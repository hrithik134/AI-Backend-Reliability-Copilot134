"""
Pydantic models for analysis requests and results.
"""

from enum import Enum
from pydantic import BaseModel, Field
from typing import List, Optional


class RiskLevel(str, Enum):
    """Risk level enumeration."""
    LOW = "LOW"
    MEDIUM = "MEDIUM"
    HIGH = "HIGH"


class AnalysisRequest(BaseModel):
    """Request model for backend change analysis."""
    change_request: str = Field(
        ...,
        description="Natural language description of the proposed backend change"
    )


class Interpretation(BaseModel):
    """Interpretation of the proposed change."""
    extracted_intent: str = Field(
        ...,
        description="Extracted intent from the change request"
    )
    proposed_changes: List[str] = Field(
        ...,
        description="List of specific backend changes being proposed"
    )
    impacted_areas: List[str] = Field(
        ...,
        description="List of areas/components that will be impacted by these changes"
    )


class ContractCheck(BaseModel):
    """Contract compatibility check results."""
    breaking_changes: List[str] = Field(
        default_factory=list,
        description="List of breaking changes identified"
    )
    compatibility_risks: List[str] = Field(
        default_factory=list,
        description="List of compatibility risks identified"
    )
    safe_alternatives: List[str] = Field(
        default_factory=list,
        description="List of safe alternative approaches that maintain compatibility"
    )


class RiskAssessment(BaseModel):
    """Risk assessment of the proposed changes."""
    risk_level: RiskLevel = Field(
        ...,
        description="Overall risk level: LOW, MEDIUM, or HIGH"
    )
    reasons: List[str] = Field(
        ...,
        description="List of reasons explaining the risk level assessment"
    )
    recommended_actions: List[str] = Field(
        ...,
        description="List of recommended actions to mitigate risks or proceed safely"
    )


class AnalysisResult(BaseModel):
    """Complete analysis result from the AI agent."""
    interpretation: Interpretation = Field(
        ...,
        description="Interpretation of the proposed changes"
    )
    contract_check: ContractCheck = Field(
        ...,
        description="Contract compatibility check results"
    )
    risk_assessment: RiskAssessment = Field(
        ...,
        description="Risk assessment of the proposed changes"
    )
