import logging
import os

def get_logger(module_name):
    """Standart bir loglama yapısı oluşturur."""
    logger = logging.getLogger(module_name)
    logger.setLevel(logging.INFO)
    
    if not os.path.exists("logs"):
        os.makedirs("logs")
        
    formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
    
    # Dosyaya yazma
    file_handler = logging.FileHandler("logs/app.log")
    file_handler.setFormatter(formatter)
    
    # Konsola yazma (Terminalde görmek için)
    console_handler = logging.StreamHandler()
    console_handler.setFormatter(formatter)
    
    if not logger.handlers:
        logger.addHandler(file_handler)
        logger.addHandler(console_handler)
        
    return logger