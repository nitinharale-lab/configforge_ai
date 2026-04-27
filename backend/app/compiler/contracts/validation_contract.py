from pydantic import BaseModel
from typing import Literal, Any


class ValidationErrorItem(BaseModel):
    code: str
    severity: Literal["low", "medium", "high", "critical"]
    layer: Literal["intent", "architecture", "database", "api", "ui", "auth", "business_logic", "cross_layer", "runtime"]
    message: str
    repair_strategy: str


class ValidationReport(BaseModel):
    is_valid: bool
    errors: list[ValidationErrorItem]
    warnings: list[str]
    repair_attempts: int


class RepairLogItem(BaseModel):
    round: int
    layer: str
    error_codes: list[str]
    strategy: str
    success: bool


class RepairReport(BaseModel):
    repair_attempted: bool
    repair_rounds: int
    repaired_layers: list[str]
    unresolved_errors: list[dict[str, Any]]
    repair_log: list[RepairLogItem]
