from dotenv import load_dotenv
load_dotenv()

import streamlit as st
import os
import sqlite3
from langchain_openai import OpenAI

# Initialize LLM (no need to pass api_key explicitly)
llm = OpenAI(temperature=0)

### Function to load OpenAI model and provide sqlite3 queries as response
def get_openai_response(user_input):
    prompt = f"""
    You are an expert in converting English text/questions to SQL/sqlite3 query.
    The sqlite3 database has the table STUDENT with the following columns: NAME, CLASS, SECTION.

    Examples:
    - Question: How many entries of records are present in database?
      SQL: SELECT COUNT(*) FROM STUDENT;

    - Question: How many students are studying in Artificial Intelligence class?
      SQL: SELECT * FROM STUDENT WHERE CLASS="Artificial Intelligence";

    Rules:
    - Do not include ``` or 'sql' in the output.
    - Return only a clean SQL query.

    Question/User Text: {user_input}
    """
    response = llm.invoke(prompt)   # ✅ Use invoke() instead of direct call
    # Remove 'SQL:' prefix if present
    response = response.strip()
    if response.lower().startswith("sql:"):
        response = response[4:].strip()

    # Replace double quotes with single quotes for SQLite
    response = response.replace('"', "'")

    # Strip any leading/trailing spaces or semicolons
    response = response.strip(" ;")
    
    return response

### Function to retrieve query from database
def read_sql_query(sql, db):
    connection = sqlite3.connect(db)
    cur = connection.cursor()
    cur.execute(sql)
    rows = cur.fetchall()
    connection.close()
    return rows

### Streamlit App setup
st.set_page_config(page_title="Text-to-SQL")
st.header("LLM App to Retrieve SQL Data")

user_input = st.text_input("Enter your question to retrieve data from DB")
submit = st.button("Retrieve Data from DB")

if submit and user_input:
    sql_query = get_openai_response(user_input)
    
    # 🔹 Debug: show raw LLM output
    st.subheader("Raw LLM Output:")
    st.write(sql_query)
    
    # Cleaned SQL Query
    st.subheader("Generated SQL Query:")
    st.code(sql_query, language="sql")

    try:
        rows = read_sql_query(sql_query, "students.db")
        st.subheader("Query Results:")
        if rows:
            for row in rows:
                st.write(row)
        else:
            st.write("No results found.")
    except Exception as e:
        st.error(f"Error executing SQL: {e}")

