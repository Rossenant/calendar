"""Generate Cyprus public-holiday calendars (.ics) for any year.

Fixed-date holidays are listed below; movable ones are derived from
Orthodox Easter, so no manual date lookup is needed for a new year.

Usage:
    python generate.py 2027            # cyprus_2027_holiday_reminders.ics
    python generate.py 2027 2028       # one file per year
    python generate.py --feed          # cyprus_holidays.ics: this year + next 2 (for subscription)
"""
import sys
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

REMINDER_DAYS = 7

FIXED = [
    ((1, 1), "new-year", "New Year's Day"),
    ((1, 6), "epiphany", "Epiphany"),
    ((3, 25), "greek-independence", "Greek Independence Day"),
    ((4, 1), "cyprus-national", "Cyprus National Holiday"),
    ((5, 1), "labour-day", "Labour Day"),
    ((8, 15), "assumption", "Assumption Day"),
    ((10, 1), "cyprus-independence", "Cyprus Independence Day"),
    ((10, 28), "ochi", "Ochi Day"),
    ((12, 25), "christmas", "Christmas Day"),
    ((12, 26), "boxing-day", "Boxing Day"),
]

# Offsets in days from Orthodox Easter Sunday.
MOVABLE = [
    (-48, "green-monday", "Green Monday"),
    (-2, "good-friday", "Good Friday"),
    (1, "easter-monday", "Easter Monday"),
    (50, "pentecost-monday", "Pentecost Monday"),
]


def orthodox_easter(year: int) -> date:
    """Meeus' Julian algorithm, converted to the Gregorian calendar (valid 1900-2099)."""
    a, b, c = year % 4, year % 7, year % 19
    d = (19 * c + 15) % 30
    e = (2 * a + 4 * b - d + 34) % 7
    month, day = divmod(d + e + 114, 31)
    return date(year, month, day + 1) + timedelta(days=13)


def holidays(year: int):
    easter = orthodox_easter(year)
    items = [(date(year, m, d), slug, name) for (m, d), slug, name in FIXED]
    items += [(easter + timedelta(days=off), slug, name) for off, slug, name in MOVABLE]
    return sorted(items)


def vevent(day: date, slug: str, name: str, stamp: str) -> list[str]:
    return [
        "BEGIN:VEVENT",
        # Stable UID: re-importing or refreshing a subscription updates events instead of duplicating them.
        f"UID:{day:%Y%m%d}-{slug}@cyprus-holidays",
        f"DTSTAMP:{stamp}",
        f"DTSTART;VALUE=DATE:{day:%Y%m%d}",
        f"DTEND;VALUE=DATE:{day + timedelta(days=1):%Y%m%d}",
        f"SUMMARY:🇨🇾 {name}",
        f"DESCRIPTION:Public holiday in Cyprus. Reminder {REMINDER_DAYS} days before.",
        "TRANSP:TRANSPARENT",
        "BEGIN:VALARM",
        f"TRIGGER:-P{REMINDER_DAYS}D",
        "ACTION:DISPLAY",
        f"DESCRIPTION:{name} in {REMINDER_DAYS} days",
        "END:VALARM",
        "END:VEVENT",
    ]


def calendar(years: list[int], title: str) -> str:
    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    lines = [
        "BEGIN:VCALENDAR",
        "VERSION:2.0",
        "CALSCALE:GREGORIAN",
        "METHOD:PUBLISH",
        "PRODID:-//Cyprus Holidays//Rossenant calendar//EN",
        f"X-WR-CALNAME:{title}",
        "X-WR-TIMEZONE:Europe/Nicosia",
        "REFRESH-INTERVAL;VALUE=DURATION:P1D",
        "X-PUBLISHED-TTL:P1D",
    ]
    for y in years:
        for day, slug, name in holidays(y):
            lines += vevent(day, slug, name, stamp)
    lines.append("END:VCALENDAR")
    return "\r\n".join(lines) + "\r\n"


def write(path: str, text: str) -> None:
    Path(path).write_text(text, encoding="utf-8", newline="")
    print(f"wrote {path}")


def main(argv: list[str]) -> None:
    if not argv:
        sys.exit(__doc__)
    if argv == ["--feed"]:
        this = date.today().year
        years = [this, this + 1, this + 2]
        write("cyprus_holidays.ics", calendar(years, "Cyprus Public Holidays"))
        return
    for y in map(int, argv):
        write(f"cyprus_{y}_holiday_reminders.ics", calendar([y], f"Cyprus Public Holidays {y}"))


if __name__ == "__main__":
    main(sys.argv[1:])
