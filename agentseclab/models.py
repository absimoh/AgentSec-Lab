from dataclasses import asdict, dataclass, field
from typing import Any

@dataclass(frozen=True)
class Observation:
    asset: str
    category: str
    description: str
    evidence: str = ""
    source: str = ""

@dataclass(frozen=True)
class AssessmentInput:
    project: str
    scope: list[str]
    observations: tuple[Observation, ...]

@dataclass
class AgentResult:
    agent: str
    status: str
    summary: str
    items: list[str] = field(default_factory=list)

@dataclass
class AssessmentReport:
    project: str
    scope: list[str]
    results: list[AgentResult]
    limitations: list[str]

    def as_dict(self) -> dict[str, Any]:
        return asdict(self)
