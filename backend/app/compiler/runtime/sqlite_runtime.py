import sqlite3


def create_schema(schema: dict) -> tuple[sqlite3.Connection, list[str], list[str]]:
    conn = sqlite3.connect(":memory:")
    cur = conn.cursor()
    created, errors = [], []
    for t in schema["tables"]:
        cols = []
        for f in t["fields"]:
            col = f"{f['name']} {f['type']}"
            if f["primary_key"]:
                col += " PRIMARY KEY"
            if not f["nullable"]:
                col += " NOT NULL"
            if f["unique"]:
                col += " UNIQUE"
            cols.append(col)
        ddl = f"CREATE TABLE {t['name']} ({', '.join(cols)});"
        try:
            cur.execute(ddl)
            created.append(t["name"])
        except Exception as exc:
            errors.append(str(exc))
    conn.commit()
    return conn, created, errors
