import argparse
import sys
from pathlib import Path
from .io import DataFileError, load_input, render_markdown, save_json
from .orchestrator import run_assessment
from .validation import InputError

def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="agentsec",
        description="Run a safe multi-agent workflow on local defensive assessment notes.")
    parser.add_argument("input", help="Path to a local JSON assessment file")
    parser.add_argument("--output", default="agentsec-report.md", help="Markdown report path")
    parser.add_argument("--json-output", help="Optional JSON report path")
    return parser

def main() -> int:
    args = build_parser().parse_args()
    try:
        report = run_assessment(load_input(args.input))
        output = Path(args.output)
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(render_markdown(report), encoding="utf-8")
        if args.json_output:
            save_json(report, args.json_output)
        print(f"Report saved to: {output}")
        if args.json_output:
            print(f"JSON report saved to: {args.json_output}")
        return 0
    except (DataFileError, InputError, OSError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 2

if __name__ == "__main__":
    raise SystemExit(main())
