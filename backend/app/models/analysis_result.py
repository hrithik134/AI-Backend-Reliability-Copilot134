from typing import List, Literal

from pydantic import BaseModel


class Interpretation(BaseModel):
    """Interpretation of the proposed backend change."""

    extracted_intent: str
    proposed_changes: List[str]
    impacted_areas: List[str]


class ContractCheck(BaseModel):
    """Results of the contract compatibility check."""

    breaking_changes: List[str]
    compatibility_risks: List[str]
    safe_alternatives: List[str]


class RiskAssessment(BaseModel):
    """Risk assessment of the proposed changes."""

    risk_level: Literal["LOW", "MEDIUM", "HIGH"]
    reasons: List[str]
    recommended_actions: List[str]


class AnalysisResult(BaseModel):
    """Complete structured analysis result from the AI agent."""

    interpretation: Interpretation
    contract_check: ContractCheck
    risk_assessment: RiskAssessment

