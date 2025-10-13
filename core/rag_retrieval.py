import os
from typing import List, Dict, Optional
import chromadb
from pathlib import Path
from sentence_transformers import SentenceTransformer
from core.ingest_curriculum import ingest_pdfs_to_chromadb
# ============================================================================
# CONFIGURATION
# ============================================================================

CHROMA_DB_PATH = "./chroma_db"
COLLECTION_NAME = "nerdccurriculum"
EMBEDDING_MODEL = "sentence-transformers/all-MiniLM-L6-v2"
TOP_K = 3

# ============================================================================
# RAG CLASS (Singleton Pattern)
# ============================================================================


class CurriculumRAG:
    """Reusable RAG retrieval system"""

    _instance = None
    _initialized = False

    def __new__(cls):
        """Singleton: only one instance of RAG system"""
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

    def __init__(self):
        """Initialize only once"""
        if not CurriculumRAG._initialized:
            self._initialize()

    def _initialize(self):
        """Load models and connect to ChromaDB (ingest if needed)"""
        print("🔧 Initializing RAG system...")
        try:
            # Load embedding model
            self.embedding_model = SentenceTransformer(EMBEDDING_MODEL)
            chroma_db_path = Path.cwd() / CHROMA_DB_PATH

            # Connect to ChromaDB
            self.client = chromadb.PersistentClient(path=chroma_db_path)

            # print all existing collections
            existing_collections = self.client.list_collections()
 

            # Try to get existing collection
            try:
                self.collection = self.client.get_collection(name=COLLECTION_NAME)
                print(f"RAG ready! {self.collection.count()} documents loaded")

            except chromadb.errors.NotFoundError:
                print("No collection found — ingesting curriculum PDFs...")
                ingest_pdfs_to_chromadb()
                self.collection = self.client.get_collection(name=COLLECTION_NAME)
                print(
                    f"Ingestion complete! {self.collection.count()} documents loaded"
                )

            CurriculumRAG._initialized = True

        except Exception as e:
            print(f"RAG initialization failed: {e}")
            CurriculumRAG._initialized = False  # ensure retry possible

    def retrieve(
        self, query: str, top_k: int = TOP_K, subject_filter: Optional[str] = None
    ) -> List[Dict]:
        """
        Retrieve relevant curriculum chunks

        Args:
            query: Search query
            top_k: Number of results to return
            subject_filter: Optional subject filter (e.g., "Mathematics")

        Returns:
            List of dicts with content, metadata, and score
        """

        if not CurriculumRAG._initialized or self.collection is None:
            return []

        try:
            # Generate query embedding
            query_embedding = self.embedding_model.encode(query).tolist()

            # Build filter if needed
            where_filter = {"subject": subject_filter} if subject_filter else None

            # Search
            results = self.collection.query(
                query_embeddings=[query_embedding], n_results=top_k, where=where_filter
            )

            # Format results
            retrieved = []
            if results["documents"] and results["documents"][0]:
                for i in range(len(results["documents"][0])):
                    retrieved.append(
                        {
                            "content": results["documents"][0][i],
                            "metadata": results["metadatas"][0][i],
                            "distance": results["distances"][0][i],
                            "similarity": 1
                            - results["distances"][0][i],  # Convert to similarity
                        }
                    )

            return retrieved

        except Exception as e:
            print(f"Retrieval error: {e}")
            return []

    def get_context(
        self, query: str, top_k: int = TOP_K, subject_filter: Optional[str] = None
    ) -> Dict:
        """
        Get formatted context for LLM prompt

        Args:
            query: Search query
            top_k: Number of chunks
            subject_filter: Optional subject filter

        Returns:
            Dict with formatted context string and sources list
        """

        chunks = self.retrieve(query, top_k, subject_filter)

        if not chunks:
            return {"context": "", "sources": [], "has_context": False}

        # Build context string
        context_parts = []
        sources = []

        for i, chunk in enumerate(chunks, 1):
            subject = chunk["metadata"].get("subject", "Curriculum")
            content = chunk["content"]

            context_parts.append(f"[{subject}]: {content}")

            sources.append(
                {
                    "subject": subject,
                    "source": chunk["metadata"].get("source", "Unknown"),
                    "similarity": round(chunk["similarity"], 2),
                }
            )

        return {
            "context": "\n\n".join(context_parts),
            "sources": sources,
            "has_context": True,
        }

    def is_initialized(self) -> bool:
        """Check if RAG is ready"""
        return CurriculumRAG._initialized


def get_curriculum_context(query: str, top_k: int = 3, subject: str = None) -> Dict:
    """
    Simple function to get curriculum context

    Args:
        query: Search query
        top_k: Number of chunks
        subject: Optional subject filter

    Returns:
        Dict with context and sources
    """
    rag = CurriculumRAG()
    return rag.get_context(query, top_k, subject)
