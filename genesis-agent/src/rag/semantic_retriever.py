from rag.embedding_model import EmbeddingModel
from rag.vector_store import VectorStore


class SemanticRetriever:

    def __init__(
        self,
        top_k=3,
        min_score=0.5
    ):

        self.top_k = top_k
        self.min_score = min_score

        self.embedding_model = EmbeddingModel()
        self.vector_store = VectorStore()

    # -------------------------------------------------
    # Index documents
    # -------------------------------------------------

    def index(self, chunks):

        for chunk in chunks:

            embedding = (
                self.embedding_model.embed(
                    chunk
                )
            )

            self.vector_store.add(
                text=chunk,
                embedding=embedding
            )

    # -------------------------------------------------
    # Retrieve relevant documents
    # -------------------------------------------------

    def retrieve(self, query):

        query_embedding = (
            self.embedding_model.embed(
                query
            )
        )

        results = self.vector_store.search(
            query_embedding=query_embedding,
            top_k=self.top_k,
            min_score=self.min_score
        )

        return results