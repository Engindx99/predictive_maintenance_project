import pandas as pd
import joblib
from src.utils.logger import get_logger
from src.utils.config_loader import load_config

logger = get_logger("model_predictor")
config = load_config()

class MaintenancePredictor:
    def __init__(self):
        # Yolları config'den alıyoruz
        self.model_path = config['artifacts']['model_path']
        self.target_cols = ['twf', 'hdf', 'pwf', 'osf', 'rnf']
        self.model = self._load_model()

    def _load_model(self):
        try:
            model = joblib.load(self.model_path)
            logger.info(f"Model başarıyla yüklendi: {self.model_path}")
            return model
        except Exception as e:
            logger.error(f"Model yüklenirken hata: {e}")
            raise

    def _feature_engineering(self, df):
        """Modelin beklediği türetilmiş özellikleri hesaplar"""
        # 1. Sıcaklık Farkı
        df['temp_diff'] = df['process_temperature_k'] - df['air_temperature_k']
        
        # 2. Güç Hesaplaması (kW)
        df['power_kw'] = (df['rotational_speed_rpm'] * df['torque_nm']) / 9550
        
        # 3. Aşınma ve Tork Etkisi
        df['wear_torque_impact'] = df['tool_wear_min'] * df['torque_nm']
        
        # 4. Type Mapping (Kategorik veriyi sayısallaştırma)
        # Eğer veri gelmezse varsayılan olarak 1 (Medium) ata
        type_mapping = {'L': 0, 'M': 1, 'H': 2}
        if df['type'].dtype == object:
            df['type'] = df['type'].map(type_mapping).fillna(1)
            
        return df

    def predict(self, sensor_data_dict):
        try:
            # 1. Giriş verilerini al ve float yap
            # Loglarda Kelvin (380+) geldiğini gördüğümüz için dönüşüm eklemiyoruz
            mapped_data = {
                "air_temperature_k": float(sensor_data_dict.get("Air_temperature")),
                "process_temperature_k": float(sensor_data_dict.get("Process_temperature")),
                "rotational_speed_rpm": float(sensor_data_dict.get("Rotational_speed")),
                "torque_nm": float(sensor_data_dict.get("Torque")),
                "tool_wear_min": float(sensor_data_dict.get("Tool_wear"))
            }

            # 2. DataFrame oluştur
            df = pd.DataFrame([mapped_data])
            
            # 3. Sıralama (Eğitimdekiyle birebir aynı: air, process, rotational, torque, tool)
            feature_order = [
                'air_temperature_k', 'process_temperature_k', 
                'rotational_speed_rpm', 'torque_nm', 'tool_wear_min'
            ]
            processed_data = df[feature_order]

            # 4. Tahmin (.values kullanarak her türlü isim hatasını önlüyoruz)
            prediction = self.model.predict(processed_data.values)
            
            # Debug için terminale basalım
            logger.info(f"Yeni Model Tahmini: {prediction.tolist()[0]}")
            
            return {"prediction": prediction.tolist()[0]}

        except Exception as e:
            logger.error(f"Tahmin hatası: {str(e)}")
            return {"error": str(e)}