from __future__ import annotations

import numpy as np
import pandas as pd


def make_demo_components(n_components: int = 20, seed: int = 7) -> pd.DataFrame:
    rng = np.random.default_rng(seed)
    components = pd.DataFrame(
        {
            "component": [f"IC{idx:02d}" for idx in range(n_components)],
            "variance_ratio": rng.uniform(0.01, 0.12, n_components),
            "eog_corr": rng.normal(0.0, 0.14, n_components),
            "emg_corr": rng.normal(0.0, 0.12, n_components),
            "line_noise_ratio": rng.uniform(0.02, 0.28, n_components),
            "high_freq_ratio": rng.uniform(0.05, 0.34, n_components),
            "focal_channel_z": rng.uniform(0.2, 2.6, n_components),
        }
    )
    artifact_templates = [
        (1, {"eog_corr": 0.86, "variance_ratio": 0.20}),
        (4, {"emg_corr": 0.68, "high_freq_ratio": 0.79}),
        (8, {"line_noise_ratio": 0.84}),
        (13, {"focal_channel_z": 5.3}),
    ]
    for index, values in artifact_templates:
        if index < len(components):
            for column, value in values.items():
                components.loc[index, column] = value
    return components

