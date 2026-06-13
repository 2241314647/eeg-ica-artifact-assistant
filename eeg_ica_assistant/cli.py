from __future__ import annotations

import argparse
from pathlib import Path

from .report import analyze_components, load_components, write_report
from .simulate import make_demo_components


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="eeg-ica-assistant",
        description="Score ICA components for common EEG artifacts and write a review report.",
    )
    subparsers = parser.add_subparsers(dest="command", required=True)

    demo = subparsers.add_parser("demo", help="Create simulated ICA metrics and a report.")
    demo.add_argument("--data-out", default="examples/simulated_ica_components.csv")
    demo.add_argument("--report-out", default="reports/demo_ica_report.md")
    demo.add_argument("--html-out", default="reports/demo_ica_report.html")
    demo.add_argument("--components", type=int, default=20)
    demo.add_argument("--seed", type=int, default=7)

    analyze = subparsers.add_parser("analyze", help="Analyze a CSV of ICA component metrics.")
    analyze.add_argument("csv_path")
    analyze.add_argument("--report-out", default="reports/ica_report.md")
    analyze.add_argument("--html-out", default=None)
    analyze.add_argument("--threshold", type=float, default=0.70)

    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)

    if args.command == "demo":
        data_path = Path(args.data_out)
        data_path.parent.mkdir(parents=True, exist_ok=True)
        components = make_demo_components(n_components=args.components, seed=args.seed)
        components.to_csv(data_path, index=False)
        result = analyze_components(components, artifact_threshold=0.70)
        report_path = write_report(result, Path(args.report_out), Path(args.html_out), source_csv=data_path)
        print(f"Wrote simulated component metrics: {data_path}")
        print(f"Wrote ICA artifact report: {report_path}")
        print(f"Review candidates: {result.review_count} / {len(result.rows)}")
        return 0

    if args.command == "analyze":
        csv_path = Path(args.csv_path)
        components = load_components(csv_path)
        result = analyze_components(components, artifact_threshold=args.threshold)
        report_path = write_report(
            result,
            Path(args.report_out),
            Path(args.html_out) if args.html_out else None,
            source_csv=csv_path,
        )
        print(f"Wrote ICA artifact report: {report_path}")
        print(f"Review candidates: {result.review_count} / {len(result.rows)}")
        return 0

    return 2

