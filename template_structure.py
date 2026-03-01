import os
from pathlib import Path # For handling file paths robustly
import logging

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

# project_name = 'backend'

list_of_files = [
    ".github/workflows/.gitkeep",
    f"flipkart/__init__.py",
    f"flipkart/rag_agent.py",
    f"flipkart/config.py",
    f"flipkart/data_ingestion.py",
    f"flipkart/data_converter.py",
    f"frontend/static/style.css",
    f"frontend/templates/index.html",
    f"grafana/empty.txt",
    f"prometheus/empty.txt",
    f"utils/__init__.py",
    f"utils/logger.py",
    f"utils/custom_exception.py",
    "config.yaml",
    "setup.py",
    "app.py"
]


# Loop through the list of files
for filepath in list_of_files:
    filepath = Path(filepath)
    filedir, filename = os.path.split(filepath)
    
    # Create directory if it does not exist
    if filedir !="":
        os.makedirs (filedir, exist_ok=True)
        logging.info(f"Creating directory: {filedir} for the file: {filename}")
    
    # Create empty file if it does not exist
    if (not os.path.exists(filepath)) or (os.path.getsize(filepath) == 0):
        with open(filepath, "w") as f:
            pass
            logging.info(f"Creating empty file: {filepath}")
    else:
        logging.info(f" {filename} is already exists")