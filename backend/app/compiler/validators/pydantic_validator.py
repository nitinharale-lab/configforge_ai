from pydantic import ValidationError
from app.compiler.contracts.intent_contract import IntentIR
from app.compiler.contracts.architecture_contract import ArchitectureIR
from app.compiler.contracts.db_contract import DBSchema
from app.compiler.contracts.api_contract import APISchema
from app.compiler.contracts.ui_contract import UISchema
from app.compiler.contracts.auth_contract import AuthSchema
from app.compiler.contracts.business_logic_contract import BusinessLogicSchema


class PydanticValidator:
    def validate(self, intent: dict, arch: dict, db: dict, api: dict, ui: dict, auth: dict, logic: dict) -> list[dict]:
        errors = []
        pairs = [
            (IntentIR, intent, "intent"),
            (ArchitectureIR, arch, "architecture"),
            (DBSchema, db, "database"),
            (APISchema, api, "api"),
            (UISchema, ui, "ui"),
            (AuthSchema, auth, "auth"),
            (BusinessLogicSchema, logic, "business_logic"),
        ]
        for model, data, layer in pairs:
            try:
                model.model_validate(data)
            except ValidationError as exc:
                errors.append({"code": "PYDANTIC_INVALID", "severity": "high", "layer": layer, "message": str(exc), "repair_strategy": "missing required key repair"})
        return errors
