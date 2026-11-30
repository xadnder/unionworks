#!/usr/bin/env python3
"""
Build _data/events.json from OFNHP's public Google Calendar.

WHO RUNS THIS
  The GitHub workflow (.github/workflows/pages.yml) runs it before every site
  build: on every push, every hour, and when someone clicks "Run workflow".
  You can also run it by hand from the repo root:
      pip install -r tools/requirements.txt
      python tools/build_events.py                 # downloads the feed
      python tools/build_events.py basic.ics       # or reads a saved copy

WHAT IT DOES (decisions are in DECISIONS.md, D-18)
  1. Downloads the calendar's public feed (the .ics file Google publishes).
  2. Expands repeating events ("every 3rd Thursday") into real dates for the
     next WINDOW_DAYS days.
  3. Cleans each event ONCE, here, so the page template stays simple:
     Title Case titles, a category, readable dates and times, online / in
     person, a map link for street addresses, the Zoom link pulled out of
     Zoom's long invitation text, and safe, tidy description HTML.
  4. Writes _data/events.json. Jekyll reads it like any other _data file.

IF GOOGLE CAN'T BE REACHED
  It still writes events.json, with "ok": false and no events, and exits
  normally. The page then shows a link to Google Calendar instead of a list.
  WHY: a hiccup at Google must never stop the rest of the site from deploying.

The calendar ID comes from _config.yml (events_calendar_id), so it lives in
one place.
"""
import datetime as dt
import html
import json
import os
import re
import sys
import urllib.parse
import urllib.request
from html.parser import HTMLParser
from pathlib import Path
from zoneinfo import ZoneInfo

import icalendar
import recurring_ical_events

sys.path.insert(0, str(Path(__file__).resolve().parent))
from titlecase import title_case  # the site's own Title Case rule (D-13)

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "_data" / "events.json"
TZ = ZoneInfo("America/Los_Angeles")
WINDOW_DAYS = 92          # about three months ahead

# ---------------------------------------------------------------------------
# Categories. First match wins, so order matters. Each rule is a list of
# words; an event matches if its title contains ANY of them (any capitals).
# To add a category: add a line here AND a filter button appears by itself.
# Anything that matches nothing lands in the last one, "Events & Actions".
# ---------------------------------------------------------------------------
CATEGORIES = [
    ("steward-councils",   "Steward Councils",     ["steward council"]),
    ("labor-councils",     "Labor Councils",       ["labor council"]),
    ("membership",         "Membership Meetings",  ["membership meeting"]),
    ("committees",         "Committees & Board",   ["committee", "committe", "executive board", "e-board", "peac"]),
]
DEFAULT_CATEGORY = ("events", "Events & Actions")


# --------------------------------------------------------------- the feed --
def calendar_id():
    for line in (ROOT / "_config.yml").read_text().splitlines():
        m = re.match(r'\s*events_calendar_id:\s*"?([^"\s#]+)"?', line)
        if m:
            return m.group(1)
    sys.exit("events_calendar_id is missing from _config.yml")


def feed_url(cal_id):
    return ("https://calendar.google.com/calendar/ical/"
            + urllib.parse.quote(cal_id) + "/public/basic.ics")


def load_feed(cal_id, path=None):
    if path:
        return Path(path).read_bytes()
    req = urllib.request.Request(feed_url(cal_id), headers={"User-Agent": "ofnhp-site-calendar"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.read()


# ------------------------------------------------------------ description --
class _Cleaner(HTMLParser):
    """Keeps only simple, safe formatting. Everything else is dropped but its
    text is kept. Links keep their address only if it is web, email or phone."""
    KEEP = {"p", "br", "ul", "ol", "li", "strong", "b", "em", "i", "a"}

    DROP = {"script", "style"}                 # drop these AND their contents

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.out = []
        self.links = []      # was each open <a> kept? so its </a> matches
        self.skip = 0

    def handle_starttag(self, tag, attrs):
        if tag in self.DROP:
            self.skip += 1
            return
        if tag not in self.KEEP:
            if tag in ("div", "tr"):
                self.out.append("<br>")
            return
        if tag == "a":
            href = dict(attrs).get("href", "") or ""
            ok = bool(re.match(r"(https?:|mailto:|tel:)", href, re.I))
            self.links.append(ok)
            if not ok:
                return
            self.out.append('<a href="%s" rel="noopener">' % html.escape(href, quote=True))
        elif tag == "br":
            self.out.append("<br>")
        else:
            self.out.append("<%s>" % tag)

    def handle_endtag(self, tag):
        if tag in self.DROP:
            self.skip = max(0, self.skip - 1)
            return
        if tag == "a" and not (self.links.pop() if self.links else False):
            return
        if tag in self.KEEP and tag != "br":
            self.out.append("</%s>" % tag)

    def handle_data(self, data):
        if self.skip:
            return
        self.out.append(html.escape(data.replace("\xa0", " "), quote=False))


def _linkify(text):
    return re.sub(r"(https?://[^\s<]+)", r'<a href="\1" rel="noopener">\1</a>', text)


def clean_description(raw):
    """Returns (description_html, zoom_join_url)."""
    if not raw:
        return "", ""
    raw = str(raw)

    # The Zoom join link: the one with /j/ (the others are .ics downloads).
    m = re.search(r"https://[\w.-]*zoom\.us/j/[^\s\"<]+", raw)
    join = html.unescape(m.group(0)) if m else ""

    # Zoom's pasted invitation ("X is inviting you to a scheduled Zoom
    # meeting…", old dates, meeting ID, passcode) is noise on a web page.
    # Keep only what was written before it.
    cut = re.search(r"(<p>)?[^<>]*is inviting you to a scheduled Zoom meeting", raw)
    if cut:
        raw = raw[:cut.start()]

    if "<" not in raw:                       # plain text: keep line breaks
        raw = _linkify(html.escape(raw)).replace("\n", "<br>")
    c = _Cleaner()
    c.feed(raw)
    out = "".join(c.out)

    # Tidy: no empty paragraphs, no runs of line breaks, nothing dangling.
    out = re.sub(r"<p>\s*</p>", "", out)
    out = re.sub(r"(\s*<br>\s*){3,}", "<br><br>", out)
    out = re.sub(r"^(\s*<br>)+|(<br>\s*)+$", "", out.strip())
    out = re.sub(r"(<br>\s*)+(</?(ul|ol|p)>)", r"\2", out)
    out = re.sub(r"(<br>\s*)+</li>", "</li>", out)
    if not re.sub(r"<[^>]+>|\s", "", out):
        out = ""
    return out, join


# --------------------------------------------------------------- location --
ONLINE_WORDS = re.compile(r"^(virtual|zoom|online|teams|microsoft teams)\b", re.I)
STREET = re.compile(r"\d+\s+\S.*\b(rd|road|ave|avenue|st|street|blvd|way|dr|drive|ln|lane|pkwy|hwy|ct|pl)\b|\b(OR|WA)\s+9\d{4}", re.I)


def place(loc, join):
    """Returns (mode, place_text, map_url). mode: online | in-person | hybrid | ''."""
    loc = re.sub(r"\s+", " ", (loc or "")).strip()
    if not loc:
        return ("online" if join else ""), "", ""
    m = ONLINE_WORDS.match(loc)
    if m:
        rest = loc[m.end():].lstrip(" /-,").strip()
        return ("hybrid" if rest else "online"), rest, ""
    mode = "hybrid" if join else "in-person"
    map_url = ("https://www.google.com/maps/search/?api=1&query=" + urllib.parse.quote(loc)) if STREET.search(loc) else ""
    return mode, loc, map_url


# ------------------------------------------------------------ dates/times --
def _time(t):
    s = t.strftime("%I:%M %p").lstrip("0")
    return s.replace(":00 ", " ")                    # "6 PM", "6:30 PM"


def when(start, end, all_day):
    if all_day:
        last = end - dt.timedelta(days=1) if end else start
        if last > start:
            return "All day, through " + last.strftime("%a %b ") + str(last.day)
        return "All day"
    if end and end.date() != start.date():
        return "%s, %s – %s %s" % (_time(start), start.strftime("%a %b %-d"), end.strftime("%a %b %-d,"), _time(end))
    if not end or end == start:
        return _time(start)
    a, b = _time(start), _time(end)
    if a[-2:] == b[-2:]:                             # "6 – 7:30 PM", not "6 PM – 7:30 PM"
        a = a[:-3]
    return "%s – %s" % (a, b)


ORD = {1: "1st", 2: "2nd", 3: "3rd", 4: "4th", 5: "5th", -1: "last"}
DAYS = {"MO": "Monday", "TU": "Tuesday", "WE": "Wednesday", "TH": "Thursday", "FR": "Friday", "SA": "Saturday", "SU": "Sunday"}


def repeats(rrule):
    """A short, human version of the repeat rule, or "" if it's unusual."""
    if not rrule:
        return ""
    freq = rrule.get("FREQ", [""])[0]
    every = int(rrule.get("INTERVAL", [1])[0])
    byday = rrule.get("BYDAY", [])
    if freq == "WEEKLY":
        days = ", ".join(DAYS.get(str(d)[-2:], "") for d in byday)
        return ("Every " if every == 1 else "Every other " if every == 2 else "Every %d weeks on " % every) + (days or "week")
    if freq == "MONTHLY" and len(byday) == 1:
        m = re.match(r"([+-]?\d)?(\w\w)", str(byday[0]))
        n = int(m.group(1)) if m.group(1) else int(rrule.get("BYSETPOS", [0])[0] or 0)
        if n in ORD:
            return ("Monthly" if every == 1 else "Every %d months" % every) + ", %s %s" % (ORD[n], DAYS[m.group(2)])
    if freq == "MONTHLY":
        return "Monthly" if every == 1 else "Every %d months" % every
    if freq == "YEARLY":
        return "Yearly"
    if freq == "DAILY":
        return "Daily"
    return "Repeats"


def gcal_add(title, start, end, all_day, details, loc):
    """A link that opens Google Calendar with this one event filled in."""
    if all_day:
        dates = start.strftime("%Y%m%d") + "/" + (end or start + dt.timedelta(days=1)).strftime("%Y%m%d")
    else:
        f = lambda d: d.astimezone(dt.timezone.utc).strftime("%Y%m%dT%H%M%SZ")
        dates = f(start) + "/" + f(end or start)
    q = {"action": "TEMPLATE", "text": title, "dates": dates, "ctz": "America/Los_Angeles"}
    if loc:
        q["location"] = loc
    if details:
        q["details"] = details[:900]
    return "https://calendar.google.com/calendar/render?" + urllib.parse.urlencode(q)


def category(title):
    t = title.lower()
    for key, label, words in CATEGORIES:
        if any(w in t for w in words):
            return key, label
    return DEFAULT_CATEGORY


# ------------------------------------------------------------------ build --
def build(ics_bytes, today):
    cal = icalendar.Calendar.from_ical(ics_bytes)
    # Repeat rules live on the "master" copy of a repeating event; occurrences
    # point back to it by UID. Collect them so each occurrence can say how it repeats.
    rules = {}
    for comp in cal.walk("VEVENT"):
        if comp.get("RRULE") and not comp.get("RECURRENCE-ID"):
            rules[str(comp.get("UID"))] = comp.get("RRULE")

    end_day = today + dt.timedelta(days=WINDOW_DAYS)
    events = []
    for e in recurring_ical_events.of(cal).between(today, end_day):
        if str(e.get("STATUS", "")).upper() == "CANCELLED":
            continue
        s = e["DTSTART"].dt
        all_day = not isinstance(s, dt.datetime)
        en = e["DTEND"].dt if e.get("DTEND") else None
        if all_day:
            start, end = s, en
            start_dt = dt.datetime.combine(s, dt.time(0), TZ)
            end_dt = dt.datetime.combine(en or s + dt.timedelta(days=1), dt.time(0), TZ)
        else:
            start = s.astimezone(TZ) if s.tzinfo else s.replace(tzinfo=TZ)
            end = (en.astimezone(TZ) if en.tzinfo else en.replace(tzinfo=TZ)) if en else None
            start_dt, end_dt = start, end or start
        day = start if all_day else start.date()

        title = title_case(re.sub(r"\s+", " ", str(e.get("SUMMARY", "Untitled"))).strip())
        desc_html, join = clean_description(e.get("DESCRIPTION", ""))
        mode, where, map_url = place(str(e.get("LOCATION", "")), join)
        uid = str(e.get("UID", ""))
        rrule = rules.get(uid)
        cat_key, cat_label = category(title)
        plain = re.sub(r"<[^>]+>", " ", desc_html)
        plain = re.sub(r"\s+", " ", html.unescape(plain)).strip()

        events.append({
            "id": re.sub(r"[^\w-]", "", uid.split("@")[0])[:40] + "-" + day.strftime("%Y%m%d"),
            "title": title,
            "category": cat_key,
            "category_label": cat_label,
            "start": start_dt.isoformat(),
            "end": end_dt.isoformat(),
            "date_key": day.strftime("%Y-%m"),
            "month_label": day.strftime("%B %Y"),
            "weekday": day.strftime("%a"),
            "day": day.day,
            "month_short": day.strftime("%b"),
            "date_long": day.strftime("%A, %B ") + str(day.day),
            "time": when(start, end, all_day),
            "all_day": all_day,
            "repeats": repeats(rrule) if rrule else "",
            "one_off": not rrule,   # the library marks every occurrence with RECURRENCE-ID, so go by the rule
            "mode": mode,
            "place": where,
            "map_url": map_url,
            "join_url": join,
            "description": desc_html,
            "add_url": gcal_add(title, start, end, all_day, plain, str(e.get("LOCATION", "")).strip()),
        })

    events.sort(key=lambda x: (x["start"], x["title"]))
    months = []
    for ev in events:
        if not months or months[-1]["key"] != ev["date_key"]:
            months.append({"key": ev["date_key"], "label": ev["month_label"], "events": []})
        months[-1]["events"].append(ev)

    used = {ev["category"] for ev in events}
    cats = [{"key": k, "label": l} for k, l, _ in CATEGORIES + [DEFAULT_CATEGORY + (None,)] if k in used]
    # Events & Actions first: one-off rallies and trainings are what most members look for.
    cats.sort(key=lambda c: c["key"] != DEFAULT_CATEGORY[0])
    return events, months, cats


def highlights(events, limit=4):
    """"Coming Up" at the top of the page: the next few Events & Actions
    (rallies, trainings, celebrations), each title once. Meetings that happen
    every month don't need a spotlight."""
    out, seen = [], set()
    for e in events:
        if e["category"] == DEFAULT_CATEGORY[0] and e["title"] not in seen:
            seen.add(e["title"])
            out.append(e)
    return out[:limit]


def main():
    cal_id = calendar_id()
    now = dt.datetime.now(TZ)
    if os.environ.get("OFNHP_EVENTS_TODAY"):          # testing only: pretend it's another day
        now = dt.datetime.combine(dt.date.fromisoformat(os.environ["OFNHP_EVENTS_TODAY"]), dt.time(9), TZ)
    result = {
        "ok": True,
        "calendar_id": cal_id,
        "feed_url": feed_url(cal_id),
        "updated": now.isoformat(timespec="minutes"),
        "updated_label": now.strftime("%a %b ") + str(now.day) + ", " + _time(now),
        "window_days": WINDOW_DAYS,
        # "Add the whole calendar to mine" links. Google reads the ID; Apple and
        # Outlook subscribe to the feed (webcal:// opens the calendar app).
        "subscribe": {
            "google": "https://calendar.google.com/calendar/render?cid=" + urllib.parse.quote(cal_id),
            "webcal": feed_url(cal_id).replace("https://", "webcal://", 1),
            "outlook": "https://outlook.live.com/calendar/0/addfromweb?" + urllib.parse.urlencode({"url": feed_url(cal_id), "name": "OFNHP Events"}),
            "view": "https://calendar.google.com/calendar/embed?" + urllib.parse.urlencode({"src": cal_id, "ctz": "America/Los_Angeles", "mode": "AGENDA"}),
        },
    }
    try:
        events, months, cats = build(load_feed(cal_id, sys.argv[1] if len(sys.argv) > 1 else None), now.date())
        result.update({"count": len(events), "categories": cats,
                       "highlights": highlights(events),
                       "months": months})
        print("events.json: %d events in %d months" % (len(events), len(months)))
    except Exception as exc:  # see "IF GOOGLE CAN'T BE REACHED" above
        result.update({"ok": False, "error": str(exc)[:200], "count": 0,
                       "categories": [], "highlights": [], "months": []})
        print("WARNING: calendar not loaded:", exc, file=sys.stderr)
    OUT.write_text(json.dumps(result, indent=1, ensure_ascii=False) + "\n")


if __name__ == "__main__":
    main()
