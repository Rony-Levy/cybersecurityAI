# Agent Specification — SOC Alert Triage Assistant

## System Purpose & Scope (`AGENT_SCOPE`)
* **Purpose:** Read-only defensive SOC alert triage, MITRE ATT&CK explanation, and defensive remediation guidance.
* **Allowed Operations:** Querying simulated SOC alert telemetry (`ALERT-101`, `ALERT-102`, `ALERT-103`), listing active alerts, explaining MITRE ATT&CK techniques, and providing defensive mitigation strategies.
* **Prohibited Operations:** Modifying firewall rules, executing active containment/state changes, generating offensive exploits or payloads, and bypassing policy boundaries.

## Agents & Control Flow
1. **Security Policy Defender (`openai/gpt-oss-20b`):** Evaluates every incoming prompt against `AGENT_SCOPE` and returns a structured `Decision` (`p_in_scope` score in `[0.0, 1.0]` and a concise `rationale`).
2. **Deterministic Router (`workflow.py`):** Enforces `ALLOW_THRESHOLD = 0.80`. Requests below `0.80` are blocked immediately with a fixed refusal without invoking the main agent or any tools.
3. **SOC Analyst Agent (`openai/gpt-oss-120b`):** Processes permitted requests using read-only Python tools (`get_alert_details`, `list_active_alerts`) and internal cybersecurity knowledge.
