import re

from httpx2 import query
import sqlglot
from sqlglot import exp


ALLOWED_QUERY_TYPES = (
    exp.Select,
    exp.Union,
    exp.Intersect,
    exp.Except,
)


def clean_sql(sql: str) -> str:
    """Remove Markdown SQL code fences."""
    if not sql or not sql.strip():
        raise ValueError("SQL query cannot be empty.")

    sql = sql.strip()

    sql = re.sub(
        r"^```(?:sql)?\s*",
        "",
        sql,
        flags=re.IGNORECASE
    )
    sql = re.sub(r"\s*```$", "", sql)

    return sql.strip()


def validate_sql(
    sql: str,
    allowed_tables: set[str]
) -> str:
    """Validate a single read-only MySQL query."""

    cleaned_sql = clean_sql(sql)

    try:
        statements = sqlglot.parse(
            cleaned_sql,
            read="mysql"
        )
    except sqlglot.errors.ParseError as exc:
        raise ValueError("Invalid SQL syntax.") from exc

    if len(statements) != 1 or statements[0] is None:
        raise ValueError("Only one SQL statement is allowed.")

    query = statements[0]

    if not isinstance(query, ALLOWED_QUERY_TYPES):
        raise ValueError("Only SELECT queries are allowed.")

    allowed = {table.lower() for table in allowed_tables}

    # Collect CTE names so they aren't mistaken for database tables.
    cte_names = {
        cte.alias_or_name.lower()
        for cte in query.find_all(exp.CTE)
    }

    # Validate every physical table reference.
    for table in query.find_all(exp.Table):
        table_name = table.name.lower()

        if table.db or table.catalog:
            raise ValueError(
                "Cross-database table references are not allowed."
            )

        if table_name in cte_names:
            continue

        if table_name not in allowed:
            raise ValueError(
                f"Table '{table.name}' is not allowed."
            )

    # Block SELECT INTO and locking clauses.
    for select in query.find_all(exp.Select):
        if select.args.get("into"):
            raise ValueError("SELECT INTO is not allowed.")

        if select.args.get("locks"):
            raise ValueError("Locking queries are not allowed.")

        # Enforce a maximum result size.
    query.limit(100)
    return query.sql(dialect="mysql")
