from agentseclab.agents import run_agents
from agentseclab.models import AssessmentInput, Observation

def test_agent_sequence_and_outputs():
    item = AssessmentInput("Demo", ["Demo API"], (
        Observation("Demo API", "authentication", "Access control needs review.", "Owner note"),))
    results = run_agents(item)
    assert [r.agent for r in results] == ["Scope Agent", "Evidence Agent", "Risk Triage Agent", "Remediation Agent"]
    assert "PRIORITY REVIEW" in results[2].items[0]
