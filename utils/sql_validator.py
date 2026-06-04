FORBIDDEN = [
    "insert", "update", "delete",
    "drop", "alter", "truncate"
]

def validate_sql(sql: str):
    s = sql.lower().strip()

    if not s.startswith("select"):
        return False, "Only SELECT allowed"

    for f in FORBIDDEN:
        if f in s:
            return False, f"Forbidden keyword: {f}"

    return True, "OK"