from database.mongo_client import db
from config import CHAT_COLLECTION

collection = db[CHAT_COLLECTION]

def save_message(session_id, role, content):
    collection.insert_one({
        "session_id": session_id,
        "role": role,
        "content": content
    })

def get_chat_history(session_id):
    chats = collection.find({"session_id": session_id})
    return [(c["role"], c["content"]) for c in chats]
