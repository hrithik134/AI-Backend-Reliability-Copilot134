"""
API routes for the backend reliability copilot.
"""

from fastapi import APIRouter, HTTPException
from app.agent.models import AnalysisRequest, AnalysisResult
from app.agent.agent import analyze_change_request

router = APIRouter()


@router.post("/analyze", response_model=AnalysisResult)
async def analyze(request: AnalysisRequest) -> AnalysisResult:
    """
    Analyze a proposed backend change request.
    
    Args:
        request: AnalysisRequest containing the natural language change request
        
    Returns:
        AnalysisResult with interpretation, contract check, and risk assessment
        
    Raises:
        HTTPException: If analysis fails
    """
    try:
        result = await analyze_change_request(request.change_request)
        return result
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Analysis failed: {str(e)}"
        )
