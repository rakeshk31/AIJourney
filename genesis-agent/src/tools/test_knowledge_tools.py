import sys
from pathlib import Path


# -------------------------------------------------
# Add src directory to Python import path
# -------------------------------------------------

src_path = Path(__file__).resolve().parents[1]

sys.path.insert(
    0,
    str(src_path)
)


from knowledge_tools import KnowledgeTool


# -------------------------------------------------
# Create Knowledge Tool
# -------------------------------------------------

tool = KnowledgeTool()


# -------------------------------------------------
# Test query
# -------------------------------------------------

query = (
    "What database does Genesis use "
    "for persistent memory?"
)


# -------------------------------------------------
# Execute knowledge search
# -------------------------------------------------

result = tool.search(
    query
)


# -------------------------------------------------
# Display result
# -------------------------------------------------

print(
    "===== KNOWLEDGE TOOL RESULT ====="
)

print(result)

print(
    "================================="
)