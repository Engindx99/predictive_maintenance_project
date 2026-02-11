import pandas as pd
from pathlib import Path

def load_raw_data():
    data_path = Path("data/raw/ai4i2020.csv")
    df = pd.read_csv(data_path)
    return df


if __name__ == "__main__":
    df = load_raw_data()
    print("Data shape:", df.shape)
    print("\nColumns:")
    print(df.columns)
    print("\nFirst rows:")
    print(df.head())
