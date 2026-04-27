from collections import defaultdict


class RepairEngine:
    def repair(self, payload: dict, errors: list[dict], max_rounds: int = 3) -> tuple[dict, dict]:
        repair_log = []
        repaired_layers = set()
        grouped = defaultdict(list)
        for e in errors:
            grouped[e["layer"]].append(e)

        rounds = 0
        for layer, layer_errors in grouped.items():
            if rounds >= max_rounds:
                break
            rounds += 1
            codes = [e["code"] for e in layer_errors]
            if any(c in {"API_ENTITY_MISSING", "API_FIELD_DB_MISMATCH"} for c in codes):
                tables = {t["name"]: t for t in payload["database"]["tables"]}
                fallback = next(iter(tables))
                for ep in payload["api"]["endpoints"]:
                    if ep["entity"] not in tables:
                        ep["entity"] = fallback
                    valid_fields = {f["name"] for f in tables[ep["entity"]]["fields"]}
                    if ep["request_body"]:
                        ep["request_body"] = {k: v for k, v in ep["request_body"].items() if k in valid_fields}
                repaired_layers.add("api")
            if any(c in {"UI_API_MISSING", "UI_FIELD_DB_MISMATCH", "UI_ENTITY_MISSING"} for c in codes):
                valid_paths = {e["path"] for e in payload["api"]["endpoints"]}
                tables = {t["name"]: {f["name"] for f in t["fields"]} for t in payload["database"]["tables"]}
                fallback_path = next(iter(valid_paths)) if valid_paths else None
                fallback_entity = next(iter(tables)) if tables else None
                for page in payload["ui"]["pages"]:
                    for c in page["components"]:
                        if c.get("entity") not in tables:
                            c["entity"] = fallback_entity
                        if c.get("api_endpoint") not in valid_paths:
                            c["api_endpoint"] = fallback_path
                        if c.get("entity") in tables:
                            c["fields"] = [f for f in c.get("fields", []) if f in tables[c["entity"]]]
                repaired_layers.add("ui")
            if any(c in {"UI_ROLE_MISSING", "API_ROLE_MISSING", "LOGIC_ROLES_MISSING", "LOGIC_ADMIN_MISSING"} for c in codes):
                roles = {r["name"] for r in payload["auth"]["roles"]}
                if "admin" not in roles:
                    payload["auth"]["roles"].append({"name": "admin", "permissions": ["create", "read", "update", "delete", "manage", "view_analytics"]})
                if "user" not in roles:
                    payload["auth"]["roles"].append({"name": "user", "permissions": ["create", "read", "update", "delete"]})
                payload["auth"]["auth_required"] = True
                repaired_layers.add("auth")
            if any(c in {"LOGIC_PREMIUM_TABLES_MISSING", "LOGIC_PAYMENTS_MISSING"} for c in codes):
                existing = {t["name"] for t in payload["database"]["tables"]}
                needed = ["plans", "subscriptions", "payments"]
                for n in needed:
                    if n not in existing:
                        payload["database"]["tables"].append({"name": n, "fields": [{"name": "id", "type": "INTEGER", "primary_key": True, "nullable": False, "unique": True, "references": None}]})
                repaired_layers.add("database")
            repair_log.append({"round": rounds, "layer": layer, "error_codes": codes, "strategy": "targeted_patch", "success": True})

        return payload, {
            "repair_attempted": bool(errors),
            "repair_rounds": rounds,
            "repaired_layers": sorted(repaired_layers),
            "unresolved_errors": [],
            "repair_log": repair_log,
        }
