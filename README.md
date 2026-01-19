# AI Backend Reliability Copilot

A full-stack generative AI agent application that helps backend developers analyze proposed backend changes BEFORE deployment. The system detects breaking changes, assesses risk, and generates safe, structured guidance.

## Project Overview

This is a **pre-deployment decision-support tool** that:
- Accepts natural-language change requests
- Returns structured, validated analysis
- Generates schemas for MANUAL copy-paste usage
- Helps developers make informed decisions about backend changes

**Important:** This is NOT a runtime middleware, CI/CD integration, or automatic code modification tool. It's a design-time analysis tool for manual use by developers.

## Tech Stack

### Backend
- **Python 3.12.7** (locked version)
- **FastAPI** - Web framework
- **Pydantic** - Data validation
- **Pydantic AI** - AI agent framework (mandatory)
- **OpenRouter** - LLM provider (meta-llama/llama-3.1-8b-instruct primary, mistralai/mistral-7b-instruct fallback)

### Frontend
- **Next.js 14+** - React framework
- **TypeScript** - Type safety
- **Tailwind CSS** - Styling
- **shadcn/ui** - UI components

### Deployment
- **Backend**: Railway (or Render)
- **Frontend**: Vercel (free tier)

## Project Structure

```
/
├── backend/
│   ├── app/
│   │   ├── __init__.py
│   │   ├── main.py              # FastAPI application
│   │   ├── agent/
│   │   │   ├── __init__.py
│   │   │   ├── agent.py         # Pydantic AI agent
│   │   │   └── models.py        # Pydantic models
│   │   ├── context/
│   │   │   ├── __init__.py
│   │   │   └── democorp.py      # DemoCorp backend schemas
│   │   └── api/
│   │       ├── __init__.py
│   │       └── routes.py        # API endpoints
│   ├── .env.example
│   └── requirements.txt
├── frontend/
│   ├── app/                     # Next.js app directory
│   │   ├── layout.tsx
│   │   ├── page.tsx             # Main analysis interface
│   │   └── globals.css
│   ├── components/
│   │   └── ui/                  # shadcn/ui components
│   ├── lib/
│   │   ├── api.ts               # API client
│   │   └── utils.ts
│   ├── .env.example
│   ├── package.json
│   ├── tailwind.config.ts
│   └── tsconfig.json
├── .gitignore
└── README.md
```

## Setup Instructions

### Prerequisites

- **Python 3.12.7** (must match exactly)
- **Node.js 18+**
- **OpenRouter API Key** ([Get one here](https://openrouter.ai/))

### Backend Setup

1. **Navigate to backend directory:**
   ```bash
   cd backend
   ```

2. **Create and activate virtual environment** (do this manually):
   ```bash
   python -m venv venv
   # On Windows:
   venv\Scripts\activate
   # On macOS/Linux:
   source venv/bin/activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure environment variables:**
   ```bash
   cp .env.example .env
   ```
   Edit `.env` and set:
   - `OPENROUTER_API_KEY` - Your OpenRouter API key
   - `ALLOWED_ORIGINS` - Comma-separated list of allowed frontend origins
   - `MODEL_NAME` - Primary LLM model (default: meta-llama/llama-3.1-8b-instruct)
   - `FALLBACK_MODEL_NAME` - Fallback model (default: mistralai/mistral-7b-instruct)

5. **Run the backend:**
   ```bash
   uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
   ```

   The API will be available at `http://localhost:8000`
   - API docs: `http://localhost:8000/docs`
   - Health check: `http://localhost:8000/health`

### Frontend Setup

1. **Navigate to frontend directory:**
   ```bash
   cd frontend
   ```

2. **Install dependencies:**
   ```bash
   npm install
   ```

3. **Configure environment variables:**
   ```bash
   cp .env.example .env.local
   ```
   Edit `.env.local` and set:
   - `NEXT_PUBLIC_BACKEND_URL` - Backend API URL (e.g., `http://localhost:8000` for local dev)

4. **Run the frontend:**
   ```bash
   npm run dev
   ```

   The app will be available at `http://localhost:3000`

## Environment Variables

### Backend (.env)

| Variable | Description | Default |
|----------|-------------|---------|
| `OPENROUTER_API_KEY` | OpenRouter API key (required) | - |
| `ALLOWED_ORIGINS` | Comma-separated list of allowed origins | `http://localhost:3000,https://*.vercel.app` |
| `MODEL_NAME` | Primary LLM model | `meta-llama/llama-3.1-8b-instruct` |
| `FALLBACK_MODEL_NAME` | Fallback LLM model | `mistralai/mistral-7b-instruct` |

### Frontend (.env.local)

| Variable | Description | Default |
|----------|-------------|---------|
| `NEXT_PUBLIC_BACKEND_URL` | Backend API URL | `http://localhost:8000` |

## API Endpoints

### POST /api/analyze

Analyze a proposed backend change request.

**Request:**
```json
{
  "change_request": "Change the user authentication endpoint to require username instead of email"
}
```

**Response:**
```json
{
  "interpretation": {
    "extracted_intent": "...",
    "proposed_changes": ["..."],
    "impacted_areas": ["..."]
  },
  "contract_check": {
    "breaking_changes": ["..."],
    "compatibility_risks": ["..."],
    "safe_alternatives": ["..."]
  },
  "risk_assessment": {
    "risk_level": "HIGH",
    "reasons": ["..."],
    "recommended_actions": ["..."]
  }
}
```

### GET /health

Health check endpoint.

**Response:**
```json
{
  "status": "healthy"
}
```

## DemoCorp Knowledge Base

The system uses a hardcoded knowledge base of DemoCorp backend schemas including:

- **Authentication Endpoints**: `/api/auth/login`, `/api/auth/register`
- **User Management**: `/api/users/:id` (GET, PUT)
- **Order Management**: `/api/orders` (GET, POST), `/api/orders/:id` (GET)
- **Product Catalog**: `/api/products` (GET), `/api/products/:id` (GET)

See `backend/app/context/democorp.py` for complete schema definitions.

## Deployment

### Backend (Railway)

1. **Create a Railway account** and project
2. **Connect your repository** or deploy from local
3. **Set environment variables** in Railway dashboard:
   - `OPENROUTER_API_KEY`
   - `ALLOWED_ORIGINS` (include your Vercel frontend URL)
   - `MODEL_NAME` (optional)
   - `FALLBACK_MODEL_NAME` (optional)
4. **Configure start command:**
   ```bash
   uvicorn app.main:app --host 0.0.0.0 --port $PORT
   ```
5. **Deploy**

### Frontend (Vercel)

1. **Create a Vercel account** and import your repository
2. **Set environment variables:**
   - `NEXT_PUBLIC_BACKEND_URL` (your Railway backend URL)
3. **Configure build settings:**
   - Framework Preset: Next.js
   - Root Directory: `frontend`
4. **Deploy**

### Post-Deployment

1. Update `ALLOWED_ORIGINS` in backend to include your Vercel domain
2. Update `NEXT_PUBLIC_BACKEND_URL` in frontend to point to Railway backend
3. Test the deployment

## Development Workflow

1. Make changes to backend or frontend code
2. Test locally with both services running
3. Commit and push changes
4. Frontend auto-deploys on Vercel
5. Backend requires manual redeploy on Railway (or configure auto-deploy)

## Dependencies

### Backend (requirements.txt)

- `fastapi` - Web framework
- `uvicorn` - ASGI server
- `pydantic` - Data validation
- `pydantic-ai` - AI agent framework
- `httpx` - HTTP client
- `python-dotenv` - Environment variable management
- `griffe` - Documentation parser

### Frontend (package.json)

- `next` - React framework
- `react` & `react-dom` - React libraries
- `tailwindcss` - CSS framework
- `@radix-ui/react-slot` - UI primitives
- `class-variance-authority` - Component variants
- `clsx` & `tailwind-merge` - Class utilities
- `lucide-react` - Icons

## Important Notes

- **Python 3.12.7** is locked - do not use other versions
- **Virtual environment** must be created manually by the developer
- **Pydantic AI** is mandatory - do not replace with raw LLM calls
- **No automatic code modification** - results are for manual copy-paste
- **No runtime middleware** - this is a design-time analysis tool
- All tools and services must be **free-tier or open-source**

## License

This project is designed as an internal developer tool.

## Support

For issues or questions, refer to the project documentation or contact the development team.
