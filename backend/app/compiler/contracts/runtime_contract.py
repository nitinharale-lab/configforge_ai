from pydantic import BaseModel


class SimulationResult(BaseModel):
    operation: str
    success: bool
    message: str


class RuntimeReport(BaseModel):
    executable: bool
    database_created: bool
    tables_created: list[str]
    api_routes_registered: list[str]
    ui_routes_validated: list[str]
    auth_rules_validated: bool
    simulation_results: list[SimulationResult]
    errors: list[str]
