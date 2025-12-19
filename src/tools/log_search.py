LOGS = [
    "2025-09-21 service-auth ERROR db timeout while acquiring connection",
    "2025-09-21 service-auth WARN retrying database connection",
    "2025-09-21 service-api INFO request completed",
    "2025-09-21 service-auth ERROR failed to authenticate user"
]

def search_logs(query: str) -> list:
    return [log for log in LOGS if query.lower() in log.lower()]
