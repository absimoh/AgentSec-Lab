# AgentSec Lab

**A safe multi-agent workflow for defensive security assessment notes.**

AgentSec Lab demonstrates how specialized agents can cooperate in a repeatable security review workflow. Each agent has one narrow responsibility: scope, evidence, risk triage, or remediation.

## Agents

1. **Scope Agent** — restates the declared assessment scope.
2. **Evidence Agent** — inventories supplied observations and notes whether evidence is present.
3. **Risk Triage Agent** — assigns preliminary review labels using simple category heuristics.
4. **Remediation Agent** — suggests defensive follow-up actions based on observation categories.

The orchestrator runs these agents in a fixed sequence and combines their results into Markdown or JSON.

## Safety and scope

This is a local educational lab. It processes only user-provided JSON data. It does not discover targets, connect to networks, scan hosts, enumerate services, exploit vulnerabilities, handle credentials, or execute remediation. Use fictional data or notes from an assessment you are authorized to conduct.

Risk labels are not CVSS scores and must not be treated as validated severity. Evidence is not independently authenticated. A human reviewer must validate all findings and approve any action.

## Requirements

- Python 3.10+
- pip

## Install (Windows PowerShell)

    py -3 -m venv .venv
    .\.venv\Scripts\Activate.ps1
    python -m pip install --upgrade pip
    pip install -e ".[dev]"

## Run

    agentsec examples/assessment.json

Save Markdown and JSON:

    agentsec examples/assessment.json --output reports/review.md --json-output reports/review.json

## Tests

    pytest -q

## Limitations

- The current agents use deterministic rules, not independent language models.
- The workflow is sequential; agents do not negotiate or call external tools.
- Triage is based on broad category keywords and is intentionally conservative.
- No technical claim is verified against a live environment.
- This is a prototype for learning orchestration patterns, not a production assessment platform.

## Disclaimer

Use only authorized assessment information. Review all output before relying on it.
