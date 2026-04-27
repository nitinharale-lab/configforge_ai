def validate_ui_bindings(ui_schema: dict, api_schema: dict) -> tuple[list[str], list[str]]:
    valid, errors = [], []
    api_paths = {e["path"] for e in api_schema["endpoints"]}
    for page in ui_schema["pages"]:
        ok = True
        for c in page["components"]:
            ep = c.get("api_endpoint")
            if ep and ep not in api_paths:
                ok = False
                errors.append(f"{page['route']} references missing endpoint {ep}")
        if ok:
            valid.append(page["route"])
    return valid, errors
