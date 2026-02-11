import pandas as pd
from pathlib import Path

def build_features():
    # 1. Yolları Tanımla
    base_path = Path(__file__).resolve().parent.parent.parent
    input_path = base_path / "data/processed/cleaned_data.csv"
    output_path = base_path / "data/processed/featured_data.csv"
    
    if not input_path.exists():
        print("Hata: Temizlenmiş veri bulunamadı!")
        return

    df = pd.read_csv(input_path)

    # 2. Ordinal Encoding (L=0, M=1, H=2)
    type_mapping = {'L': 0, 'M': 1, 'H': 2}
    df['type'] = df['type'].map(type_mapping)

    # 3. Yeni Mühendislik Özellikleri (Domain Knowledge)
    # Sıcaklık Farkı
    df['temp_diff'] = df['process_temperature_k'] - df['air_temperature_k']
    
    # Güç Hesabı (Power)
    df['power_kw'] = (df['rotational_speed_rpm'] * df['torque_nm']) / 9550
    
    # Aşınma x Tork Etkisi
    df['wear_torque_impact'] = df['tool_wear_min'] * df['torque_nm']

    # 4. Kaydet
    # Model eğitimi sırasında 'machine_failure'ı ve gereksiz etiketleri droplayacağız 
    # ama dosyada şimdilik hepsi kalsın.
    df.to_csv(output_path, index=False)
    print(f"Özellik mühendisliği tamamlandı ve kaydedildi: {output_path}")
    return df

if __name__ == "__main__":
    build_features()