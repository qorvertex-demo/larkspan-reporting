"""Reporting periods and money, with no Django, so they are tested on their own."""
from __future__ import annotations

from datetime import date, timedelta


def month_bounds(year: int, month: int) -> tuple[date, date]:
    """[first day, first day of the next month) — half-open, as the SQL uses it."""
    if not 1 <= month <= 12:
        raise ValueError(f"month must be 1-12, got {month}")
    start = date(year, month, 1)
    end = date(year + (month == 12), month % 12 + 1, 1)
    return start, end


def week_bounds(day: date) -> tuple[date, date]:
    """The Monday-to-Monday week holding `day`."""
    start = day - timedelta(days=day.weekday())
    return start, start + timedelta(days=7)


def dollars(cents: int | None) -> str:
    return f"{(cents or 0) / 100:.2f}"
