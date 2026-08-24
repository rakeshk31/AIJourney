from retriever import Retriever


chunks = [

    """
    Genesis Agent is a local-first
    Agentic AI system built using Python.
    """,

    """
    Genesis uses Ollama for
    local LLM inference.
    """,

    """
    Persistent conversation memory
    is implemented using SQLite.
    """,

    """
    The Planner generates structured
    execution plans dynamically.
    """,

    """
    Reflection evaluates the results
    of tool execution.
    """
]


retriever = Retriever(
    top_k=2
)


query = (
    "What database does Genesis use "
    "for persistent memory?"
)


results = retriever.retrieve(
    query,
    chunks
)


print("===== RETRIEVAL RESULTS =====")

for index, result in enumerate(results):

    print(
        f"\n--- Result {index + 1} ---"
    )

    print(result)

print("\n============================")