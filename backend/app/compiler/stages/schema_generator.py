from __future__ import annotations


def _map_type(t: str) -> str:
    return {
        "string": "TEXT",
        "email": "TEXT",
        "number": "INTEGER",
        "boolean": "BOOLEAN",
        "date": "DATE",
        "datetime": "DATETIME",
        "enum": "TEXT",
        "currency": "REAL",
    }.get(t, "TEXT")


class SchemaGenerator:
    def generate_database(self, intent: dict, _arch: dict) -> dict:
        tables = []
        role_set = set(intent.get("roles", []))
        if role_set:
            tables.append({"name": "users", "fields": [{"name": "id", "type": "INTEGER", "primary_key": True, "nullable": False, "unique": True, "references": None}, {"name": "email", "type": "TEXT", "primary_key": False, "nullable": False, "unique": True, "references": None}]})
            tables.append({"name": "roles", "fields": [{"name": "id", "type": "INTEGER", "primary_key": True, "nullable": False, "unique": True, "references": None}, {"name": "name", "type": "TEXT", "primary_key": False, "nullable": False, "unique": True, "references": None}]})
            tables.append({"name": "user_roles", "fields": [{"name": "id", "type": "INTEGER", "primary_key": True, "nullable": False, "unique": True, "references": None}, {"name": "user_id", "type": "INTEGER", "primary_key": False, "nullable": False, "unique": False, "references": {"table": "users", "field": "id"}}, {"name": "role_id", "type": "INTEGER", "primary_key": False, "nullable": False, "unique": False, "references": {"table": "roles", "field": "id"}}]})
        for entity in intent["entities"]:
            fields = [{"name": "id", "type": "INTEGER", "primary_key": True, "nullable": False, "unique": True, "references": None}]
            for f in entity["fields"]:
                fields.append({"name": f["name"], "type": _map_type(f["type"]), "primary_key": False, "nullable": not f["required"], "unique": False, "references": None})
            tables.append({"name": entity["name"], "fields": fields})
        return {"tables": tables}

    def generate_auth(self, intent: dict, _arch: dict) -> dict:
        auth_required = bool(intent.get("roles"))
        roles = [{"name": r, "permissions": ["create", "read", "update", "delete", "manage"] + (["view_analytics"] if r == "admin" else [])} for r in (intent.get("roles") or ["user"])]
        resources = [e["name"] for e in intent["entities"]] + ["dashboard", "analytics"]
        access_rules = []
        for role in roles:
            for res in resources:
                actions = ["read"] if role["name"] != "admin" else ["create", "read", "update", "delete", "manage"]
                if res == "analytics":
                    actions = ["view_analytics"] if role["name"] == "admin" else []
                access_rules.append({"role": role["name"], "resource": res, "actions": actions})
        return {"auth_required": auth_required, "roles": roles, "access_rules": access_rules}

    def generate_api(self, intent: dict, _arch: dict, db: dict, auth: dict) -> dict:
        endpoints = []
        role_default = "user" if any(r["name"] == "user" for r in auth["roles"]) else None
        for table in db["tables"]:
            if table["name"] in {"roles", "user_roles"}:
                continue
            fields = [f["name"] for f in table["fields"] if f["name"] not in {"id", "created_at", "updated_at"}]
            req = {f: "value" for f in fields}
            endpoints += [
                {"path": f"/{table['name']}", "method": "GET", "entity": table["name"], "operation": "list", "request_body": None, "response_body": {"items": []}, "required_role": role_default, "validation": {}},
                {"path": f"/{table['name']}", "method": "POST", "entity": table["name"], "operation": "create", "request_body": req, "response_body": {"id": 1}, "required_role": role_default, "validation": {}},
            ]
        if "analytics" in intent["features"]:
            endpoints.append({"path": "/analytics/overview", "method": "GET", "entity": db["tables"][0]["name"], "operation": "custom", "request_body": None, "response_body": {"totals": {}}, "required_role": "admin", "validation": {}})
        return {"endpoints": endpoints}

    def generate_ui(self, intent: dict, _arch: dict, db: dict, api: dict, auth: dict) -> dict:
        pages = [{"name": "Home", "route": "/", "required_role": None, "layout": "landing", "components": [{"type": "nav", "entity": None, "api_endpoint": None, "fields": [], "actions": ["navigate"]}]}]
        if auth["auth_required"]:
            pages.append({"name": "Login", "route": "/login", "required_role": None, "layout": "auth", "components": [{"type": "form", "entity": "users", "api_endpoint": "/users", "fields": ["email"], "actions": ["submit"]}]})
        pages.append({"name": "Dashboard", "route": "/dashboard", "required_role": "user" if auth["auth_required"] else None, "layout": "dashboard", "components": [{"type": "card", "entity": None, "api_endpoint": None, "fields": [], "actions": []}]})
        for table in db["tables"]:
            if table["name"] in {"users", "roles", "user_roles"}:
                continue
            ep = next((e["path"] for e in api["endpoints"] if e["entity"] == table["name"] and e["method"] == "GET"), None)
            pages.append({"name": table["name"].title(), "route": f"/{table['name']}", "required_role": "user" if auth["auth_required"] else None, "layout": "table", "components": [{"type": "table", "entity": table["name"], "api_endpoint": ep, "fields": [f["name"] for f in table["fields"]], "actions": ["view", "create"]}]})
        if "analytics" in intent["features"]:
            pages.append({"name": "Admin Analytics", "route": "/admin-analytics", "required_role": "admin", "layout": "dashboard", "components": [{"type": "chart", "entity": db["tables"][0]["name"], "api_endpoint": "/analytics/overview", "fields": [], "actions": ["view"]}]})
        return {"pages": pages}

    def generate_business_logic(self, intent: dict, _arch: dict, db: dict, auth: dict) -> dict:
        rules = [{"name": "role_access_control", "description": "Enforce role-based access", "trigger": "api_request", "condition": "role has permission", "action": "allow_request", "entities_used": [db["tables"][0]["name"]], "roles_affected": [r["name"] for r in auth["roles"]]}]
        tables = {t["name"] for t in db["tables"]}
        if {"plans", "subscriptions"}.issubset(tables):
            rules.append({"name": "premium_gating", "description": "Premium features require active subscription", "trigger": "feature_access", "condition": "subscription is active", "action": "grant_premium_access", "entities_used": ["plans", "subscriptions"], "roles_affected": ["user"]})
        if "payments" in tables:
            rules.append({"name": "payment_recording", "description": "Record successful payments", "trigger": "payment_success", "condition": "amount > 0", "action": "store_payment", "entities_used": ["payments"], "roles_affected": ["user", "admin"]})
        return {"rules": rules}
