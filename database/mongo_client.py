import os
from urllib.parse import quote_plus
from pymongo import MongoClient
import certifi
from config import MONGO_URI, DB_NAME

# Use the MONGO_URI from config which loads it from utils/.env
FINAL_URI = MONGO_URI

try:
    client = MongoClient(
        FINAL_URI,
        tlsCAFile=certifi.where(),
        serverSelectionTimeoutMS=5000
    )
except Exception as e:
    print(f"ERROR: MongoDB connection failed: {e}")

db = client[DB_NAME]
