# ICA Artifact Assistant Report

- Source CSV: `examples\simulated_ica_components.csv`
- Review threshold: `0.70`
- Components flagged for review: `4` of `20`

This assistant ranks components for human review; it does not replace visual ICA inspection.

| Component | Score | Likely pattern | Recommendation | Main reasons |
| --- | ---: | --- | --- | --- |
| IC13 | 0.88 | focal channel | review/reject | focal channel z-score 5.30 |
| IC01 | 0.86 | blink/eye | review/reject | EOG correlation 0.86; large explained variance 0.20 |
| IC08 | 0.84 | line noise | review/reject | line-noise ratio 0.84 |
| IC04 | 0.73 | muscle | review/reject | EMG correlation 0.68; high-frequency ratio 0.79 |
| IC12 | 0.41 | focal channel | keep unless visual review disagrees | no strong artifact metric |
| IC10 | 0.40 | focal channel | keep unless visual review disagrees | no strong artifact metric |
| IC03 | 0.38 | focal channel | keep unless visual review disagrees | no strong artifact metric |
| IC18 | 0.36 | focal channel | keep unless visual review disagrees | no strong artifact metric |
| IC15 | 0.36 | focal channel | keep unless visual review disagrees | no strong artifact metric |
| IC06 | 0.35 | blink/eye | keep unless visual review disagrees | no strong artifact metric |
| IC09 | 0.34 | focal channel | keep unless visual review disagrees | no strong artifact metric |
| IC14 | 0.33 | focal channel | keep unless visual review disagrees | no strong artifact metric |
| IC00 | 0.30 | focal channel | keep unless visual review disagrees | no strong artifact metric |
| IC07 | 0.27 | line noise | keep unless visual review disagrees | no strong artifact metric |
| IC05 | 0.27 | focal channel | keep unless visual review disagrees | no strong artifact metric |
| IC16 | 0.26 | line noise | keep unless visual review disagrees | no strong artifact metric |
| IC11 | 0.25 | line noise | keep unless visual review disagrees | no strong artifact metric |
| IC02 | 0.24 | focal channel | keep unless visual review disagrees | no strong artifact metric |
| IC17 | 0.20 | focal channel | keep unless visual review disagrees | no strong artifact metric |
| IC19 | 0.19 | muscle | keep unless visual review disagrees | no strong artifact metric |

## Expected CSV Columns

`component`, `variance_ratio`, `eog_corr`, `emg_corr`, `line_noise_ratio`, `high_freq_ratio`, `focal_channel_z`.

Use this report as a triage aid before reviewing component maps, time courses, and spectra.
