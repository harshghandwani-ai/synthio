import time
from langchain_core.messages import AIMessage, SystemMessage
from backend.schemas.models import AgentState, SQLQueryOutput
from backend.core import config

def generate_sql(state: AgentState):
    print("--- NODE: generate_sql ---")
    start = time.time()
    
    history = "\n".join([f"{type(m).__name__}: {m.content}" for m in state['messages'] if not isinstance(m, SystemMessage)])
    
    prompt = f"""You are a SQL expert. Given the database schema, write a SQL query to answer the user's latest question.
Take the conversation history into account if the question refers to previous context (e.g. "What about for territory 2?").
Do not include markdown formatting or backticks in your SQL query, just output the raw SQL.

Schema:
{state['schema']}

Conversation History:
{history}

Current User Question: {state['question']}
"""
    if state.get("error"):
        prompt += f"\n\nWARNING: Your previous query failed with this error: {state['error']}. \nPlease fix the query and try again."
        
    # We remove with_structured_output because it causes massive latency (170s+) with langchain-google-genai
    response = config.llm.invoke(prompt)
    raw_query = response.content.strip()
    
    # Strip markdown backticks if the LLM accidentally includes them
    if raw_query.startswith("```sql"):
        raw_query = raw_query[6:]
    if raw_query.startswith("```"):
        raw_query = raw_query[3:]
    if raw_query.endswith("```"):
        raw_query = raw_query[:-3]
        
    raw_query = raw_query.strip()
    
    elapsed = time.time() - start
    print(f"generate_sql finished in {elapsed:.2f} seconds")
    
    return {"sql_query": raw_query, "iterations": state.get("iterations", 0) + 1}
    
def execute_sql(state: AgentState):
    print("--- NODE: execute_sql ---")
    start = time.time()
    query = state['sql_query']
    try:
        result = config.db.run(query)
        elapsed = time.time() - start
        print(f"execute_sql finished in {elapsed:.2f} seconds")
        return {"sql_result": result, "error": None}
    except Exception as e:
        elapsed = time.time() - start
        print(f"execute_sql failed in {elapsed:.2f} seconds")
        return {"error": str(e), "sql_result": None}
        
def generate_answer(state: AgentState):
    print("--- NODE: generate_answer ---")
    start = time.time()
    
    if state.get("error") and state.get("iterations", 0) >= 3:
        ans = f"I'm sorry, I couldn't formulate a valid SQL query to answer your question. The last error was: {state['error']}"
        elapsed = time.time() - start
        print(f"generate_answer finished in {elapsed:.2f} seconds")
        return {"final_answer": ans, "messages": [AIMessage(content=ans)]}

    prompt = f"""Based on the following SQL query and result, provide a natural language answer to the user's question.
    
Question: {state['question']}
SQL Query: {state['sql_query']}
SQL Result: {state['sql_result']}

Answer clearly and concisely."""
    response = config.llm.invoke(prompt)
    elapsed = time.time() - start
    print(f"generate_answer finished in {elapsed:.2f} seconds")
    return {"final_answer": response.content, "messages": [AIMessage(content=response.content)]}
    
def should_continue(state: AgentState):
    if state.get("error") and state.get("iterations", 0) < 3:
        return "generate_sql"
    return "generate_answer"

