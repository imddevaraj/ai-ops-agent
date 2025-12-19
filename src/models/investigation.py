from pydantic import BaseModel, Field


class InvestigationStep(BaseModel):
    """Model representing a single investigation step."""
    
    id: int = Field(..., description="Step ID", ge=1)
    action: str = Field(..., description="Tool/action to execute")
    input: str = Field(..., description="Input for the tool")

    class Config:
        json_schema_extra = {
            "example": {
                "id": 1,
                "action": "insightops_log_search",
                "input": "service:auth-service level:ERROR"
            }
        }


class InvestigationPlan(BaseModel):
    """Model representing a complete investigation plan."""
    
    incident_id: str = Field(..., description="ID of the incident being investigated")
    steps: list[InvestigationStep] = Field(..., description="Ordered list of investigation steps")

    class Config:
        json_schema_extra = {
            "example": {
                "incident_id": "INC-001",
                "steps": [
                    {
                        "id": 1,
                        "action": "insightops_log_search",
                        "input": "service:auth-service level:ERROR"
                    },
                    {
                        "id": 2,
                        "action": "service_config_lookup",
                        "input": "auth-service"
                    }
                ]
            }
        }
