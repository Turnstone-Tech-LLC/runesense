# RuneSense Backend

FastAPI backend for ingesting and serving AI interaction logs.

## Features

- **Log Ingestion:** REST API for receiving log entries from the watcher
- **Storage:** SQLite database for local storage (PostgreSQL-ready)
- **AI Summaries:** Claude 3.5 Haiku integration for daily summaries
- **CORS Enabled:** Configured for local frontend development

## API Endpoints

### Health Check
```
GET /health
```
Returns API health status.

### Create Log Entry
```
POST /api/logs
Content-Type: application/json

{
  "timestamp": "2025-10-26T15:30:00Z",
  "source": "claude_code",
  "prompt": "How do I...",
  "completion": "Here's how...",
  "model": "claude-3-5-sonnet-20241022"
}
```
Ingest a new log entry.

### Get Log Entries
```
GET /api/logs?date=2025-10-26&source=claude_code&limit=50&offset=0
```
Retrieve log entries with optional filtering.

**Query Parameters:**
- `date` (optional): Filter by date (YYYY-MM-DD)
- `source` (optional): Filter by source (claude_code, augment_code)
- `limit` (optional): Max entries to return (default: 100)
- `offset` (optional): Number of entries to skip (default: 0)

### Get Today's Summary
```
GET /api/summary/today
```
Generate AI-powered summary of today's interactions.

## Setup

### Prerequisites
- Python 3.11+
- Anthropic API key

### Installation

1. **Create virtual environment:**
   ```bash
   python -m venv venv
   source venv/bin/activate  # Windows: venv\Scripts\activate
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Configure environment:**
   ```bash
   cp .env.example .env
   # Edit .env and add your ANTHROPIC_API_KEY
   ```

4. **Initialize database:**
   ```bash
   python database.py
   ```

### Running the Server

**Development mode (auto-reload):**
```bash
uvicorn main:app --reload
```

**Production mode:**
```bash
uvicorn main:app --host 0.0.0.0 --port 8000
```

The API will be available at `http://localhost:8000`.

**API Documentation:** Visit `http://localhost:8000/docs` for interactive Swagger UI.

## Database

### SQLite (Default)
The default configuration uses SQLite with a local file `runesense.db`.

**Pros:**
- Zero configuration
- Portable (single file)
- Perfect for local development

**Cons:**
- Not ideal for concurrent writes
- Single-machine only

### PostgreSQL (Optional)
For production or multi-user setups, you can use PostgreSQL:

```bash
# In .env
DATABASE_URL=postgresql://user:password@localhost/runesense
```

## Project Structure

```
apps/backend/
├── main.py           # FastAPI app and endpoints
├── models.py         # SQLAlchemy models
├── database.py       # Database configuration
├── schemas.py        # Pydantic schemas
├── requirements.txt  # Python dependencies
├── .env.example      # Environment template
└── README.md         # This file
```

## Development

### Adding New Endpoints

1. Define Pydantic schemas in `schemas.py`
2. Add endpoint to `main.py`
3. Test with Swagger UI at `/docs`

### Database Migrations

For now, we're using `Base.metadata.create_all()` for table creation.

For production, consider using Alembic:
```bash
pip install alembic
alembic init alembic
# Follow Alembic documentation for migrations
```

## Troubleshooting

### API Key Error
```
ANTHROPIC_API_KEY not configured
```
**Solution:** Add your API key to `.env` file.

### Database Locked
```
OperationalError: database is locked
```
**Solution:** SQLite doesn't handle concurrent writes well. Consider PostgreSQL for multi-process setups.

### CORS Error
```
Access to fetch blocked by CORS policy
```
**Solution:** Add your frontend URL to `ALLOWED_ORIGINS` in `.env`.

## License

MIT License - see [LICENSE](../../LICENSE) for details.
