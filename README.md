# Network Configuration Audit Tool

A lightweight application that simulates auditing and compliance validation of enterprise network device configurations (Alcatel-Lucent Enterprise — OmniSwitch, OmniAccess, etc.).

## Components

| File | Purpose |
|---|---|
| `app.py` | Flask backend — serves the dashboard and REST API endpoints |
| `data.py` | In-memory mock dataset: devices, configurations, and audit rules |
| `static/index.html` | Frontend dashboard (HTML) |
| `static/style.css` | Dashboard styling (CSS) |
| `static/app.js` | Dashboard interactivity (vanilla JavaScript) |
| `requirements.txt` | Python dependencies |

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| `GET` | `/` | Serves the frontend dashboard |
| `GET` | `/devices` | Returns list of all network devices |
| `GET` | `/config/<id>` | Returns mock configuration for a device |
| `GET` | `/audit/<id>` | Runs compliance audit and returns findings |

## Audit Rules

| Rule | Severity | Description |
|---|---|---|
| Password Encryption | High | Detects plaintext passwords |
| Telnet Access | High | Flags enabled Telnet (insecure) |
| VLAN Segmentation | Medium | Checks for proper VLAN isolation |
| SNMP Community String | High | Detects weak/default SNMP strings |
| Unused Open Ports | Low | Flags excessive enabled ports |
| SSH Access | Medium | Checks that SSH is enabled |
| Open Wireless Network | High | Detects unencrypted wireless SSIDs |

## How to Run

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Start the server
python app.py

# 3. Open the dashboard
# Visit http://localhost:5000 in your browser
```

## Mock Devices

The tool includes 6 simulated Alcatel-Lucent Enterprise devices:
- **OmniSwitch 6860** — Core switch (Data Center)
- **OmniSwitch 6560** — Access switch (Building B)
- **OmniSwitch 9900** — Router (Data Center)
- **OmniAccess Stellar AP1321** — Access point (Building A)
- **OmniSwitch 6360** — Distribution switch (Building C)
- **OmniAccess Stellar AP1431** — Access point (Warehouse)
