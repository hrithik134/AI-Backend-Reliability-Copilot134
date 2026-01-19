"""
Pydantic AI agent for analyzing backend change requests.
"""

import os
from pydantic_ai import Agent #ignore this
from pydantic_ai.models.openrouter import OpenRouterModel #ignore this
from dotenv import load_dotenv #ignore this

from app.agent.models import AnalysisResult
from app.context.democorp import DEMOCORP_SCHEMAS

# Load environment variables
load_dotenv()

# Get model configuration from environment
MODEL_NAME = os.getenv("MODEL_NAME", "meta-llama/llama-3.1-8b-instruct")
FALLBACK_MODEL_NAME = os.getenv("FALLBACK_MODEL_NAME", "mistralai/mistral-7b-instruct")
OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")

if not OPENROUTER_API_KEY:
    raise ValueError("OPENROUTER_API_KEY environment variable is required")

# Create the primary model
primary_model = OpenRouterModel(
    MODEL_NAME,
    api_key=OPENROUTER_API_KEY,
)

# Create the fallback model
fallback_model = OpenRouterModel(
    FALLBACK_MODEL_NAME,
    api_key=OPENROUTER_API_KEY,
)

# System prompt with DemoCorp schemas as knowledge base
SYSTEM_PROMPT = f"""You are an expert backend reliability analyst for DemoCorp SaaS Platform.

Your role is to analyze proposed backend changes BEFORE deployment and provide structured risk assessment.

## Knowledge Base - DemoCorp Backend Schemas

{DEMOCORP_SCHEMAS}

## Your Task

When given a natural language change request, you must:

1. **Interpret** the request:
   - Extract the clear intent
   - Identify specific proposed backend changes
   - Determine which areas/components will be impacted

2. **Check Contract Compatibility**:
   - Identify any breaking changes to existing API contracts
   - Assess compatibility risks (changes that might break existing clients)
   - Suggest safe alternatives that maintain backward compatibility

3. **Assess Risk**:
   - Determine overall risk level (LOW, MEDIUM, HIGH)
   - Provide clear reasons for the risk level
   - Recommend specific actions to mitigate risks or proceed safely

## Guidelines

- Be thorough but concise
- Focus on practical, actionable insights
- Consider both immediate and downstream impacts
- Prioritize backward compatibility unless breaking changes are explicitly acceptable
- Reference specific endpoints, models, or fields when relevant
- If the change request is ambiguous, state assumptions clearly

## Output Format

You must return a structured AnalysisResult with:
- interpretation: extracted intent, proposed changes, impacted areas
- contract_check: breaking changes, compatibility risks, safe alternatives
- risk_assessment: risk level (LOW/MEDIUM/HIGH), reasons, recommended actions

Be precise and avoid creative or conversational output. Focus on technical accuracy."""

# Create the agent with the primary model
# Note: Pydantic AI will handle fallback automatically if primary fails
analysis_agent = Agent(
    model=primary_model,
    system_prompt=SYSTEM_PROMPT,
    result_type=AnalysisResult,
)


async def analyze_change_request(change_request: str) -> AnalysisResult:
    """
    Analyze a backend change request using the Pydantic AI agent.
    
    Args:
        change_request: Natural language description of the proposed change
        
    Returns:
        AnalysisResult containing interpretation, contract check, and risk assessment
        
    Raises:
        Exception: If the agent fails to generate a valid result
    """
    try:
        # Run the agent with the change request
        result = await analysis_agent.run(change_request)
        
        # Return the structured result
        return result.data
    except Exception as e:
        # If primary model fails, try fallback
        try:
            fallback_agent = Agent(
                model=fallback_model,
                system_prompt=SYSTEM_PROMPT,
                result_type=AnalysisResult,
            )
            result = await fallback_agent.run(change_request)
            return result.data
        except Exception as fallback_error:
            raise Exception(
                f"Both primary and fallback models failed. "
                f"Primary error: {str(e)}, Fallback error: {str(fallback_error)}"
            ) from fallback_error
