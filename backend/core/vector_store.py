from typing import List, Dict
import chromadb
from sentence_transformers import SentenceTransformer


class LocalVectorStore:
    def __init__(
        self,
        collection_name: str = "support_documents",
        persist_directory: str = "local_chroma_db"
    ):
        self.client = chromadb.PersistentClient(path=persist_directory)
        self.collection = self.client.get_or_create_collection(
            name=collection_name
        )
        self.embedding_model = SentenceTransformer("all-MiniLM-L6-v2")

    def add_chunks(self, chunks: List[Dict[str, object]], document_name: str) -> None:
        if not chunks:
            return

        ids = []
        texts = []
        metadatas = []

        for chunk in chunks:
            chunk_id = str(chunk["chunk_id"])
            text = str(chunk["text"])

            ids.append(f"{document_name}-{chunk_id}")
            texts.append(text)
            metadatas.append({
                "document_name": document_name,
                "chunk_id": chunk_id
            })

        embeddings = self.embedding_model.encode(texts).tolist()

        self.collection.add(
            ids=ids,
            documents=texts,
            embeddings=embeddings,
            metadatas=metadatas
        )

    def search(self, query: str, top_k: int = 3) -> List[Dict[str, object]]:
        query_embedding = self.embedding_model.encode([query]).tolist()[0]

        results = self.collection.query(
            query_embeddings=[query_embedding],
            n_results=top_k
        )

        documents = results.get("documents", [[]])[0]
        metadatas = results.get("metadatas", [[]])[0]
        distances = results.get("distances", [[]])[0]

        matches = []

        for doc, metadata, distance in zip(documents, metadatas, distances):
            matches.append({
                "text": doc,
                "metadata": metadata,
                "distance": distance
            })

        return matches
