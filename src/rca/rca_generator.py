import json
from models.llm_request import LLMRequest

class RCAGenerator:
    def __init__(self, llm_client):
        self.client = llm_client

    def generate(self, incident: dict, signals: list):
        system_prompt = """
You are a senior Site Reliability Engineer.

Given observed signals from logs and configurations:
- Identify the most likely root cause
- Base conclusions ONLY on provided signals
- Do NOT invent new evidence
- Express uncertainty via confidence score
- Respond ONLY in valid JSON matching this schema:

{
  "root_cause": "...",
  "evidence": ["..."],
  "confidence": 0.0-1.0,
  "recommended_action": "..."
}
"""

        user_prompt = f"""
Incident:
{incident}

Observed Signals:
{json.dumps(signals, indent=2)}
"""

        req = LLMRequest(
            system_prompt=system_prompt,
            user_prompt=user_prompt,
            temperature=0.2,
            max_tokens=400
        )

        response = self.client.execute(req)["output"]
        return json.loads(response)
