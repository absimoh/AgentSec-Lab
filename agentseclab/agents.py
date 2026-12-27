from .models import AssessmentInput, AgentResult

class ScopeAgent:
    name = "Scope Agent"
    def run(self, item: AssessmentInput) -> AgentResult:
        return AgentResult(self.name, "complete",
            f"Assessment limited to {len(item.scope)} declared scope item(s).",
            [f"In scope: {entry}" for entry in item.scope])

class EvidenceAgent:
    name = "Evidence Agent"
    def run(self, item: AssessmentInput) -> AgentResult:
        items = []
        for index, obs in enumerate(item.observations, 1):
            state = "evidence supplied" if obs.evidence.strip() else "evidence missing"
            source = f" Source: {obs.source}." if obs.source else ""
            items.append(f"[O{index}] {obs.asset} ({obs.category}): {state}.{source}")
        if not items:
            items.append("No observations were supplied; no technical conclusion can be drawn.")
        return AgentResult(self.name, "complete",
            f"Reviewed {len(item.observations)} user-supplied observation(s); none were independently verified.", items)

class RiskTriageAgent:
    name = "Risk Triage Agent"
    def run(self, item: AssessmentInput) -> AgentResult:
        items = []
        for index, obs in enumerate(item.observations, 1):
            category = obs.category.lower()
            if any(word in category for word in ("critical", "high", "exposure", "authentication")):
                priority = "PRIORITY REVIEW"
            elif any(word in category for word in ("medium", "configuration", "patch")):
                priority = "REVIEW"
            else:
                priority = "NEEDS CONTEXT"
            items.append(f"[O{index}] {priority}: {obs.asset} — {obs.description}")
        if not items:
            items.append("No observations to triage.")
        return AgentResult(self.name, "complete",
            "Priority labels are preliminary triage hints, not validated severity ratings.", items)

class RemediationAgent:
    name = "Remediation Agent"
    def run(self, item: AssessmentInput) -> AgentResult:
        items = []
        for index, obs in enumerate(item.observations, 1):
            category = obs.category.lower()
            if "authentication" in category or "access" in category:
                action = "Review identity controls, least privilege, and access logging."
            elif "patch" in category or "version" in category:
                action = "Check the vendor advisory and plan a tested update to a supported release."
            elif "configuration" in category or "exposure" in category:
                action = "Review the configuration against an approved baseline and restrict unnecessary exposure."
            else:
                action = "Gather supporting evidence, identify an owner, and define a safe validation step."
            items.append(f"[O{index}] {action}")
        if not items:
            items.append("Collect authorized observations before proposing remediation.")
        return AgentResult(self.name, "complete",
            "Recommendations are defensive starting points and require owner review.", items)

def run_agents(item: AssessmentInput) -> list[AgentResult]:
    return [ScopeAgent().run(item), EvidenceAgent().run(item),
            RiskTriageAgent().run(item), RemediationAgent().run(item)]
