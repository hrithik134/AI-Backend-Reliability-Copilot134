"""
Basic configuration utilities for the backend application.

This module is intentionally minimal for Phase 1.1:
- Loads environment variables via python-dotenv
- Exposes OPENROUTER_API_KEY (not used yet)
- Provides a frontend origin with a safe default for local development
"""

import os

from dotenv import load_dotenv

# Load environment variables from a .env file if present.
# This is safe to call at import time for this simple configuration.
load_dotenv()

# Read but do not validate or use yet – reserved for later phases.
OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")


def get_frontend_origins() -> list[str]:
    """
    Return the list of allowed frontend origins for CORS.

    FRONTEND_ORIGIN:
        - Read from the environment if set
        - Defaults to "http://localhost:3000" for local development

    The returned list always includes "http://localhost:3000" to ensure
    a working default for local setups.
    """
    configured_origin = os.getenv("FRONTEND_ORIGIN", "http://localhost:3000")

    # Ensure localhost is always allowed; use a set to avoid duplicates.
    origins = {configured_origin, "http://localhost:3000"}
    return list(origins)

