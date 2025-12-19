from pydantic import BaseModel, Field
from typing import Any


class ExecutionResult(BaseModel):
    """Model representing the result of executing a single investigation step."""
    
    step_id: int = Field(..., description="ID of the executed step", ge=1)
    tool: str = Field(..., description="Tool that was executed")
    input: str = Field(..., description="Input that was provided to the tool")
    output: Any = Field(..., description="Output from the tool execution")

    class Config:
        json_schema_extra = {
            "example": {
                "step_id": 1,
                "tool": "insightops_log_search",
                "input": "service:auth-service level:ERROR",
                "output": {
                    "status": "success",
                    "count": 2,
                    "results": [
                        {"timestamp": "2025-12-19T22:00:00Z", "level": "ERROR", "message": "DB timeout"}
                    ]
                }
            }
        }


class InvestigationResult(BaseModel):
    """Model representing the complete investigation result."""
    
    incident_id: str = Field(..., description="ID of the incident that was investigated")
    plan: list[dict[str, Any]] = Field(..., description="Investigation plan that was executed")
    findings: list[ExecutionResult] = Field(..., description="Results from executing the plan")

    class Config:
        json_schema_extra = {
            "example": {
                "incident_id": "INC-001",
                "plan": [
                    {"id": 1, "action": "insightops_log_search", "input": "service:auth-service"}
                ],
                "findings": [
                    {
                        "step_id": 1,
                        "tool": "insightops_log_search",
                        "input": "service:auth-service",
                        "output": {"status": "success", "count": 5}
                    }
                ]
            }
        }
