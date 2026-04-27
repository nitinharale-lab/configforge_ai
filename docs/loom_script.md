# Loom Script (5–10 mins)

1. Problem overview: NL app generation is unreliable without contracts.
2. Compiler-style framing: staged IR + strict validation + execution proof.
3. Why single prompt fails: inconsistency across UI/API/DB/Auth layers.
4. Pipeline walkthrough: intent -> architecture -> schema generation -> refinement -> validation -> repair -> runtime.
5. Schema contracts: pydantic models enforce type and required keys.
6. Validation engine: pydantic + cross-layer + logical checks.
7. Targeted repair example: API entity mismatch fixed without full regeneration.
8. Runtime simulation: SQLite tables, route registration, CRUD simulation, UI bindings.
9. Evaluation metrics: success rate, runtime executable rate, cost and latency.
10. Fast vs quality mode: lower latency vs higher reliability.
11. Limitations/future: richer domain adapters, stronger auth and policy engine, code generation adapters.
