import os

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles

from app.agents import router as agents_router
from app.chat import router as chat_router
from app.memory import router as memory_router

application = FastAPI(title="RAA", version="0.1.0", description="The Ascended AI Workspace")
application.add_middleware(
    CORSMiddleware,
    allow_origins=["http://127.0.0.1:5173", "http://localhost:5173", "http://127.0.0.1:7000", "http://localhost:7000"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)
application.include_router(memory_router, prefix="/memory", tags=["memory"])
application.include_router(agents_router, prefix="/agents", tags=["agents"])
application.include_router(chat_router, prefix="/chat", tags=["chat"])


@application.get("/healthz")
async def healthz():
    return {"status": "ok", "version": "0.1.0"}


frontend = os.path.join(os.path.dirname(__file__), "..", "..", "frontend", "dist")
if os.path.isdir(frontend):
    application.mount("/", StaticFiles(directory=frontend, html=True), name="static")

app = application
