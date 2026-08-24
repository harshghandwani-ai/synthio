from typing import TypedDict, Optional, Annotated
from pydantic import BaseModel, Field
from langchain_core.messages import AnyMessage
from langgraph.graph.message import add_messages

class AgentState(TypedDict):
    messages: Annotated[list[AnyMessage], add_messages]
    question: str
    schema: str
    sql_query: Optional[str]
    sql_result: Optional[str]
    error: Optional[str]
    final_answer: Optional[str]
    iterations: int

class SQLQueryOutput(BaseModel):
    query: str = Field(description="The SQLite/Postgres query to execute.")

class ChatRequest(BaseModel):
    message: str
    thread_id: str
