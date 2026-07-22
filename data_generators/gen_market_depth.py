from pathlib import Path

import numpy as np
import pandas as pd


SEED = 42
ROW_COUNT = 1200


def generate_market_depth() -> Path:
    rng = np.random.default_rng(SEED)

    data = {
        "tick_id": range(900000, 900000 + ROW_COUNT),
        "bid_ask_spread": rng.exponential(
            0.02, ROW_COUNT
        ).round(4),
        "order_volume_lots": rng.poisson(100, ROW_COUNT),
        "trade_price": rng.normal(
            450.50, 0.15, ROW_COUNT
        ).round(2),
        "volatility_index": rng.uniform(
            12, 18, ROW_COUNT
        ).round(2),
        "execution_speed_ms": rng.normal(
            5, 0.8, ROW_COUNT
        ).round(3),
    }

    df = pd.DataFrame(data)

    project_root = Path(__file__).resolve().parents[1]
    samples_directory = project_root / "samples"
    samples_directory.mkdir(parents=True, exist_ok=True)

    output_path = samples_directory / "market_depth_testing.csv"
    df.to_csv(output_path, index=False)

    return output_path


if __name__ == "__main__":
    generated_file = generate_market_depth()
    print(f"Generated {generated_file}")