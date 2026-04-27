import json


def validate_json_text(raw: str) -> tuple[bool, str | None]:
    try:
        json.loads(raw)
        return True, None
    except Exception as exc:
        return False, str(exc)
