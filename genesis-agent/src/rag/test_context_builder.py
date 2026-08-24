from context_builder import ContextBuilder


chunks = [

    """
    Persistent conversation memory
    is implemented using SQLite.
    """,

    """
    MemoryStore is responsible for
    persistence of conversation messages.
    """
]


query = (
    "What database does Genesis use "
    "for persistent memory?"
)


builder = ContextBuilder()

prompt = builder.build(
    query,
    chunks
)


print("===== GENERATED PROMPT =====")
print(repr(prompt))
print("============================")