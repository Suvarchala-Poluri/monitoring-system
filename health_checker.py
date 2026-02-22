def system_health(metrics):
    if metrics["errors"] > 50:
        return "UNHEALTHY"
    elif metrics["warnings"] > 10:
        return "DEGRADED"
    else:
        return "HEALTHY"