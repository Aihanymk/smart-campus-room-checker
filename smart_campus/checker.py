"""Smart Campus Room Availability Checker.

Acceptance criteria (shared):
  AC1: start time is in the future.
  AC2: duration is > 0 and <= 120 minutes.
  AC3: overlapping bookings are unavailable.
  AC4: blocked room is unavailable.
  AC5: result is clear; bookings remain unchanged.
  AC6: invalid inputs show understandable feedback.
"""
from dataclasses import dataclass
from datetime import datetime, timedelta
from typing import Iterable, Optional

MAX_DURATION_MINUTES = 120


@dataclass(frozen=True)
class Booking:
    room: str
    start: datetime
    end: datetime


@dataclass(frozen=True)
class Result:
    available: bool
    message: str


def _overlaps(a_start, a_end, b_start, b_end) -> bool:
    # Half-open intervals [start, end): adjacent bookings do NOT overlap.
    return a_start < b_end and b_start < a_end


def check_availability(
    room: str,
    start: datetime,
    duration_minutes: int,
    bookings: Iterable[Booking],
    blocked_rooms: Iterable[str] = (),
    now: Optional[datetime] = None,
) -> Result:
    """Return whether `room` can be booked. Never mutates `bookings`."""
    now = now or datetime.now()

    if not isinstance(duration_minutes, int) or isinstance(duration_minutes, bool):
        return Result(False, "Invalid duration: enter a whole number of minutes.")
    if duration_minutes <= 0:
        return Result(
            False,
            f"Invalid duration: {duration_minutes} minutes. "
            f"Duration must be at least 1 minute.",
        )
    if duration_minutes > MAX_DURATION_MINUTES:
        return Result(
            False,
            f"Invalid duration: {duration_minutes} minutes. "
            f"Maximum booking length is {MAX_DURATION_MINUTES} minutes; "
            f"please choose {MAX_DURATION_MINUTES} minutes or less.",
        )
    if start <= now:
        return Result(False, "Start time must be in the future.")
    if room in set(blocked_rooms):
        return Result(False, f"Room {room} is blocked and cannot be booked.")

    end = start + timedelta(minutes=duration_minutes)
    for b in bookings:
        if b.room == room and _overlaps(start, end, b.start, b.end):
            return Result(
                False,
                f"Room {room} is unavailable: overlaps booking "
                f"{b.start:%H:%M}-{b.end:%H:%M}.",
            )
    return Result(True, f"Room {room} is available {start:%H:%M}-{end:%H:%M}.")
