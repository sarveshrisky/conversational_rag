from mistralai.client import Mistral
from config import MISTRAL_API_KEY
from search.retriever import retrieve
from database.chat_memory import get_chat_history

client = Mistral(api_key=MISTRAL_API_KEY)

def build_prompt(query, session_id):
    history = get_chat_history(session_id)

    history_text = ""
    for role, content in history:
        history_text += f"{role}: {content}\n"

    docs = retrieve(query)
    context = "\n".join(docs)

    prompt = f"""
You are a helpful AI assistant.

Chat History:
{history_text}

Context:
{context}

User Question:
{query}

Answer clearly:
"""
    return prompt

def get_response(query, session_id):
    prompt = build_prompt(query, session_id)
    
    print("\n[MISTRAL] Sending prompt to Mistral AI (mistral-small)...")
    response = client.chat.complete(
        model="mistral-small",
        messages=[{"role": "user", "content": prompt}]
    )
    
    print("[MISTRAL] Received response from Mistral AI!")
    return response.choices[0].message.content
