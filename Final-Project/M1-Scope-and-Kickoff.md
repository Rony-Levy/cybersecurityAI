
# 🛡️ AI SOC Analyst — M1: Scope & Kickoff

*An Autonomous AI System for Cyber Threat Detection, Analysis, and Prioritization*

📅 **Due Date:** December 06, 2026 | 📌 **Milestone:** M1 | 🏷️ **Status:** Approved

## 🎯 1. Approved Topic

Development of an autonomous **AI SOC Analyst** agent designed to assist Blue Team security operations. The system ingests raw security alerts and logs (SIEM / EDR / Authentication logs), correlates security events and enriches indicators against Threat Intelligence feeds, maps attack behaviors to the **MITRE ATT&CK** framework, assesses potential false positives, and outputs prioritized incidents with actionable remediation recommendations.

- **Problem Statement:** Security Operations Centers (SOCs) suffer from severe alert fatigue, extended triage times, and high Mean Time to Respond (MTTR) caused by repetitive manual Tier-1 triage.
- **Proposed Solution:** An LLM-powered agentic pipeline that performs automated, multi-step initial triage and delivers structured, evidence-backed threat assessments.
- **Project Scope:** The system will focus on brute-force authentication attempts, suspicious successful logins, potential credential compromise, and suspicious PowerShell execution.
- **Data Sources:** Simulated and labeled authentication logs, Windows security and PowerShell logs, representative SIEM/EDR alerts, Threat Intelligence APIs (AbuseIPDB or VirusTotal, subject to availability), and the MITRE ATT&CK framework. The dataset will include both malicious and benign scenarios.
- **Detection & Analysis:** The system will combine rule-based detection, event correlation, Threat Intelligence enrichment, and LLM-powered contextual analysis. Risk scores will range from 0 to 100 based on threat severity, supporting evidence, indicator reputation, and event correlation.
- **AI Role:** The AI agent will interpret security events, classify threats, map attack techniques, explain its assessments, and recommend remediation actions. Final operational decisions will remain under human supervision.

## 👥 2. Group Roles & Responsibilities

| Team Member | Role | Core Responsibilities |
| :--- | :--- | :--- |
| **Rony Levy** | **Project Lead & AI Security Architect** | Designing the agent architecture, engineering reasoning prompts, implementing MITRE ATT&CK mapping and risk-scoring logic, managing project milestones, and overseeing evaluation benchmarks. |
| **Noa Cohen** | **Full-Stack & Data Pipeline Engineer** | Building the log ingestion pipeline, integrating Threat Intelligence APIs, developing the analyst dashboard UI, curating simulated attack datasets, and managing storage. |

## 🔍 3. Core Use Case

**Scenario: Automated Triage of a Multi-Stage Credential Compromise & Suspicious PowerShell Execution**

```text
[Raw Security Logs] ──▶ [AI Triage Agent] ──▶ [Threat Intel & MITRE] ──▶ [Prioritized Alert + Playbook] ──▶ [Human Review]
```

1. **Alert Ingestion:** The system ingests a sequence of failed login attempts from external IP addresses targeting an internal corporate account, followed by an off-hours successful authentication and suspicious PowerShell execution.
2. **Correlation & Enrichment:** The AI agent queries available Threat Intelligence feeds for IP reputation, cross-references available user baseline activity, correlates related security events, and identifies potential behavioral anomalies.
3. **Classification & MITRE Mapping:** The agent maps the activity to MITRE ATT&CK techniques `T1110` (Brute Force), `T1059.001` (PowerShell), and, when supported by evidence, `T1078` (Valid Accounts). It calculates a risk score, assigns a severity rating, and assesses potential false positives.
4. **Actionable Output:** Generates a concise incident report featuring an illustrative risk score (**Risk Score: 92/100**), a severity rating (**Critical**), an attack timeline, supporting log evidence, an explanation of the assessment, and recommended containment steps (IP blocking and credential reset, subject to analyst validation). The risk score and severity are examples of expected output, not measured results.
5. **Human-in-the-Loop Validation:** The SOC analyst can review the original log evidence, examine the AI-generated explanations, approve, reject, or modify recommendations, and adjust the incident severity. The system will not independently execute containment or remediation actions.

## 📊 4. Success Criteria

| Metric | Target | Measurement Methodology |
| :--- | :--- | :--- |
| **Classification Accuracy** | **≥ 90%** | Evaluated against ground-truth labels (malicious vs. benign) across a benchmark dataset of 50+ labeled simulated security scenarios. |
| **Threat Detection Recall** | **≥ 90%** | Percentage of actual malicious scenarios correctly identified by the system. |
| **False Positive Rate** | **≤ 10%** | Percentage of benign scenarios incorrectly classified as malicious. |
| **Mean Time to Triage** | **< 15 seconds** | Average end-to-end processing time from raw log ingestion to full structured triage report generation, including external API calls when enabled. |
| **MITRE ATT&CK Mapping Precision** | **≥ 85%** | Percentage of assigned Technique IDs matching manually validated ground-truth annotations. |
| **Explainability & Traceability** | **100%** | Every generated incident report must include direct log evidence and a clear rationale justifying its classification, risk score, and recommendations. |

The benchmark dataset will include both malicious and benign scenarios. Evaluation scenarios will be kept separate from scenarios used for prompt development and system configuration. All targets represent proposed success criteria to be validated during later project milestones.

## 🗂️ 5. Repository Plan

### Planned Directory Structure (`Final-Project`)

```text
Final-Project/
├── docs/                 # Milestone deliverables (M1, M2...), architecture diagrams, and specs
│   ├── M1/
│   └── M2/
├── data/                 # Simulated SIEM/EDR logs and benchmark attack scenarios
├── src/
│   ├── agents/           # LLM agent orchestration, prompt templates, and contextual analysis
│   ├── ingestion/        # Security log parsers and normalization
│   ├── enrichment/       # Threat Intelligence API connectors
│   ├── detection/        # Detection rules, risk scoring, and MITRE mapping
│   └── ui/               # Analyst dashboard and human review interface
├── tests/                # Unit tests and automated evaluation scripts
├── requirements.txt      # Python dependencies
├── .env.example          # Environment variable template without secrets
├── .gitignore            # Exclusion of sensitive configuration files
└── README.md             # Main project documentation and setup instructions
```

All project work will be hosted in the existing [Rony-Levy/hit-cybersecurityAI](https://github.com/Rony-Levy/hit-cybersecurityAI) repository inside a dedicated `Final-Project/` folder. Each milestone (M1, M2, etc.) will be organized into its own subfolder with clear Markdown documentation, while source code, sample security logs, and tests will be cleanly separated. Rony and Noa will collaborate using feature branches, Pull Requests for code reviews, and GitHub Issues to track upcoming tasks and deadlines.

The project will use simulated or appropriately anonymized security data. API keys and credentials will be managed through environment variables and will not be committed to the repository.
