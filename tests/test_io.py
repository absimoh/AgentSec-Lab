import json
from agentseclab.io import load_input, render_markdown
from agentseclab.orchestrator import run_assessment

def test_load_and_render(tmp_path):
    path = tmp_path / "assessment.json"
    path.write_text(json.dumps({"project": "Demo", "scope": ["Demo asset"], "observations": []}), encoding="utf-8")
    rendered = render_markdown(run_assessment(load_input(path)))
    assert "# AgentSec Lab Report: Demo" in rendered
    assert "Limitations" in rendered
