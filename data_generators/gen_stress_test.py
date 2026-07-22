from pathlib import Path

import numpy as np
import pandas as pd


SEED = 42
ROW_COUNT = 100


def generate_stress_test() -> Path:
    rng = np.random.default_rng(SEED)

    data = {
        "Trade_ID": range(1000, 1000 + ROW_COUNT),
        "Execution_Latency_ms": rng.uniform(0.1, 5.0, ROW_COUNT),
        "Order_Volume": rng.integers(1, 5000, ROW_COUNT),
        "Price_Volatility": rng.normal(0.02, 0.01, ROW_COUNT),
        "System_Heat_Index": rng.uniform(30, 85, ROW_COUNT),
    }
    df = pd.DataFrame(data)

    missing_count = ROW_COUNT // 10
    latency_missing_rows = rng.choice(
        df.index, size=missing_count, replace=False
    )
    heat_missing_rows = rng.choice(
        df.index, size=missing_count, replace=False
    )
    df.loc[latency_missing_rows, "Execution_Latency_ms"] = np.nan
    df.loc[heat_missing_rows, "System_Heat_Index"] = np.nan

    df.at[5, "Price_Volatility"] = 0.5
    df.at[50, "Order_Volume"] = 100000

    project_root = Path(__file__).resolve().parents[1]
    samples_directory = project_root / "samples"
    samples_directory.mkdir(parents=True, exist_ok=True)
    output_path = samples_directory / "complex_stress_test.csv"
    df.to_csv(output_path, index=False)

    return output_path


if __name__ == "__main__":
    generated_file = generate_stress_test()
    print(f"Generated {generated_file}")
