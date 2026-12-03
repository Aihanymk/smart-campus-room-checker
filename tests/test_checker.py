import copy
from datetime import datetime, timedelta

import pytest

from smart_campus import check_availability
from smart_campus.data import BASE_DAY, BLOCKED_ROOMS, FICTIONAL_BOOKINGS

NOW = BASE_DAY.replace(hour=8)          # fixed "now" so tests are reproducible
FREE_SLOT = BASE_DAY.replace(hour=15)   # A-101 is free from 15:00


def check(room="A-101", start=FREE_SLOT, duration=60):
    return check_availability(room, start, duration, FICTIONAL_BOOKINGS, BLOCKED_ROOMS, now=NOW)


# AC1
def test_start_in_past_rejected():
    r = check(start=NOW - timedelta(minutes=1))
    assert not r.available and "future" in r.message


# AC2
@pytest.mark.parametrize("duration", [1, 60, 120])
def test_valid_durations_accepted(duration):
    assert check(duration=duration).available


@pytest.mark.parametrize("duration", [0, -5, 121])
def test_invalid_durations_rejected(duration):
    assert not check(duration=duration).available


# AC2 + AC6 — regression for Issue #2 (121-minute request)
def test_121_minutes_rejected_with_clear_message():
    r = check(duration=121)
    assert r.available is False
    assert "121 minutes" in r.message
    assert "Maximum booking length is 120 minutes" in r.message


def test_120_minutes_boundary_still_accepted():
    r = check(duration=120)
    assert r.available is True
    assert "15:00-17:00" in r.message


def test_zero_minutes_message_explains_minimum():
    r = check(duration=0)
    assert r.available is False
    assert "at least 1 minute" in r.message


def test_non_integer_duration_rejected():
    r = check(duration=60.5)
    assert r.available is False
    assert "whole number of minutes" in r.message


def test_invalid_duration_reported_before_past_start():
    # Review comment 2: duration is checked first, so the user fixes it first
    r = check(start=NOW - timedelta(minutes=1), duration=121)
    assert r.available is False
    assert "121 minutes" in r.message


def test_cli_non_integer_duration_message(capsys):
    # Review comment 3: CLI rejects 60.5 before calling the checker
    from smart_campus.cli import main
    code = main(["A-101", "2030-01-15T15:00", "60.5"])
    assert code == 2
    assert "whole minutes" in capsys.readouterr().out


# AC3
def test_overlap_unavailable():
    r = check(start=BASE_DAY.replace(hour=9, minute=30))
    assert not r.available and "overlaps" in r.message


def test_adjacent_intervals_available():
    # 10:00-11:00 touches the 09:00-10:00 booking but does not overlap it
    assert check(start=BASE_DAY.replace(hour=10), duration=60).available
    # 12:00-13:00 ends exactly when the 13:00 booking starts
    assert check(start=BASE_DAY.replace(hour=12), duration=60).available


# AC4
def test_blocked_room_unavailable():
    r = check(room="C-303")
    assert not r.available and "blocked" in r.message


# AC5
def test_bookings_unchanged():
    before = copy.deepcopy(FICTIONAL_BOOKINGS)
    for d in (0, 60, 120, 121):
        check(duration=d)
    check(start=BASE_DAY.replace(hour=9, minute=30))
    assert FICTIONAL_BOOKINGS == before
