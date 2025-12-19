from pydantic import BaseModel, Field
from typing import Any


class LLMResponse(BaseModel):
    """Response model from LLM API calls."""
    
    output: str = Field(..., description="The generated output from the LLM")
    usage: dict[str, int] = Field(..., description="Token usage statistics")

    class Config:
        json_schema_extra = {
            "example": {
                "output": "Investigation plan generated successfully.",
                "usage": {
                    "prompt_tokens": 150,
                    "completion_tokens": 75,
                    "total_tokens": 225
                }
            }
        }
