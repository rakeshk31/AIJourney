from rag.document_loader import DocumentLoader
from rag.chunker import Chunker
from rag.semantic_retriever import SemanticRetriever
from tool_result import ToolResult


class KnowledgeTool:

    def __init__(
        self,
        document_path="src/Knowledge/genesis_guide.txt"
    ):

        self.document_path = document_path

        self.loader = DocumentLoader()

        self.chunker = Chunker(
            chunk_size=500
        )

        self.retriever = SemanticRetriever(
            top_k=3,
            min_score=0.5
        )

        # Build the vector index once
        self._index_document()

    # -------------------------------------------------
    # Build semantic vector index
    # -------------------------------------------------

    def _index_document(self):

        document = self.loader.load(
            self.document_path
        )

        chunks = self.chunker.split(
            document
        )

        self.retriever.index(
            chunks
        )

    # -------------------------------------------------
    # Search knowledge
    # -------------------------------------------------

    def search(self, query):

        try:

            results = self.retriever.retrieve(
                query
            )

            if not results:

                return ToolResult(
                    success=False,
                    data=None,
                    error={
                        "type": "KNOWLEDGE_NOT_FOUND",
                        "message": (
                            "No relevant knowledge "
                            "was found."
                        )
                    }
                )

            relevant_chunks = [
                result["text"]
                for result in results
            ]

            return ToolResult(
                success=True,
                data={
                    "query": query,
                    "chunks": relevant_chunks
                }
            )

        except Exception as error:

            return ToolResult(
                success=False,
                data=None,
                error={
                    "type": "KNOWLEDGE_SEARCH_ERROR",
                    "message": str(error)
                }
            )