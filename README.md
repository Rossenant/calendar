# Cyprus public holidays — phone calendar

All-day events for Cyprus public holidays, with a reminder 7 days before.

## Option 1 — subscribe once (recommended)

Subscribe to the feed and it stays current: it covers the current year and the
next two, and a GitHub Action rolls it forward every 1 January.

Feed URL:

```
https://raw.githubusercontent.com/Rossenant/calendar/main/cyprus_holidays.ics
```

**iPhone:** Settings → Calendar → Accounts → Add Account → Other → Add Subscribed
Calendar → paste the URL. Then turn **Remove Alerts** off, or the 7-day reminder is dropped.

**Android / Google Calendar:** on a computer open calendar.google.com → Other
calendars **+** → From URL → paste the URL. Google ignores reminders inside
subscribed feeds, so open the calendar's settings and set a default
notification for all-day events (for example, 7 days before at 09:00).

## Option 2 — import a single year

Open `cyprus_YYYY_holiday_reminders.ics` on the phone (or import it in Google
Calendar on the web). Imported events keep their reminders, but they do not update.

## A new year

```
python generate.py 2028        # cyprus_2028_holiday_reminders.ics
python generate.py --feed      # rebuild cyprus_holidays.ics
```

Fixed dates live in `FIXED` in `generate.py`; Green Monday, Good Friday, Easter
Monday and Pentecost Monday are computed from Orthodox Easter. Check the result
against the official list once a year, in case a one-off holiday is announced.
