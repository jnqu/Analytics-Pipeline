from pathlib import Path

import numpy as np
import pandas as pd


SEED = 42
ROW_COUNT = 700


def generate_radiology_system_logs() -> Path:
    rng = np.random.default_rng(SEED)

    data = {
        "study_instance_id": range(10001, 10001 + ROW_COUNT),
        "image_file_size_mb": rng.normal(
            150, 40, ROW_COUNT
        ).round(1),
        "processing_latency_sec": rng.gamma(
            2, 5, ROW_COUNT
        ).round(2),
        "transfer_speed_mbps": rng.uniform(
            50, 200, ROW_COUNT
        ).round(1),
        "cpu_usage_pct": rng.beta(
            5, 2, ROW_COUNT
        ) * 100,
        "error_flag_count": rng.poisson(
            0.1, ROW_COUNT
        ),
    }

    df = pd.DataFrame(data)

    project_root = Path(__file__).resolve().parents[1]
    samples_directory = project_root / "samples"
    samples_directory.mkdir(parents=True, exist_ok=True)

    output_path = samples_directory / "radiology_system_logs.csv"
    df.to_csv(output_path, index=False)

    return output_path


if __name__ == "__main__":
    generated_file = generate_radiology_system_logs()
    print(f"Generated {generated_file}")