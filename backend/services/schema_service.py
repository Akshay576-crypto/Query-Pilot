from sqlalchemy import inspect

from app.database import engine


def get_database_schema():

    inspector = inspect(engine)

    schema = {}

    for table_name in inspector.get_table_names():

        columns = inspector.get_columns(table_name)
        primary_keys = inspector.get_pk_constraint(table_name)
        foreign_keys = inspector.get_foreign_keys(table_name)

        schema[table_name] = {
            "columns": [
                {
                    "name": column["name"],
                    "type": str(column["type"]),
                    "nullable": column["nullable"]
                }
                for column in columns
            ],

            "primary_keys": primary_keys.get(
                "constrained_columns", []
            ),

            "foreign_keys": [
                {
                    "columns": fk["constrained_columns"],
                    "references_table": fk["referred_table"],
                    "references_columns": fk["referred_columns"]
                }
                for fk in foreign_keys
            ]
        }

    return schema

def format_schema_for_prompt(schema: dict) -> str:
    schema_text = []

    for table_name, details in schema.items():
        schema_text.append(f"Table: {table_name}")

        for column in details["columns"]:
            schema_text.append(
                f"  Column: {column['name']} "
                f"| Type: {column['type']}"
            )

        schema_text.append(
            f"  Primary Keys: {details['primary_keys']}"
        )

        for fk in details["foreign_keys"]:
            schema_text.append(
                f"  Foreign Key: {fk['columns']} -> "
                f"{fk['references_table']}."
                f"{fk['references_columns']}"
            )

        schema_text.append("")

    return "\n".join(schema_text)