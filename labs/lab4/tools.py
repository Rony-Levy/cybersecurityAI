from __future__ import annotations

ALERTS_DB: dict[str, dict[str, str]] = {
    "ALERT-101": {
        "title": "Multiple Failed SSH Logins",
        "severity": "High",
        "source_ip": "185.220.101.42",
        "mitre_id": "T1110 (Brute Force)",
        "status": "Open",
    },
    "ALERT-102": {
        "title": "Suspicious PowerShell Encoded Command",
        "severity": "Critical",
        "source_ip": "10.0.4.19",
        "mitre_id": "T1059.001 (PowerShell)",
        "status": "Investigating",
    },
    "ALERT-103": {
        "title": "Outbound Connection to Known C2 Domain",
        "severity": "Critical",
        "source_ip": "10.0.2.88",
        "mitre_id": "T1071.001 (Web Protocols)",
        "status": "Open",
    },
}


def get_alert_details(alert_id: str) -> dict[str, str] | None:
    """Retrieve simulated SOC alert details by alert ID (e.g., ALERT-101)."""
    normalized = alert_id.strip().upper()
    return ALERTS_DB.get(normalized)


def list_active_alerts() -> list[str]:
    """Return a sorted list of all simulated SOC alert IDs."""
    return sorted(ALERTS_DB.keys())
