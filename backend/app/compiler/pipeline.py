from __future__ import annotations

import uuid

from app.compiler.contracts.validation_contract import ValidationReport
from app.compiler.repair.repair_engine import RepairEngine
from app.compiler.runtime.executor import RuntimeExecutor
from app.compiler.stages.intent_extractor import IntentExtractor
from app.compiler.stages.refinement_layer import RefinementLayer
from app.compiler.stages.schema_generator import SchemaGenerator
from app.compiler.stages.system_designer import SystemDesigner
from app.compiler.trace import stage_timer
from app.compiler.validators.cross_layer_validator import CrossLayerValidator
from app.compiler.validators.logical_validator import LogicalValidator
from app.compiler.validators.pydantic_validator import PydanticValidator
from app.core.utils import now_iso, stable_hash


class CompilerPipeline:
    def __init__(self) -> None:
        self.intent_extractor = IntentExtractor()
        self.system_designer = SystemDesigner()
        self.schema_generator = SchemaGenerator()
        self.refiner = RefinementLayer()
        self.pydantic_validator = PydanticValidator()
        self.cross_validator = CrossLayerValidator()
        self.logical_validator = LogicalValidator()
        self.repair_engine = RepairEngine()
        self.runtime = RuntimeExecutor()

    def _validate(self, prompt: str, payload: dict, repair_attempts: int) -> dict:
        errors = []
        errors.extend(self.pydantic_validator.validate(payload["intent"], payload["architecture"], payload["database"], payload["api"], payload["ui"], payload["auth"], payload["business_logic"]))
        errors.extend(self.cross_validator.validate(payload["architecture"], payload["database"], payload["api"], payload["ui"], payload["auth"], payload["business_logic"]))
        logical_errors, warnings = self.logical_validator.validate(prompt, payload["database"], payload["api"], payload["ui"], payload["auth"])
        errors.extend(logical_errors)
        return ValidationReport(is_valid=not errors, errors=errors, warnings=warnings, repair_attempts=repair_attempts).model_dump()

    def run(self, prompt: str, mode: str = "quality") -> dict:
        trace_id = str(uuid.uuid4())
        stage_traces = []

        with stage_timer() as t:
            intent = self.intent_extractor.extract(prompt)
        stage_traces.append({"stage": "intent_extraction", "status": "success", "latency_ms": t["latency_ms"], "repair_attempts": 0, "notes": []})

        with stage_timer() as t:
            architecture = self.system_designer.design(intent)
        stage_traces.append({"stage": "system_design", "status": "success", "latency_ms": t["latency_ms"], "repair_attempts": 0, "notes": []})

        with stage_timer() as t:
            db = self.schema_generator.generate_database(intent, architecture)
            auth = self.schema_generator.generate_auth(intent, architecture)
            api = self.schema_generator.generate_api(intent, architecture, db, auth)
            ui = self.schema_generator.generate_ui(intent, architecture, db, api, auth)
            logic = self.schema_generator.generate_business_logic(intent, architecture, db, auth)
        stage_traces.append({"stage": "schema_generation", "status": "success", "latency_ms": t["latency_ms"], "repair_attempts": 0, "notes": ["generated db/api/ui/auth/business_logic separately"]})

        with stage_timer() as t:
            db, api, ui, auth, logic = self.refiner.refine(db, api, ui, auth, logic)
        stage_traces.append({"stage": "refinement", "status": "success", "latency_ms": t["latency_ms"], "repair_attempts": 0, "notes": []})

        payload = {"intent": intent, "architecture": architecture, "database": db, "api": api, "ui": ui, "auth": auth, "business_logic": logic}

        with stage_timer() as t:
            validation = self._validate(prompt, payload, repair_attempts=0)
        stage_traces.append({"stage": "validation", "status": "success" if validation["is_valid"] else "failed", "latency_ms": t["latency_ms"], "repair_attempts": 0, "notes": [f"errors={len(validation['errors'])}"]})

        max_repairs = 1 if mode == "fast" else 3
        repair_report = {"repair_attempted": False, "repair_rounds": 0, "repaired_layers": [], "unresolved_errors": [], "repair_log": []}
        if not validation["is_valid"]:
            with stage_timer() as t:
                payload, repair_report = self.repair_engine.repair(payload, validation["errors"], max_rounds=max_repairs)
                validation = self._validate(prompt, payload, repair_attempts=repair_report["repair_rounds"])
            stage_traces.append({"stage": "targeted_repair", "status": "repaired" if validation["is_valid"] else "failed", "latency_ms": t["latency_ms"], "repair_attempts": repair_report["repair_rounds"], "notes": repair_report["repaired_layers"]})
        else:
            stage_traces.append({"stage": "targeted_repair", "status": "skipped", "latency_ms": 0, "repair_attempts": 0, "notes": []})

        with stage_timer() as t:
            runtime = self.runtime.execute(payload["database"], payload["api"], payload["ui"], payload["auth"])
            if not runtime["executable"]:
                validation["errors"].append({"code": "RUNTIME_EXECUTION_FAILED", "severity": "high", "layer": "runtime", "message": "; ".join(runtime["errors"]), "repair_strategy": "Runtime failure repair"})
                validation["is_valid"] = False
        stage_traces.append({"stage": "runtime_execution", "status": "success" if runtime["executable"] else "failed", "latency_ms": t["latency_ms"], "repair_attempts": 0, "notes": runtime["errors"][:2]})

        final_without_hash = {
            "metadata": {"app_name": intent["app_name"], "version": "1.0.0", "generated_at": now_iso(), "mode": mode, "config_hash": "", "trace_id": trace_id, "assumptions": intent["assumptions"], "warnings": validation["warnings"]},
            **payload,
            "validation_report": validation,
            "repair_report": repair_report,
            "runtime_report": runtime,
            "pipeline_trace": stage_traces,
        }
        config_hash = stable_hash(final_without_hash)
        final_without_hash["metadata"]["config_hash"] = config_hash

        latency_total = sum(s["latency_ms"] for s in stage_traces)
        return {
            "success": validation["is_valid"] and runtime["executable"],
            "trace_id": trace_id,
            "config_hash": config_hash,
            "final_config": final_without_hash,
            "validation_report": validation,
            "repair_report": repair_report,
            "runtime_report": runtime,
            "metrics": {
                "latency_ms": latency_total,
                "repair_attempts": repair_report["repair_rounds"],
                "estimated_cost_usd": 0.0,
                "stage_count": len(stage_traces),
            },
        }
