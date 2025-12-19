from pydantic import BaseModel, Field


class LLMRequest(BaseModel):
    """Request model for LLM API calls."""
    
    system_prompt: str = Field(..., description="System prompt for the LLM")
    user_prompt: str = Field(..., description="User prompt for the LLM")
    temperature: float = Field(default=0.2, ge=0.0, le=2.0, description="Temperature for sampling")
    max_tokens: int = Field(default=512, gt=0, description="Maximum tokens to generate")
    model: str = Field(default="gpt-4o-mini", description="Model to use")

    class Config:
        json_schema_extra = {
            "example": {
                "system_prompt": "You are an SRE investigation assistant.",
                "user_prompt": "Investigate auth service errors.",
                "temperature": 0.2,
                "max_tokens": 512,
                "model": "gpt-4o-mini"
            }
        }

