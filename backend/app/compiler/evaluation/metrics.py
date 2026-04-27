from collections import Counter


def summarize(results: list[dict]) -> dict:
    total = len(results)
    success = [r for r in results if r["success"]]
    runtime = [r for r in results if r["runtime_executable"]]
    normal = [r for r in results if r["prompt_type"] == "normal"]
    edge = [r for r in results if r["prompt_type"] == "edge"]
    c = Counter([f for r in results for f in r.get("failure_types", [])])
    return {
        "total_prompts": total,
        "success_rate": (len(success) / total) if total else 0,
        "runtime_executable_rate": (len(runtime) / total) if total else 0,
        "average_repair_attempts": sum(r["repair_attempts"] for r in results) / total if total else 0,
        "average_latency_ms": sum(r["latency_ms"] for r in results) / total if total else 0,
        "estimated_total_cost_usd": sum(r["estimated_cost_usd"] for r in results),
        "normal_prompt_success_rate": sum(r["success"] for r in normal) / len(normal) if normal else 0,
        "edge_prompt_success_rate": sum(r["success"] for r in edge) / len(edge) if edge else 0,
        "most_common_failure_types": [k for k, _ in c.most_common(5)],
    }
