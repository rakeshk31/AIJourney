import re


class Retriever:

    STOP_WORDS = {
        "a",
        "an",
        "the",
        "is",
        "are",
        "was",
        "were",
        "what",
        "which",
        "who",
        "where",
        "when",
        "why",
        "how",
        "does",
        "do",
        "did",
        "for",
        "from",
        "to",
        "of",
        "in",
        "on",
        "at",
        "and",
        "or",
        "with",
        "use",
        "uses",
        "used"
    }

    def __init__(
        self,
        top_k=3,
        min_score=2
    ):

        self.top_k = top_k
        self.min_score = min_score

    def retrieve(
        self,
        query,
        chunks
    ):

        query_words = self._tokenize(
            query
        )

        scored_chunks = []

        for chunk in chunks:

            chunk_words = self._tokenize(
                chunk
            )

            score = 0

            for word in query_words:

                if word in chunk_words:

                    score += 1

            scored_chunks.append(
                (score, chunk)
            )

        # Highest score first
        scored_chunks.sort(
            key=lambda item: item[0],
            reverse=True
        )

        # Only keep sufficiently relevant chunks
        relevant_chunks = [
            chunk
            for score, chunk in scored_chunks
            if score >= self.min_score
        ]

        return relevant_chunks[
            :self.top_k
        ]

    def _tokenize(
        self,
        text
    ):

        words = re.findall(
            r"\b\w+\b",
            text.lower()
        )

        return {
            word
            for word in words
            if word not in self.STOP_WORDS
        }