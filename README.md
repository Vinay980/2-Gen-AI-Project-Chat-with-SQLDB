# 💬 GenAI Chat with SQL Database

<p align="center">
  <img src="https://capsule-render.vercel.app/api?type=rounded&height=180&color=0:0F172A,55:1D4ED8,100:06B6D4&text=Chat%20with%20Your%20SQL%20Database&fontSize=34&fontColor=ffffff&fontAlignY=42&desc=Learning%20Natural%20Language%20to%20SQL%20with%20LLMs&descAlignY=68&descSize=15" alt="Project banner"/>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Project-Learning%20%26%20Building-2563EB?style=for-the-badge"/>
  <img src="https://img.shields.io/badge/Python-3.11%2B-3776AB?style=for-the-badge&logo=python&logoColor=white"/>
  <img src="https://img.shields.io/badge/LLM-Groq-F55036?style=for-the-badge&logo=groq&logoColor=white"/>
  <img src="https://img.shields.io/badge/UI-Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white"/>
</p>

<p align="center"><b>Ask questions in plain English. Learn how an LLM can translate them into SQL, query a database, and explain the results.</b></p>

---

## 📌 About This Project

**GenAI Chat with SQL Database** is a hands-on learning project focused on building a natural-language interface for relational databases.

The goal is to let users ask questions such as:

- How many customers are in the database?
- Show the five products with the highest sales.
- Which month had the most orders?
- Summarize revenue by product category.

The application is intended to use an LLM to understand a question, inspect the database schema, generate an SQL query, validate and execute the query, and explain the returned results in natural language.

This repository is part of my learning journey in **Generative AI, LangChain, LLM-powered applications, and AI-assisted data workflows**. Planned features below are learning goals—not claims that they are already implemented.

## 🎯 Learning Objectives

- Understand **Text-to-SQL / Natural Language to SQL** systems.
- Connect an LLM to a relational database.
- Provide database schema and table metadata as model context.
- Generate SQL from natural-language questions.
- Execute approved queries and explain tabular results.
- Explore LangChain SQL utilities, tools, and agent workflows.
- Add validation and guardrails for model-generated SQL.
- Build an interactive chat experience with Streamlit.
- Practice connecting frontend interfaces, backend logic, databases, and LLMs.

## 🧠 Planned Application Architecture

```mermaid
flowchart TD
    A[User question] --> B[Streamlit chat UI]
    B --> C[LLM through Groq]
    C --> D[Inspect database schema]
    D --> E[Generate SQL]
    E --> F{Validate query}
    F -->|Approved read-only query| G[Execute SQL]
    F -->|Rejected| H[Return safe error]
    G --> I[Database results]
    I --> J[LLM explains results]
    J --> K[Display answer and SQL]
```

## 🧰 Planned Tech Stack

| Area | Technology | Purpose |
|---|---|---|
| Language | Python | Application and database logic |
| LLM provider | Groq | Inference with supported open models |
| LLM framework | LangChain | Prompts, model integration, SQL tools, agent workflows |
| UI | Streamlit | Interactive chat interface |
| Initial database | SQLite | Lightweight local relational database |
| Future database | PostgreSQL | Practice with a production-style database |
| Configuration | python-dotenv | Local environment variables |
| Version control | Git & GitHub | Track development |

> The stack may evolve as implementation progresses. This README will be updated to reflect the actual code.

## 🗂️ Intended Project Structure

This is a proposed structure and may change during development.

```text
2-Gen-AI-Project-Chat-with-SQLDB/
├── app.py
├── src/
│   ├── agents/
│   │   └── sql_agent.py
│   ├── database/
│   │   ├── connection.py
│   │   └── schema.py
│   ├── prompts/
│   │   └── sql_prompts.py
│   └── utils/
│       └── sql_validator.py
├── database/
│   └── sample.db
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

## ⚙️ Getting Started

The repository is currently being set up. Once the application files and dependencies are added, the intended local setup is:

### 1. Clone

```bash
git clone https://github.com/Vinay980/2-Gen-AI-Project-Chat-with-SQLDB.git
cd 2-Gen-AI-Project-Chat-with-SQLDB
```

### 2. Create a virtual environment

**Windows PowerShell**

```powershell
uv venv
.venv\Scripts\Activate.ps1
```

**macOS / Linux**

```bash
uv venv
source .venv/bin/activate
```

### 3. Install dependencies

After adding `requirements.txt`:

```bash
uv pip install -r requirements.txt
```

### 4. Configure environment variables

Create a local `.env` file:

```env
GROQ_API_KEY=your_groq_api_key
```

Keep `.env` in `.gitignore`. Never commit real API keys or credentials; commit a safe `.env.example` instead.

### 5. Run the application

Once `app.py` is implemented:

```bash
streamlit run app.py
```

## 🔐 SQL Safety & Guardrails

Model-generated SQL is untrusted input. Safe database access is a core learning objective.

Planned safeguards:

- Use a **read-only database user / connection** wherever possible.
- Initially allow only intended read operations, such as `SELECT`.
- Reject destructive or modifying statements, including `DROP`, `DELETE`, `UPDATE`, `INSERT`, and schema changes.
- Validate SQL before execution; do not rely on prompt instructions alone.
- Apply query timeouts and row limits.
- Avoid exposing credentials, sensitive columns, or unnecessary schema details to the model.
- Handle database errors without leaking secrets.

## 🗺️ Learning Roadmap

| Stage | Topic | Status |
|---|---|---|
| 01 | SQL fundamentals, tables, relationships, and schemas | 📚 To learn |
| 02 | Connect Python to SQLite and inspect database metadata | 📚 To build |
| 03 | Integrate Groq models with LangChain | 📚 To build |
| 04 | Generate SQL from natural-language questions | 📚 To build |
| 05 | Validate and execute safe read-only queries | 📚 To build |
| 06 | Convert query results into natural-language answers | 📚 To build |
| 07 | Build a Streamlit chat interface | 📚 To build |
| 08 | Add error handling, limits, and tests | 📚 To build |
| 09 | Explore PostgreSQL and advanced SQL-agent patterns | 🔭 Future |
| 10 | Consider FastAPI backend with React / Next.js frontend | 🔭 Future |

## 💡 Concepts to Explore

- Natural Language to SQL (Text-to-SQL)
- Schema-aware prompting and context construction
- LangChain SQLDatabase utilities and SQL tools
- Agent tool selection and execution
- SQL validation, permissions, and read-only access
- Query errors, retries, and correction strategies
- Conversation history and follow-up questions
- Evaluating SQL correctness and safety

## 👨‍💻 About Me

I'm a **Frontend Developer with 3 years of software development experience**, currently working with React.js, Next.js, TypeScript, and JavaScript.

I'm expanding into **Python, backend development, Generative AI, and Agentic AI** by building practical projects. I enjoy connecting product-focused interfaces with APIs, databases, and LLM-powered capabilities.

This project is a step in that journey: learning to build an AI application that can interact with structured data and turn natural-language questions into useful insights.

## 🔗 Connect

<p align="center">
  <a href="https://github.com/Vinay980"><img src="https://img.shields.io/badge/GitHub-Vinay980-181717?style=for-the-badge&logo=github&logoColor=white" alt="GitHub"/></a>
  <a href="https://www.linkedin.com/in/vinay980"><img src="https://img.shields.io/badge/LinkedIn-Connect-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white" alt="LinkedIn"/></a>
  <a href="https://vinaykumarmahto.vercel.app/"><img src="https://img.shields.io/badge/Portfolio-Visit-0F172A?style=for-the-badge&logo=vercel&logoColor=white" alt="Portfolio"/></a>
</p>

---

<p align="center"><i>Learning by building · Experimenting with GenAI · Improving one project at a time</i></p>
