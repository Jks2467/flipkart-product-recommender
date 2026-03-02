import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    LLM_URI = os.getenv('LLM_URI')
    LLM_MODEL = os.getenv('LLM_MODEL')
    EMBEDDING_MODEL = os.getenv('EMBEDDING_MODEL')
    DATABASE_NAME = os.getenv('DATABASE_NAME')
    DB_USERNAME = os.getenv('DB_USERNAME')
    DB_PASSWORD = os.getenv('DB_PASSWORD')

    