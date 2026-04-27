from app.compiler.evaluation.benchmark_dataset import BENCHMARK_PROMPTS
from app.compiler.evaluation.metrics import summarize


class Evaluator:
    def __init__(self, pipeline):
        self.pipeline = pipeline

    def run(self, mode: str) -> dict:
        results = []
        for row in BENCHMARK_PROMPTS:
            out = self.pipeline.run(row["prompt"], mode=mode)
            v = out["validation_report"]
            results.append(
                {
                    "prompt_id": row["prompt_id"],
                    "prompt_type": row["prompt_type"],
                    "success": out["success"],
                    "valid_json": True,
                    "schema_valid": len([e for e in v["errors"] if e["layer"] != "cross_layer"]) == 0,
                    "cross_layer_valid": len([e for e in v["errors"] if e["layer"] == "cross_layer"]) == 0,
                    "runtime_executable": out["runtime_report"]["executable"],
                    "repair_attempts": out["repair_report"]["repair_rounds"],
                    "failure_types": [e["code"] for e in v["errors"]],
                    "latency_ms": out["metrics"]["latency_ms"],
                    "estimated_cost_usd": out["metrics"]["estimated_cost_usd"],
                    "config_hash": out["config_hash"],
                }
            )
        return {"summary": summarize(results), "results": results}
