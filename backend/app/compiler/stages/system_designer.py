class SystemDesigner:
    def design(self, intent: dict) -> dict:
        entities = [e["name"] for e in intent["entities"]]
        modules = [{"name": f"{f}_module", "responsibility": f"Handle {f}", "entities_used": [entities[0]] if entities else []} for f in intent["features"]]
        if "analytics" in intent["features"]:
            modules.append({"name": "analytics_module", "responsibility": "Provide admin analytics", "entities_used": entities})
        user_flows = []
        roles = intent["roles"] or ["user"]
        for role in roles:
            user_flows.append({"name": f"{role}_primary_flow", "actor": role, "steps": ["login" if intent["roles"] else "open app", "view dashboard", "manage records"]})
        if "plans" in intent["features"]:
            user_flows.append({"name": "subscription_flow", "actor": "user", "steps": ["select plan", "create subscription", "record payment"]})

        return {
            "app_name": intent["app_name"],
            "modules": modules,
            "user_flows": user_flows,
            "data_flows": [
                {"source": "ui", "target": "api", "description": "User interactions call API"},
                {"source": "api", "target": "database", "description": "API persists data"},
            ],
            "role_model": {"roles": [{"name": r, "description": f"{r} role"} for r in roles]},
        }
