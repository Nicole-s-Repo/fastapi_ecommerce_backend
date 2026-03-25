import datetime
from starlette_context import context


def tz_aware_conversion(o: datetime.datetime) -> str:
    try:
        user = context.data["user"]
        tz = user["timezone"]
        return o.astimezone(tz).strftime("%Y-%m-%d %H:%M:%S")
    except:
        return o.isoformat()


# Custom JSON encoders for FastAPI's jsonable_encoder
ENCODERS_BY_TYPE = {
    datetime.datetime: tz_aware_conversion,
}
