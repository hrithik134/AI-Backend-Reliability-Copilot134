/**
 * API client for backend communication.
 */

export interface AnalysisRequest {
  change_request: string;
}

export interface Interpretation {
  extracted_intent: string;
  proposed_changes: string[];
  impacted_areas: string[];
}

export interface ContractCheck {
  breaking_changes: string[];
  compatibility_risks: string[];
  safe_alternatives: string[];
}

export type RiskLevel = "LOW" | "MEDIUM" | "HIGH";

export interface RiskAssessment {
  risk_level: RiskLevel;
  reasons: string[];
  recommended_actions: string[];
}

export interface AnalysisResult {
  interpretation: Interpretation;
  contract_check: ContractCheck;
  risk_assessment: RiskAssessment;
}

const BACKEND_URL = process.env.NEXT_PUBLIC_BACKEND_URL || "http://localhost:8000";

export async function analyzeChangeRequest(
  changeRequest: string
): Promise<AnalysisResult> {
  const response = await fetch(`${BACKEND_URL}/api/analyze`, {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
    },
    body: JSON.stringify({ change_request: changeRequest }),
  });

  if (!response.ok) {
    const errorData = await response.json().catch(() => ({ detail: response.statusText }));
    throw new Error(errorData.detail || `HTTP error! status: ${response.status}`);
  }

  return response.json();
}
