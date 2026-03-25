import datetime
from starlette_context import context


def isoformat(o: datetime.datetime) -> str:
    return o.isoformat()


def tz_aware_conversion(o: datetime.datetime) -> str:
    try:
        user = context.data["user"]
        timezone = user["timezone"]
        return o.astimezone(timezone).strftime("%Y-%m-%d %H:%M:%S")
    except:
        return isoformat(o)
