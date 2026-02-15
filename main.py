import uvicorn
from fastapi import FastAPI
from src.models.model_service import MaintenancePredictor 
from src.utils.config_loader import load_config
from src.utils.logger import get_logger

# Logger'ı başlatalım ki API hareketlerini görelim
logger = get_logger("api_main")
config = load_config()

app = FastAPI(title="Kestirimci Bakım API")

# Model servis katmanını başlat
try:
    predictor = MaintenancePredictor() 
    logger.info("API ve Model Servisi başarıyla hazırlandı.")
except Exception as e:
    logger.error(f"Başlatma sırasında hata: {e}")
    raise e

@app.get("/health")
def health_check():
    return {"status": "healthy", "service": "predictive_maintenance"}

@app.post("/predict")
async def get_prediction(data: dict):
    logger.info(f"Tahmin isteği alındı: {data}")
    return predictor.predict(data)

if __name__ == "__main__":
    # Config'den gelen host ve port bilgilerini kullanıyoruz
    uvicorn.run(
        app, 
        host=config['api']['host'], 
        port=config['api']['port']
    )