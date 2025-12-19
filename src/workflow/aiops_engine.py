class AIOpsEngine:
    def __init__(self, planner, executor, tool_registry):
        self.planner = planner
        self.executor = executor
        self.tool_registry = tool_registry

    def investigate(self, incident: dict):
        tool_view = self.tool_registry.get_tool_view()

        plan = self.planner.plan(
            incident=incident,
            tool_view=tool_view
        )

        execution_results = self.executor.execute(plan)

        return {
            "incident_id": incident["id"],
            "plan": plan["steps"],
            "findings": execution_results
        }
