import pandas as pd
import joblib
from pathlib import Path
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.multioutput import MultiOutputClassifier
from sklearn.metrics import classification_report, f1_score, recall_score

def train_model():
    # 1. Veri Yükleme
    base_path = Path(__file__).resolve().parent.parent.parent
    data_path = base_path / "data" / "processed" / "featured_data.csv"
    df = pd.read_csv(data_path)

    # 2. X ve y Ayrımı (Multi-label)
    target_cols = ['twf', 'hdf', 'pwf', 'osf', 'rnf']
    X = df.drop(columns=['machine_failure'] + target_cols)
    y = df[target_cols]

    # 3. Eğitim ve Test Seti
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=df['machine_failure'])

    # 4. Model: Random Forest (Dengelenmiş Ağırlıklarla)
    # class_weight='balanced_subsample' arızalara ekstra ağırlık verir
    rf = RandomForestClassifier(
        n_estimators=200, 
        max_depth=15,
        class_weight='balanced_subsample', 
        random_state=42
    )
    
    multi_model = MultiOutputClassifier(rf, n_jobs=-1)

    # 5. Eğitim
    print("Model eğitiliyor (Recall Odaklı)...")
    multi_model.fit(X_train, y_train)

    # 6. Profesyonel Değerlendirme
    y_pred = multi_model.predict(X_test)
    
    print("\n" + "="*50)
    print("PROFESYONEL MODEL PERFORMANS ANALİZİ")
    print("="*50)

    for i, col in enumerate(target_cols):
        # Sadece 1 (Arıza) sınıfı için metriklere odaklanıyoruz
        recall = recall_score(y_test.iloc[:, i], y_pred[:, i])
        f1 = f1_score(y_test.iloc[:, i], y_pred[:, i])
        
        print(f"\n>>> Arıza Türü: {col.upper()}")
        print(f"    Gerçek Arızaları Yakalama Oranı (Recall): %{recall*100:.2f}")
        print(f"    Genel Başarı Dengesi (F1-Score): %{f1*100:.2f}")
        
        # Detaylı rapor (precision, recall, f1)
        print("-" * 30)
        print(classification_report(y_test.iloc[:, i], y_pred[:, i]))

    # 7. Kaydet
    model_save_path = base_path / "models" / "maintenance_model.pkl"
    joblib.dump(multi_model, model_save_path)
    print(f"\nModel kaydedildi: {model_save_path}")

if __name__ == "__main__":
    train_model()