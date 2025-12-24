
import requests

class InsightOpsClient:
    def __init__(self, api_key: str, region: str = "us"):
        self.base_url = f"https://{region}.api.insight.rapid7.com/log_search"
        self.headers = {
            "X-Api-Key": api_key,
            "Content-Type": "application/json"
        }

    def search_logs(self, payload: dict):
        response = requests.post(
            f"{self.base_url}/query/logs",
            headers=self.headers,
            json=payload,
            timeout=10
        )
        response.raise_for_status()
        return response.json()
