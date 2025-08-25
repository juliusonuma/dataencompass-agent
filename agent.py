import time
from sources import syslog
from connectors import splunk

# Switch between demo and real Splunk
DEMO_MODE = True   # 🔒 True = safe console-only, False = real Splunk

def main():
    print("🚀 DataEncompass Agent started")
    print("Source type: syslog at 127.0.0.1:514")
    print("Destination type: splunk at 127.0.0.1:8088")

    if DEMO_MODE:
        print("🔒 Demo mode: ON (safe, no real Splunk traffic)")
    else:
        print("🟢 Demo mode: OFF (logs will be sent to Splunk)")

    demo_runs = 0
    max_runs = 5 if DEMO_MODE else None  # limit only in demo

    while True:
        message = syslog.collect()
        print(f"📥 Collected log: {message}")

        if DEMO_MODE:
            print("🚫 DEMO MODE is ON — blocking real Splunk send")
            print("📤 [Simulated Splunk Send]")
            print("Host: 127.0.0.1  Port: 8088")
            print("Token: YOUR_... (hidden)")
            print(f"Event: {message}")
            demo_runs += 1
            if demo_runs >= max_runs:
                print("✅ Demo finished after 5 logs")
                break
        else:
            print("📤 Sending to Splunk...")
            splunk.send(message)

        time.sleep(1)

if __name__ == "__main__":
    main()
