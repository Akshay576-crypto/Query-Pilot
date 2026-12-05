import pytest

from validators.sql_validator import validate_sql


ALLOWED_TABLES = {
    "employees",
    "sales",
    "customers",
    "products",
    "orders",
    "order_items",
}


def test_valid_select_query():
    result = validate_sql(
        "SELECT employee_name FROM employees",
        ALLOWED_TABLES,
    )
    assert "SELECT" in result.upper()
    assert "EMPLOYEES" in result.upper()


def test_sql_markdown_fences_are_removed():
    result = validate_sql(
        "```sql\nSELECT employee_name FROM employees\n```",
        ALLOWED_TABLES,
    )
    assert "SELECT" in result.upper()


def test_update_query_is_rejected():
    with pytest.raises(ValueError):
        validate_sql(
            "UPDATE employees SET employee_name = 'Test'",
            ALLOWED_TABLES,
        )


def test_delete_query_is_rejected():
    with pytest.raises(ValueError):
        validate_sql(
            "DELETE FROM employees",
            ALLOWED_TABLES,
        )


def test_multiple_statements_are_rejected():
    with pytest.raises(ValueError):
        validate_sql(
            "SELECT * FROM employees; SELECT * FROM customers",
            ALLOWED_TABLES,
        )


def test_unknown_table_is_rejected():
    with pytest.raises(ValueError):
        validate_sql(
            "SELECT * FROM secret_table",
            ALLOWED_TABLES,
        )


def test_cross_database_reference_is_rejected():
    with pytest.raises(ValueError):
        validate_sql(
            "SELECT * FROM another_db.employees",
            ALLOWED_TABLES,
        )


def test_empty_query_is_rejected():
    with pytest.raises(ValueError):
        validate_sql("", ALLOWED_TABLES)


def test_cte_query_is_allowed():
    result = validate_sql(
        """
        WITH employee_data AS (
            SELECT employee_name FROM employees
        )
        SELECT employee_name FROM employee_data
        """,
        ALLOWED_TABLES,
    )
    assert "SELECT" in result.upper()
