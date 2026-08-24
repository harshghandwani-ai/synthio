from langgraph.graph import StateGraph, END
from langgraph.checkpoint.memory import MemorySaver
from backend.schemas.models import AgentState
from backend.agent.nodes import generate_sql, execute_sql, generate_answer, should_continue

def build_graph():
    workflow = StateGraph(AgentState)
    workflow.add_node("generate_sql", generate_sql)
    workflow.add_node("execute_sql", execute_sql)
    workflow.add_node("generate_answer", generate_answer)
    
    workflow.set_entry_point("generate_sql")
    workflow.add_edge("generate_sql", "execute_sql")
    workflow.add_conditional_edges("execute_sql", should_continue)
    workflow.add_edge("generate_answer", END)
    
    # Add conversational memory
    memory = MemorySaver()
    return workflow.compile(checkpointer=memory)
