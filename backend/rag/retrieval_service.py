
from backend.rag.embedding_generator import embedding_generator
from backend.rag.vector_store import vector_store


class RetrievalService:

    def retrieve(self, query: str, top_k=3):

        query_embedding = embedding_generator.generate_embeddings(
            [query]
        )[0]

        results = vector_store.search(
            query_embedding,
            top_k=top_k
        )

        return results


retrieval_service = RetrievalService()
