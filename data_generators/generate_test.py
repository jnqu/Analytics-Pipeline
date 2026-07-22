from pathlib import Path

import numpy as np
import pandas as pd


SEED = 42
ROW_COUNT = 500


def generate_distribution_test() -> Path:
    rng = np.random.default_rng(SEED)
    half = ROW_COUNT // 2

    data = {
        "id": range(1, ROW_COUNT + 1),
        "Reference_No": range(5000, 5000 + ROW_COUNT),
        "Normal_Dist": rng.normal(100, 15, ROW_COUNT),
        "Log_Normal": rng.lognormal(0, 0.5, ROW_COUNT),
        "Uniform_Range": rng.uniform(10, 90, ROW_COUNT),
        "Exponential": rng.exponential(5, ROW_COUNT),
        "Bimodal_Mix": np.concatenate(
            [
                rng.normal(20, 5, half),
                rng.normal(80, 5, ROW_COUNT - half),
            ]
        ),
        "Precision_Floats": rng.normal(0, 0.01, ROW_COUNT),
    }

    df = pd.DataFrame(data)

    project_root = Path(__file__).resolve().parents[1]
    samples_directory = project_root / "samples"
    samples_directory.mkdir(parents=True, exist_ok=True)

    output_path = samples_directory / "testing_sample.csv"
    df.to_csv(output_path, index=False)

    return output_path


if __name__ == "__main__":
    generated_file = generate_distribution_test()
    print(f"Generated {generated_file}")