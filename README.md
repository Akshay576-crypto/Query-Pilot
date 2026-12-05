# QueryPilot AI

**Agentic Text-to-SQL Business Intelligence Platform**

QueryPilot AI transforms natural-language business questions into database-driven insights. Users can ask questions about their business data and receive clear answers, structured results, and visual analytics without manually writing SQL queries.

## Overview

QueryPilot AI combines Large Language Models, SQL validation, database execution, and a React-based dashboard to simplify business analytics.

A user can ask questions such as:

- Who are the top 5 employees by total sales?
- How many customers are in the database?
- Which products generate the highest revenue?

The platform generates SQL internally, validates the query, executes it against MySQL, and converts the results into natural-language business insights.

## Key Features

- **Natural Language to SQL:** Convert business questions into MySQL queries using an LLM.
- **Schema-Aware Generation:** Inspect database tables, columns, and relationships to generate context-aware queries.
- **SQL Validation:** Validate generated queries using SQLGlot before execution.
- **Database Integration:** Execute validated queries against MySQL.
- **AI-Powered Insights:** Generate concise business explanations from query results.
- **Interactive Dashboard:** Explore results through tables, KPI cards, and charts.
- **Read-Only Query Workflow:** Restrict generated queries to supported read operations at the application layer.

## Architecture

```text
                 User
                   |
                   v
          React Dashboard
                   |
                   v
             FastAPI API
                   |
                   v
          QueryPilot Workflow
                   |
          +--------+---------+
          |                  |
          v                  v
     Schema Service     LLM Service
          |                  |
          |             Qwen 2.5 7B
          |                  |
          +--------+---------+
                   |
                   v
            SQL Generation
                   |
                   v
            SQL Validation
                SQLGlot
                   |
                   v
             MySQL Database
                   |
                   v
           Query Result Processing
                   |
                   v
          Natural Language Insights
                   |
                   v
          React Dashboard Output
```

## Technology Stack

| Layer | Technologies |
|---|---|
| Backend | Python, FastAPI |
| Frontend | React.js, Vite |
| LLM | Ollama, Qwen 2.5 7B |
| Database | MySQL |
| SQL Validation | SQLGlot |
| ORM / Database Access | SQLAlchemy |
| HTTP Client | Axios |
| Data Visualization | Recharts |
| UI Icons | Lucide React |

## Project Structure

```text
QueryPilot-AI/
|
├── backend/
│   ├── agents/
│   ├── app/
│   ├── prompts/
│   ├── services/
│   ├── tests/
│   ├── validators/
│   ├── workflows/
│   └── requirements.txt
│
├── frontend/
│   ├── src/
│   ├── public/
│   └── package.json
│
├── .gitignore
└── README.md
```

## Getting Started

### Prerequisites

- Python 3.10+
- Node.js and npm
- MySQL Server
- Ollama

### 1. Clone the Repository

```bash
git clone https://github.com/Akshay576-crypto/Query-Pilot.git
cd Query-Pilot
```

### 2. Backend Setup

```bash
python -m venv venv
```

Activate the environment on Windows:

```powershell
.\venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
cd backend
pip install -r requirements.txt
```

### 3. Configure Environment Variables

Create a `.env` file in the project root:

```env
DB_HOST=localhost
DB_PORT=3306
DB_NAME=querypilot_db
DB_USER=your_mysql_username
DB_PASSWORD=your_mysql_password
```

Use your own local database credentials. Never commit `.env` files or secrets.

### 4. Configure Ollama

Install Ollama and pull the model:

```bash
ollama pull qwen2.5:7b
```

Make sure the Ollama service is running locally.

### 5. Start the Backend

From the `backend` directory:

```bash
python -m uvicorn app.main:app --reload
```

Backend API:

`http://localhost:8000`

Interactive API documentation:

`http://localhost:8000/docs`

### 6. Start the Frontend

Open another terminal:

```bash
cd frontend
npm install
```

Create `frontend/.env`:

```env
VITE_API_URL=http://localhost:8000
```

Start the development server:

```bash
npm run dev
```

Open the local URL displayed by Vite, usually:

`http://localhost:5173`

## API

### POST `/ask`

Accepts a natural-language business question.

Example request:

```json
{
  "question": "Who are the top 5 employees by total sales?"
}
```

The response contains:

- Natural-language answer
- Structured database results
- Column information
- Row count and truncation status

## Security Notes

- Generated SQL is validated before execution.
- Application-level validation is not a substitute for database permissions.
- Configure a dedicated MySQL account with SELECT-only privileges before using this application with sensitive or production data.
- Keep credentials and API keys outside version control.

## Current Development Status

- [x] FastAPI backend
- [x] LLM-based SQL generation
- [x] Database schema inspection
- [x] SQL validation
- [x] MySQL query execution
- [x] Natural-language answer generation
- [x] React dashboard
- [x] Interactive data visualization
- [ ] Automated backend test suite
- [ ] Docker deployment
- [ ] GitHub Actions CI/CD

## Future Improvements

- Automated testing and CI/CD pipelines
- Docker-based deployment
- Query execution timeout and stronger database safeguards
- Improved SQL generation and validation
- Advanced business analytics and visualization

## Author

**Akshay Sapariya**

GitHub: [Akshay576-crypto](https://github.com/Akshay576-crypto)

Project: [QueryPilot AI](https://github.com/Akshay576-crypto/Query-Pilot)