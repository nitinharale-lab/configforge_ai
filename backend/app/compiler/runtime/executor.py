from app.compiler.runtime.sqlite_runtime import create_schema
from app.compiler.runtime.api_simulator import register_routes, simulate_crud
from app.compiler.runtime.ui_binding_validator import validate_ui_bindings


class RuntimeExecutor:
    def execute(self, db: dict, api: dict, ui: dict, auth: dict) -> dict:
        conn, tables_created, db_errors = create_schema(db)
        _ = conn
        routes = register_routes(api)
        sim = simulate_crud(api)
        ui_valid, ui_errors = validate_ui_bindings(ui, api)
        role_names = {r["name"] for r in auth["roles"]}
        auth_ok = all(ar["role"] in role_names for ar in auth["access_rules"])
        errors = db_errors + ui_errors
        return {
            "executable": not errors and auth_ok,
            "database_created": not db_errors,
            "tables_created": tables_created,
            "api_routes_registered": routes,
            "ui_routes_validated": ui_valid,
            "auth_rules_validated": auth_ok,
            "simulation_results": sim,
            "errors": errors,
        }
