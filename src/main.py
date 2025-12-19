import yaml
from client.llm_client import LLMClient
from registry.tool_registry import ToolRegistry

from planner.investigation_planner import InvestigationPlanner
from executor.investigation_executor import InvestigationExecutor
from workflow.aiops_engine import AIOpsEngine

from tools.insightops_log_search import search_logs
from tools.insightops_log_aggregate import aggregate_logs
from tools.service_config_lookup import lookup_config

# Load incident
with open("datasets/sample_incidents.yaml") as f:
    incidents = yaml.safe_load(f)

incident = incidents[0]

# Init LLM
llm_client = LLMClient()

# Register tools (Rapid7-style)
tool_registry = ToolRegistry()
tool_registry.register(
    "insightops_log_search",
    "Search logs in Rapid7 InsightOps",
    search_logs
)
tool_registry.register(
    "insightops_log_aggregate",
    "Aggregate log patterns (errors, warnings)",
    aggregate_logs
)
tool_registry.register(
    "service_config_lookup",
    "Lookup service configuration",
    lookup_config
)

# Create agents
planner = InvestigationPlanner(llm_client)
executor = InvestigationExecutor(
    tool_registry.get_executor_tools()
)

# Engine
engine = AIOpsEngine(planner, executor, tool_registry)

# Run investigation
result = engine.investigate(incident)

print("\n=== INVESTIGATION RESULT ===\n")
print(result)
