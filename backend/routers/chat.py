from fastapi import APIRouter, HTTPException
from langchain_core.messages import HumanMessage
from backend.schemas.models import ChatRequest
from backend.core import config

router = APIRouter()

@router.post("/chat")
def chat(request: ChatRequest):
    if not config.graph_app:
        raise HTTPException(status_code=500, detail="Graph app not initialized")
        
    thread_config = {"configurable": {"thread_id": request.thread_id}}
    
    try:
        # We pass the new human message. The graph state will accumulate it.
        result = config.graph_app.invoke({
            "messages": [HumanMessage(content=request.message)],
            "question": request.message,
            "schema": config.schema_info,
            "iterations": 0,
            "error": None
        }, config=thread_config)
        
        return {
            "answer": result.get("final_answer"),
            "sql_query": result.get("sql_query"),
            "tables_used": [t for t in config.db.get_usable_table_names() if t.lower() in str(result.get("sql_query", "")).lower()]
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/schema")
def get_schema():
    return {"schema": config.schema_info}
