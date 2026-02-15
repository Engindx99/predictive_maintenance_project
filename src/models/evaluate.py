import pandas as pd
import joblib
from sklearn.metrics import recall_score, f1_score
from src.utils.logger import get_logger
from src.utils.config_loader import load_config

logger = get_logger("evaluate_model")
config = load_config()

def evaluate_model():
    logger.info("Model değerlendirme süreci başlatıldı (5 Feature)...")

    # 1. Veri ve Model Yükleme
    # config.yaml içinde artifacts -> test_data tanımladığından emin ol
    data_path = config['artifacts']['test_data']
    model_path = config['artifacts']['model_path']
    df = pd.read_csv(data_path)
    model = joblib.load(model_path)

    # 2. X ve y Ayrımı (EĞİTİM KODUYLA BİREBİR AYNI OLMALI)
    target_cols = ['twf', 'hdf', 'pwf', 'osf', 'rnf']
    feature_cols = [
        'air_temperature_k', 
        'process_temperature_k', 
        'rotational_speed_rpm', 
        'torque_nm', 
        'tool_wear_min'
    ]

    # featured_data.csv içindeki küçük harfli kolonları kullanıyoruz
    X_test = df[feature_cols].copy()
    y_test = df[target_cols]

    # 3. Tahmin Yapma
    # Eğitimde .values kullanıldığı için burada da uyum adına kullanıyoruz
    y_pred = model.predict(X_test.values)

    # 4. Detaylı Raporlama
    print("\n" + "="*50)
    print("🎯 MODEL TEST SONUÇLARI (5 KOLON)")
    print("="*50)

    for i, col in enumerate(target_cols):
        recall = recall_score(y_test.iloc[:, i], y_pred[:, i], zero_division=0)
        f1 = f1_score(y_test.iloc[:, i], y_pred[:, i], zero_division=0)
        
        print(f"\n🔍 Arıza: {col.upper()}")
        print(f"Recall: %{recall*100:.2f}")
        print(f"F1-Score: %{f1*100:.2f}")
    
    print("\n" + "="*50)
    logger.info("Değerlendirme tamamlandı.")

if __name__ == "__main__":
    try:
        evaluate_model()
    except Exception as e:
        logger.error(f"Değerlendirme hatası: {str(e)}")