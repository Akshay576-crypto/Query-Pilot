from app.llm import generate_response
from services.schema_service import (
    get_database_schema,
    format_schema_for_prompt,
)

from pathlib import Path
PROMPT_PATH = (
    Path(__file__).resolve().parents[1]
    / "prompts"
    / "sql_generation.txt"
)

def generate_sql(question: str) -> str:

    if not question or not question.strip():
        raise ValueError("Question cannot be empty.")

    schema = get_database_schema()

    formatted_schema = format_schema_for_prompt(schema)

    prompt_template = PROMPT_PATH.read_text(
        encoding="utf-8"
    )

    prompt = prompt_template.format(
        schema=formatted_schema,
        question=question.strip(),
    )

    sql = generate_response(prompt)

    return sql.strip()
