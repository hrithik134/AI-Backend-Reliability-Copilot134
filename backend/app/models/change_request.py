from pydantic import BaseModel


class ChangeRequest(BaseModel):
    """API request model for backend change analysis."""

    change_description: str

