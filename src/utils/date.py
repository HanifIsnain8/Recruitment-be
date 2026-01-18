from datetime import datetime, time, date, timezone, timedelta
from zoneinfo import ZoneInfo

MONTH_ID = {
    1: "Januari", 2: "Februari", 3: "Maret", 4: "April",
    5: "Mei", 6: "Juni", 7: "Juli", 8: "Agustus",
    9: "September", 10: "Oktober", 11: "November", 12: "Desember"
}

def toDatetime(d: date) -> datetime:
    return datetime.combine(d, time.min)

WIB = timezone(timedelta(hours=7))

def to_wib(dt):
    if isinstance(dt, str):
        dt = datetime.fromisoformat(dt.replace("Z", ""))

    if dt.tzinfo is None:
        dt = dt.replace(tzinfo=timezone.utc)

    return dt.astimezone(WIB)

def splitDatetime(dt: datetime):
    return dt.date(), dt.time().replace(tzinfo=None)

def formatDate(dt):
    if isinstance(dt, str):
        dt = datetime.fromisoformat(dt.replace("Z", ""))
    return f"{dt.day} {MONTH_ID[dt.month]} {dt.year}"

def getJobStatus(start_date: datetime, end_date: datetime) -> str:
    now = datetime.now(timezone.utc)
    if now < start_date:
        return "Upcoming"
    elif start_date <= now <= end_date:
        return "Open"
    else:
        return "Closed"