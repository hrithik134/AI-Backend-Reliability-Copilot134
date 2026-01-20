"""
Minimal FastAPI application entry point for AI Backend Reliability Copilot.

Phase 1.1 (Backend Skeleton) requirements:
- Minimal FastAPI app
- CORS configured for the frontend origin
- Simple /health endpoint for verification
"""

from fastapi import FastAPI, HTTPException
from fastapi.concurrency import run_in_threadpool
from fastapi.middleware.cors import CORSMiddleware

from .agent import analyze_change
from .config import get_frontend_origins
from .models.change_request import ChangeRequest
from .models.analysis_result import AnalysisResult

# Application instance expected by:
#   uvicorn app.main:app --reload
app = FastAPI()

# Configure CORS to allow the configured frontend origin and localhost:3000.
app.add_middleware(
    CORSMiddleware,
    allow_origins=get_frontend_origins(),
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/health")
async def health() -> dict[str, str]:
    """
    Health check endpoint used for deployment and uptime verification.

    Returns a small JSON payload confirming the service is running.
    """
    return {"status": "ok"}


@app.post("/analyze-change", response_model=AnalysisResult)
async def analyze_change_endpoint(request: ChangeRequest) -> AnalysisResult:
    """Analyze a proposed backend change request using the AI agent."""

    try:
        result = await analyze_change(request.change_description)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

    return result
