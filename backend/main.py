from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from backend.api.home import router as home_router
from backend.api.health import router as health_router
from backend.api.about import router as about_router
from backend.api.scan import router as scan_router
from backend.api.ai import router as ai_router
from backend.api.scanner import router as scanner_router
from backend.api.workflow import router as workflow_router
from backend.api.langgraph import router as langgraph_router
from backend.api.dashboard import router as dashboard_router
from backend.api.report import router as report_router

from backend.database.database import engine, Base
from backend.models.scan import Scan

# Create FastAPI app
app = FastAPI(
    title="Dynamic Bug Bounty Hunter API",
    version="1.0.0"
)
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

Base.metadata.create_all(bind=engine)

# Register routers
app.include_router(home_router)
app.include_router(health_router)
app.include_router(about_router)
app.include_router(scan_router)
app.include_router(ai_router)
app.include_router(scanner_router)
app.include_router(workflow_router)
app.include_router(langgraph_router)
app.include_router(dashboard_router)
app.include_router(report_router)