from pathlib import Path

import numpy as np
import pandas as pd


SEED = 42
ROW_COUNT = 800


def generate_quant_portfolio_stats() -> Path:
    rng = np.random.default_rng(SEED)

    data = {
        "portfolio_id": range(1, ROW_COUNT + 1),
        "daily_return_pct": rng.normal(
            0.05, 1.2, ROW_COUNT
        ).round(3),
        "sharpe_ratio": rng.normal(
            1.5, 0.5, ROW_COUNT
        ).round(2),
        "value_at_risk_var": rng.exponential(
            2500, ROW_COUNT
        ).round(0),
        "beta_to_benchmark": rng.uniform(
            0.5, 1.8, ROW_COUNT
        ).round(2),
        "max_drawdown_pct": rng.beta(
            2, 10, ROW_COUNT
        ) * 50,
    }

    df = pd.DataFrame(data)

    project_root = Path(__file__).resolve().parents[1]
    samples_directory = project_root / "samples"
    samples_directory.mkdir(parents=True, exist_ok=True)

    output_path = samples_directory / "quant_portfolio_stats.csv"
    df.to_csv(output_path, index=False)

    return output_path


if __name__ == "__main__":
    generated_file = generate_quant_portfolio_stats()
    print(f"Generated {generated_file}")