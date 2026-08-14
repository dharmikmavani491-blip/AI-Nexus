from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api.analyzer import router as analyzer_router
from app.api.memory import router as memory_router
from app.api.execution import router as execution_router
from app.api.agent import router as agent_router
from app.database.database import engine
from app.database.models import Base

# Create database tables
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="AI-Nexus API",
    version="0.1.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "https://ai-nexus-bice.vercel.app",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Register Routers
app.include_router(analyzer_router)
app.include_router(memory_router)
app.include_router(execution_router)
app.include_router(agent_router)

@app.get("/")
def root():
    return {
        "message": "Welcome to AI-Nexus API",
        "status": "Running Successfully"
    }


@app.get("/health")
def health():
    return {
        "status": "healthy"
    }