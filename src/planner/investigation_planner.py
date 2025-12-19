
import json
from models.llm_request import LLMRequest

class InvestigationPlanner:
    def __init__(self, llm_client):
        self.client = llm_client

    def plan(self, incident: dict, tool_view: dict):
        tools_text = "\n".join(
            f"- {name}: {desc}"
            for name, desc in tool_view.items()
        )

        system_prompt = f"""
You are an SRE investigation planner.

Available tools:
{tools_text}

Rules:
- ONLY use the tools listed above
- Do NOT invent tools
- Think like a Site Reliability Engineer
- Decompose the incident into ordered investigation steps
- Respond ONLY in valid JSON with this format:

{{
  "incident_id": "<id>",
  "steps": [
    {{
      "id": 1,
      "action": "<tool_name>",
      "input": "<tool_input>"
    }}
  ]
}}
"""

        user_prompt = f"""
Incident:
Title: {incident['title']}
Description: {incident['description']}
Affected Service: {incident['affected_service']}
"""

        req = LLMRequest(
            system_prompt=system_prompt,
            user_prompt=user_prompt,
            temperature=0.2,
            max_tokens=400
        )

        response = self.client.execute(req)["output"]
        return json.loads(response)
