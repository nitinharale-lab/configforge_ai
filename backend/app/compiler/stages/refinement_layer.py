from app.compiler.normalizer import normalize_api, normalize_auth, normalize_database, normalize_logic, normalize_ui


class RefinementLayer:
    def refine(self, db: dict, api: dict, ui: dict, auth: dict, logic: dict) -> tuple[dict, dict, dict, dict, dict]:
        return (
            normalize_database(db),
            normalize_api(api),
            normalize_ui(ui),
            normalize_auth(auth),
            normalize_logic(logic),
        )
