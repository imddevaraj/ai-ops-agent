from models.llm_request import LLMRequest
import json

class RCAEvaluator:
    def __init__(self, llm_client):
        self.client = llm_client

    def evaluate(self, incident: dict, signals: list, rca: dict):
        system_prompt = """
You are an independent reviewer evaluating an RCA.

Rules:
- Judge correctness ONLY based on provided signals
- Penalize hallucinated causes
- Score clarity, evidence alignment, and actionability
- Respond ONLY in valid JSON:

{
  "score": 0-100,
  "strengths": ["..."],
  "risks": ["..."]
}
"""

        user_prompt = f"""
Incident:
{json.dumps(incident, indent=2)}

Signals:
{json.dumps(signals, indent=2)}

RCA:
{json.dumps(rca, indent=2)}
"""

        req = LLMRequest(
            system_prompt=system_prompt,
            user_prompt=user_prompt,
            temperature=0.1,
            max_tokens=300
        )

        response = self.client.execute(req)["output"]
        return json.loads(response)
