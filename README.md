DataEncompass Agent
# DataEncompass Agent

![Python](https://img.shields.io/badge/python-3.10+-blue.svg)
![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)
![Build](https://img.shields.io/badge/build-passing-brightgreen.svg)

A lightweight log collection and forwarding agent with **demo mode** for safe testing.

## Features
- Collects logs from syslog source
- Forwards logs to Splunk HTTP Event Collector (HEC)
- 🔒 **Demo mode** for console-only simulation (no Splunk traffic)
- Switch between demo and real mode with one flag


A lightweight log collection and forwarding agent with demo mode for safe testing.

Features

Collects logs from syslog source

Forwards logs to Splunk HTTP Event Collector (HEC)

🔒 Demo mode for console-only simulation (no Splunk traffic)

Switch between demo and real mode with one flag

Usage
1. Clone the repo
git clone https://github.com/YOUR-USERNAME/dataencompass-agent.git
cd dataencompass-agent

2. Run the agent
python agent.py

3. Demo Mode vs Real Mode

Demo mode (default): Logs are collected and displayed in the console, but not sent to Splunk.

Real mode: Set DEMO_MODE = False in agent.py to send logs to your Splunk HEC endpoint.

Example Output
🚀 DataEncompass Agent started
Source type: syslog at 127.0.0.1:514
Destination type: splunk at 127.0.0.1:8088
🔒 Demo mode: ON (safe, no real Splunk traffic)
📥 Collected log: <34>1 2025-08-24T15:12:26Z host app 4740 - - This is a ERROR test log
🚫 DEMO MODE is ON — blocking real Splunk send
📤 [Simulated Splunk Send]
Host: 127.0.0.1  Port: 8088
Token: YOUR_... (hidden)
Event: <34>1 2025-08-24T15:12:26Z host app 4740 - - This is a ERROR test log

Project Structure
dataencompass-agent/
│
├── agent.py             # Main entry point
├── sources/             # Log source connectors (e.g., syslog)
│   └── syslog.py
├── connectors/          # Output connectors
│   ├── splunk.py
│   └── console.py
└── README.md            # Project documentation

License

MIT License.
This repository is for demonstration and development purposes.


