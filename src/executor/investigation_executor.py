class InvestigationExecutor:
    def __init__(self, tools: dict):
        self.tools = tools

    def execute(self, plan: dict):
        results = []

        for step in plan["steps"]:
            action = step["action"]

            if action not in self.tools:
                raise Exception(f"Invalid tool requested: {action}")

            tool_fn = self.tools[action]["fn"]
            output = tool_fn(step["input"])

            results.append({
                "step_id": step["id"],
                "tool": action,
                "input": step["input"],
                "output": output
            })

        return results
