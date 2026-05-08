import numpy as np
from database.mongo_client import db
from config import COLLECTION_NAME
from ingestion.embeddings import get_embedding

collection = db[COLLECTION_NAME]

def cosine_similarity(a, b):
    return np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b))

def retrieve(query, top_k=3):
    print(f"\n[RETRIEVER] Generating embedding for query: '{query}'")
    query_emb = get_embedding(query)

    docs = list(collection.find())
    print(f"[RETRIEVER] Searching through {len(docs)} documents in MongoDB Atlas...")
    
    scored = []
    for doc in docs:
        score = cosine_similarity(query_emb, doc["embedding"])
        scored.append((score, doc["text"]))

    scored.sort(reverse=True)
    
    top_docs = scored[:top_k]
    print(f"[RETRIEVER] Found top {top_k} matching chunks!")
    for i, (score, text) in enumerate(top_docs):
        print(f"   -> Match {i+1} (Score: {score:.4f}): {text[:60]}...")

    return [text for _, text in top_docs]
