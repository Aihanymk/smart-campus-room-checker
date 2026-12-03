"""Tiny CLI: python -m smart_campus.cli ROOM YYYY-MM-DDTHH:MM DURATION_MIN"""
import sys
from datetime import datetime

from .checker import check_availability
from .data import BLOCKED_ROOMS, FICTIONAL_BOOKINGS


def main(argv=None) -> int:
    argv = sys.argv[1:] if argv is None else argv
    if len(argv) != 3:
        print("Usage: python -m smart_campus.cli ROOM YYYY-MM-DDTHH:MM DURATION_MIN")
        return 2
    room, start_s, dur_s = argv
    try:
        start = datetime.fromisoformat(start_s)
        duration = int(dur_s)
    except ValueError:
        print("Invalid input: use ROOM YYYY-MM-DDTHH:MM DURATION_MIN (whole minutes).")
        return 2
    result = check_availability(room, start, duration, FICTIONAL_BOOKINGS, BLOCKED_ROOMS)
    print(("AVAILABLE: " if result.available else "UNAVAILABLE: ") + result.message)
    return 0 if result.available else 1


if __name__ == "__main__":
    raise SystemExit(main())
