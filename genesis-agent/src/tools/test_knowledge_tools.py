from knowledge_tools import KnowledgeTool


def test_knowledge_tool_semantic_search():
    tool = KnowledgeTool()

    query = (
        "What database does Genesis use "
        "for persistent memory?"
    )

    result = tool.search(query)

    assert result.success is True
    assert result.data is not None
    assert result.data["query"] == query
    assert len(result.data["chunks"]) > 0