def search_logs(query: str) -> dict:
    """Search logs in Rapid7 InsightOps."""
    # This is a stub implementation
    # In a real scenario, this would make API calls to Rapid7
    return {
        "status": "success",
        "query": query,
        "results": [
            {"timestamp": "2025-12-19T22:00:00Z", "level": "ERROR", "message": "Sample error log"},
            {"timestamp": "2025-12-19T22:05:00Z", "level": "WARN", "message": "Sample warning log"}
        ],
        "count": 2
    }
def insightops_log_search(input_payload: dict):
    """
    input_payload = {
      "logset": "Origo Credential Management Prod",
      "service": "pass-issuance-command-service",
      "query": "status:500 OR ERROR OR timeout"
    }
    """

    client = InsightOpsClient(
        api_key=os.getenv("RAPID7_API_KEY"),
        region=os.getenv("RAPID7_REGION", "us")
    )

    query = f'service:"{input_payload["service"]}" AND {input_payload["query"]}'

    payload = {
        "logset": input_payload["logset"],
        "query": query,
        "time_range": { "relative": "last_15_minutes" },
        "limit": 200
    }

    result = client.search_logs(payload)

    return [
        event["message"]
        for event in result.get("events", [])
    ]