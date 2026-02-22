from app.log_generator import generate_logs
from app.log_analyzer import analyze_logs
from app.health_checker import system_health
def run_monitoring():
    generate_logs()
    metrics = analyze_logs("application.log")
    status = system_health(metrics)

    print("System Metrics:", metrics)
    print("System Health Status:", status)

    if status == "UNHEALTHY":
        raise Exception("System is unhealthy! Failing pipeline.")

if __name__ == "__main__":
    run_monitoring()