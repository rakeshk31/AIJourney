from rag.similarity import cosine_similarity


class VectorStore:

    def __init__(self):

        self.documents = []

    def add(
        self,
        text,
        embedding,
        metadata=None
    ):

        self.documents.append(
            {
                "text": text,
                "embedding": embedding,
                "metadata": metadata
            }
        )

    def search(
        self,
        query_embedding,
        top_k=3,
        min_score=0.5
    ):

        scored_documents = []

        for document in self.documents:

            score = cosine_similarity(
                query_embedding,
                document["embedding"]
            )

            scored_documents.append(
                {
                    "score": score,
                    "text": document["text"],
                    "metadata": document["metadata"]
                }
            )

        # Highest similarity first
        scored_documents.sort(
            key=lambda item: item["score"],
            reverse=True
        )

        # Apply relevance threshold
        relevant_documents = [
            document
            for document in scored_documents
            if document["score"] >= min_score
        ]

        return relevant_documents[:top_k]

    def count(self):

        return len(self.documents)