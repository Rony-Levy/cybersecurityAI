# 🛡️ AI SOC Analyst — M1: Scope & Kickoff

	⁠*An Autonomous AI System for Cyber Threat Detection, Analysis, and Prioritization*  
	⁠📅 *Due Date:* December 06, 2026 | 📌 *Milestone:* M1 | 🏷️ *Status:* Approved

---

## 🎯 1. Approved Topic

Development of an autonomous *AI SOC Analyst* agent designed to assist Blue Team security operations. The system ingests raw security alerts and logs (SIEM / EDR / Authentication logs), correlates and enriches indicators against Threat Intelligence feeds, maps attack behaviors to the *MITRE ATT&CK* framework, filters out false positives, and outputs prioritized incidents with actionable remediation playbooks.

•⁠  ⁠*Problem Statement:* Security Operations Centers (SOC) suffer from severe alert fatigue and high Mean Time to Respond (MTTR) caused by repetitive manual Tier-1 triage.
•⁠  ⁠*Proposed Solution:* An LLM-powered agentic pipeline that performs automated, multi-step initial triage in seconds and delivers structured, evidence-backed threat assessments.

---

## 👥 2. Group Roles & Responsibilities

| Team Member | Role | Core Responsibilities |
| :--- | :--- | :--- |
| *Rony Levy* | *Project Lead & AI Security Architect* | Designing the agent architecture, engineering reasoning prompts, implementing MITRE ATT&CK mapping logic, managing project milestones, and overseeing evaluation benchmarks. |
| *Noa Cohen* | *Full-Stack & Data Pipeline Engineer* | Building the log ingestion pipeline, integrating Threat Intelligence APIs, developing the analyst dashboard UI, curating simulated attack datasets, and managing storage. |

---

## 🔍 3. Core Use Case

*Scenario: Automated Triage of a Multi-Stage Credential Compromise & Lateral Movement Attack*

⁠ text
[Raw Security Logs] ──▶ [AI Triage Agent] ──▶ [Threat Intel & MITRE] ──▶ [Prioritized Alert + Playbook]
 ⁠

1.⁠ ⁠*Alert Ingestion:* The system ingests a sequence of failed login attempts from external IP addresses targeting an internal corporate account, followed by an off-hours successful authentication and suspicious PowerShell execution.
2.⁠ ⁠*Correlation & Enrichment:* The AI agent queries Threat Intelligence feeds for IP reputation, cross-references user baseline activity, and identifies behavioral anomalies.
3.⁠ ⁠*Classification & MITRE Mapping:* The agent maps the activity to *MITRE ATT&CK* techniques ⁠ T1110 ⁠ (Brute Force) and ⁠ T1059.001 ⁠ (PowerShell), assigns a *Critical* severity rating, and rules out false positives.
4.⁠ ⁠*Actionable Output:* Generates a concise incident report featuring a calculated risk score (⁠ Risk Score: 92/100 ⁠), an attack timeline, log evidence, and immediate containment steps (IP block + credential reset).

---

## 📊 4. Success Criteria

| Metric | Target | Measurement Methodology |
| :--- | :--- | :--- |
| *Classification Accuracy* | *≥ 90%* | Evaluated against ground-truth labels (True Positive vs. False Positive) across a benchmark dataset of 50+ simulated security scenarios. |
| *Mean Time to Triage* | *< 15 seconds* | Measured end-to-end from raw log ingestion to full structured triage report generation. |
| *MITRE ATT&CK Mapping Precision* | *≥ 85%* | Accuracy of assigned Tactic and Technique IDs compared to expert-annotated attack logs. |
| *Explainability & Traceability* | *100%* | Every generated alert must include direct log evidence and a clear rationale justifying its risk score. |
## 🗂️ 5. Repository Plan

### Planned Directory Structure (`ai-soc-analyst`)

```text
ai-soc-analyst/
├── docs/                 # Milestone deliverables (M1, M2...), architecture diagrams, and specs
├── data/                 # Simulated SIEM/EDR logs and benchmark attack scenarios
├── src/
│   ├── agents/           # LLM agent orchestration, prompt templates, and reasoning chains
│   ├── ingestion/        # Log parsers and Threat Intelligence API connectors
│   └── ui/               # Analyst dashboard for viewing prioritized alerts and reports
├── tests/                # Unit tests and automated evaluation scripts
├── .gitignore
└── README.md             # Main project documentation and setup instructions
```

## 🗂️ 5. Repository Plan

All project work will be hosted in the existing [`Rony-Levy/hit-cybersecurityAI`](https://github.com/Rony-Levy/hit-cybersecurityAI) repository inside a dedicated `Final-Project/` folder. Each milestone (M1, M2, etc.) will be organized into its own subfolder with clear Markdown documentation, while source code, sample security logs, and tests will be cleanly separated. Rony and Noa will collaborate using feature branches, Pull Requests for code reviews, and GitHub Issues to track upcoming tasks and deadlines.
