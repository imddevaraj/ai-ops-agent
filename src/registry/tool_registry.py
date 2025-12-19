class ToolRegistry:
    def __init__(self):
        self.tools = {}

    def register(self, name: str, description: str, fn):
        """Register a tool with its name, description, and function."""
        self.tools[name] = {
            "description": description,
            "fn": fn
        }

    def get_tool_view(self) -> dict:
        """Get a view of available tools (name -> description)."""
        return {
            name: tool["description"]
            for name, tool in self.tools.items()
        }

    def get_executor_tools(self) -> dict:
        """Get tools in executor format (name -> {description, fn})."""
        return self.tools
