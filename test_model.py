import joblib
import pandas as pd
import numpy as np
import os

def find_model(name):
    for root, dirs, files in os.walk("."):
        if name in files:
            return os.path.join(root, name)
    return None

MODEL_NAME = "maintenance_model.pkl"
model_path = find_model(MODEL_NAME)

if not model_path:
    print(f"❌ HATA: '{MODEL_NAME}' bilgisayarda hiçbir klasörde bulunamadı!")
    print("Mevcut klasör içeriği:", os.listdir("."))
else:
    try:
        print(f"📂 Model bulundu: {model_path}")
        model = joblib.load(model_path)
        
        # Test Verisi (Modelin tam olarak beklediği isimler ve hesaplamalar)
        air_k = 350.0
        proc_k = 360.0
        rpm = 2850
        torque = 95.0
        
        # Verileri hazırla
        air_k = 350.0
        proc_k = 360.0
        rpm = 2850
        torque = 95.0
        wear = 250

       # Veriler
        air_k = 350.0
        proc_k = 360.0
        rpm = 2850
        torque = 95.0
        wear = 250
        
        # Eksik kolonları modele göre hesaplayarak ekliyoruz
        test_case = pd.DataFrame([{
            "type": 1, # Genellikle 0:L, 1:M, 2:H olarak encode edilir, 1 deneyelim
            "air_temperature_k": air_k,
            "process_temperature_k": proc_k,
            "rotational_speed_rpm": rpm,
            "torque_nm": torque, 
            "tool_wear_min": wear,
            "temp_diff": proc_k - air_k,
            "power_kw": (torque * rpm) / 9550,
            "wear_torque_impact": wear * torque # Yeni eksik kolon
        }])
        
        # Kolon sırasını garantiye almak için (opsiyonel ama önerilir):
        # test_case = test_case[["air_temperature_k", "process_temperature_k", ...]]

        prediction = model.predict(test_case)
        print(f"\n--- TEST SONUCU ---")
        print(f"Kritik Durum Çıktısı: {prediction}")
        
        if np.sum(prediction) > 0:
            print("🚀 Model arızayı yakalıyor! Sorun bağlantılarda.")
        else:
            print("⚠️ Model hala 0 diyor. Modelin eğitilmesi sorunlu.")

    except Exception as e:
        print(f"❌ Hata: {e}")