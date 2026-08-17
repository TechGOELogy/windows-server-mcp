from datetime import datetime, timezone
from typing import Any


def utc_timestamp() -> str:
    return datetime.now(timezone.utc).isoformat()


def tool_response(
    data: Any,
    *,
    errors: list[dict[str, Any]] | None = None,
    meta: dict[str, Any] | None = None,
) -> dict[str, Any]:
    response_meta = {
        "timestamp": utc_timestamp(),
        "source": "psutil",
    }

    if meta:
        response_meta.update(meta)

    return {
        "data": data,
        "errors": errors or [],
        "meta": response_meta,
    }
