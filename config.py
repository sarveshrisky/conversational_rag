import os
from dotenv import load_dotenv

# Load environment variables from utils/.env
load_dotenv(dotenv_path="utils/.env")

MISTRAL_API_KEY = os.getenv("MISTRAL_API_KEY")
MONGO_URI = os.getenv("MONGO_URI")
DB_NAME = os.getenv("DB_NAME", "conversational_rag_db")
COLLECTION_NAME = os.getenv("COLLECTION_NAME", "vector_store")
CHAT_COLLECTION = os.getenv("CHAT_COLLECTION", "chat_history")