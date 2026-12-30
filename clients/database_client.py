import os
import sqlite3
from contextlib import closing
from pathlib import Path


# Set TURSO_DATABASE_URL and TURSO_AUTH_TOKEN to use a hosted Turso database.
# Otherwise SQLite is used, at TODO_DB_PATH or todos.db in the project folder.
# The project folder is read-only on Horizon, so one of the two must be set there.
TURSO_URL = os.getenv("TURSO_DATABASE_URL")
DB_PATH = os.getenv("TODO_DB_PATH") or Path(__file__).resolve().parent.parent / "todos.db"


def connect():
    """Opens a connection to Turso if configured, otherwise to local SQLite"""

    if TURSO_URL:
        import turso_serverless

        connection = turso_serverless.connect(TURSO_URL, auth_token=os.environ["TURSO_AUTH_TOKEN"])
        connection.row_factory = turso_serverless.Row
    else:
        connection = sqlite3.connect(DB_PATH)
        connection.row_factory = sqlite3.Row
    return connection


def execute_query(statement: str, params: tuple = ()) -> list[dict]:
    """Executes given statement, commits it and returns all resulting rows"""

    with closing(connect()) as connection:
        with connection:
            rows = connection.execute(statement, params).fetchall()
        return [dict(row) for row in rows]


def create_table():
    """Creates TODO table if not exists"""

    execute_query("""
        CREATE TABLE IF NOT EXISTS todos (
            todo_id INTEGER PRIMARY KEY,
            title TEXT NOT NULL,
            description TEXT,
            is_done INTEGER NOT NULL DEFAULT 0 CHECK (is_done IN (0, 1)),
            created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
        )
    """)
