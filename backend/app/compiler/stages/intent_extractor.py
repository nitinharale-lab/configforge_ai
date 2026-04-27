from __future__ import annotations

from app.core.utils import snake_case


class IntentExtractor:
    def extract(self, prompt: str) -> dict:
        p = prompt.lower()
        app_type = "crm" if "crm" in p or "app" in p else "internal_tool"
        app_name = "ConfigForge Generated App"
        features: list[str] = ["dashboard", "contacts"] if "crm" in p or "app" in p else ["dashboard"]
        entities = [
            {
                "name": "contacts",
                "description": "Customer/contact records",
                "fields": [
                    {"name": "name", "type": "string", "required": True, "description": "Contact name"},
                    {"name": "email", "type": "email", "required": False, "description": "Contact email"},
                ],
            }
        ]
        roles: list[str] = []
        assumptions: list[str] = []
        ambiguities: list[str] = []
        permissions = ["create", "read", "update", "delete"]

        if any(k in p for k in ["login", "auth", "role-based", "role based"]):
            roles = ["admin", "user"]
            features.append("authentication")
        if "analytics" in p:
            features.append("analytics")
        if "dashboard" in p and "dashboard" not in features:
            features.append("dashboard")
        if any(k in p for k in ["premium", "payment", "plan", "subscription"]):
            features += ["plans", "subscriptions", "payments"]
            entities += [
                {"name": "plans", "description": "Subscription plans", "fields": [{"name": "name", "type": "string", "required": True, "description": "Plan name"}, {"name": "price", "type": "currency", "required": True, "description": "Plan price"}]},
                {"name": "subscriptions", "description": "User subscriptions", "fields": [{"name": "user_id", "type": "number", "required": True, "description": "User id"}, {"name": "plan_id", "type": "number", "required": True, "description": "Plan id"}]},
                {"name": "payments", "description": "Payment records", "fields": [{"name": "subscription_id", "type": "number", "required": True, "description": "Subscription id"}, {"name": "amount", "type": "currency", "required": True, "description": "Amount"}]},
            ]
            assumptions.append("Premium/payments imply plan, subscription, and payment entities.")
        if "build me an app" in p or p.strip() in {"build an app", "create an app"}:
            assumptions.append("Vague prompt resolved to simple CRM with contacts and dashboard.")
        if "public anonymous" in p and "admin login" in p:
            assumptions.append("Public landing page is anonymous; admin routes require authentication.")
            ambiguities.append("Conflicting access requirement detected and safely resolved.")
            if "admin" not in roles:
                roles = ["admin", "user"]
        if "banking" in p and "no auth" in p:
            assumptions.append("Security-critical domain overrides no-auth request; auth enforced.")
            if "admin" not in roles:
                roles = ["admin", "user"]

        entities = [{**e, "name": snake_case(e["name"])} for e in entities]
        return {
            "app_name": app_name,
            "app_type": app_type,
            "description": prompt,
            "primary_users": ["admins", "staff"],
            "features": sorted(set(features)),
            "entities": entities,
            "roles": roles,
            "permissions": sorted(set(permissions + (["manage", "view_analytics"] if "analytics" in features else ["manage"]))),
            "business_rules": ["Enforce role-based access where configured."],
            "integrations": [],
            "ambiguities": ambiguities,
            "assumptions": assumptions or ["Missing details inferred using business-app defaults."],
        }
