from pdfreader import read_pdf
from chunker import chunk_pages
from vectorstore import store_in_chroma
from typing import List

pdf_path = "./resources/HRPolicy.pdf"
def run():
    # Read HR Policy PDF and extract text
    pages = read_pdf(pdf_path)

    # Chunk the extracted text into manageable pieces
    chunks = chunk_pages(pages, chunk_size=900, chunk_overlap=150)

    # Store embeddings and chunks in the Chroma vector store
    store_in_chroma(chunks, namespace="")
   
    
if __name__ == "__main__":
    run()