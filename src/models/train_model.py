import pandas as pd
import joblib
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.multioutput import MultiOutputClassifier
from sklearn.metrics import f1_score, recall_score
from src.utils.logger import get_logger
from src.utils.config_loader import load_config

# Kurulumlar
logger = get_logger("train_model")
config = load_config()

def train_model():
    logger.info("Eğitim süreci başlatıldı (Sadece 5 Feature)...")

    # 1. Veri Yükleme
    data_path = config['artifacts']['train_data']
    df = pd.read_csv(data_path)
    logger.info(f"Veri yüklendi: {data_path}")

    # 2. Sadece 5 temel feature ve Hedefler
    feature_cols = [
        'air_temperature_k', 
        'process_temperature_k', 
        'rotational_speed_rpm', 
        'torque_nm', 
        'tool_wear_min'
    ]
    target_cols = ['twf', 'hdf', 'pwf', 'osf', 'rnf']
    
    X = df[feature_cols].copy()
    y = df[target_cols]

    # 3. Eğitim ve Test Seti Ayrımı
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, 
        test_size=config['training']['test_size'], 
        random_state=config['training']['random_state'],
        stratify=df['machine_failure']
    )

    # 4. Model Kurulumu
    rf = RandomForestClassifier(
        n_estimators=config['training']['n_estimators'], 
        max_depth=15, 
        class_weight='balanced_subsample', 
        random_state=config['training']['random_state']
    )
    
    multi_model = MultiOutputClassifier(rf, n_jobs=-1)

    # 5. Eğitim
    logger.info("Model eğitiliyor...")
    multi_model.fit(X_train, y_train)

    # 6. Değerlendirme
    y_pred = multi_model.predict(X_test)
    
    logger.info("Performans analizi tamamlandı.")
    for i, col in enumerate(target_cols):
        recall = recall_score(y_test.iloc[:, i], y_pred[:, i])
        f1 = f1_score(y_test.iloc[:, i], y_pred[:, i])
        msg = f"Arıza: {col.upper()} | Recall: %{recall*100:.2f} | F1: %{f1*100:.2f}"
        print(msg) 
        logger.info(msg)

    # 7. Kaydet
    save_path = config['artifacts']['model_path']
    joblib.dump(multi_model, save_path)
    logger.info(f"Model başarıyla kaydedildi: {save_path}")

if __name__ == "__main__":
    try:
        train_model()
    except Exception as e:
        logger.error(f"Eğitim sırasında bir hata oluştu: {str(e)}")
        import traceback
        print(traceback.format_exc())