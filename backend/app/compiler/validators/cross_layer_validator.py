class CrossLayerValidator:
    def validate(self, arch: dict, db: dict, api: dict, ui: dict, auth: dict, logic: dict) -> list[dict]:
        errors = []
        table_names = {t["name"] for t in db["tables"]}
        table_fields = {t["name"]: {f["name"] for f in t["fields"]} for t in db["tables"]}
        roles = {r["name"] for r in auth["roles"]}
        endpoints = {(e["path"], e["method"]) for e in api["endpoints"]}
        resources = table_names | {m["name"] for m in arch["modules"]} | {p["route"].strip("/") for p in ui["pages"]}

        for ep in api["endpoints"]:
            if ep["entity"] not in table_names:
                errors.append({"code": "API_ENTITY_MISSING", "severity": "critical", "layer": "cross_layer", "message": f"API entity {ep['entity']} not in DB.", "repair_strategy": "API to DB entity mismatch repair"})
            if ep["required_role"] and ep["required_role"] not in roles:
                errors.append({"code": "API_ROLE_MISSING", "severity": "high", "layer": "cross_layer", "message": f"Missing API role {ep['required_role']}.", "repair_strategy": "Auth role mismatch repair"})
            req = ep.get("request_body") or {}
            for k in req:
                if ep["entity"] in table_fields and k not in table_fields[ep["entity"]]:
                    errors.append({"code": "API_FIELD_DB_MISMATCH", "severity": "high", "layer": "cross_layer", "message": f"Field {k} not in table {ep['entity']}.", "repair_strategy": "API to DB entity mismatch repair"})

        api_paths = {e["path"] for e in api["endpoints"]}
        for page in ui["pages"]:
            if page["required_role"] and page["required_role"] not in roles:
                errors.append({"code": "UI_ROLE_MISSING", "severity": "high", "layer": "cross_layer", "message": f"UI role {page['required_role']} missing.", "repair_strategy": "Auth role mismatch repair"})
            for c in page["components"]:
                ent = c.get("entity")
                if ent and ent not in table_names:
                    errors.append({"code": "UI_ENTITY_MISSING", "severity": "high", "layer": "cross_layer", "message": f"UI entity {ent} missing in DB.", "repair_strategy": "API to DB entity mismatch repair"})
                ep = c.get("api_endpoint")
                if ep and ep not in api_paths:
                    errors.append({"code": "UI_API_MISSING", "severity": "high", "layer": "cross_layer", "message": f"UI endpoint {ep} missing.", "repair_strategy": "UI to API endpoint mismatch repair"})
                if ent and ent in table_fields:
                    for f in c.get("fields", []):
                        if f not in table_fields[ent]:
                            errors.append({"code": "UI_FIELD_DB_MISMATCH", "severity": "medium", "layer": "cross_layer", "message": f"UI field {f} not in {ent}.", "repair_strategy": "UI to API endpoint mismatch repair"})

        for t in db["tables"]:
            for f in t["fields"]:
                ref = f.get("references")
                if ref and (ref["table"] not in table_names or ref["field"] not in table_fields.get(ref["table"], set())):
                    errors.append({"code": "DB_FK_INVALID", "severity": "critical", "layer": "cross_layer", "message": f"Invalid foreign key in {t['name']}.{f['name']}", "repair_strategy": "missing required key repair"})

        for ar in auth["access_rules"]:
            if ar["resource"] not in resources:
                errors.append({"code": "AUTH_RESOURCE_INVALID", "severity": "medium", "layer": "cross_layer", "message": f"Invalid auth resource {ar['resource']}", "repair_strategy": "Auth role mismatch repair"})

        for r in logic["rules"]:
            for ent in r["entities_used"]:
                if ent not in table_names:
                    errors.append({"code": "LOGIC_ENTITY_MISSING", "severity": "high", "layer": "cross_layer", "message": f"Logic entity {ent} missing", "repair_strategy": "Business rule mismatch repair"})
            for role in r["roles_affected"]:
                if role not in roles:
                    errors.append({"code": "LOGIC_ROLE_MISSING", "severity": "high", "layer": "cross_layer", "message": f"Logic role {role} missing", "repair_strategy": "Business rule mismatch repair"})

        return errors
