
import pymupdf
import faiss
import numpy as np

from pathlib import Path
from typing import Dict, List
from sentence_transformers import SentenceTransformer


class KnowledgeAgent:
    """PDF extraction, chunking, embeddings and semantic search."""

    def __init__(self):
        print("Loading embedding model...")
        self.model = SentenceTransformer("all-MiniLM-L6-v2")
        self.index = None
        self.chunks = []

    def extract_text(self, pdf_path: str) -> Dict:

        path = Path(pdf_path)

        if not path.exists():
            raise FileNotFoundError(f"PDF not found: {pdf_path}")

        if path.suffix.lower() != ".pdf":
            raise ValueError("Please provide a PDF file.")

        document = pymupdf.open(str(path))
        pages = []

        try:
            for page_number, page in enumerate(document, start=1):
                page_text = page.get_text("text").strip()

                if page_text:
                    pages.append({
                        "page": page_number,
                        "text": page_text
                    })
        finally:
            document.close()

        full_text = "\n\n".join(
            page["text"] for page in pages
        )

        return {
            "file_name": path.name,
            "total_pages": len(pages),
            "full_text": full_text,
            "pages": pages
        }

    def chunk_text(
        self,
        text: str,
        chunk_size: int = 500,
        overlap: int = 100
    ) -> List[str]:

        if chunk_size <= 0:
            raise ValueError("Chunk size must be positive.")

        if overlap < 0 or overlap >= chunk_size:
            raise ValueError("Invalid overlap value.")

        words = text.split()
        chunks = []
        start = 0

        while start < len(words):
            end = min(start + chunk_size, len(words))
            chunks.append(" ".join(words[start:end]))

            if end == len(words):
                break

            start = end - overlap

        return chunks

    def build_index(self, pages: List[Dict]):

        self.chunks = []

        for page in pages:
            page_chunks = self.chunk_text(page["text"])

            for chunk in page_chunks:
                self.chunks.append({
                    "text": chunk,
                    "page": page["page"]
                })

        if not self.chunks:
            raise ValueError("No text available to index.")

        texts = [chunk["text"] for chunk in self.chunks]

        print("Generating embeddings...")

        embeddings = self.model.encode(
            texts,
            convert_to_numpy=True,
            normalize_embeddings=True,
            show_progress_bar=True
        )

        embeddings = np.asarray(
            embeddings, dtype=np.float32
        )

        dimension = embeddings.shape[1]

        self.index = faiss.IndexFlatIP(dimension)
        self.index.add(embeddings)

        print("FAISS index created successfully!")

        return len(self.chunks)

    def search(self, question: str, top_k: int = 3):

        if self.index is None:
            raise ValueError("Build the index before searching.")

        if not question.strip():
            raise ValueError("Question cannot be empty.")

        if top_k <= 0:
            raise ValueError("top_k must be positive.")

        query_embedding = self.model.encode(
            [question],
            convert_to_numpy=True,
            normalize_embeddings=True
        )

        query_embedding = np.asarray(
            query_embedding, dtype=np.float32
        )

        scores, indices = self.index.search(
            query_embedding,
            min(top_k, len(self.chunks))
        )

        results = []

        for score, idx in zip(scores[0], indices[0]):

            if idx == -1:
                continue

            results.append({
                "text": self.chunks[idx]["text"],
                "page": self.chunks[idx]["page"],
                "similarity": float(score)
            })

        return results


if __name__ == "__main__":

    agent = KnowledgeAgent()

    pdf_path = input("Enter PDF file path: ")

    try:
        document = agent.extract_text(pdf_path)

        print("\nPDF extraction successful!")
        print("Pages:", document["total_pages"])

        count = agent.build_index(document["pages"])

        print("Total indexed chunks:", count)

        question = input("\nAsk a question about the paper: ")

        results = agent.search(question, top_k=3)

        print("\nMOST RELEVANT RESEARCH PASSAGES")

        for number, result in enumerate(results, start=1):

            print("\n" + "=" * 60)
            print(f"RESULT {number}")
            print("=" * 60)

            print("Page:", result["page"])
            print("Similarity:", round(result["similarity"], 4))
            print("Text:", result["text"])

    except (FileNotFoundError, ValueError) as error:
        print("Error:", error)
