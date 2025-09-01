# config.py
import os

VERIFY_TOKEN = os.getenv("VERIFY_TOKEN", "dev-verify")
WHATSAPP_TOKEN = os.getenv("WHATSAPP_TOKEN", "")
PHONE_NUMBER_ID = os.getenv("PHONE_NUMBER_ID", "")
XAI_API_KEY = os.getenv("XAI_API_KEY", "")
MODEL_NAME = os.getenv("MODEL_NAME", "grok-2")

DATABASE_URL = os.getenv("DATABASE_URL", "postgresql+psycopg2://bot:bot@db:5432/bot")
CHROMA_DIR = os.getenv("CHROMA_DIR", "/data/chroma")

ALIVEE_API_URL = os.getenv("ALIVEE_API_URL", "http://alivee.local/api")
ALIVEE_API_TOKEN = os.getenv("ALIVEE_API_TOKEN", "")
