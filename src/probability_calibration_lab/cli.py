from __future__ import annotations

import argparse
import csv
import json
import math
from pathlib import Path


def load_rows(path: Path) -> list[tuple[int, float]]:
    rows: list[tuple[int, float]] = []
    with path.open("r", encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        if not reader.fieldnames or not {"label", "probability"}.issubset(reader.fieldnames):
            raise ValueError("CSV must contain label and probability columns")
        for line, row in enumerate(reader, start=2):
            try:
                label = int(row["label"])
                probability = float(row["probability"])
            except (TypeError, ValueError) as error:
                raise ValueError(f"line {line}: label must be 0/1 and probability must be numeric") from error
            if label not in (0, 1):
                raise ValueError(f"line {line}: label must be 0 or 1")
            if not math.isfinite(probability) or not 0 <= probability <= 1:
                raise ValueError(f"line {line}: probability must be finite and between 0 and 1")
            rows.append((label, probability))
    if not rows:
        raise ValueError("CSV contains no data rows")
    return rows


def evaluate(rows: list[tuple[int, float]], bins: int) -> dict[str, object]:
    count = len(rows)
    epsilon = 1e-15
    brier = sum((prob - label) ** 2 for label, prob in rows) / count
    log_loss = -sum(
        label * math.log(max(prob, epsilon)) +
        (1 - label) * math.log(max(1 - prob, epsilon))
        for label, prob in rows
    ) / count

    groups: list[list[tuple[int, float]]] = [[] for _ in range(bins)]
    for label, probability in rows:
        index = min(int(probability * bins), bins - 1)
        groups[index].append((label, probability))

    bin_rows = []
    ece = 0.0
    for index, group in enumerate(groups):
        if not group:
            bin_rows.append({
                "bin": index, "count": 0, "mean_probability": None, "observed_rate": None
            })
            continue
        mean_probability = sum(prob for _, prob in group) / len(group)
        observed_rate = sum(label for label, _ in group) / len(group)
        ece += len(group) / count * abs(mean_probability - observed_rate)
        bin_rows.append({
            "bin": index,
            "count": len(group),
            "mean_probability": mean_probability,
            "observed_rate": observed_rate,
        })

    return {
        "samples": count,
        "brier_score": brier,
        "log_loss": log_loss,
        "expected_calibration_error": ece,
        "bins": bin_rows,
    }


def write_svg(report: dict[str, object], path: Path) -> None:
    width, height, pad = 560, 440, 54
    plot = width - 2 * pad
    bins = report["bins"]
    points = []
    for item in bins:
        if item["count"]:
            x = pad + float(item["mean_probability"]) * plot
            y = height - pad - float(item["observed_rate"]) * plot
            points.append((x, y))
    circles = "".join(
        f'<circle cx="{x:.1f}" cy="{y:.1f}" r="6" fill="#0f766e" stroke="#99f6e4" stroke-width="2"/>'
        for x, y in points
    )
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}">
<rect width="100%" height="100%" fill="#0b1120"/>
<text x="{width/2}" y="28" fill="#f8fafc" text-anchor="middle" font-family="sans-serif" font-size="18">Reliability Diagram</text>
<path d="M{pad} {height-pad}V{pad}H{width-pad} M{pad} {height-pad}L{width-pad} {pad}" fill="none" stroke="#64748b" stroke-width="2"/>
<path d="M{pad} {height-pad}L{width-pad} {pad}" stroke="#94a3b8" stroke-dasharray="7 6" fill="none"/>
{circles}
<text x="{width/2}" y="{height-10}" fill="#cbd5e1" text-anchor="middle" font-family="sans-serif">Mean predicted probability</text>
<text x="18" y="{height/2}" fill="#cbd5e1" text-anchor="middle" font-family="sans-serif" transform="rotate(-90 18 {height/2})">Observed positive rate</text>
</svg>'''
    path.write_text(svg, encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description="Evaluate binary probability calibration from a CSV file.")
    parser.add_argument("csv_file", type=Path)
    parser.add_argument("--bins", type=int, default=10)
    parser.add_argument("--json", action="store_true", help="Print the full report as JSON")
    parser.add_argument("--svg", type=Path, help="Write a reliability diagram SVG")
    args = parser.parse_args()
    if not 2 <= args.bins <= 100:
        parser.error("--bins must be between 2 and 100")

    try:
        report = evaluate(load_rows(args.csv_file), args.bins)
    except (OSError, UnicodeError, ValueError) as error:
        parser.error(str(error))

    if args.svg:
        write_svg(report, args.svg)
    if args.json:
        print(json.dumps(report, indent=2))
    else:
        print(f"Samples: {report['samples']}")
        print(f"Brier score: {report['brier_score']:.6f}")
        print(f"Log loss: {report['log_loss']:.6f}")
        print(f"Expected calibration error: {report['expected_calibration_error']:.6f}")
        print("\nBIN  COUNT  MEAN PROBABILITY  OBSERVED RATE")
        for item in report["bins"]:
            if item["count"]:
                print(f"{item['bin']:>3}  {item['count']:>5}  {item['mean_probability']:>16.3f}  {item['observed_rate']:>13.3f}")
            else:
                print(f"{item['bin']:>3}  {0:>5}  {'-':>16}  {'-':>13}")
        if args.svg:
            print(f"\nWrote {args.svg}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
