import hashlib
from pymongo import UpdateOne
from database.mongo_client import db
from config import COLLECTION_NAME
from ingestion.embeddings import get_embedding

collection = db[COLLECTION_NAME]

def store_chunks(chunks):
    """Store text chunks with their embeddings into MongoDB (Upsert to prevent duplicates)."""
    operations = []
    for chunk in chunks:
        if chunk.strip():
            # Create a unique MD5 hash for the text to prevent duplicates
            chunk_hash = hashlib.md5(chunk.encode('utf-8')).hexdigest()
            
            # Use upsert to only insert if the text hash doesn't already exist
            operations.append(
                UpdateOne(
                    {"_id": chunk_hash}, 
                    {"$set": {
                        "text": chunk,
                        "embedding": get_embedding(chunk)
                    }}, 
                    upsert=True
                )
            )
            
    if operations:
        result = collection.bulk_write(operations)
        print(f"Upsert complete! New chunks inserted: {result.upserted_count}, Ignored duplicates: {result.matched_count}")
    else:
        print("No chunks to store.")

def clear_collection():
    """Delete all documents in the collection (use before re-ingesting)."""
    result = collection.delete_many({})
    print(f"Deleted {result.deleted_count} documents from collection.")
