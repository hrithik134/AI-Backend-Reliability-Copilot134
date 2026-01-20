# AI Backend Reliability Copilot - Phases

## 1. Project Overview

**Project Name:** AI Backend Reliability Copilot

The AI Backend Reliability Copilot is a full-stack generative AI agent application designed to help backend developers analyze proposed backend changes before deployment. The system detects breaking changes, assesses risk, and generates safe, structured guidance. This is a PRE-DEPLOYMENT decision-support tool used manually by developers. It is NOT runtime middleware, a request proxy, or an automatic code modification system.

## 2. Real-World Problem Being Solved

Backend API changes often introduce breaking changes that disrupt existing clients. Frontend applications and other services fall out of sync when schema or endpoint contracts change. Existing users experience failures after deployment when breaking changes go undetected. Development teams lack a safe, automated way to analyze the impact of proposed changes before committing to deployment. This tool addresses the gap by providing structured risk assessment and compatibility analysis at design time.

## 3. Core Constraints (Locked)

- Full-stack application architecture
- Must use Pydantic AI for the AI agent system (mandatory, non-optional)
- Must use Pydantic for all data validation
- All tools and services must be free-tier or open-source
- Python version locked to 3.12.7
- Schema application is manual (copy-paste by developer, intentional design)
- 24-hour build constraint

## 4. Technology Stack (Locked)

### Backend
- Python 3.12.7
- FastAPI
- Pydantic
- Pydantic AI
- httpx
- python-dotenv
- SQLite or JSON for lightweight persistence
- Python virtual environment (managed manually by developer)

### Frontend
- Next.js
- Tailwind CSS
- shadcn/ui

### LLM
- Primary: OpenRouter → meta-llama/llama-3.1-8b-instruct
- Fallback: mistralai/mistral-7b-instruct

### Deployment
- Frontend: Vercel (free tier)
- Backend: Railway (preferred) or Render
- Split deployment architecture (backend not hosted on Vercel)

## 5. AI Agent Design (Simplified & Final)

The system uses EXACTLY ONE Pydantic AI Agent. The agent performs three logical steps internally within a single LLM call:

1. **Requirement interpretation** - Extract intent, proposed changes, and impacted areas
2. **API / contract analysis** - Identify breaking changes, compatibility risks, and safe alternatives
3. **Risk assessment** - Determine risk level (LOW/MEDIUM/HIGH), provide reasons, and recommend actions

These are logical reasoning steps, not separate agents or multiple LLM calls.

**Output Model:** `AnalysisResult`

The output model contains three sections:
- `interpretation` - Extracted intent, proposed changes, impacted areas
- `contract_check` - Breaking changes, compatibility risks, safe alternatives
- `risk_assessment` - Risk level, reasons, recommended actions

The agent's `system_prompt` includes DemoCorp backend schemas as its knowledge base. All output is strictly structured and validated through Pydantic models.

## 6. Context Model (DemoCorp SaaS Platform)

DemoCorp represents a simulated SaaS company used for demonstration and evaluation purposes. The context model includes:

**Included:**
- Hardcoded backend schemas (e.g., User, Auth, Orders, Products)
- Sample API request/response contracts with field types and validation rules
- Optional seeded past change history for context

**Explicitly NOT Included:**
- Repository scanning
- File uploads
- Runtime inspection
- Automatic schema discovery

The context is statically defined and manually maintained, not dynamically discovered.

## 7. Phased Execution Plan

### Phase 0: Context Lock
- Lock project context and requirements
- Define environment constraints
- Establish technology stack decisions
- Document core constraints and non-goals

### Phase 1: Backend Foundation
- Create backend skeleton (FastAPI application)
  - `backend/app/main.py`: FastAPI application with CORS configuration and `/health` endpoint.
  - `backend/app/config.py`: Helper for resolving allowed frontend origins used by CORS.
- Define DemoCorp context (hardcoded schemas and contracts)
  - `backend/app/context.py`: Static DemoCorp context entrypoint used by the backend.
  - `backend/app/context/democorp.py`: Hardcoded DemoCorp schemas, API contracts, and optional past change history.
- Implement unified Pydantic AI agent with DemoCorp knowledge base
  - `backend/app/models/analysis_result.py`: Pydantic `AnalysisResult` model and nested sections (`interpretation`, `contract_check`, `risk_assessment`).
  - `backend/app/agent.py`: Single Pydantic AI agent (`ContextDeps`, OpenRouter model configuration, system prompt, and `analyze_change` function).
- Create analysis endpoint
  - `backend/app/models/change_request.py`: Pydantic `ChangeRequest` model for incoming analysis requests.
  - `backend/app/main.py`: `POST /analyze-change` FastAPI endpoint wired to call `analyze_change` and return an `AnalysisResult`.
- Deploy backend to Railway or Render
- Verify structured output and agent functionality

### Phase 2: Frontend Interface
- Implement frontend login (fake authentication for demo)
- Create dashboard with change request input (prompt bar)
- Build results UI displaying risk badge and schema output
- Connect frontend to backend API
- Deploy frontend to Vercel
- Verify end-to-end workflow

### Phase 3: Polish & Demo
- Add lightweight persistence (SQLite or JSON) for change history
- Final deployment verification and testing
- Prepare for 1-minute Loom demo
- Document deployment and usage instructions

## 8. Explicit Non-Goals

- No CI/CD integration
- No GitHub repository integration or scanning
- No automatic schema application or code generation
- No runtime middleware or request interception
- No advanced authentication (OAuth, SSO)
- No multi-tenant onboarding or user management
- No automatic code modification
- No file upload or repository connection features

## 9. Demo & Evaluation Notes

This project operates in a simulated company workspace (DemoCorp) rather than connecting to real repositories or production systems. The design prioritizes clarity, reliability, and structured AI output over feature completeness. The system is optimized for a 1-minute Loom demo that clearly demonstrates:

- Real backend problem being solved
- Correct Pydantic AI usage
- Structured, validated output
- Practical risk assessment

Pydantic AI usage and structured output validation are key evaluation signals. The system should feel like an internal developer tool, not a chatbot or marketing demo.
