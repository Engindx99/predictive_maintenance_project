# 1. Hafif bir Python imajı seçiyoruz
FROM python:3.10-slim

# 2. Uygulama klasörünü oluşturuyoruz
WORKDIR /app

# 3. Önce bağımlılıkları kopyalayıp yüklüyoruz (Cache avantajı için)
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# 4. Projenin tüm dosyalarını kopyalıyoruz
COPY . .

# 5. API'nin çalışacağı portu dışarı açıyoruz
EXPOSE 8000

# 6. Uygulamayı başlatan tetikleyici komut
CMD ["python", "main.py"]