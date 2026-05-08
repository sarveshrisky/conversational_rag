# 🤖 Conversational RAG Chatbot

An advanced Retrieval-Augmented Generation (RAG) chatbot built with **Mistral AI**, **MongoDB Atlas (Vector Search)**, and **Streamlit**. This application allows you to upload PDFs (specifically Madras High Court judgments), ingest them into a vector database, and have a natural conversation with the data.

---

## 🚀 Quick Start Guide

### 1. Prerequisites
*   **Python 3.11** (Highly recommended for stability with ML libraries).
*   **MongoDB Atlas Account**: You need a cluster with a database user.
*   **Mistral AI API Key**: Get one from [console.mistral.ai](https://console.mistral.ai/).

### 2. Installation
Clone the repository and set up your virtual environment:
```bash
# Create virtual environment
python -m venv .venv

# Activate it (Windows)
.\.venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### 3. Configuration
Create a folder named `utils/` and inside it, create a file named `.env`. Add your credentials:
```env
MISTRAL_API_KEY=your_mistral_key_here
MONGO_URI=mongodb+srv://your_user:your_pass@cluster.mongodb.net/conversational_rag_db?tlsInsecure=true
DB_NAME=conversational_rag_db
COLLECTION_NAME=vector_store
CHAT_COLLECTION=chat_history
```

---

## 🛠️ Running the Application

### Step 1: Ingest Your Data
Place your PDF files in the `data/` folder. Then, run the ingestion script to process the documents and store them in MongoDB:
```bash
python main.py
```
*This script will handle chunking, embedding generation, and duplicate prevention (using MD5 hashing).*

### Step 2: Start the Chatbot
Launch the Streamlit frontend to start asking questions:
```bash
python streamlit_app.py
```
*The app will automatically open in your browser at `http://localhost:8501`.*

---

---

## 📂 Project Structure: What is What?

This project follows a modular architecture to keep the code organized and scalable.

### 🏠 Root Files
*   **`main.py`**: The entry point for the **Ingestion Pipeline**. Run this script to process your PDFs and populate the database.
*   **`streamlit_app.py`**: The entry point for the **Search Pipeline**. This runs the web interface where you chat with your documents.
*   **`config.py`**: Central configuration script that loads all environment variables and exports them for use throughout the app.
*   **`requirements.txt`**: Lists all the Python libraries (Streamlit, Pymongo, Mistral, etc.) required to run the project.

### 🗄️ `database/` - Connection & Memory
*   **`mongo_client.py`**: Manages the connection to MongoDB Atlas. It handles security parameters like SSL/TLS specifically for Windows users.
*   **`chat_memory.py`**: Logic for saving and retrieving chat sessions. This ensures the chatbot remembers the context of your current conversation.

### 📥 `ingestion/` - Data Processing
*   **`loader.py`**: Responsible for reading PDF files and splitting the text into smaller, overlapping "chunks" for the AI to process.
*   **`embeddings.py`**: Contains the logic to turn text chunks into mathematical vectors (embeddings) using the `all-MiniLM-L6-v2` model.
*   **`storage.py`**: Handles the storage of chunks and embeddings into MongoDB. It includes **Upsert logic** based on MD5 hashes to prevent duplicate data.

### 🔍 `search/` - Retrieval & RAG Logic
*   **`retriever.py`**: The core search engine. It performs **Vector Similarity Search** in MongoDB Atlas to find the best matching documents for your question.
*   **`chain.py`**: The orchestration layer. It combines the retrieved context, chat history, and the user's question into a prompt for the **Mistral AI** model.

### 📦 Other Folders
*   **`utils/`**: Contains your sensitive `.env` file (API keys and database credentials).
*   **`data/`**: The storage folder for your source PDF documents.
*   **`chunkings/`**: A local cache folder where the system saves `.txt` versions of your document chunks for quick verification.
*   **`.venv/`**: Your local Python virtual environment (hidden folder).

---
Conversational RAG Architecture: From Scratch to Advanced
You have successfully built an advanced, end-to-end Conversational Retrieval-Augmented Generation (RAG) application! Here is a complete breakdown of the system, including why we used each specific file in your project.

📂 File-by-File Breakdown: Why We Used Them
🎨 The Frontend & Entry Points
streamlit_app.py: The heart of your user interface. We used this to build the chat window, handle user inputs, and display the AI's responses in a beautiful, interactive way.
main.py: The master switch for your data. We use this script to start the "Ingestion Pipeline"—it scans your data/ folder and coordinates the loading, chunking, and saving process.
⚙️ Configuration & Security
config.py: A central hub that loads settings. It reads your secrets from the .env file and makes them available to the rest of the application. This keeps your code clean and organized.
utils/.env: The "Safe Box." This is where we store your private Mistral API key and MongoDB connection string. We keep this separate from the code for security.
🗄️ The Database Layer (database/)
mongo_client.py: The "Bridge." This file handles the actual connection to MongoDB Atlas. It ensures we connect securely (handling Windows SSL issues) and exports the database object for everyone else to use.
chat_memory.py: The "Librarian." This file manages your conversation history. It saves your messages and the AI's replies to MongoDB so that the chatbot can "remember" what you said earlier in the session.
📥 The Ingestion Layer (ingestion/)
loader.py: The "Reader." This file takes your PDFs and uses pypdf to extract the text. It then intelligently breaks that text into smaller chunks so the AI doesn't get overwhelmed.
embeddings.py: The "Translator." This file uses the sentence-transformers model to turn your English text into a list of numbers (vectors) that represent the meaning of the text.
storage.py: The "Vault Keeper." This file takes those text chunks and embeddings and saves them into MongoDB. It includes advanced "Upsert" logic to prevent duplicates if you run it multiple times.
🔍 The Search Layer (search/)
retriever.py: The "Search Engine." When you ask a question, this file calculates "Cosine Similarity" to find which saved chunks in MongoDB are mathematically most similar to your question.
chain.py: The "Orchestrator." This is the brains of the operation. it gathers the top matching chunks, fetches your chat history, builds a master prompt, and sends it all to Mistral AI to get the final answer.
🏗️ 1. Architecture Overview
Your application is split into two primary pipelines:

The Ingestion Pipeline (main.py): Takes raw PDFs, turns them into numbers (embeddings), and saves them to a database.
The Search Pipeline (streamlit_app.py): Takes user questions, searches the database for relevant data, and asks an AI to answer.
📄 2. Data Ingestion (The Backend)
Before you can chat, your AI needs to "read" your documents. This happens when you run python main.py.

A. Document Parsing
The system reads your Madras High Court PDFs from the data/ folder and breaks them down into small, digestible paragraphs called "Chunks".

B. Embedding Generation (ingestion/embeddings.py)
Computers don't understand English, but they understand math. Your code uses a free, local AI model (all-MiniLM-L6-v2) to read each chunk and map its meaning onto a 384-dimensional mathematical graph. This generates an array of 384 numbers known as an Embedding.

C. MongoDB Atlas Storage (ingestion/storage.py)
Your code then connects to MongoDB Atlas. It saves both the raw text chunk and its 384-number embedding into the database.

TIP

Advanced Feature: Your code uses Cryptographic Hashing (MD5). Before saving a chunk, it calculates a unique digital fingerprint for the text. If you run the script twice, MongoDB checks the fingerprint and ignores duplicates, ensuring your database stays clean!

💬 3. The Search & Chat Pipeline (The Frontend)
When you run python streamlit_app.py, the user interface launches. Here is what happens the moment you type a question:

A. Question Embedding
You ask: "What is the date of the judgment?" The same local AI model takes your question and turns it into its own 384-number embedding.

B. Vector Search (search/retriever.py)
Your app connects to MongoDB Atlas. It takes the numbers from your question and compares them against the numbers of all the chunks in your database. It uses a mathematical formula called Cosine Similarity to calculate which chunks are physically closest to your question on the 384-dimensional graph. It instantly grabs the top matching chunks.

C. Context Building (search/chain.py)
Your app grabs your Chat History from the database (so the AI remembers what you talked about earlier) and combines it with the matching chunks from the vector search.

D. LLM Generation (Mistral AI)
Your app sends a giant, hidden prompt to the Mistral AI API that looks like this: "You are a helpful assistant. Here is what the user said previously. Here are several paragraphs from the official court document. Using ONLY this information, answer the user's question."

Mistral reads the context, generates a beautiful, human-sounding response, and streams it back to your Streamlit screen!

🚀 How to Operate Your System
Adding New Data
If you get new PDFs, just drop them into the data/ folder and run:

bash
python main.py
(It will automatically skip the ones it already processed!)

Chatting with the Data
To launch your user interface, run:

bash
python streamlit_app.py
## 🛠️ Key Libraries & Technologies

The power of this chatbot comes from these industry-standard libraries:

*   **[Streamlit](https://streamlit.io/)**: Used to create the web interface. It allows for rapid development of interactive data apps with pure Python.
*   **[Mistral AI](https://mistral.ai/)**: Provides the Large Language Model (LLM) `mistral-small` that generates the final conversational answers.
*   **[MongoDB Atlas](https://www.mongodb.com/atlas/vector-search)**: Our cloud database. We use its **Vector Search** capabilities to find relevant text chunks based on mathematical similarity.
*   **[Sentence-Transformers](https://www.sbert.net/)**: Used for the embedding logic. We use the `all-MiniLM-L6-v2` model to turn text into vectors locally on your machine.
*   **[pypdf](https://pypi.org/project/pypdf/)**: A robust library used to extract text from PDF documents during the ingestion phase.
*   **[PyMongo](https://pymongo.readthedocs.io/)**: The official Python driver for MongoDB, used to manage all database operations.
*   **[NumPy](https://numpy.org/)**: Used for high-performance mathematical operations, specifically for calculating Cosine Similarity between vectors.
*   **[python-dotenv](https://pypi.org/project/python-dotenv/)**: Used to securely load environment variables from the `.env` file.
*   **[Certifi](https://pypi.org/project/certifi/)**: Provides Mozilla's carefully curated collection of Root Certificates for validating the trustworthiness of SSL certificates while connecting to MongoDB.

---

## ✨ Key Features

*   **Vector Search**: Uses `sentence-transformers` and Cosine Similarity to find relevant context.
*   **Duplicate Prevention**: Uses MD5 hashing of text chunks to ensure the database remains clean even if you run ingestion multiple times.
*   **Conversational Memory**: Stores previous chat messages in MongoDB to provide context-aware answers.
*   **Windows SSL Fix**: Pre-configured to handle TLS/SSL certificate issues common on Windows systems.

---

## ⚖️ License
This project is for educational and research purposes.
