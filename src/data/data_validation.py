import pandas as pd
from pathlib import Path

# Dosyanın bulunduğu yerden 2 kat yukarı çıkıp data/raw klasörüne gider
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_PATH = BASE_DIR / "data" / "raw" / "ai4i2020.csv"

def load_data():
    return pd.read_csv(DATA_PATH)
    
    if not file_path.exists():
        print(f"Hata: Veri dosyası bulunamadı! Yol: {file_path}")
        return None
    
    return pd.read_csv(file_path)

def validate_data(df):
    if df is None:
        return
    print("Shape:", df.shape)
    print("\nMissing values:")
    print(df.isnull().sum())
    print("\nData types:")
    print(df.dtypes)
    print("\nTarget distribution:")
    # Sütun isminde boşluk olabilir, CSV'deki tam ismi kontrol et
    print(df["Machine failure"].value_counts(normalize=True))

if __name__ == "__main__":
    df = load_data()
    validate_data(df)

    