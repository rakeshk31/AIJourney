from rag.document_loader import DocumentLoader
from rag.chunker import Chunker
from rag.retriever import Retriever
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

        self.retriever = Retriever(
            top_k=3
        )

    def search(self, query):

        try:

            document = self.loader.load(
                self.document_path
            )

            chunks = self.chunker.split(
                document
            )

            relevant_chunks = (
                self.retriever.retrieve(
                    query,
                    chunks
                )
            )

            if not relevant_chunks:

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