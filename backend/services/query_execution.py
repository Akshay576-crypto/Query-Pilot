import json

from sqlalchemy import text
from app.database import engine


MAX_ROWS = 100


def execute_readonly_query(sql: str) -> dict:
    """
    Execute a validated SELECT query and return at most 100 rows.

    Production deployment must use a MySQL account with SELECT-only
    privileges. Application validation alone is not a security boundary.
    """
    with engine.connect() as connection:
        result = connection.execute(text(sql))

        columns = list(result.keys())
        rows = [
            dict(row)
            for row in result.mappings().fetchmany(MAX_ROWS)
        ]

        # Convert dates, decimals and other non-JSON values.
        rows = json.loads(json.dumps(rows, default=str))

        return {
            "columns": columns,
            "rows": rows,
            "row_count": len(rows),
            "truncated": len(rows) == MAX_ROWS,
        }
