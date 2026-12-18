# 💬 Chat with SQL Database using LangChain & Groq

<p align="center">
  <img src="https://capsule-render.vercel.app/api?type=waving&height=210&color=0:0F172A,45:1D4ED8,100:06B6D4&text=Chat%20with%20SQL%20Database&fontSize=38&fontColor=ffffff&fontAlignY=38&desc=Learn%20how%20LLM%20Agents%20work%20with%20relational%20databases&descAlignY=60&descSize=15" alt="Chat with SQL Database banner"/>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.14-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python"/>
  <img src="https://img.shields.io/badge/LangChain-SQL%20Agent-1C3C3C?style=for-the-badge&logo=langchain&logoColor=white" alt="LangChain"/>
  <img src="https://img.shields.io/badge/Groq-LLM-F55036?style=for-the-badge&logo=groq&logoColor=white" alt="Groq"/>
  <img src="https://img.shields.io/badge/Streamlit-Chat%20UI-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white" alt="Streamlit"/>
  <img src="https://img.shields.io/badge/Database-SQLite%20%7C%20MySQL-003B57?style=for-the-badge&logo=sqlite&logoColor=white" alt="SQLite and MySQL"/>
</p>

<p align="center">
  <b>A practical, step-by-step learning project for understanding how an LLM-powered SQL agent answers questions about your database.</b>
</p>

<p align="center">
  <a href="#-start-here-learning-path">Start Learning</a> ·
  <a href="#-run-the-project">Run the Project</a> ·
  <a href="#-how-the-application-works">Understand the Code</a> ·
  <a href="#-practice-exercises">Practice</a>
</p>

---

## 👋 Welcome — Learn by Building

Have you ever wanted to ask a database a question in plain English instead of writing SQL yourself?

For example:

- "Show me all students who scored more than 85."
- "What is the average mark of the Data Science class?"
- "Which student has the highest marks?"
- "Count the number of students in each class."

Normally, you would write a SQL query, execute it, inspect the result, and explain what it means. In this project, a **LangChain SQL agent** uses a language model to help perform that workflow from a natural-language question.

This repository is designed as a learning resource. You can follow the learning path, run the code, inspect each component, experiment with questions, and extend the application as you understand more.

> **Learning note:** The current code is a working learning implementation, not a production-ready database assistant. This README explains what the code currently does and highlights areas you should improve as you learn.

## 📚 Start Here: Learning Path

You do not need to understand every LangChain concept before starting. Follow these stages in order.

| Stage | Learn this | Why it matters |
|---|---|---|
| 1. SQL foundations | Tables, rows, columns, SELECT, WHERE, GROUP BY, ORDER BY, COUNT, AVG | Understand the data the agent will query. |
| 2. Python + SQLite | Connect to a database, create tables, insert records, fetch results | Learn how Python communicates with a database. |
| 3. LLM basics | Prompts, model calls, temperature, model responses | Understand the language model used by the agent. |
| 4. LangChain models | ChatGroq and chat model integration | Connect an LLM to your Python application. |
| 5. LangChain tools | Tools, tool descriptions, tool execution | Understand how an LLM can use external functionality. |
| 6. SQLDatabase | Database connection, table inspection, schema information | Make database structure available to the agent. |
| 7. SQLDatabaseToolkit | SQL tools available to the agent | Give the agent a way to inspect and query the database. |
| 8. SQL Agent | Reasoning, choosing tools, executing actions, returning answers | Connect the LLM and database tools into a workflow. |
| 9. Streamlit | Sidebar, chat input, chat messages, session state | Build a simple conversational interface. |
| 10. Safety & evaluation | Read-only access, validation, permissions, query limits, testing | Learn to use AI with databases responsibly. |

### Suggested priority while learning

- **VERY HIGH:** SQL basics, database connection, schema inspection, SQLDatabaseToolkit, SQL agent flow.
- **HIGH:** ChatGroq, tool calling, Streamlit chat UI, session state, error handling.
- **MEDIUM:** MySQL connection, caching, streaming callbacks, query-result presentation.
- **LOW / ADVANCED:** Multi-user chat persistence, database permissions management, query evaluation, FastAPI + React frontend.

---

## 🎯 What You Will Learn

By exploring this project, you will learn how to:

- Connect Python to SQLite and MySQL databases.
- Connect a Groq-hosted language model using LangChain's `ChatGroq`.
- Use LangChain's `SQLDatabase` abstraction to connect to a relational database.
- Create an `SQLDatabaseToolkit` and understand the tools it provides.
- Create a tool-calling SQL agent with `create_sql_agent`.
- Let an agent inspect database tables and use SQL tools to answer questions.
- Display agent execution steps using Streamlit's `StreamlitCallbackHandler`.
- Maintain chat messages during a Streamlit session.
- Handle missing credentials and database connection errors.

## 🧠 How the Application Works

The current application follows this high-level flow:

```mermaid
flowchart TD
    A[User selects SQLite or MySQL] --> B[Enter Groq API key]
    B --> C[Connect to selected database]
    C --> D[Create SQLDatabase object]
    E[Initialize ChatGroq model] --> F[Create SQLDatabaseToolkit]
    D --> F
    F --> G[Create tool-calling SQL agent]
    H[User asks a question in Streamlit] --> G
    G --> I[Agent chooses database tools]
    I --> J[Inspect schema / execute SQL]
    J --> K[Receive query result]
    K --> L[LLM prepares natural-language answer]
    L --> M[Display answer in chat]
```

### Example interaction

**User asks:**

```text
Which student has the highest marks?
```

**The agent's task:**

1. Understand the user's question.
2. Inspect the available table information if needed.
3. Select an appropriate SQL tool.
4. Form and execute a query, conceptually similar to:

```sql
SELECT NAME, MARKS
FROM STUDENT
ORDER BY MARKS DESC
LIMIT 1;
```

5. Read the returned row.
6. Explain the result in natural language.

The exact SQL and tool sequence are chosen by the agent at runtime; the query above is an illustrative example.

---

## 🧰 Tech Stack Explained

| Technology | How it is used in this project |
|---|---|
| **Python** | Main programming language for the application. |
| **Streamlit** | Creates the web-based chat interface and sidebar. |
| **LangChain** | Connects the language model with database tools and the agent. |
| **ChatGroq** | Sends prompts to a Groq-hosted LLM. |
| **SQLDatabase** | Provides LangChain with a database connection and schema access. |
| **SQLDatabaseToolkit** | Supplies database-related tools to the agent. |
| **SQL Agent** | Uses the LLM and toolkit to answer database questions. |
| **SQLAlchemy** | Creates and manages database engine connections. |
| **SQLite** | Local sample database stored in `student.db`. |
| **MySQL Connector** | Driver used for the optional MySQL connection. |
| **StreamlitCallbackHandler** | Displays agent/tool activity in the Streamlit interface. |

## 🗂️ Repository Guide

Here are the important files currently present in this repository:

| File / folder | What it does |
|---|---|
| `app.py` | Main Streamlit application: database selection, Groq model, toolkit, SQL agent, and chat interface. |
| `sqlite.py` | Creates the STUDENT table and inserts sample student records into SQLite. |
| `student.db` | Sample SQLite database used by the local database option. |
| `requirements.txt` | Python dependencies required by the application. |
| `pyproject.toml` | Project and Python version configuration for uv. |
| `.python-version` | Specifies Python 3.14 for this project. |
| `.env.example` | Example environment-variable file. The current app asks for the Groq key in the Streamlit sidebar. |
| `.gitignore` | Excludes local environment files and generated Python files. |
| `src/` | Python package scaffold. The current Streamlit entry point is still the root `app.py`. |

---

## 🚀 Run the Project

### 1. Prerequisites

Before you begin, install:

- Python **3.14** (the version specified in `.python-version`).
- [uv](https://docs.astral.sh/uv/) or pip for dependency installation.
- A [Groq API key](https://console.groq.com/keys).
- Git.

> If one of the dependencies does not yet support your installed Python version, use a compatible Python release and update the project version configuration accordingly.

### 2. Clone the repository

```bash
git clone https://github.com/Vinay980/2-Gen-AI-Project-Chat-with-SQLDB.git
cd 2-Gen-AI-Project-Chat-with-SQLDB
```

### 3. Create and activate a virtual environment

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

### 4. Install dependencies

```bash
uv pip install -r requirements.txt
```

You can also use pip:

```bash
python -m pip install -r requirements.txt
```

### 5. Start the application

```bash
streamlit run app.py
```

The Streamlit page will open in your browser.

### 6. Connect to SQLite

1. Select **Use SQLite 3 Database - Student.db** in the sidebar.
2. Enter your Groq API key in the password field.
3. Ask a question about the student records.

The existing `student.db` file is included in the repository, so you can start with the sample database.

### 7. Connect to MySQL (optional)

1. Select **Connect to your MySQL Database**.
2. Enter the MySQL host, username, password, and database name.
3. Enter your Groq API key.
4. Ask a question about tables in that database.

Make sure MySQL is running, the database exists, and the account has the appropriate permissions. For safe experimentation, use a dedicated account with read-only permissions.

---

## 🧩 Understand the Code Step by Step

Open `app.py` and follow these sections in order.

### Step 1 — Streamlit page configuration

```python
st.set_page_config(
    page_title="LangChain: Chat with SQL DB",
    page_icon="🦜"
)

st.title("🦜 LangChain: Chat with SQL DB")
```

**Learn:** How to configure a Streamlit page and display a title.

### Step 2 — Let the user select a database

The sidebar radio button lets the user choose between SQLite and MySQL.

**Learn:** Streamlit sidebar components, radio inputs, and conditional logic.

### Step 3 — Collect the Groq API key

```python
api_key = st.sidebar.text_input(
    label="Groq API Key",
    type="password"
)
```

**Learn:** How to collect a secret through a password input. The key is passed to `ChatGroq`; it is not hardcoded in the source file.

### Step 4 — Initialize the chat model

```python
llm = ChatGroq(
    groq_api_key=api_key,
    model="openai/gpt-oss-120b",
    temperature=0,
    streaming=True
)
```

**Learn:**

- `ChatGroq` connects LangChain to a Groq-hosted model.
- `model` selects the model identifier.
- `temperature=0` requests more deterministic responses.
- `streaming=True` enables streaming support where used by the integration.

Model availability and identifiers can change. Check the Groq model catalogue if the configured model is unavailable.

### Step 5 — Understand the SQLite connection

The application builds a SQLAlchemy engine for the local `student.db` file and opens it in SQLite read-only mode.

**Learn:** Database paths, SQLAlchemy engines, SQLite connections, and why a read-only connection is useful when experimenting with AI-generated SQL.

### Step 6 — Understand the MySQL connection

The application uses `URL.create()` to construct a MySQL connection URL and SQLAlchemy to create the engine.

**Learn:** Database credentials, connection drivers, SQLAlchemy URLs, and the importance of using a least-privilege database account.

### Step 7 — Create the LangChain database object

```python
db = SQLDatabase(engine)
```

**Learn:** How LangChain represents a relational database and makes its schema and query interface available to other components.

### Step 8 — Create the SQL toolkit

```python
toolkit = SQLDatabaseToolkit(
    db=db,
    llm=llm
)
```

**Learn:** A toolkit groups database tools that an agent can select and call. Explore the toolkit's available tools and understand each tool's purpose.

### Step 9 — Create the SQL agent

```python
agent = create_sql_agent(
    llm=llm,
    toolkit=toolkit,
    verbose=True,
    agent_type="tool-calling"
)
```

**Learn:**

- An agent can choose tools based on the user's request.
- The toolkit provides the database operations.
- The model decides which tool to call and uses the returned information to continue.
- `verbose=True` helps expose execution details during development.

### Step 10 — Maintain chat history

The app stores messages in `st.session_state` and displays them on subsequent Streamlit reruns.

**Learn:** Streamlit session state, message roles, and how a simple chat history is maintained during a browser session.

### Step 11 — Invoke the agent

```python
response = agent.invoke(
    {"input": user_query},
    config={
        "callbacks": [streamlit_callback]
    }
)

answer = response["output"]
```

**Learn:** How to pass a user question to an agent, attach callbacks, and read the final response.

---

## 🗃️ Explore the Sample Student Database

The `student.db` database contains a `STUDENT` table with the following columns:

| Column | Description | Example |
|---|---|---|
| `NAME` | Student name | Krish |
| `CLASS` | Course or class | Data Science |
| `SECTION` | Student section | A |
| `MARKS` | Student marks | 90 |

The `sqlite.py` script shows how to create the table and insert sample records using Python's built-in `sqlite3` module.

To inspect the database manually, try:

```sql
SELECT * FROM STUDENT;

SELECT * FROM STUDENT
WHERE MARKS > 85;

SELECT CLASS, AVG(MARKS) AS average_marks
FROM STUDENT
GROUP BY CLASS;

SELECT NAME, MARKS
FROM STUDENT
ORDER BY MARKS DESC
LIMIT 3;
```

> **Important:** `sqlite.py` inserts the sample records each time it is executed. Running it repeatedly against the same database will add duplicate rows. Use a fresh database file or clear the existing sample data before re-running the seed script.

## 💬 Questions to Try

Start with simple questions, then gradually ask questions that require aggregation or sorting.

### Beginner

- Show all students.
- How many students are there?
- Show the names of all students.
- Find students who scored more than 80.

### Intermediate

- Which student scored the highest marks?
- What is the average mark of the students?
- Count the students in each class.
- Show students from the Data Science class in descending order of marks.

### Advanced

- Which class has the highest average marks?
- How many students scored above the overall average?
- Show the top two students in each class.
- Compare the average marks across sections.

The agent may generate different SQL depending on the model and database schema. Verify important answers by running the SQL yourself.

## 🧪 Practice Exercises

Use these exercises to check whether you understand the project—not just whether the app runs.

| Exercise | Task | Priority |
|---|---|---|
| 1 | Write five SQL queries manually before asking the agent. | VERY HIGH |
| 2 | Print and inspect the tools returned by the SQL toolkit. | VERY HIGH |
| 3 | Trace one question from `agent.invoke()` to the final response. | VERY HIGH |
| 4 | Change the sample question and compare the generated SQL with your own query. | HIGH |
| 5 | Add a button to show the database tables and schema. | HIGH |
| 6 | Add better handling for invalid questions and database errors. | HIGH |
| 7 | Display the generated SQL separately from the natural-language answer. | MEDIUM |
| 8 | Add query limits and enforce read-only access for every database option. | VERY HIGH |
| 9 | Add conversation persistence using a database or another storage layer. | MEDIUM |
| 10 | Build a FastAPI backend and a React / Next.js frontend. | LOW / ADVANCED |

## 🔒 Security: Read This Before Connecting Your Own Database

An LLM-generated query is not automatically safe. The current app uses a read-only SQLite connection for its local database option, but the MySQL connection is created using the credentials entered by the user and does not itself enforce read-only access.

Before connecting a real or important database:

- Create a separate database user with **read-only permissions**.
- Do not connect the agent to production credentials or sensitive datasets.
- Restrict which tables and columns the model can inspect.
- Add query validation, statement restrictions, row limits, and execution timeouts.
- Do not assume a prompt that says "only use SELECT" is a security boundary.
- Avoid showing credentials or sensitive database errors to the end user.
- Test with a disposable database before using any external database.

## ⚠️ Current Project Notes

- The current UI asks for the Groq API key in the Streamlit sidebar; it does not load that key from `.env` in `app.py`.
- SQLite uses the committed `student.db` file and opens it in read-only mode.
- MySQL connection details are entered through the sidebar.
- The current chat history uses Streamlit session state; it is not permanent storage.
- The app uses a tool-calling SQL agent and displays agent activity with `StreamlitCallbackHandler`.
- The MySQL option should only be used with a test database and a least-privilege account.
- Dependencies are listed in `requirements.txt`; package versions are not currently pinned.

---

## 🛣️ Ideas to Extend This Project

After you understand the current implementation, you can turn it into a more complete AI application:

1. **Better SQL validation:** Add robust validation and query policies before execution.
2. **Query explanation:** Explain generated SQL in beginner-friendly language.
3. **Visual results:** Display query results as Streamlit dataframes and charts.
4. **Conversation memory:** Support follow-up questions with clear context management.
5. **Database support:** Add PostgreSQL and more sample datasets.
6. **Evaluation:** Create a test set of questions with expected SQL and expected results.
7. **Backend API:** Expose the SQL-agent workflow through FastAPI.
8. **Modern frontend:** Build a React or Next.js chat interface.
9. **Observability:** Add tracing and monitoring to understand agent/tool execution.
10. **Access control:** Add authentication and per-user database permissions before multi-user use.

## 🧠 Key Takeaways

By the end of this learning project, you should be able to explain:

- How an LLM differs from a traditional SQL query engine.
- Why the model needs database schema information.
- What tools a SQL toolkit provides to an agent.
- How an agent decides which tool to call.
- How a database result becomes a natural-language answer.
- Why generated SQL needs validation and database permissions.
- How Streamlit can provide a simple interface for an LLM application.

If you are learning LangChain, don't just copy and run the code. Read each section, predict what it does, run it, inspect the output, and then modify it yourself. That is how you turn this project into practical understanding.

## 👨‍💻 About the Author

I'm a **Frontend Developer with 3 years of software development experience**, currently working with React.js, Next.js, TypeScript, and JavaScript. I'm expanding my skills into Python, backend engineering, Generative AI, and Agentic AI by building practical applications.

This project is part of my journey toward building complete AI-powered products—from user interfaces and APIs to LLM workflows and database integrations.

## 🔗 Connect

<p align="center">
  <a href="https://github.com/Vinay980"><img src="https://img.shields.io/badge/GitHub-Vinay980-181717?style=for-the-badge&logo=github&logoColor=white" alt="GitHub"/></a>
  <a href="https://www.linkedin.com/in/vinay980"><img src="https://img.shields.io/badge/LinkedIn-Connect-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white" alt="LinkedIn"/></a>
  <a href="https://vinaykumarmahto.vercel.app/"><img src="https://img.shields.io/badge/Portfolio-Visit-0F172A?style=for-the-badge&logo=vercel&logoColor=white" alt="Portfolio"/></a>
</p>

---

<p align="center"><b>Learn the concepts. Understand the code. Experiment. Build something better.</b></p>
