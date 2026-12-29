import sqlite3
from contextlib import closing
from pathlib import Path


DB_PATH = Path(__file__).resolve().parent.parent / "todos.db"


def execute_query(statement: str, params: tuple = ()) -> list[dict]:
    """Executes given statement, commits it and returns all resulting rows"""

    with closing(sqlite3.connect(DB_PATH)) as connection:
        connection.row_factory = sqlite3.Row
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
