from pathlib import Path

import pandas as pd


DATASET = Path(__file__).resolve().parents[1] / "Datasets" / "practice_data.csv"


def main():
    df = pd.read_csv(DATASET)
    print("Natural Language Processing")
    print("=" * 40)
    print("Rows:", len(df))
    print("Columns:", list(df.columns))
    print()
    print(df.head())


if __name__ == "__main__":
    main()

