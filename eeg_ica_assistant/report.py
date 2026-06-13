from __future__ import annotations

from dataclasses import dataclass
from html import escape
from pathlib import Path

import numpy as np
import pandas as pd


REQUIRED_COLUMNS = {
    "component",
    "variance_ratio",
    "eog_corr",
    "emg_corr",
    "line_noise_ratio",
    "high_freq_ratio",
    "focal_channel_z",
}


@dataclass(frozen=True)
class ComponentRow:
    component: str
    score: float
    label: str
    recommendation: str
    reasons: tuple[str, ...]


@dataclass(frozen=True)
class AnalysisResult:
    rows: tuple[ComponentRow, ...]
    artifact_threshold: float

    @property
    def review_count(self) -> int:
        return sum(row.score >= self.artifact_threshold for row in self.rows)


def load_components(csv_path: Path) -> pd.DataFrame:
    if not csv_path.exists():
        raise FileNotFoundError(f"Input CSV not found: {csv_path}")
    data = pd.read_csv(csv_path)
    missing = REQUIRED_COLUMNS.difference(data.columns)
    if missing:
        missing_list = ", ".join(sorted(missing))
        raise ValueError(f"Missing required columns: {missing_list}")
    return data


def analyze_components(data: pd.DataFrame, artifact_threshold: float = 0.70) -> AnalysisResult:
    missing = REQUIRED_COLUMNS.difference(data.columns)
    if missing:
        raise ValueError(f"Missing required columns: {', '.join(sorted(missing))}")

    rows: list[ComponentRow] = []
    for _, raw in data.iterrows():
        reasons: list[str] = []
        scores = {
            "blink/eye": _clip01(abs(raw["eog_corr"])),
            "muscle": _clip01(0.55 * abs(raw["emg_corr"]) + 0.45 * raw["high_freq_ratio"]),
            "line noise": _clip01(raw["line_noise_ratio"]),
            "focal channel": _clip01(raw["focal_channel_z"] / 6.0),
        }
        label, score = max(scores.items(), key=lambda item: item[1])

        if abs(raw["eog_corr"]) >= 0.55:
            reasons.append(f"EOG correlation {raw['eog_corr']:.2f}")
        if abs(raw["emg_corr"]) >= 0.45:
            reasons.append(f"EMG correlation {raw['emg_corr']:.2f}")
        if raw["high_freq_ratio"] >= 0.60:
            reasons.append(f"high-frequency ratio {raw['high_freq_ratio']:.2f}")
        if raw["line_noise_ratio"] >= 0.55:
            reasons.append(f"line-noise ratio {raw['line_noise_ratio']:.2f}")
        if raw["focal_channel_z"] >= 3.5:
            reasons.append(f"focal channel z-score {raw['focal_channel_z']:.2f}")
        if raw["variance_ratio"] >= 0.18 and score >= artifact_threshold:
            reasons.append(f"large explained variance {raw['variance_ratio']:.2f}")

        recommendation = "review/reject" if score >= artifact_threshold else "keep unless visual review disagrees"
        if not reasons:
            reasons.append("no strong artifact metric")

        rows.append(
            ComponentRow(
                component=str(raw["component"]),
                score=float(score),
                label=label,
                recommendation=recommendation,
                reasons=tuple(reasons),
            )
        )

    rows.sort(key=lambda row: row.score, reverse=True)
    return AnalysisResult(rows=tuple(rows), artifact_threshold=artifact_threshold)


def write_report(
    result: AnalysisResult,
    markdown_path: Path,
    html_path: Path | None = None,
    source_csv: Path | None = None,
) -> Path:
    markdown_path.parent.mkdir(parents=True, exist_ok=True)
    markdown = _render_markdown(result, source_csv)
    markdown_path.write_text(markdown, encoding="utf-8")
    if html_path:
        html_path.parent.mkdir(parents=True, exist_ok=True)
        html_path.write_text(_render_html(result, source_csv), encoding="utf-8")
    return markdown_path


def _clip01(value: float) -> float:
    if np.isnan(value):
        return 0.0
    return float(max(0.0, min(1.0, value)))


def _render_markdown(result: AnalysisResult, source_csv: Path | None) -> str:
    lines = [
        "# ICA Artifact Assistant Report",
        "",
        f"- Source CSV: `{source_csv}`" if source_csv else "- Source CSV: not recorded",
        f"- Review threshold: `{result.artifact_threshold:.2f}`",
        f"- Components flagged for review: `{result.review_count}` of `{len(result.rows)}`",
        "",
        "This assistant ranks components for human review; it does not replace visual ICA inspection.",
        "",
        "| Component | Score | Likely pattern | Recommendation | Main reasons |",
        "| --- | ---: | --- | --- | --- |",
    ]
    for row in result.rows:
        reasons = "; ".join(row.reasons)
        lines.append(
            f"| {row.component} | {row.score:.2f} | {row.label} | {row.recommendation} | {reasons} |"
        )
    lines.extend(
        [
            "",
            "## Expected CSV Columns",
            "",
            "`component`, `variance_ratio`, `eog_corr`, `emg_corr`, `line_noise_ratio`, `high_freq_ratio`, `focal_channel_z`.",
            "",
            "Use this report as a triage aid before reviewing component maps, time courses, and spectra.",
        ]
    )
    return "\n".join(lines) + "\n"


def _render_html(result: AnalysisResult, source_csv: Path | None) -> str:
    rows = "\n".join(
        "<tr>"
        f"<td>{escape(row.component)}</td>"
        f"<td>{row.score:.2f}</td>"
        f"<td>{escape(row.label)}</td>"
        f"<td>{escape(row.recommendation)}</td>"
        f"<td>{escape('; '.join(row.reasons))}</td>"
        "</tr>"
        for row in result.rows
    )
    return f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <title>ICA Artifact Assistant Report</title>
  <style>
    body {{ font-family: Arial, sans-serif; margin: 32px; line-height: 1.45; color: #17202a; }}
    table {{ border-collapse: collapse; width: 100%; margin-top: 16px; }}
    th, td {{ border: 1px solid #d7dde5; padding: 8px; text-align: left; }}
    th {{ background: #eef2f6; }}
    .note {{ color: #566573; }}
  </style>
</head>
<body>
  <h1>ICA Artifact Assistant Report</h1>
  <p><strong>Source CSV:</strong> {escape(str(source_csv)) if source_csv else "not recorded"}</p>
  <p><strong>Review threshold:</strong> {result.artifact_threshold:.2f}</p>
  <p><strong>Components flagged:</strong> {result.review_count} of {len(result.rows)}</p>
  <p class="note">This assistant ranks components for human review; it does not replace visual ICA inspection.</p>
  <table>
    <thead>
      <tr><th>Component</th><th>Score</th><th>Likely pattern</th><th>Recommendation</th><th>Main reasons</th></tr>
    </thead>
    <tbody>
      {rows}
    </tbody>
  </table>
</body>
</html>
"""

