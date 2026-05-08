import os
from pypdf import PdfReader

def chunk_text(text):
    """Simple paragraph-based chunking."""
    return [c.strip() for c in text.split("\n\n") if c.strip()]

def load_text_file(file_path):
    """Loads a plain text file."""
    with open(file_path, "r", encoding="utf-8") as f:
        return f.read()

def load_pdf_file(file_path):
    """Loads a PDF file and extracts text."""
    reader = PdfReader(file_path)
    text = ""
    for page in reader.pages:
        content = page.extract_text()
        if content:
            text += content + "\n\n"
    return text

def get_chunks_from_file(file_path):
    """Main entry point to get chunks from a file dynamically."""
    ext = os.path.splitext(file_path)[1].lower()
    
    if ext == ".txt":
        text = load_text_file(file_path)
    elif ext == ".pdf":
        text = load_pdf_file(file_path)
    else:
        print(f"Skipping {file_path}: Unsupported file type {ext}.")
        return []
        
    return chunk_text(text)
