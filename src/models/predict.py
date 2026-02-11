import pandas as pd
import joblib
from pathlib import Path

class MaintenancePredictor:
    def __init__(self):
        self.base_path = Path(__file__).resolve().parent.parent.parent
        self.model_path = self.base_path / "models" / "maintenance_model.pkl"
        
        # Modeli yükle
        if not self.model_path.exists():
            raise FileNotFoundError("Model dosyası bulunamadı! Lütfen önce train_model.py çalıştırın.")
        
        self.model = joblib.load(self.model_path)
        self.target_cols = ['twf', 'hdf', 'pwf', 'osf', 'rnf']

    def _feature_engineering(self, raw_data):
        """Ham veriyi modelin anlayacağı formata dönüştürür."""
        df = raw_data.copy()
        
        # Ordinal Encoding (Type: L, M, H)
        type_mapping = {'L': 0, 'M': 1, 'H': 2}
        df['type'] = df['type'].map(type_mapping)
        
        # Yeni Özellikler
        df['temp_diff'] = df['process_temperature_k'] - df['air_temperature_k']
        df['power_kw'] = (df['rotational_speed_rpm'] * df['torque_nm']) / 9550
        df['wear_torque_impact'] = df['tool_wear_min'] * df['torque_nm']
        
        return df

    def predict(self, sensor_data):
        """Yeni gelen sensör verisi için arıza tahmini yapar."""
        # 1. Veriyi işle
        processed_data = self._feature_engineering(sensor_data)
        
        # 2. Tahmin yap (Olasılıkları al)
        # Çok etiketli olduğu için her sınıfın olasılığını ayrı döner
        probabilities = self.model.predict_proba(processed_data)
        predictions = self.model.predict(processed_data)
        
        results = {}
        for i, col in enumerate(self.target_cols):
            # Arıza olma olasılığı (Sınıf 1)
            prob = probabilities[i][0][1] 
            is_failed = predictions[0][i]
            results[col] = {"alarm": bool(is_failed), "probability": f"%{prob*100:.2f}"}
            
        return results

if __name__ == "__main__":
    # SİMÜLASYON: Fabrikadan yeni bir veri geldiğini varsayalım
    sample_data = pd.DataFrame([{
        'type': 'L',
        'air_temperature_k': 300.1,
        'process_temperature_k': 310.5,
        'rotational_speed_rpm': 1400,
        'torque_nm': 55.2,
        'tool_wear_min': 210
    }])

    predictor = MaintenancePredictor()
    prediction_report = predictor.predict(sample_data)

    print("\n" + "="*40)
    print("CANLI MAKİNE SAĞLIK RAPORU")
    print("="*40)
    
    any_alarm = False
    for fault, info in prediction_report.items():
        status = "🚨 KRİTİK" if info['alarm'] else "✅ NORMAL"
        print(f"{fault.upper():<5}: {status} (Olasılık: {info['probability']})")
        if info['alarm']: any_alarm = True
    
    if any_alarm:
        print("\n[UYARI] Acil bakım ekiplerine haber veriliyor!")
    else:
        print("\n[BİLGİ] Makine stabil çalışıyor.")