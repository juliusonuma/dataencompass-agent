from connectors.console import log_demo

def send(message, config):
    """
    Simulated Splunk sender (demo mode).
    """
    log_demo("[Simulated Splunk Send]")
    log_demo(f"Host: {config['host']}  Port: {config['port']}")
    log_demo(f"Token: {config['token'][:5]}... (hidden)")
    log_demo(f"Event: {message}")
