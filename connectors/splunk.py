import requests

def send(message):
    """
    Send log to Splunk HEC.
    """
    url = "http://127.0.0.1:8088/services/collector"
    token = "YOUR_SPLUNK_HEC_TOKEN"

    headers = {"Authorization": f"Splunk {token}"}
    payload = {"event": message}

    try:
        response = requests.post(url, json=payload, headers=headers, timeout=5)
        if response.status_code == 200:
            print("✅ Successfully sent to Splunk")
        else:
            print(f"⚠️ Splunk responded with status {response.status_code}: {response.text}")
    except Exception as e:
        print(f"❌ Failed to send log to Splunk: {e}")
