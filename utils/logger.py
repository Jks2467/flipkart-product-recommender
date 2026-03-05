import logging
import os
from datetime import datetime

LOGS_DIR = 'logs'

os.makedirs(LOGS_DIR, exist_ok=True)

LOG_FILE = os.path.join(LOGS_DIR, f"log_info_{datetime.now().strftime("%Y-%b-%d")}.log")

format = "%(asctime)s - %(levelname)s - %(message)s"

logging.basicConfig(
    filename=LOG_FILE,
    format=format,
    level=logging.INFO
)

def get_logger(name):
    logger = logging.getLogger(name)
    logger.setLevel(logging.info)
    return logger