import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
from pathlib import Path

def run_eda():
    # 1. Veri Yolunu Belirle (src içinden data/processed'a gider)
    base_path = Path(__file__).resolve().parent.parent
    data_path = base_path / "data" / "processed" / "cleaned_data.csv"
    
    if not data_path.exists():
        print(f"Hata: {data_path} bulunamadı! Önce data_preprocessing.py çalışmalı.")
        return

    df = pd.read_csv(data_path)

    # 2. Temel İstatistik Analizi
    print("\n--- Veri Seti Özeti ---")
    print(df.info())
    
    # 3. Hedef Değişken Analizi (Arıza Durumu)
    failure_counts = df['machine_failure'].value_counts()
    failure_rate = df['machine_failure'].mean() * 100
    print(f"\nArıza Sayısı: {failure_counts[1]}")
    print(f"Sağlam Sayısı: {failure_counts[0]}")
    print(f"Arıza Oranı: %{failure_rate:.2f}")

    # 4. Görselleştirme (Grafikler pencere olarak açılır)
    sns.set_theme(style="whitegrid")
    
    # Korelasyon Matrisi
    plt.figure(figsize=(12, 8))
    numeric_df = df.select_dtypes(include=['float64', 'int64'])
    sns.heatmap(numeric_df.corr(), annot=True, cmap='RdYlGn', fmt='.2f')
    plt.title("Sensörler ve Arıza Arasındaki Korelasyon")
    
    plt.show() # Grafiği ekrana basar

if __name__ == "__main__":
    run_eda()