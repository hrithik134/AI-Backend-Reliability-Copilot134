from dataclasses import dataclass
from typing import Any, Dict
import re
import json
import os

from dotenv import load_dotenv
from pydantic_ai import Agent, RunContext
from pydantic_ai.models.openrouter import OpenRouterModel

from .context import DEMO_CORP_CONTEXT
from .models.analysis_result import AnalysisResult


load_dotenv()


@dataclass
class ContextDeps:
    """Dependency container for the DemoCorp context."""

    demo_corp_context: Dict[str, Any]


openrouter_api_key = os.getenv("OPENROUTER_API_KEY")
if not openrouter_api_key:
    raise RuntimeError(
        "OPENROUTER_API_KEY must be set in backend/.env before starting the backend service."
    )

openrouter_model = OpenRouterModel("meta-llama/llama-3.1-8b-instruct")

# Agent configured to return structured output
agent = Agent[str, ContextDeps](  # Changed to str since LLM returns string
    model=openrouter_model
)


@agent.system_prompt
async def system_prompt(ctx: RunContext[ContextDeps]) -> str:
    demo_corp_context_json = json.dumps(ctx.deps.demo_corp_context, indent=2)

    return (
        "You are an AI Backend Reliability Copilot.\n\n"
        "Your job is to analyze proposed backend changes BEFORE deployment and provide "
        "structured guidance for backend developers.\n\n"
        "Follow these reasoning steps for every request:\n"
        "1. Interpret the requested backend change.\n"
        "2. Compare it against DemoCorp schemas and API contracts.\n"
        "3. Identify breaking changes and compatibility risks.\n"
        "4. Assess risk and recommend safe actions.\n\n"
        "DemoCorp context (the ONLY source of truth):\n"
        f"{demo_corp_context_json}\n\n"
        "Strict rules:\n"
        "- Use ONLY the DemoCorp context available.\n"
        "- Do NOT invent new schemas, fields, APIs, or entities.\n"
        "- Do NOT guess beyond the provided context; if something is unknown, say so explicitly.\n\n"
        "CRITICAL OUTPUT REQUIREMENTS:\n"
        "- Return ONLY a valid JSON object\n"
        "- Do NOT include any markdown formatting (no ```json or ``` code fences)\n"
        "- Do NOT include any explanatory text before or after the JSON\n"
        "- Do NOT include any commentary or notes\n"
        "- Your response must START with { and END with }\n"
        "- The JSON must exactly match this structure:\n\n"
        "{\n"
        '  "interpretation": {\n'
        '    "extracted_intent": "string describing the intent",\n'
        '    "proposed_changes": ["list of proposed changes"],\n'
        '    "impacted_areas": ["list of impacted areas"]\n'
        "  },\n"
        '  "contract_check": {\n'
        '    "breaking_changes": ["list of breaking changes"],\n'
        '    "compatibility_risks": ["list of compatibility risks"],\n'
        '    "safe_alternatives": ["list of safe alternatives"]\n'
        "  },\n"
        '  "risk_assessment": {\n'
        '    "risk_level": "LOW" or "MEDIUM" or "HIGH",\n'
        '    "reasons": ["list of reasons for the risk level"],\n'
        '    "recommended_actions": ["list of recommended actions"]\n'
        "  }\n"
        "}\n\n"
        "Remember: Return ONLY the JSON object, nothing else!"
    )


def extract_json_from_response(response: str) -> dict:
    """Extract JSON from LLM response, handling markdown and extra text."""
    
    # Try to find JSON in markdown code blocks first
    markdown_pattern = r'```(?:json)?\s*(\{.*?\})\s*```'
    match = re.search(markdown_pattern, response, re.DOTALL)
    
    if match:
        json_str = match.group(1)
    else:
        # Try to find JSON object directly
        json_pattern = r'\{.*\}'
        match = re.search(json_pattern, response, re.DOTALL)
        if match:
            json_str = match.group(0)
        else:
            raise ValueError("No JSON object found in response")
    
    # Parse the JSON
    try:
        return json.loads(json_str)
    except json.JSONDecodeError as e:
        raise ValueError(f"Invalid JSON in response: {e}")


async def analyze_change(change_request: str) -> AnalysisResult:
    """Analyze a backend change request and return a structured AnalysisResult."""

    deps = ContextDeps(demo_corp_context=DEMO_CORP_CONTEXT)
    result = await agent.run(change_request, deps=deps)
    
    # Extract the string output
    output_str = result.output
    
    # Parse JSON from the string (handles markdown and extra text)
    try:
        json_data = extract_json_from_response(output_str)
        # Convert to AnalysisResult model
        return AnalysisResult(**json_data)
    except Exception as e:
        print(f"Error parsing LLM response: {e}")
        print(f"Raw response: {output_str}")
        raise ValueError(f"Failed to parse agent response: {e}")