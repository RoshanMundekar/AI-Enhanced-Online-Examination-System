"""
General-purpose helper functions used across the application.
"""

from datetime import datetime, timezone
from typing import Optional
import re
import math


def utcnow() -> datetime:
    """Return timezone-aware current UTC time."""
    return datetime.now(timezone.utc)


def paginate(query, page: int = 1, per_page: int = 20):
    """Apply pagination to a SQLAlchemy query. Returns (items, total, pages)."""
    page = max(1, page)
    per_page = min(max(1, per_page), 100)
    total = query.count()
    items = query.offset((page - 1) * per_page).limit(per_page).all()
    pages = math.ceil(total / per_page) if total > 0 else 1
    return items, total, pages


def sanitize_filename(filename: str) -> str:
    """Remove unsafe characters from a filename."""
    filename = re.sub(r"[^\w\s\-.]", "", filename)
    filename = re.sub(r"\s+", "_", filename).strip("_")
    return filename[:200]


def format_datetime(dt: Optional[datetime], fmt: str = "%d %b %Y, %I:%M %p") -> str:
    """Format a datetime object to a human-readable string."""
    if dt is None:
        return "—"
    return dt.strftime(fmt)


def seconds_to_hms(seconds: Optional[int]) -> str:
    """Convert seconds to HH:MM:SS string."""
    if seconds is None:
        return "—"
    hours = seconds // 3600
    minutes = (seconds % 3600) // 60
    secs = seconds % 60
    if hours > 0:
        return f"{hours:02d}:{minutes:02d}:{secs:02d}"
    return f"{minutes:02d}:{secs:02d}"


def get_client_ip(request) -> str:
    """Extract real client IP, considering proxies."""
    forwarded_for = request.headers.get("X-Forwarded-For")
    if forwarded_for:
        return forwarded_for.split(",")[0].strip()
    return request.client.host if request.client else "unknown"


def truncate_text(text: str, max_length: int = 100) -> str:
    """Truncate text to max_length and add ellipsis."""
    if not text:
        return ""
    return text if len(text) <= max_length else text[:max_length - 3] + "..."


def is_exam_active(start_dt: datetime, end_dt: datetime) -> bool:
    """Check if an exam is currently active based on current UTC time."""
    now = utcnow().replace(tzinfo=None)
    return start_dt <= now <= end_dt
