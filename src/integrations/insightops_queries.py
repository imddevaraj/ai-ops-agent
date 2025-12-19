def api_failure_query(
    service: str,
    endpoint: str = None,
    status_codes: list = None,
    minutes: int = 15
):
    query_parts = [f'service:"{service}"']

    if endpoint:
        query_parts.append(f'endpoint:"{endpoint}"')

    if status_codes:
        codes = " OR ".join(str(c) for c in status_codes)
        query_parts.append(f'status:({codes})')

    return {
        "query": " AND ".join(query_parts),
        "time_range": {
            "relative": f"last_{minutes}_minutes"
        },
        "limit": 100
    }
