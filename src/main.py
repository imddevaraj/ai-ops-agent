import yaml, json
from client.llm_client import LLMClient
from registry.tool_registry import ToolRegistry
from planner.investigation_planner import InvestigationPlanner
from executor.investigation_executor import InvestigationExecutor
from workflow.aiops_engine import AIOpsEngine
from tools.insightops_log_search import search_logs
from tools.insightops_log_aggregate import aggregate_logs
from tools.service_config_lookup import lookup_config
from models.incident import Incident

# Load incident
with open("datasets/sample_incidents.yaml") as f:
    incident_dict = yaml.safe_load(f)[0]
    
# Convert to Pydantic model
incident = Incident(**incident_dict)

# Load RCA schema
with open("src/schemas/rca_schema.json") as f:
    rca_schema = json.load(f)

llm_client = LLMClient()

tool_registry = ToolRegistry()
tool_registry.register("insightops_log_search", "Search logs", search_logs)
tool_registry.register("insightops_log_aggregate", "Aggregate logs", aggregate_logs)
tool_registry.register("service_config_lookup", "Lookup config", lookup_config)

planner = InvestigationPlanner(llm_client)
executor = InvestigationExecutor(tool_registry.get_executor_tools())

engine = AIOpsEngine(
    planner=planner,
    executor=executor,
    tool_registry=tool_registry,
    llm_client=llm_client,
    rca_schema=rca_schema
)

result = engine.investigate(incident)

print("\n=== FINAL RCA ===\n")
print(json.dumps(result, indent=2))
