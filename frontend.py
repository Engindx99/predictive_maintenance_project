import streamlit as st
import requests
import pandas as pd

st.set_page_config(page_title="Makine Sağlık Merkezi", page_icon="🚀", layout="wide")

st.title("🏭 Akıllı Fabrika: Kestirimci Bakım Paneli")
st.markdown("---")

# Yan Menü (Sidebar) - Geçmiş Kayıtlar İçin
st.sidebar.header("Sistem Durumu")
st.sidebar.info("API: Bağlı (Docker)")
st.sidebar.warning("Model: Random Forest v1.0")

# Ana Panel
col1, col2 = st.columns([1, 1])

with col1:
    st.subheader("📊 Sensör Veri Girişi")
    temp = st.slider("Hava Sıcaklığı (°C)", 20.0, 100.0, 30.0)
    proc_temp = st.slider("İşlem Sıcaklığı (°C)", 30.0, 110.0, 40.0)
    rpm = st.number_input("Devir Sayısı (RPM)", 500, 3000, 1500)
    torque = st.slider("Tork (Nm)", 0.0, 100.0, 40.0)
    wear = st.slider("Takım Aşınması (dk)", 0, 300, 50)

with col2:
    st.subheader("🤖 Analiz Sonucu")
    if st.button("Sistemi Analiz Et", use_container_width=True):
        data = {
            "Air_temperature": float(temp)+ 273.15,
            "Process_temperature": float(proc_temp)+ 273.15,
            "Rotational_speed": float(rpm),
            "Torque": float(torque),
            "Tool_wear": float(wear)    
        }
        
        try:
            response = requests.post("http://backend:8000/predict", json=data)
            res = response.json()
            prediction = res.get("prediction") # Bu artık bir liste: [0,0,1,0,0] gibi
            
            # Eğer listenin içinde herhangi bir 1 varsa, makine arızalıdır
            is_failed = any(p == 1 for p in prediction) if isinstance(prediction, list) else (prediction == 1)
            
            if is_failed:
                # Hangi arıza tipinin gerçekleştiğini de gösterebiliriz
                failure_types = ['Takım Aşınması', 'Isı Dağılımı', 'Güç', 'Aşırı Yük', 'Rastgele']
                detected_failures = [failure_types[i] for i, p in enumerate(prediction) if p == 1]
                
                st.error(f"🚨 KRİTİK HATA: {', '.join(detected_failures)} Arızası Bekleniyor!")
                st.metric(label="Sistem Durumu", value="TEHLİKELİ", delta="-90%")
            else:
                st.success("✅ SİSTEM SAĞLIKLI")
                st.metric(label="Sistem Durumu", value="STABİL", delta="100%")
                st.balloons()
                
        except Exception as e:
            st.error(f"Bağlantı koptu! Docker'ı kontrol et. Hata: {e}")

st.markdown("---")
st.caption("Bu panel Docker üzerinde koşan bir FastAPI servisine bağlıdır.")