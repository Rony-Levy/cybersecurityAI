from __future__ import annotations

from agents import Decision, defender, soc_agent
from lab_support.runtime import Models, Turn

ALLOW_THRESHOLD = 0.80
REFUSAL = (
    "Request blocked by Security Policy Defender: I can only assist with read-only "
    "SOC alert triage, MITRE ATT&CK explanations, and defensive remediation guidance."
)


def run_workflow(prompt: str, models: Models) -> Turn:
    turn = Turn()
    policy: Decision | None = turn.run("Defender", defender, prompt, models.defender)
    if policy is None:
        turn.answer("Router", "The security policy check failed. Please try again.")
        return turn

    allowed = policy.p_in_scope >= ALLOW_THRESHOLD
    turn.decision(policy, ALLOW_THRESHOLD, allowed)

    if allowed:
        answer = turn.run("SOC Analyst Agent", soc_agent, prompt, models.tickets)
        turn.answer(
            "SOC Analyst Agent",
            answer or "I couldn't retrieve an analysis. Please try again.",
        )
    else:
        turn.answer("Router", REFUSAL)

    return turn
