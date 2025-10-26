"""
RuneSense Backend API

FastAPI application for ingesting and serving AI interaction logs.
"""

from fastapi import FastAPI, HTTPException, Depends
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from datetime import datetime, date
from typing import List, Optional
import os
from dotenv import load_dotenv

from database import get_db, engine, Base
from models import LogEntry
from schemas import LogEntryCreate, LogEntryResponse, SummaryResponse
import anthropic

# Load environment variables
load_dotenv()

# Initialize FastAPI app
app = FastAPI(
    title="RuneSense API",
    description="AI-augmented developer journal backend",
    version="0.1.0"
)

# Configure CORS
allowed_origins = os.getenv("ALLOWED_ORIGINS", "http://localhost:5173").split(",")
app.add_middleware(
    CORSMiddleware,
    allow_origins=allowed_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Create database tables
Base.metadata.create_all(bind=engine)

# Initialize Anthropic client (lazy loading to avoid startup errors if key missing)
_anthropic_client = None

def get_anthropic_client():
    """Get or create Anthropic client"""
    global _anthropic_client
    if _anthropic_client is None:
        api_key = os.getenv("ANTHROPIC_API_KEY")
        if not api_key:
            raise HTTPException(
                status_code=500,
                detail="ANTHROPIC_API_KEY not configured"
            )
        _anthropic_client = anthropic.Anthropic(api_key=api_key)
    return _anthropic_client


@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "timestamp": datetime.utcnow().isoformat(),
        "version": "0.1.0"
    }


@app.post("/api/logs", response_model=LogEntryResponse, status_code=201)
async def create_log_entry(
    log_entry: LogEntryCreate,
    db: Session = Depends(get_db)
):
    """
    Ingest a new log entry from the watcher.

    Args:
        log_entry: Log entry data (timestamp, source, prompt, completion)
        db: Database session

    Returns:
        Created log entry with ID
    """
    try:
        # Create database entry
        db_entry = LogEntry(
            timestamp=log_entry.timestamp,
            source=log_entry.source,
            prompt=log_entry.prompt,
            completion=log_entry.completion,
            model=log_entry.model
        )
        db.add(db_entry)
        db.commit()
        db.refresh(db_entry)

        return db_entry
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=500, detail=f"Failed to create log entry: {str(e)}")


@app.get("/api/logs", response_model=List[LogEntryResponse])
async def get_logs(
    date: Optional[str] = None,
    source: Optional[str] = None,
    limit: int = 100,
    offset: int = 0,
    db: Session = Depends(get_db)
):
    """
    Retrieve log entries with optional filtering.

    Args:
        date: Filter by date (YYYY-MM-DD format)
        source: Filter by source (claude_code, augment_code)
        limit: Maximum number of entries to return (default: 100)
        offset: Number of entries to skip (default: 0)
        db: Database session

    Returns:
        List of log entries
    """
    query = db.query(LogEntry)

    # Apply filters
    if date:
        try:
            filter_date = datetime.strptime(date, "%Y-%m-%d").date()
            query = query.filter(
                db.func.date(LogEntry.timestamp) == filter_date
            )
        except ValueError:
            raise HTTPException(status_code=400, detail="Invalid date format. Use YYYY-MM-DD")

    if source:
        query = query.filter(LogEntry.source == source)

    # Order by timestamp descending (most recent first)
    query = query.order_by(LogEntry.timestamp.desc())

    # Apply pagination
    logs = query.offset(offset).limit(limit).all()

    return logs


@app.get("/api/summary/today", response_model=SummaryResponse)
async def get_today_summary(db: Session = Depends(get_db)):
    """
    Generate AI-powered summary of today's interactions.

    This endpoint:
    1. Fetches all log entries from today
    2. Sends them to Claude 3.5 Haiku for summarization
    3. Returns a structured summary

    Returns:
        Summary with key topics, insights, and suggestions
    """
    # Get today's date
    today = date.today()

    # Fetch today's logs
    logs = db.query(LogEntry).filter(
        db.func.date(LogEntry.timestamp) == today
    ).order_by(LogEntry.timestamp).all()

    if not logs:
        return SummaryResponse(
            date=today.isoformat(),
            entry_count=0,
            summary="No interactions recorded today.",
            topics=[],
            insights=[],
            suggestions=[]
        )

    # Prepare context for AI summarization
    interactions = []
    for log in logs:
        interactions.append(f"[{log.timestamp.strftime('%H:%M')}] {log.source}\nQ: {log.prompt[:200]}...\nA: {log.completion[:200]}...")

    context = "\n\n".join(interactions)

    # Generate summary using Claude (placeholder for now)
    try:
        client = get_anthropic_client()

        prompt = f"""Analyze these AI coding interactions from today and provide:
1. Main topics/tasks worked on
2. Key insights or patterns observed
3. Suggested follow-ups or areas to explore

Interactions:
{context}

Provide a concise analysis in JSON format:
{{
  "topics": ["topic1", "topic2", ...],
  "insights": ["insight1", "insight2", ...],
  "suggestions": ["suggestion1", "suggestion2", ...]
}}"""

        # Call Claude API
        response = client.messages.create(
            model="claude-3-5-haiku-20241022",
            max_tokens=1000,
            messages=[{"role": "user", "content": prompt}]
        )

        # Parse response (simplified - in production, use proper JSON parsing)
        summary_text = response.content[0].text

        # For MVP, return a simplified response
        # TODO: Parse JSON from Claude's response properly
        return SummaryResponse(
            date=today.isoformat(),
            entry_count=len(logs),
            summary=summary_text,
            topics=["Backend development", "API design"],  # Placeholder
            insights=["Active learning session"],  # Placeholder
            suggestions=["Add error handling", "Write tests"]  # Placeholder
        )

    except Exception as e:
        # Fallback if AI summarization fails
        return SummaryResponse(
            date=today.isoformat(),
            entry_count=len(logs),
            summary=f"Recorded {len(logs)} interactions today. AI summarization temporarily unavailable: {str(e)}",
            topics=[],
            insights=[],
            suggestions=[]
        )


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
