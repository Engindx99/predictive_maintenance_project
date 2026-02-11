import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import joblib
from pathlib import Path

def explain_model():
    base_path = Path(__file__).resolve().parent.parent.parent
    model_path = base_path / "models" / "maintenance_model.pkl"
    data_path = base_path / "data" / "processed" / "featured_data.csv"
    
    # Modeli ve veri sütunlarını yükle
    model = joblib.load(model_path)
    df = pd.read_csv(data_path)
    
    # Modelin kullandığı X sütunlarını belirle
    target_cols = ['twf', 'hdf', 'pwf', 'osf', 'rnf']
    feature_names = df.drop(columns=['machine_failure'] + target_cols).columns
    
    # Çok etiketli modelde her etiket için ayrı önem derecesi vardır
    # Biz OSF (Aşırı Yükleme) için olanı inceleyelim
    # multi_model.estimators_[3] OSF'ye denk gelir
    osf_model = model.estimators_[3]
    importances = osf_model.feature_importances_
    
    # Görselleştirme
    plt.figure(figsize=(10, 6))
    feat_importances = pd.Series(importances, index=feature_names)
    feat_importances.nlargest(10).plot(kind='barh', color='salmon')
    plt.title("OSF (Aşırı Yükleme) Arızasını Tetikleyen En Önemli Özellikler")
    plt.xlabel("Önem Derecesi")
    
    # Raporu kaydet
    report_path = base_path / "reports" / "feature_importance_osf.png"
    plt.tight_layout()
    plt.savefig(report_path)
    print(f"\nAnaliz raporu kaydedildi: {report_path}")
    plt.show()

if __name__ == "__main__":
    explain_model()