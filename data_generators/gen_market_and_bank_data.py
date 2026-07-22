from pathlib import Path

import numpy as np
import pandas as pd


SEED = 42
MARKET_ROW_COUNT = 500
LOAN_ROW_COUNT = 1000


def generate_market_and_bank_data() -> tuple[Path, Path]:
    rng = np.random.default_rng(SEED)

    market_data = {
        "id": range(1, MARKET_ROW_COUNT + 1),
        "stock_price": rng.normal(150, 15, MARKET_ROW_COUNT).round(2),
        "volume": rng.poisson(3000, MARKET_ROW_COUNT),
        "volatility": rng.uniform(10, 25, MARKET_ROW_COUNT).round(2),
        "sentiment_score": (
            rng.normal(0.5, 0.2, MARKET_ROW_COUNT)
            .clip(0, 1)
            .round(3)
        ),
    }

    loan_data = {
        "id": range(1, LOAN_ROW_COUNT + 1),
        "credit_score": rng.integers(580, 850, LOAN_ROW_COUNT),
        "annual_income": rng.normal(
            75000, 20000, LOAN_ROW_COUNT
        ).round(0),
        "loan_amount": rng.gamma(
            5, 5000, LOAN_ROW_COUNT
        ).round(0),
        "interest_rate": rng.uniform(
            3.5, 12.0, LOAN_ROW_COUNT
        ).round(2),
    }

    project_root = Path(__file__).resolve().parents[1]
    samples_directory = project_root / "samples"
    samples_directory.mkdir(parents=True, exist_ok=True)

    market_output = samples_directory / "large_market_data_500.csv"
    loan_output = samples_directory / "large_loan_data_1000.csv"

    pd.DataFrame(market_data).to_csv(market_output, index=False)
    pd.DataFrame(loan_data).to_csv(loan_output, index=False)

    return market_output, loan_output


if __name__ == "__main__":
    market_file, loan_file = generate_market_and_bank_data()
    print(f"Generated {market_file}")
    print(f"Generated {loan_file}")