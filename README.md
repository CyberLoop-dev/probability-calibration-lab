<p align="center">
  <img src="https://capsule-render.vercel.app/api?type=waving&color=0:111827,100:0F766E&height=170&section=header&text=Probability%20Calibration%20Lab&fontSize=34&fontColor=F8FAFC&animation=fadeIn" width="100%" alt="Animated project header">
</p>
<p align="center">
  <img src="https://readme-typing-svg.demolab.com?font=Fira+Code&size=21&duration=2600&pause=700&color=2DD4BF&center=true&vCenter=true&width=760&lines=Measure%20whether%20predicted%20probabilities%20match%20outcomes" alt="Animated project tagline">
</p>
<p align="center">
  <img src="https://img.shields.io/github/license/CyberLoop-dev/probability-calibration-lab?style=for-the-badge" alt="MIT license">
  <img src="https://img.shields.io/github/languages/top/CyberLoop-dev/probability-calibration-lab?style=for-the-badge" alt="Top language">
  <img src="https://img.shields.io/github/stars/CyberLoop-dev/probability-calibration-lab?style=for-the-badge" alt="GitHub stars">
  <img src="https://img.shields.io/github/last-commit/CyberLoop-dev/probability-calibration-lab?style=for-the-badge" alt="Last commit">
</p>
<p align="center"><img src="assets/mark.svg" width="190" alt="Probability Calibration Lab project mark"></p>

## 🧭 Overview

A local CSV evaluator for binary classifiers. It compares predicted probabilities with observed labels, computes Brier score, log loss, and expected calibration error, and can write a simple reliability-diagram SVG. It uses no ML framework and does not train a model.

## ✨ Features

- 📊 Read `label,probability` rows from a local CSV file.
- 🧮 Calculate Brier score, clipped log loss, and expected calibration error.
- 🪣 Group predictions into configurable probability bins.
- 🖼️ Export a dependency-free SVG reliability diagram and JSON summary.

## 🖥️ Demo

No hosted demo is published. Run the local examples with the commands below. Sample inputs are included in the repository.

## 🚀 Quick Start

```bash
python -m pip install -e .
probability-calibration-lab data/sample.csv --bins 5 --svg reliability.svg
```
Requires Python 3.10 or newer.

## 🧰 Tech Stack

- **Python 3.10+** — `csv`, `math`, `argparse`, and `json`
- **No runtime dependencies**

## 📁 Folder Structure

```text
pyproject.toml
data/sample.csv
src/probability_calibration_lab/__init__.py
src/probability_calibration_lab/__main__.py
src/probability_calibration_lab/cli.py
assets/mark.svg
README.md
LICENSE
.gitignore
```

## 🗺️ Roadmap

- 📈 Add calibration summaries for multiple model columns.
- 🧪 Add confidence intervals for bin-level observed rates.
- 📄 Add a self-contained HTML report with the SVG plot.

## 🤝 Contributing

- 🧩 Open an issue with a reproducible example or a focused improvement.
- 🔧 Keep pull requests small and document any output changes.
- 📝 Add sample data when introducing a new analysis mode.

## 📄 License

MIT License. See [LICENSE](LICENSE).

<p align="center"><img src="https://capsule-render.vercel.app/api?type=waving&color=0:0F766E,100:111827&height=100&section=footer&animation=fadeIn" width="100%" alt="Animated wave footer"></p>
