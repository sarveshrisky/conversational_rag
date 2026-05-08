import uuid
from search.chain import get_response
from database.chat_memory import save_message

session_id = str(uuid.uuid4())

print("Conversational RAG Chatbot (Mistral + MongoDB)")
print("Type 'exit' to quit\n")

while True:
    query = input("You: ")

    if query.lower() == "exit":
        break

    save_message(session_id, "user", query)

    response = get_response(query, session_id)

    save_message(session_id, "assistant", response)

    print("Bot:", response)