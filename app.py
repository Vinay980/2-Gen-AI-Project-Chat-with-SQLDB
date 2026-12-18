
import streamlit as st
import sqlite3

from pathlib import Path
from sqlalchemy import create_engine
from sqlalchemy.engine import URL

from langchain_groq import ChatGroq
from langchain_community.utilities import SQLDatabase
from langchain_community.agent_toolkits import (
    SQLDatabaseToolkit,
    create_sql_agent
)
from langchain_community.callbacks.streamlit import (
    StreamlitCallbackHandler
)


# --------------------------------------------------
# 1. Streamlit UI
# --------------------------------------------------

st.set_page_config(
    page_title="LangChain: Chat with SQL DB",
    page_icon="🦜"
)

st.title("🦜 LangChain: Chat with SQL DB")


# --------------------------------------------------
# 2. Database Selection
# --------------------------------------------------

LOCALDB = "USE_LOCALDB"
MYSQL = "USE_MYSQL"

radio_opt = [
    "Use SQLite 3 Database - Student.db",
    "Connect to your MySQL Database"
]

selected_opt = st.sidebar.radio(
    label="Choose the DB which you want to chat",
    options=radio_opt
)


# --------------------------------------------------
# 3. Database Connection Details
# --------------------------------------------------

if selected_opt == radio_opt[1]:

    db_uri = MYSQL

    mysql_host = st.sidebar.text_input("Provide MySQL Host")
    mysql_user = st.sidebar.text_input("MySQL User")

    mysql_password = st.sidebar.text_input(
        "MySQL Password",
        type="password"
    )

    mysql_db = st.sidebar.text_input("MySQL Database")

else:
    db_uri = LOCALDB


# --------------------------------------------------
# 4. Groq API Key
# --------------------------------------------------``

api_key = st.sidebar.text_input(
    label="Groq API Key",
    type="password"
)

if not api_key:
    st.info("Please add your Groq API key.")
    st.stop()


# --------------------------------------------------
# 5. Initialize LLM Model
# --------------------------------------------------

llm = ChatGroq(
    groq_api_key=api_key,
    model="openai/gpt-oss-120b",
    temperature=0,
    streaming=True
)


# --------------------------------------------------
# 6. Configure Database Connection
# --------------------------------------------------

@st.cache_resource(ttl="2h")
def configure_db(
    db_uri,
    mysql_host=None,
    mysql_user=None,
    mysql_password=None,
    mysql_db=None
):

    # SQLite Database
    if db_uri == LOCALDB:

        dbfilepath = (
            Path(__file__).parent / "student.db"
        ).absolute()

        if not dbfilepath.exists():
            raise FileNotFoundError(
                f"Database file not found: {dbfilepath}"
            )

        # Read-only SQLite connection
        creator = lambda: sqlite3.connect(
            f"{dbfilepath.as_uri()}?mode=ro",
            uri=True
        )

        engine = create_engine(
            "sqlite:///",
            creator=creator
        )

        return SQLDatabase(engine)

    # MySQL Database
    elif db_uri == MYSQL:

        connection_url = URL.create(
            drivername="mysql+mysqlconnector",
            username=mysql_user,
            password=mysql_password,
            host=mysql_host,
            database=mysql_db
        )

        engine = create_engine(connection_url)

        return SQLDatabase(engine)


# --------------------------------------------------
# 7. Connect to Selected Database
# --------------------------------------------------

try:

    if db_uri == MYSQL:

        if not all([
            mysql_host,
            mysql_user,
            mysql_password,
            mysql_db
        ]):
            st.info("Please provide all MySQL connection details.")
            st.stop()

        db = configure_db(
            db_uri,
            mysql_host,
            mysql_user,
            mysql_password,
            mysql_db
        )

    else:
        db = configure_db(db_uri)

except Exception as e:
    st.error(f"Database connection error: {e}")
    st.stop()


# --------------------------------------------------
# 8. Create SQL Database Toolkit
# --------------------------------------------------

toolkit = SQLDatabaseToolkit(
    db=db,
    llm=llm
)


# --------------------------------------------------
# 9. Create SQL Agent
# --------------------------------------------------

agent = create_sql_agent(
    llm=llm,
    toolkit=toolkit,
    verbose=True,
    agent_type="tool-calling"
)


# --------------------------------------------------
# 10. Chat History
# --------------------------------------------------

if (
    "messages" not in st.session_state
    or st.sidebar.button("Clear message history")
):

    st.session_state["messages"] = [
        {
            "role": "assistant",
            "content": "How can I help you?"
        }
    ]


# Display previous messages
for msg in st.session_state.messages:

    st.chat_message(msg["role"]).write(
        msg["content"]
    )


# --------------------------------------------------
# 11. User Query
# --------------------------------------------------

user_query = st.chat_input(
    placeholder="Ask anything from the database"
)


# --------------------------------------------------
# 12. Execute SQL Agent
# --------------------------------------------------

if user_query:

    st.session_state.messages.append(
        {
            "role": "user",
            "content": user_query
        }
    )

    st.chat_message("user").write(user_query)

    with st.chat_message("assistant"):

        # Display agent execution steps in Streamlit
        streamlit_callback = StreamlitCallbackHandler(
            st.container()
        )

        try:

            response = agent.invoke(
                {"input": user_query},
                config={
                    "callbacks": [streamlit_callback]
                }
            )

            answer = response["output"]

            st.session_state.messages.append(
                {
                    "role": "assistant",
                    "content": answer
                }
            )

            st.write(answer)

        except Exception as e:
            st.error(f"An error occurred: {e}")
