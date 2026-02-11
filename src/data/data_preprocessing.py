import pandas as pd
from pathlib import Path

def clean_column_names(df):
    """Sütun isimlerini teknik analize uygun hale getirir."""
    df.columns = [
        col.replace(" [K]", "_k")
           .replace(" [Nm]", "_nm")
           .replace(" [rpm]", "_rpm")
           .replace(" [min]", "_min")
           .replace(" ", "_")
           .lower() 
        for col in df.columns
    ]
    return df

def preprocess_data():
    # Proje kök dizinini bul
    base_path = Path(__file__).resolve().parent.parent
    raw_data_path = base_path / "data/raw/ai4i2020.csv"
    processed_path = base_path / "data/processed/cleaned_data.csv"

    # 1. Veriyi Yükle
    df = pd.read_csv(raw_data_path)

    # 2. Gereksiz Sütunları At (UDI ve Product ID model için anlamsızdır)
    df = df.drop(columns=['UDI', 'Product ID'])

    # 3. İsimleri Düzenle
    df = clean_column_names(df)

    # 4. Temizlenmiş veriyi kaydet
    df.to_csv(processed_path, index=False)
    print(f"Veri başarıyla temizlendi ve kaydedildi: {processed_path}")
    return df

if __name__ == "__main__":
    df_cleaned = preprocess_data()
    print("\nYeni Sütun İsimleri:")
    print(df_cleaned.columns.tolist())