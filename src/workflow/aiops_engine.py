from models.incident import Incident
from models.result import InvestigationResult


class AIOpsEngine:
    def __init__(self, planner, executor, tool_registry):
        self.planner = planner
        self.executor = executor
        self.tool_registry = tool_registry

    def investigate(self, incident: Incident) -> InvestigationResult:
        tool_view = self.tool_registry.get_tool_view()

        plan = self.planner.plan(
            incident=incident,
            tool_view=tool_view
        )

        execution_results = self.executor.execute(plan)

        return InvestigationResult(
            incident_id=incident.id,
            plan=[step.model_dump() for step in plan.steps],
            findings=execution_results
        )

