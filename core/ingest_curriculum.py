import os
import chromadb
from pathlib import Path
from typing import List
import PyPDF2


PDF_FOLDER = "data/curriculum"  # Folder containing your curriculum PDFs
CHROMA_DB_PATH = "chroma_db"
COLLECTION_NAME = "nerdccurriculum"
CHUNK_SIZE = 1000  # Characters per chunk
CHUNK_OVERLAP = 200  # Overlap between chunks

# ============================================================================
# PDF PROCESSING
# ============================================================================


def extract_text_from_pdf(pdf_path: str) -> str:
    """Extract all text from a PDF file"""

    text = ""
    try:
        with open(pdf_path, "rb") as file:
            pdf_reader = PyPDF2.PdfReader(file)

            for page_num in range(len(pdf_reader.pages)):
                page = pdf_reader.pages[page_num]
                text += page.extract_text()

        return text

    except Exception as e:
        print(f"Error reading {pdf_path}: {e}")
        return ""


def chunk_text(
    text: str, chunk_size: int = CHUNK_SIZE, overlap: int = CHUNK_OVERLAP
) -> List[str]:
    """Split text into overlapping chunks"""

    chunks = []
    start = 0
    text_length = len(text)

    while start < text_length:
        end = start + chunk_size
        chunk = text[start:end]

        # Don't create tiny chunks at the end
        if len(chunk) > 100:
            chunks.append(chunk)

        start += chunk_size - overlap

    return chunks


def get_pdf_files(folder_path: str) -> List[Path]:
    """Get all PDF files from folder"""
    base_dir = Path.cwd()
    pdf_folder = base_dir / folder_path

    print("===Folder path, exists?===", folder_path, pdf_folder.exists())

    if not pdf_folder.exists():
        print(f"Folder {folder_path} does not exist!")
        return []

    pdf_files = list(pdf_folder.glob("*.pdf"))
    print(f"Found {len(pdf_files)} PDF files")

    return pdf_files


# ============================================================================
# CHROMADB INGESTION
# ============================================================================


def ingest_pdfs_to_chromadb():
    """Main function to ingest all PDFs into ChromaDB"""

    print("🚀 Starting curriculum ingestion...")
    chroma_db_path = Path.cwd() / CHROMA_DB_PATH
    # 1. Initialize ChromaDB
    client = chromadb.PersistentClient(path=chroma_db_path)

    # Delete existing collection if it exists (for fresh start)
    try:
        client.delete_collection(COLLECTION_NAME)
        print("Deleted existing collection")
    except:
        pass

    # Create new collection
    collection = client.create_collection(
        name=COLLECTION_NAME, metadata={"description": "Nigerian 2025 Curriculum PDFs"}
    )

    # 2. Get all PDF files
    pdf_files = get_pdf_files(PDF_FOLDER)

    if not pdf_files:
        print("No PDF files found. Please add curriculum PDFs to the folder.")
        return

    # 3. Process each PDF
    total_chunks = 0

    for pdf_file in pdf_files:
        print(f"\n Processing: {pdf_file.name}")

        # Extract text
        text = extract_text_from_pdf(str(pdf_file))

        if not text:
            print(f" No text extracted from {pdf_file.name}")
            continue

        # Split into chunks
        chunks = chunk_text(text)
        print(f"  Created {len(chunks)} chunks")

        # Prepare metadata for each chunk
        subject_name = pdf_file.stem  # Filename without extension

        documents = chunks
        metadatas = [
            {"source": pdf_file.name, "subject": subject_name, "chunk_id": i}
            for i in range(len(chunks))
        ]
        ids = [f"{subject_name}_{i}" for i in range(len(chunks))]

        # Add to ChromaDB (embeddings generated automatically)
        collection.add(documents=documents, metadatas=metadatas, ids=ids)

        total_chunks += len(chunks)
        print(f"Added {len(chunks)} chunks to database")

    print(f"\nIngestion complete!")
    print(f"Total documents: {collection.count()}")
    print(f"Total chunks: {total_chunks}")
    print(f"Database location: {CHROMA_DB_PATH}")


# ============================================================================
# MAIN EXECUTION
# ============================================================================

if __name__ == "__main__":
    # Check if PDF folder exists
    if not os.path.exists(PDF_FOLDER):
        print(f"Creating folder: {PDF_FOLDER}")
        os.makedirs(PDF_FOLDER)
        print(f"Please add your curriculum PDF files to: {PDF_FOLDER}")
    else:
        ingest_pdfs_to_chromadb()
