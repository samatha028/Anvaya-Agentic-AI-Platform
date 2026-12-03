
class EmbeddingGenerator:

    def __init__(self):
        self.model = None

    def load_model(self):
        if self.model is None:
            from sentence_transformers import SentenceTransformer

            self.model = SentenceTransformer(
                "all-MiniLM-L6-v2",
                device="cpu"
            )

        return self.model

    def generate_embeddings(self, texts: list[str]):

        if not texts:
            return []

        model = self.load_model()

        embeddings = model.encode(
            texts,
            convert_to_numpy=True,
            show_progress_bar=False
        )

        return embeddings


embedding_generator = EmbeddingGenerator()
