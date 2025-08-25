import random
import time

def collect():
    """
    Simulate collecting a syslog message.
    """
    log_levels = ["INFO", "WARN", "ERROR"]
    chosen_level = random.choice(log_levels)

    message = f"<34>1 2025-08-24T15:12:26Z host app 4740 - - This is a {chosen_level} test log"
    time.sleep(0.5)
    return message
