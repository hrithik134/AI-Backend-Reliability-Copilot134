## 1. Overview

This setup guide explains how to run the AI Backend Reliability Copilot project locally and prepare it for deployment.  
The project is a full-stack application with:

- **Backend**: FastAPI + Pydantic + Pydantic AI (Python)
- **Frontend**: Next.js (React)

All tools and services used are **free-tier or open source**.

---

## 2. Prerequisites

Install and verify the following on your machine:

- **Python 3.12.7** (explicitly required)
- **Node.js 18+** (includes `npm`)
- **Git**
- **OpenRouter account** with a free API key (`https://openrouter.ai/`)

Do **not** use Docker or any paid tools for this setup.

---

## 3. Backend Setup (Python / FastAPI)

### 3.1 Navigate to Backend Directory

From the project root:

```bash
cd backend
```

Make sure all subsequent backend commands are run from this `backend` directory.

---

### 3.2 Create Virtual Environment (Manual)

Create and activate a Python 3.12.7 virtual environment.

**Windows (PowerShell or CMD):**

```bash
py -3.12 -m venv venv
venv\Scripts\activate
```

**macOS / Linux:**

```bash
python3.12 -m venv venv
source venv/bin/activate
```

You **must** have the virtual environment activated **before** installing dependencies or running the backend.

---

### 3.3 Install Backend Dependencies

With the virtual environment activated and in the `backend` directory:

```bash
pip install -r requirements.txt
```

Notes:

- Do **not** install additional packages manually unless explicitly required.
- Do **not** change dependency versions in `requirements.txt` unless instructed.

---

### 3.4 Environment Variables

Create a `.env` file in the `backend` directory:

```bash
# from backend/
copy NUL .env  # Windows (CMD)
# or
touch .env     # macOS / Linux
```

Edit `.env` and add:

```bash
OPENROUTER_API_KEY=your_key_here
FRONTEND_ORIGIN=http://localhost:3000
```

Explanation:

- `OPENROUTER_API_KEY`: Your OpenRouter API key, used by the AI agent in `backend/app/agent.py`. If this is missing, the backend will fail fast at startup with a clear error.
- `FRONTEND_ORIGIN`: The allowed frontend origin for CORS. For local development, this should be `http://localhost:3000`.

---

### 3.5 Run Backend Locally

From the `backend` directory, with the virtual environment activated:

```bash
uvicorn app.main:app --reload
```

Behavior:

- Backend runs at: `http://127.0.0.1:8000`
- Health check endpoint: `http://127.0.0.1:8000/health`

If everything is configured correctly, visiting `/health` in a browser or via `curl` should return a small JSON response, for example:

```json
{"status": "ok"}
```

You can also exercise the AI analysis endpoint directly:

- **Endpoint**: `POST http://127.0.0.1:8000/analyze-change`
- **Request body** (matches `ChangeRequest` in `backend/app/models/change_request.py`):

  ```json
  {
    "change_description": "Describe the proposed backend change here"
  }
  ```

- **Response**: A JSON object matching `AnalysisResult` (as defined in `backend/app/models/analysis_result.py`), with the following top-level sections:
  - `interpretation`
  - `contract_check`
  - `risk_assessment`

The response is produced by the unified Pydantic AI agent in `backend/app/agent.py` and requires a valid `OPENROUTER_API_KEY` to be set.

---

## 4. Frontend Setup (Next.js)

### 4.1 Navigate to Frontend Directory

From the project root:

```bash
cd frontend
```

---

### 4.2 Install Frontend Dependencies

From the `frontend` directory:

```bash
npm install
```

Do **not** use `yarn` or `pnpm`; only `npm` is supported in this guide.

---

### 4.3 Environment Variables

Create a `.env.local` file in the `frontend` directory:

```bash
# from frontend/
copy NUL .env.local  # Windows (CMD)
# or
touch .env.local     # macOS / Linux
```

Add:

```bash
NEXT_PUBLIC_API_URL=http://localhost:8000
```

Explanation:

- `NEXT_PUBLIC_API_URL`: The base URL the frontend uses to talk to the backend API.  
  For local development, this should point to the local backend (`http://localhost:8000`).

---

### 4.4 Run Frontend Locally

From the `frontend` directory:

```bash
npm run dev
```

Behavior:

- Frontend runs at: `http://localhost:3000`

Open `http://localhost:3000` in your browser to access the frontend.

---

## 5. Local End-to-End Verification

To verify the system locally:

1. **Backend**: Confirm `uvicorn app.main:app --reload` is running and `http://127.0.0.1:8000/health` returns JSON.
2. **Backend AI Endpoint**: Send a `POST` request to `http://127.0.0.1:8000/analyze-change` with a sample `change_description` and verify that a structured `AnalysisResult` JSON object is returned.
3. **Frontend**: Confirm `npm run dev` is running and `http://localhost:3000` loads without errors.
4. **API Connectivity**: Trigger any frontend action that calls the backend (once implemented) and ensure requests go to `http://localhost:8000`.
5. **CORS**: Open the browser dev console (Network/Console) and ensure no CORS-related errors appear when the frontend calls the backend.

---

## 6. Deployment Overview (High-Level)

This project uses **split deployment**: backend and frontend are deployed separately.

### Backend (Railway or Render)

- Deploy the `backend` directory to:
  - **Railway** (preferred), or
  - **Render**
- Configure environment variables in the hosting platform:
  - `OPENROUTER_API_KEY` = your OpenRouter API key
  - `FRONTEND_ORIGIN` = your deployed frontend URL (e.g., `https://your-app.vercel.app`)

### Frontend (Vercel)

- Deploy the `frontend` directory to **Vercel**.
- Configure environment variable:
  - `NEXT_PUBLIC_API_URL` = your deployed backend URL (e.g., `https://your-backend.onrailway.app`)

Remember:

- Backend and frontend are deployed separately.
- The frontend always talks to the backend via `NEXT_PUBLIC_API_URL`.

---

## 7. Common Issues & Notes

- **Virtual environment not activated**  
  - Symptoms: `ModuleNotFoundError`, wrong Python packages, or using system Python instead of 3.12.7.  
  - Fix: Ensure you see the `(venv)` prefix in your terminal before running backend commands.

- **Wrong Python version**  
  - Symptoms: Installation or runtime errors related to incompatible syntax or dependencies.  
  - Fix: Confirm `python --version` or `py -3.12 --version` shows **3.12.7** before creating the virtual environment.

- **Missing environment variables**  
  - Symptoms: Backend failing to start or AI-related features failing later.  
  - Fix: Ensure `.env` in `backend` has `OPENROUTER_API_KEY` and `FRONTEND_ORIGIN` set; ensure the deployment platform has these variables configured.

- **CORS errors (frontend → backend)**  
  - Symptoms: Browser console shows CORS errors when frontend calls backend.  
  - Fix: Confirm:
    - `FRONTEND_ORIGIN` in backend configuration matches the exact frontend URL (including protocol and domain).
    - `NEXT_PUBLIC_API_URL` in the frontend points to the correct backend URL.

