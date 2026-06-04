"""Execute validated SQL statements against the configured DB.

This node validates incoming SQL using `validate_sql` and then runs
the query returning a stringified result. Errors are caught and
returned as concise, non-sensitive error messages to the caller.
"""

from services.db import get_connection, DBConnectionError
from utils.sql_validator import validate_sql
from typing import Dict, Any


def sql_executor(state: Dict[str, Any]) -> Dict[str, Any]:
    sql = state.get("sql", "")

    ok, msg = validate_sql(sql)

    if not ok:
        return {**state, "sql_result": f"Blocked: {msg}"}

    conn = None
    cur = None
    try:
        conn = get_connection()
        cur = conn.cursor()
        cur.execute(sql)
        rows = cur.fetchall()
        return {**state, "sql_result": str(rows)}
    except DBConnectionError as db_exc:
        return {**state, "sql_result": f"Database connection error: {db_exc}"}
    except Exception as exc:
        # Generic catch-all for runtime SQL errors. Return a safe
        # description rather than raw exception objects.
        return {**state, "sql_result": f"Error executing query: {exc}"}
    finally:
        try:
            if cur:
                cur.close()
        except Exception:
            pass
        try:
            if conn:
                conn.close()
        except Exception:
            pass