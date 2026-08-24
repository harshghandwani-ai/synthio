from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from backend.core import config
from backend.agent.graph import build_graph
from backend.routers import chat

# Initialize FastAPI
app = FastAPI(title="Synthio Q&A API")

# Setup CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include Routers
app.include_router(chat.router)

@app.on_event("startup")
async def startup_event():
    # Initialize globals (DB, LLM, Schema)
    config.init_globals()
    # Build and store LangGraph workflow
    config.graph_app = build_graph()

# Mount frontend build if it exists (for production)
import os
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse

frontend_dist = os.path.join(os.path.dirname(__file__), "..", "frontend", "dist")
if os.path.exists(frontend_dist):
    # Mount the assets directory specifically
    assets_path = os.path.join(frontend_dist, "assets")
    if os.path.exists(assets_path):
        app.mount("/assets", StaticFiles(directory=assets_path), name="assets")
    
    # Catch-all route to serve the React index.html for client-side routing
    @app.get("/{catchall:path}")
    async def serve_react_app(catchall: str):
        # Check if the requested file exists in dist (e.g., favicon.ico, manifest.json)
        file_path = os.path.join(frontend_dist, catchall)
        if os.path.exists(file_path) and os.path.isfile(file_path):
            return FileResponse(file_path)
        # Otherwise return index.html for React router
        return FileResponse(os.path.join(frontend_dist, "index.html"))
