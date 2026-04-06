"""
In-memory mock dataset for network devices, configurations, and audit rules.
Simulates Alcatel-Lucent Enterprise devices (OmniSwitch, OmniAccess, etc.)
"""

DEVICES = [
    {
        "id": 1,
        "hostname": "ALE-OS6860-CORE-01",
        "type": "Switch",
        "vendor": "Alcatel-Lucent Enterprise",
        "model": "OmniSwitch 6860",
        "location": "Data Center - Rack A3",
        "ip": "10.1.1.1",
        "status": "Active",
    },
    {
        "id": 2,
        "hostname": "ALE-OS6560-ACCESS-01",
        "type": "Switch",
        "vendor": "Alcatel-Lucent Enterprise",
        "model": "OmniSwitch 6560",
        "location": "Building B - Floor 2",
        "ip": "10.1.2.1",
        "status": "Active",
    },
    {
        "id": 3,
        "hostname": "ALE-OS9900-ROUTER-01",
        "type": "Router",
        "vendor": "Alcatel-Lucent Enterprise",
        "model": "OmniSwitch 9900",
        "location": "Data Center - Rack B1",
        "ip": "10.1.3.1",
        "status": "Active",
    },
    {
        "id": 4,
        "hostname": "ALE-OAW-AP1321-01",
        "type": "Access Point",
        "vendor": "Alcatel-Lucent Enterprise",
        "model": "OmniAccess Stellar AP1321",
        "location": "Building A - Floor 3",
        "ip": "10.1.4.1",
        "status": "Active",
    },
    {
        "id": 5,
        "hostname": "ALE-OS6360-DIST-01",
        "type": "Switch",
        "vendor": "Alcatel-Lucent Enterprise",
        "model": "OmniSwitch 6360",
        "location": "Building C - Floor 1",
        "ip": "10.1.5.1",
        "status": "Inactive",
    },
    {
        "id": 6,
        "hostname": "ALE-OAW-AP1431-02",
        "type": "Access Point",
        "vendor": "Alcatel-Lucent Enterprise",
        "model": "OmniAccess Stellar AP1431",
        "location": "Warehouse - Zone D",
        "ip": "10.1.6.1",
        "status": "Active",
    },
]

CONFIGS = {
    1: """! ALE-OS6860-CORE-01 Configuration
! Alcatel-Lucent OmniSwitch 6860
!
system name ALE-OS6860-CORE-01
system contact admin@enterprise.local
!
vlan 10 name MANAGEMENT
vlan 20 name SERVERS
vlan 30 name USERS
vlan 99 name NATIVE
!
ip interface management address 10.1.1.1/24 vlan 10
!
snmp community map public user snmpv1_user enable
snmp security no security
!
aaa authentication console local
user admin password encrypted sha256 $6$rounds=10000$abcdef$hashedpassword
!
ssh server enable
ssh server port 22
!
ntp server 10.1.1.100
!
spanning-tree mode flat
!
port 1/1/1 admin-state enable
port 1/1/2 admin-state enable
port 1/1/3 admin-state disable
port 1/1/4 admin-state disable
!
ip routing enable
""",
    2: """! ALE-OS6560-ACCESS-01 Configuration
! Alcatel-Lucent OmniSwitch 6560
!
system name ALE-OS6560-ACCESS-01
system contact admin@enterprise.local
!
vlan 10 name MANAGEMENT
!
ip interface management address 10.1.2.1/24 vlan 10
!
snmp community map public user snmpv1_user enable
!
aaa authentication console local
user admin password plaintext admin123
!
telnet server enable
ssh server enable
ssh server port 22
!
port 1/1/1 admin-state enable
port 1/1/2 admin-state enable
port 1/1/3 admin-state enable
port 1/1/4 admin-state enable
port 1/1/5 admin-state enable
port 1/1/6 admin-state disable
port 1/1/7 admin-state disable
port 1/1/8 admin-state disable
!
no ip routing
""",
    3: """! ALE-OS9900-ROUTER-01 Configuration
! Alcatel-Lucent OmniSwitch 9900
!
system name ALE-OS9900-ROUTER-01
system contact noc@enterprise.local
!
vlan 10 name MANAGEMENT
vlan 100 name WAN-LINK
vlan 200 name DMZ
vlan 300 name INTERNAL
!
ip interface management address 10.1.3.1/24 vlan 10
ip interface wan address 203.0.113.1/30 vlan 100
ip interface dmz address 172.16.0.1/24 vlan 200
ip interface internal address 192.168.0.1/16 vlan 300
!
snmp community map enterprise_rw user snmpv2_user enable
snmp security no security
!
aaa authentication console local
user admin password encrypted sha256 $6$rounds=10000$ghijkl$hashedpassword
user operator password encrypted sha256 $6$rounds=10000$mnopqr$hashedpassword
!
telnet server enable
ssh server enable
ssh server port 22
!
ip routing enable
ip route 0.0.0.0/0 203.0.113.2
!
policy condition always_true
policy action permit
policy rule allow_all condition always_true action permit
!
ntp server 10.1.1.100
!
port 1/1/1 admin-state enable
port 1/1/2 admin-state enable
port 1/1/3 admin-state enable
port 1/1/4 admin-state enable
""",
    4: """! ALE-OAW-AP1321-01 Configuration
! Alcatel-Lucent OmniAccess Stellar AP1321
!
system name ALE-OAW-AP1321-01
!
wlan ssid CORP-WIFI security wpa2-enterprise
wlan ssid GUEST-WIFI security wpa2-personal passphrase Guest1234
!
ip address 10.1.4.1/24
ip default-gateway 10.1.4.254
!
snmp community map public user snmpv1_user enable
!
user admin password plaintext wireless_admin
!
telnet server enable
ssh server disable
!
radio 1 channel auto power auto
radio 2 channel auto power auto
!
logging server 10.1.1.200
!
port eth0 admin-state enable
""",
    5: """! ALE-OS6360-DIST-01 Configuration
! Alcatel-Lucent OmniSwitch 6360
!
system name ALE-OS6360-DIST-01
system contact admin@enterprise.local
!
vlan 1 name DEFAULT
!
ip interface management address 10.1.5.1/24 vlan 1
!
snmp community map private user snmpv1_user enable
!
aaa authentication console local
user admin password plaintext changeme
!
telnet server enable
ssh server disable
!
port 1/1/1 admin-state enable
port 1/1/2 admin-state enable
port 1/1/3 admin-state disable
port 1/1/4 admin-state disable
port 1/1/5 admin-state disable
port 1/1/6 admin-state disable
port 1/1/7 admin-state disable
port 1/1/8 admin-state disable
port 1/1/9 admin-state disable
port 1/1/10 admin-state disable
port 1/1/11 admin-state disable
port 1/1/12 admin-state disable
!
no ip routing
""",
    6: """! ALE-OAW-AP1431-02 Configuration
! Alcatel-Lucent OmniAccess Stellar AP1431
!
system name ALE-OAW-AP1431-02
!
wlan ssid WAREHOUSE-WIFI security wpa2-personal passphrase warehouse2024
wlan ssid IOT-NET security open
!
ip address 10.1.6.1/24
ip default-gateway 10.1.6.254
!
snmp community map public user snmpv1_user enable
snmp security no security
!
user admin password plaintext admin
!
telnet server enable
ssh server enable
ssh server port 22
!
radio 1 channel 6 power high
radio 2 channel 36 power high
!
port eth0 admin-state enable
port eth1 admin-state enable
""",
}

AUDIT_RULES = [
    {
        "id": "RULE-001",
        "name": "Password Encryption Check",
        "description": "Passwords must be stored in encrypted form, not plaintext.",
        "severity": "High",
        "check": lambda config: "password plaintext" in config.lower(),
        "issue": "Plaintext password detected — credentials are stored without encryption.",
        "recommendation": "Enable password encryption and reset all plaintext passwords. "
        "Use 'user admin password encrypted sha256 ...' format.",
    },
    {
        "id": "RULE-002",
        "name": "Telnet Access Check",
        "description": "Telnet transmits data in cleartext and must be disabled.",
        "severity": "High",
        "check": lambda config: "telnet server enable" in config.lower(),
        "issue": "Telnet is enabled — insecure, unencrypted remote access method.",
        "recommendation": "Disable Telnet immediately with 'no telnet server' and use SSH exclusively.",
    },
    {
        "id": "RULE-003",
        "name": "VLAN Segmentation Check",
        "description": "Network must use multiple VLANs for proper traffic isolation.",
        "severity": "Medium",
        "check": lambda config: config.lower().count("vlan ") <= 2,
        "issue": "Insufficient VLAN segmentation — poor network isolation between traffic types.",
        "recommendation": "Implement VLAN segmentation: create separate VLANs for management, "
        "users, servers, and guests at minimum.",
    },
    {
        "id": "RULE-004",
        "name": "SNMP Community String Check",
        "description": "Default or weak SNMP community strings must not be used.",
        "severity": "High",
        "check": lambda config: any(
            weak in config.lower()
            for weak in [
                'community map public',
                'community map private',
                'community map default',
            ]
        ),
        "issue": "Weak or default SNMP community string detected (public/private/default).",
        "recommendation": "Replace default SNMP community strings with strong, unique values. "
        "Consider migrating to SNMPv3 with authentication and encryption.",
    },
    {
        "id": "RULE-005",
        "name": "Unused Open Ports Check",
        "description": "Ports that are enabled but not in use present a security risk.",
        "severity": "Low",
        "check": lambda config: _check_unused_ports(config),
        "issue": "Multiple ports are administratively enabled but may be unused — "
        "potential attack surface.",
        "recommendation": "Disable all unused ports with 'port X/X/X admin-state disable'. "
        "Implement port-security on active ports.",
    },
    {
        "id": "RULE-006",
        "name": "SSH Access Check",
        "description": "SSH must be enabled for secure remote management.",
        "severity": "Medium",
        "check": lambda config: "ssh server disable" in config.lower()
        or "ssh server enable" not in config.lower(),
        "issue": "SSH is disabled — no secure remote management available.",
        "recommendation": "Enable SSH with 'ssh server enable' and configure key-based "
        "authentication for enhanced security.",
    },
    {
        "id": "RULE-007",
        "name": "Open Wireless Network Check",
        "description": "Wireless networks must not use open (no encryption) security.",
        "severity": "High",
        "check": lambda config: "security open" in config.lower(),
        "issue": "Open (unencrypted) wireless network detected — all traffic is exposed.",
        "recommendation": "Secure all wireless networks with WPA2-Enterprise or WPA3. "
        "Remove or reconfigure any open SSIDs.",
    },
]


def _check_unused_ports(config):
    """Check if there are many enabled ports relative to total, suggesting unused ones."""
    lines = config.lower().split("\n")
    enabled = sum(1 for l in lines if "admin-state enable" in l and "port " in l)
    total = sum(1 for l in lines if "admin-state" in l and "port " in l)
    # Flag if more than 4 ports are enabled (heuristic for potential unused ports)
    return enabled > 4


def get_device(device_id):
    """Return a device by ID, or None."""
    for device in DEVICES:
        if device["id"] == device_id:
            return device
    return None


def get_config(device_id):
    """Return config text for a device, or None."""
    return CONFIGS.get(device_id)


def run_audit(device_id):
    """Run all audit rules against a device config and return findings."""
    config = CONFIGS.get(device_id)
    if config is None:
        return None

    findings = []
    for rule in AUDIT_RULES:
        if rule["check"](config):
            findings.append(
                {
                    "rule_id": rule["id"],
                    "rule_name": rule["name"],
                    "issue": rule["issue"],
                    "severity": rule["severity"],
                    "recommendation": rule["recommendation"],
                }
            )

    return {
        "device_id": device_id,
        "total_rules_checked": len(AUDIT_RULES),
        "issues_found": len(findings),
        "findings": findings,
    }
