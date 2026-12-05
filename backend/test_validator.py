from validators.sql_validator import validate_sql

allowed_tables = {
    "employees",
    "sales",
    "customers",
    "products",
    "orders",
    "order_items",
}

# Test 1: Valid SELECT
query = """
```sql
SELECT employee_name
FROM employees
LIMIT 5;"""