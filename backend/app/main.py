from fastapi import FastAPI , HTTPException
from services.schema_service import get_database_schema
from app.database import test_connection
from pydantic import BaseModel
from services.sql_generation import generate_sql
import logging
from validators.sql_validator import validate_sql
from services.query_execution import execute_readonly_query
from services.answer_generation import generate_answer
from fastapi.middleware.cors import CORSMiddleware

logger = logging.getLogger(__name__)


app = FastAPI(
    title="QueryPilot AI",
    description="Agentic Text-to-SQL platform",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def home():
    return {
        "message": "Welcome to QueryPilot AI",
        "status": "running"
    }


@app.get("/db-health")
def database_health():
    try:
        result = test_connection()

        return {
            "database": "connected",
            "test_result": result
        }

    except Exception as error:
        return {
            "database": "connection_failed",
            "error": str(error)
        }


@app.get("/schema")
def database_schema():

    try:
        schema = get_database_schema()

        return {
            "status": "success",
            "database_schema": schema
        }

    except Exception as error:

        return {
            "status": "failed",
            "error": str(error)
        }

class SQLGenerationRequest(BaseModel):
    question: str

@app.post("/generate-sql")
def generate_sql_endpoint(request: SQLGenerationRequest):

    try:
        sql = generate_sql(request.question)

        return {
            "status": "success",
            "generated_sql": sql
        }

    except ValueError as error:
        raise HTTPException(
            status_code=400,
            detail=str(error)
        )

    except Exception:
        logger.exception("SQL generation failed")

        raise HTTPException(
            status_code=500,
            detail="SQL generation failed. Check server logs."
        )


class AskRequest(BaseModel):
    question: str


@app.post("/ask")
def ask_querypilot(request: AskRequest):
    try:
        if not request.question or not request.question.strip():
            raise HTTPException(
                status_code=400,
                detail="Question cannot be empty."
            )

        # 1. Read the actual database schema.
        schema = get_database_schema()
        allowed_tables = set(schema.keys())

        # 2. Generate SQL using Qwen.
        generated_sql = generate_sql(request.question)

        # 3. Validate SQL before execution.
        safe_sql = validate_sql(
            generated_sql,
            allowed_tables
        )

        # 4. Execute the validated query.
        results = execute_readonly_query(safe_sql)

        # 5. Generate a natural-language business answer.
        answer = generate_answer(
            request.question,
            results
        )

        # SQL remains internal; return business results.
        return {
            "status": "success",
            "question": request.question,
            "answer": answer,
            "data": results
        }

    except HTTPException:
        raise

    except ValueError as error:
        raise HTTPException(
            status_code=400,
            detail=str(error)
        )

    except Exception:
        logger.exception("QueryPilot ask workflow failed")

        raise HTTPException(
            status_code=500,
            detail="Unable to process your question. Check server logs."
        )
