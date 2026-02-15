import yaml
import os

def load_config(config_path="configs/config.yaml"):
    """YAML formatındaki konfigürasyon dosyasını yükler."""
    if not os.path.exists(config_path):
        raise FileNotFoundError(f"Config dosyası bulunamadı: {config_path}")
        
    with open(config_path, "r") as f:
        return yaml.safe_load(f)