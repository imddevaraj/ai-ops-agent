METRICS = {
    "cpu_usage": "95%",
    "error_rate": "12%"
}

def query_metric(name: str) -> str:
    return METRICS.get(name, "unknown")
