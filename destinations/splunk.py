def send_to_splunk(message, config):
    # Instead of sending to Splunk HEC, just print
    print("📤 [Simulated Splunk Send]")
    print(f"Host: {config['host']}  Port: {config['port']}")
    print(f"Token: {config['token'][:5]}... (hidden)")  # hide full token
    print(f"Event: {message}")
