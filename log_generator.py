import random
import logging

logging.basicConfig(
    filename="application.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

def generate_logs():
    levels = ["INFO", "WARNING", "ERROR"]
    messages = [
        "User login successful",
        "Database connection slow",
        "Service timeout occurred",
        "Memory usage high",
        "Disk space low"
    ]

    for _ in range(50):
        level = random.choice(levels)
        message = random.choice(messages)

        if level == "INFO":
            logging.info(message)
        elif level == "WARNING":
            logging.warning(message)
        else:
            logging.error(message)