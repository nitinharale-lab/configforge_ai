from pydantic import BaseModel
from app.compiler.contracts.intent_contract import IntentIR
from app.compiler.contracts.architecture_contract import ArchitectureIR
from app.compiler.contracts.db_contract import DBSchema
from app.compiler.contracts.api_contract import APISchema
from app.compiler.contracts.ui_contract import UISchema
from app.compiler.contracts.auth_contract import AuthSchema
from app.compiler.contracts.business_logic_contract import BusinessLogicSchema
from app.compiler.contracts.validation_contract import ValidationReport, RepairReport
from app.compiler.contracts.runtime_contract import RuntimeReport


class Metadata(BaseModel):
    app_name: str
    version: str
    generated_at: str
    mode: str
    config_hash: str
    trace_id: str
    assumptions: list[str]
    warnings: list[str]


class StageTrace(BaseModel):
    stage: str
    status: str
    latency_ms: int
    repair_attempts: int
    notes: list[str]


class FinalAppConfig(BaseModel):
    metadata: Metadata
    intent: IntentIR
    architecture: ArchitectureIR
    database: DBSchema
    api: APISchema
    ui: UISchema
    auth: AuthSchema
    business_logic: BusinessLogicSchema
    validation_report: ValidationReport
    repair_report: RepairReport
    runtime_report: RuntimeReport
    pipeline_trace: list[StageTrace]
