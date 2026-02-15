import streamlit as st
import requests
import json

st.set_page_config(page_title="Makine Sağlık Merkezi", layout="wide")

st.title("🏭 Akıllı Bakım Tahmin Paneli")
st.write("Sensör verilerini girerek makine durumunu anlık kontrol edin.")

# Kullanıcı Giriş Alanları
col1, col2 = st.columns(2)

with col1:
    air_temp = st.number_input("Hava Sıcaklığı (°C)", value=25.0)
    proc_temp = st.number_input("İşlem Sıcaklığı (°C)", value=35.0)
    speed = st.number_input("Dönüş Hızı (RPM)", value=1500)

with col2:
    torque = st.number_input("Tork (Nm)", value=40.0)
    wear = st.number_input("Takım Aşınması (min)", value=0)

if st.button("Analiz Et"):
    # API'ye gidecek veri paketi
    # ÖNEMLİ: API'ye gönderirken Kelvin dönüşümü burada veya API'de yapılmalı
    payload = {
        "Air_temperature": air_temp + 273.15,
        "Process_temperature": proc_temp + 273.15,
        "Rotational_speed": speed,
        "Torque": torque,
        "Tool_wear": wear
    }

    try:
        # Docker içinde çalıştığı için 'machine-health-api' ismini kullanıyoruz
        response = requests.post("http://machine-health-api:8000/predict", json=payload)
        prediction = response.json().get("prediction")

        # Sonuç Değerlendirme
        # Listede herhangi bir 1 varsa arıza tetiklenir
        if any(p == 1 for p in prediction):
            st.error("🚨 KRİTİK DURUM: Makine Arızası Tespit Edildi!")
            
            target_names = ['Takım Aşınması (TWF)', 'Isı Tahliye (HDF)', 'Güç (PWF)', 'Aşırı Yük (OSF)', 'Rastgele (RNF)']
            for i, val in enumerate(prediction):
                if val == 1:
                    st.warning(f"Tespit Edilen Arıza Tipi: {target_names[i]}")
        else:
            st.success("✅ Sistem Normal: Makine Sağlıklı Çalışıyor.")

    except Exception as e:
        st.error(f"API Bağlantı Hatası: {e}")