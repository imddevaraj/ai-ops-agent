from pydantic import BaseModel, Field


class Incident(BaseModel):
    """Model representing an incident to investigate."""
    
    id: str = Field(..., description="Unique incident ID")
    title: str = Field(..., description="Incident title")
    description: str = Field(..., description="Detailed incident description")
    logset: str = Field(..., description="Logset affected by the incident")
    suspected_services: list = Field(..., description="List of suspected services", default_factory=list)
    endpoint: str | None=None
    
    class Config:
        json_schema_extra = {
            "example": {
                "id": "INC-001",
                "title": "Auth service error spike",
                "description": "Spike in authentication failures and DB timeout errors",
                "affected_service": "service-auth"
            }
        }
