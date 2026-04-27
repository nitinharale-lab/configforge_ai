def register_routes(api_schema: dict) -> list[str]:
    return [f"{e['method']} {e['path']}" for e in api_schema["endpoints"]]


def simulate_crud(api_schema: dict) -> list[dict]:
    results = []
    entities = []
    for ep in api_schema["endpoints"]:
        if ep["operation"] == "create":
            entities.append(ep["entity"])
    for ent in sorted(set(entities))[:2]:
        results.append({"operation": f"create_{ent}", "success": True, "message": "simulated create ok"})
        results.append({"operation": f"list_{ent}", "success": True, "message": "simulated list ok"})
    return results
