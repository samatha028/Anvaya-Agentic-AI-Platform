
import faiss
import numpy as np


class VectorStore:

    def __init__(self, dimension=384):
        self.dimension = dimension

        self.index = faiss.IndexFlatL2(
            self.dimension
        )

        self.documents = []

    def add_documents(self, documents, embeddings):

        if not documents:
            return

        embeddings = np.asarray(
            embeddings,
            dtype="float32"
        )

        self.index.add(embeddings)

        self.documents.extend(documents)

    def search(self, query_embedding, top_k=3):

        if self.index.ntotal == 0:
            return []

        query_embedding = np.asarray(
            [query_embedding],
            dtype="float32"
        )

        distances, indices = self.index.search(
            query_embedding,
            min(top_k, self.index.ntotal)
        )

        results = []

        for index in indices[0]:

            if index != -1:
                results.append(
                    self.documents[index]
                )

        return results


vector_store = VectorStore()
