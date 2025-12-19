def lookup_config(service_name: str) -> dict:
    """Lookup service configuration."""
    # This is a stub implementation
    # In a real scenario, this would fetch from a config management system
    configs = {
        "auth-service": {
            "port": 8080,
            "replicas": 3,
            "health_check": "/health",
            "version": "1.2.3"
        },
        "payment-service": {
            "port": 8081,
            "replicas": 5,
            "health_check": "/health",
            "version": "2.0.1"
        }
    }
    
    return {
        "status": "success",
        "service": service_name,
        "config": configs.get(service_name, {"error": "Service not found"})
    }
