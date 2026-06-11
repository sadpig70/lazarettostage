"""Command line interface."""

from __future__ import annotations

import argparse
from pathlib import Path

from .adapters import load_case, sample_case, write_json
from .planner import build_report
from .report import render_markdown


def _cmd_sample(args: argparse.Namespace) -> int:
    organism, ecosystem = sample_case()
    write_json(args.organism_output, organism)
    write_json(args.coupling_output, ecosystem)
    print(f"wrote {args.organism_output}")
    print(f"wrote {args.coupling_output}")
    return 0


def _cmd_run(args: argparse.Namespace) -> int:
    organism, ecosystem = load_case(args.traits, args.coupling)
    report = build_report(organism, ecosystem)
    output = Path(args.output)
    output.parent.mkdir(parents=True, exist_ok=True)
    if args.markdown:
        output.write_text(render_markdown(report), encoding="utf-8", newline="\n")
    else:
        data = report.to_dict() if args.full else report.summary_dict()
        write_json(output, data)
    print(f"wrote {output}")
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="lazarettostage")
    sub = parser.add_subparsers(dest="command", required=True)

    sample = sub.add_parser("sample", help="write a sample organism and ecosystem case")
    sample.add_argument("-o", "--organism-output", default="examples/organism_traits.json")
    sample.add_argument("-c", "--coupling-output", default="examples/ecosystem_coupling.json")
    sample.set_defaults(func=_cmd_sample)

    run = sub.add_parser("run", help="build a staged release-observation plan")
    run.add_argument("-t", "--traits", required=True, help="organism traits JSON")
    run.add_argument("-c", "--coupling", required=True, help="ecosystem coupling JSON")
    run.add_argument("-o", "--output", required=True)
    run.add_argument("--full", action="store_true", help="write the full JSON report")
    run.add_argument("--markdown", action="store_true", help="write Markdown instead of JSON")
    run.set_defaults(func=_cmd_run)
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    return int(args.func(args))
