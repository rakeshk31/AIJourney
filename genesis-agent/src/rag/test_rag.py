import sys
from pathlib import Path

# Add src directory to Python import path
src_path = Path(__file__).resolve().parents[1]

sys.path.insert(
    0,
    str(src_path)
)


from document_loader import DocumentLoader
from chunker import Chunker
from retriever import Retriever
from context_builder import ContextBuilder
from agent import chat


# -------------------------------------------------
# 1. Load document
# -------------------------------------------------

loader = DocumentLoader()

document = loader.load(
    "src/Knowledge/genesis_guide.txt"
)


# -------------------------------------------------
# 2. Chunk document
# -------------------------------------------------

chunker = Chunker(
    chunk_size=500
)

chunks = chunker.split(
    document
)


print(
    f"Document loaded. "
    f"Total chunks: {len(chunks)}"
)


# -------------------------------------------------
# 3. User question
# -------------------------------------------------

query = (
    "What database does Genesis use "
    "for persistent memory?"
)


# -------------------------------------------------
# 4. Retrieve relevant chunks
# -------------------------------------------------

retriever = Retriever(
    top_k=3
)

relevant_chunks = retriever.retrieve(
    query,
    chunks
)


print("\n===== RETRIEVED CHUNKS =====")

for index, chunk in enumerate(
    relevant_chunks
):

    print(
        f"\n--- Chunk {index + 1} ---"
    )

    print(chunk)

print("============================")


# -------------------------------------------------
# 5. Build RAG prompt
# -------------------------------------------------

builder = ContextBuilder()

prompt = builder.build(
    query,
    relevant_chunks
)


print("\n===== RAG PROMPT =====")
print(prompt)
print("======================")


# -------------------------------------------------
# 6. Generate answer
# -------------------------------------------------

response = chat(
    [
        {
            "role": "user",
            "content": prompt
        }
    ]
)


print("\n===== RAG ANSWER =====")
print(response)
print("======================")