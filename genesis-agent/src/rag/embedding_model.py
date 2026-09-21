import ollama


class EmbeddingModel:

    def __init__(
        self,
        model="nomic-embed-text"
    ):

        self.model = model

    def embed(self, text):

        response = ollama.embed(
            model=self.model,
            input=text
        )

        return response["embeddings"][0]