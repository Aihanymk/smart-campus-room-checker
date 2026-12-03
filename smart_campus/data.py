"""Fictional booking data. Do not modify in feature work (scenario rule)."""
from datetime import datetime

from .checker import Booking

BASE_DAY = datetime(2030, 1, 15)

FICTIONAL_BOOKINGS = (
    Booking("A-101", BASE_DAY.replace(hour=9), BASE_DAY.replace(hour=10)),
    Booking("A-101", BASE_DAY.replace(hour=13), BASE_DAY.replace(hour=14, minute=30)),
    Booking("B-202", BASE_DAY.replace(hour=11), BASE_DAY.replace(hour=12)),
)

BLOCKED_ROOMS = ("C-303",)
