import os
from ingestion.loader import get_chunks_from_file
from ingestion.storage import store_chunks

DATA_DIR = "data"
CHUNKS_OUT_DIR = "chunkings"

def save_chunks_to_local(filename, chunks):
    """Saves chunks to the local chunkings folder."""
    if not os.path.exists(CHUNKS_OUT_DIR):
        os.makedirs(CHUNKS_OUT_DIR)
    
    # Create a subfolder for this file to keep things organized
    file_folder = os.path.join(CHUNKS_OUT_DIR, os.path.splitext(filename)[0])
    if not os.path.exists(file_folder):
        os.makedirs(file_folder)
        
    for i, chunk in enumerate(chunks):
        chunk_filename = f"chunk_{i+1}.txt"
        chunk_path = os.path.join(file_folder, chunk_filename)
        with open(chunk_path, "w", encoding="utf-8") as f:
            f.write(chunk)
    
    print(f"Saved {len(chunks)} chunks to {file_folder}")

def run_ingestion_pipeline():
    print("Starting Dynamic Ingestion Pipeline...")
    
    if not os.path.exists(DATA_DIR):
        print(f"Data directory {DATA_DIR} not found.")
        return

    # Filter for PDF files only
    files = [f for f in os.listdir(DATA_DIR) if f.lower().endswith('.pdf')]
    if not files:
        print(f"No PDF files found in {DATA_DIR}.")
        return

    for filename in files:
        file_path = os.path.join(DATA_DIR, filename)
        
        print(f"Processing {filename}...")
        try:
            # 1. Get chunks
            chunks = get_chunks_from_file(file_path)
            
            if chunks:
                # 2. Save chunks to local folder
                save_chunks_to_local(filename, chunks)
                
                # 3. Store in MongoDB
                store_chunks(chunks)
                print(f"Successfully processed {filename}")
            else:
                print(f"No chunks extracted from {filename}")
        except Exception as e:
            print(f"Error processing {filename}: {e}")

    print("Ingestion Pipeline Complete!")

if __name__ == "__main__":
    run_ingestion_pipeline()
