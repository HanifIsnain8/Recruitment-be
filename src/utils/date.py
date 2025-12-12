from datetime import datetime, time, date

def to_datetime(d: date) -> datetime:
    return datetime.combine(d, time.min)