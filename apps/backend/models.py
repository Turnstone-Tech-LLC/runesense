"""
Database Models

SQLAlchemy ORM models for RuneSense.
"""

from sqlalchemy import Column, Integer, String, Text, DateTime, func
from sqlalchemy.ext.declarative import declarative_base
from datetime import datetime

Base = declarative_base()


class LogEntry(Base):
    """
    LogEntry model for storing AI interaction logs.

    Attributes:
        id: Primary key
        timestamp: When the interaction occurred (from log file)
        source: Which AI tool was used (claude_code, augment_code, etc.)
        prompt: User's question/request
        completion: AI's response
        model: AI model used (e.g., claude-3-5-sonnet-20241022)
        created_at: When this entry was inserted into the database
    """
    __tablename__ = "log_entries"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    timestamp = Column(DateTime, nullable=False, index=True)
    source = Column(String(50), nullable=False, index=True)
    prompt = Column(Text, nullable=False)
    completion = Column(Text, nullable=False)
    model = Column(String(100), nullable=True)
    created_at = Column(DateTime, nullable=False, default=datetime.utcnow, server_default=func.now())

    def __repr__(self):
        return f"<LogEntry(id={self.id}, source={self.source}, timestamp={self.timestamp})>"
