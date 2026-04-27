class LogicalValidator:
    def validate(self, prompt: str, db: dict, api: dict, ui: dict, auth: dict) -> tuple[list[dict], list[str]]:
        p = prompt.lower()
        errors = []
        warnings = []
        table_names = {t["name"] for t in db["tables"]}
        api_paths = {e["path"] for e in api["endpoints"]}
        ui_routes = {p["route"] for p in ui["pages"]}
        roles = {r["name"] for r in auth["roles"]}

        if any(k in p for k in ["login", "auth"]) and not auth["auth_required"]:
            errors.append({"code": "LOGIC_AUTH_REQUIRED", "severity": "critical", "layer": "auth", "message": "Prompt requests auth but auth_required=false.", "repair_strategy": "Logical app requirement repair"})
        if "role-based" in p and not roles:
            errors.append({"code": "LOGIC_ROLES_MISSING", "severity": "critical", "layer": "auth", "message": "Role-based access requested but roles missing.", "repair_strategy": "Logical app requirement repair"})
        if "admin" in p and "analytics" in p and "admin" not in roles:
            errors.append({"code": "LOGIC_ADMIN_MISSING", "severity": "critical", "layer": "auth", "message": "Admin analytics requested but admin role missing.", "repair_strategy": "Logical app requirement repair"})
        if "premium" in p and not ({"plans", "subscriptions"} <= table_names):
            errors.append({"code": "LOGIC_PREMIUM_TABLES_MISSING", "severity": "high", "layer": "database", "message": "Premium requested but plans/subscriptions missing.", "repair_strategy": "Logical app requirement repair"})
        if "payment" in p and ("payments" not in table_names or not any("payments" in ep for ep in api_paths)):
            errors.append({"code": "LOGIC_PAYMENTS_MISSING", "severity": "high", "layer": "api", "message": "Payment requested but payment table or endpoint missing.", "repair_strategy": "Logical app requirement repair"})
        if "analytics" in p and ("/admin-analytics" not in ui_routes or "/analytics/overview" not in api_paths):
            errors.append({"code": "LOGIC_ANALYTICS_MISSING", "severity": "high", "layer": "ui", "message": "Analytics requested but analytics route missing.", "repair_strategy": "Logical app requirement repair"})
        if "no database" in p:
            warnings.append("Prompt requested no database; system enforced minimal persistent schema for executable runtime.")
        if "public anonymous" in p and "admin login" in p:
            warnings.append("Conflict resolved: public landing remains anonymous while admin pages require login.")
        if "banking" in p and "no auth" in p:
            warnings.append("Security override applied: auth enabled for banking domain.")

        return errors, warnings
