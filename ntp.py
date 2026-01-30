"""NTP Time synchronization for Central European Time (CET/CEST)."""

import time

import ntptime
from machine import RTC

MIN_VALID_YEAR = 2021


class InvalidYearError(RuntimeError):
    """Exception raised when NTP returns an implausible year."""


def _validate_time():
    """Check if the synchronized system time is plausible."""
    if time.localtime()[0] < MIN_VALID_YEAR:
        raise InvalidYearError("NTP returned invalid year")


def cettime():
    """
    Calculate CET/CEST offset based on UTC system time.

    Returns:
        tuple: (year, month, day, weekday, hour, minute, second, microsecond)

    """
    year = time.localtime()[0]

    # DST: last Sunday of March to last Sunday of October
    dst_start = time.mktime(
        (year, 3, (31 - (int(5 * year / 4 + 4)) % 7), 1, 0, 0, 0, 0),
    )
    dst_end = time.mktime(
        (year, 10, (31 - (int(5 * year / 4 + 1)) % 7), 1, 0, 0, 0, 0),
    )

    now_utc = time.time()
    offset = 7200 if dst_start <= now_utc < dst_end else 3600

    cet_tuple = time.localtime(now_utc + offset)
    y, m, d, hh, mm, ss, wd, _ = cet_tuple
    return y, m, d, wd + 1, hh, mm, ss, 0


def sync():
    """Sync system RTC with NTP and apply local timezone offset."""
    print("Synchronizing RTC with NTP (UTC)...")
    rtc = RTC()
    for attempt in range(3):
        try:
            ntptime.settime()
            _validate_time()

            new_time = cettime()
            rtc.datetime(new_time)
            print(f"RTC set to CET/CEST: {new_time[4]:02d}:{new_time[5]:02d}")
            return True  # noqa: TRY300
        except (OSError, InvalidYearError) as e:
            print(f"NTP attempt {attempt + 1} failed: {e}")
            time.sleep(2)
    return False
