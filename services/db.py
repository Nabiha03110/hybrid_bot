"""Lightweight DB connection helper.

This module centralizes database connection creation and exposes a
single `get_connection()` helper. It wraps the underlying
`psycopg2.connect` call with basic error handling so callers receive
clear exceptions they can catch and react to.
"""

import psycopg2
from psycopg2 import OperationalError
from config import DB_CONFIG
from typing import Any


class DBConnectionError(RuntimeError):
    """Raised when a database connection cannot be established."""


def get_connection() -> Any:
    """Create and return a new DB connection using `DB_CONFIG`.

    Raises:
        DBConnectionError: when the connection cannot be created.
    """

    try:
        conn = psycopg2.connect(**DB_CONFIG)
        return conn
    except OperationalError as exc:
        # Provide a clearer, higher-level exception for callers
        raise DBConnectionError(f"Failed to connect to the database: {exc}") from exc
    except Exception as exc:
        # Catch-all to avoid leaking implementation details
        raise DBConnectionError(f"Unexpected DB error: {exc}") from exc