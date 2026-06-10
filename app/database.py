"""
Database Connection — SQLAlchemy session factory.
Uses PyMySQL driver. Compatible with MySQL 5.x and newer.
"""

from sqlalchemy import create_engine, event
from sqlalchemy.orm import sessionmaker, DeclarativeBase
from sqlalchemy.pool import QueuePool
from app.config import settings
import logging

logger = logging.getLogger(__name__)


class Base(DeclarativeBase):
    pass


engine = create_engine(
    settings.DATABASE_URL,
    poolclass=QueuePool,
    pool_size=10,
    max_overflow=20,
    pool_pre_ping=True,       # verify connections before checkout
    pool_recycle=3600,        # recycle connections every hour
    echo=settings.DEBUG,      # log SQL in development
    connect_args={
        "charset": "utf8",
        "connect_timeout": 30,
    },
)

SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine,
)


def get_db():
    """Dependency: yields a database session and ensures it's closed."""
    db = SessionLocal()
    try:
        yield db
    except Exception:
        db.rollback()
        raise
    finally:
        db.close()


def create_all_tables():
    """Create all tables defined in models (called on startup)."""
    from app.models import (  # noqa: F401 — import triggers table registration
        user, course, subject, teacher_profile, student_profile,
        teacher_subject, question_bank, exam, exam_question,
        exam_enrollment, attempt, answer, result, feedback_report,
        activity_log, notification, refresh_token
    )
    Base.metadata.create_all(bind=engine)
    logger.info("Database tables verified/created.")
