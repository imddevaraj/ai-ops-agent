CONFIGS = {
    "service-auth": {
        "db_pool_size": 10,
        "timeout_ms": 5000
    }
}

def lookup_config(service: str) -> dict:
    return CONFIGS.get(service, {})
