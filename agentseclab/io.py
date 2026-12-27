import json
from pathlib import Path
from typing import Any
from .models import AssessmentInput, Observation, AssessmentReport

class DataFileError(ValueError):
    pass

def load_input(path: str | Path) -> AssessmentInput:
    try:
        data: Any = json.loads(Path(path).read_text(encoding="utf-8"))
    except OSError as exc:
        raise DataFileError(f"Could not read input file: {exc.__class__.__name__}") from exc
    except json.JSONDecodeError as exc:
        raise DataFileError(f"Invalid JSON at line {exc.lineno}, column {exc.colno}.") from exc
    if not isinstance(data, dict):
        raise DataFileError("Input must be a JSON object.")
    raw_scope, raw_observations = data.get("scope", []), data.get("observations", [])
    if not isinstance(raw_scope, list) or not isinstance(raw_observations, list):
        raise DataFileError("'scope' and 'observations' must be arrays.")
    observations = []
    for raw in raw_observations:
        if not isinstance(raw, dict):
            raise DataFileError("Each observation must be an object.")
        observations.append(Observation(
            asset=str(raw.get("asset", "")), category=str(raw.get("category", "")),
            description=str(raw.get("description", "")), evidence=str(raw.get("evidence", "")),
            source=str(raw.get("source", ""))))
    return AssessmentInput(str(data.get("project", "")), [str(x) for x in raw_scope], tuple(observations))

def save_json(report: AssessmentReport, path: str | Path) -> None:
    target = Path(path)
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(json.dumps(report.as_dict(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

def render_markdown(report: AssessmentReport) -> str:
    lines = [f"# AgentSec Lab Report: {report.project}", "", "## Declared scope"]
    lines.extend(f"- {entry}" for entry in report.scope)
    for result in report.results:
        lines.extend(["", f"## {result.agent}", result.summary])
        lines.extend(f"- {entry}" for entry in result.items)
    lines.extend(["", "## Limitations"])
    lines.extend(f"- {entry}" for entry in report.limitations)
    return "\n".join(lines) + "\n"
