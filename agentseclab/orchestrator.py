from .agents import run_agents
from .models import AssessmentInput, AssessmentReport
from .validation import validate_input

def run_assessment(item: AssessmentInput) -> AssessmentReport:
    validated = validate_input(item)
    return AssessmentReport(
        project=validated.project,
        scope=validated.scope,
        results=run_agents(validated),
        limitations=[
            "Agents process only observations supplied in the local input file.",
            "No network requests, target discovery, scanning, exploitation, or credential handling occur.",
            "Risk labels are heuristic triage hints and are not formal severity scores.",
            "Evidence is not independently authenticated or verified.",
            "A human reviewer must approve conclusions and remediation actions.",
        ],
    )
