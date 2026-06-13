# EEG ICA Artifact Assistant

A small Python utility for triaging ICA components in EEG/BCI preprocessing. It reads a CSV of component-level metrics, scores likely artifact patterns, and writes a review report for human inspection.

This is a lightweight assistant, not an automatic rejection authority. Always confirm candidates with component maps, time courses, spectra, and task context.

## Features

- Scores likely blink/eye, muscle, line-noise, and focal-channel artifact patterns.
- Generates Markdown and optional HTML reports.
- Includes a simulated demo dataset with deliberately suspicious components.
- Runs locally with standard Python data tools.

## Install

```bash
git clone https://github.com/2241314647/eeg-ica-artifact-assistant.git
cd eeg-ica-artifact-assistant
python -m venv .venv
```

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOS/Linux:

```bash
source .venv/bin/activate
python -m pip install -r requirements.txt
```

## Run the Demo

```bash
python -m eeg_ica_assistant demo
```

Outputs:

- `examples/simulated_ica_components.csv`
- `reports/demo_ica_report.md`
- `reports/demo_ica_report.html`

## Analyze Your Own Metrics

```bash
python -m eeg_ica_assistant analyze path/to/ica_components.csv --report-out reports/my_ica_report.md --html-out reports/my_ica_report.html
```

Required CSV columns:

| Column | Meaning |
| --- | --- |
| `component` | Component name, such as `IC00` |
| `variance_ratio` | Fraction of signal variance explained |
| `eog_corr` | Correlation with EOG/blink reference |
| `emg_corr` | Correlation with EMG or muscle proxy |
| `line_noise_ratio` | Relative narrow-band line noise score |
| `high_freq_ratio` | Relative high-frequency activity score |
| `focal_channel_z` | Z-score for unusually focal channel loading |

## 中文说明

这是一个用于 EEG/BCI 预处理的轻量级 ICA 成分辅助审阅工具。它读取 ICA 成分指标 CSV，给出可能的眼动、肌电、工频噪声和局部通道异常评分，并生成 Markdown/HTML 报告。

它只用于辅助筛查，不应替代人工检查。删除 ICA 成分前，请结合拓扑图、时间序列、频谱和实验任务背景进行确认。

### 快速运行

```bash
python -m eeg_ica_assistant demo
```

### 分析自己的 CSV

```bash
python -m eeg_ica_assistant analyze path/to/ica_components.csv --report-out reports/my_ica_report.md
```

CSV 需要包含以下列：`component`, `variance_ratio`, `eog_corr`, `emg_corr`, `line_noise_ratio`, `high_freq_ratio`, `focal_channel_z`。

