from app.core.utils import kebab_case, snake_case


SYSTEM_FIELDS = {"id", "created_at", "updated_at"}


def normalize_database(db: dict) -> dict:
    for table in db.get("tables", []):
        table["name"] = snake_case(table["name"])
        fields = sorted(table["fields"], key=lambda f: (f["name"] != "id", f["name"]))
        for field in fields:
            field["name"] = snake_case(field["name"])
            if field.get("references"):
                field["references"]["table"] = snake_case(field["references"]["table"])
                field["references"]["field"] = snake_case(field["references"]["field"])
        table["fields"] = fields
    db["tables"] = sorted({t["name"]: t for t in db.get("tables", [])}.values(), key=lambda t: t["name"])
    return db


def normalize_api(api: dict) -> dict:
    seen = {}
    for ep in api.get("endpoints", []):
        ep["path"] = "/" + kebab_case(ep["path"].strip("/"))
        key = (ep["path"], ep["method"])
        seen[key] = ep
    api["endpoints"] = sorted(seen.values(), key=lambda e: (e["path"], e["method"]))
    return api


def normalize_ui(ui: dict) -> dict:
    for page in ui.get("pages", []):
        page["route"] = "/" + kebab_case(page["route"].strip("/"))
    ui["pages"] = sorted(ui.get("pages", []), key=lambda p: p["route"])
    return ui


def normalize_auth(auth: dict) -> dict:
    auth["roles"] = sorted({r["name"]: r for r in auth.get("roles", [])}.values(), key=lambda r: r["name"])
    return auth


def normalize_logic(logic: dict) -> dict:
    logic["rules"] = sorted(logic.get("rules", []), key=lambda r: r["name"])
    return logic
