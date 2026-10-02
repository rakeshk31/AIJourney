from mcp_client import list_tools
from tools.datetime_tools import get_current_time

from tools.calculator_tools import (
    calculate_expression
)

from tools.filesystem_tools import (
    list_files,
    read_file,
    create_folder,
    count_files
)

from tools.knowledge_tools import KnowledgeTool


# -------------------------------------------------
# Knowledge Tool
# -------------------------------------------------

knowledge_tool = KnowledgeTool()


def search_knowledge(query):

    return knowledge_tool.search(
        query
    )


# -------------------------------------------------
# Tool Registry
# -------------------------------------------------

TOOLS = {

    "time": {
        "function": get_current_time,
        "requires_parameter": False,
        "description": "Get the current date and time."
    },

    "calculate": {
        "function": calculate_expression,
        "requires_parameter": True,
        "description": "Perform a mathematical calculation."
    },

    "list files": {
        "function": list_files,
        "requires_parameter": False,
        "description": "List files in the current folder."
    },

    "read file": {
        "function": read_file,
        "requires_parameter": True,
        "description": "Read the contents of a specified file."
    },

    "create folder": {
        "function": create_folder,
        "requires_parameter": True,
        "description": "Create a new folder."
    },

    "count files": {
        "function": count_files,
        "requires_parameter": True,
        "description": "Count the files provided as input."
    },

    "search knowledge": {
        "function": search_knowledge,
        "requires_parameter": True,
        "description": (
            "Search the Genesis knowledge base "
            "for information relevant to a question."
        )
    }
}


# -------------------------------------------------
# Get available tool capabilities
# -------------------------------------------------


def get_capabilities():

    capabilities = []

    # Existing local tools
    for name, tool in TOOLS.items():
        capabilities.append({
            "name": name,
            "description": tool["description"],
            "requires_parameter": tool["requires_parameter"]
        })

    # Tools discovered from the MCP server
    for tool in list_tools():
        capabilities.append({
            "name": f"mcp:{tool.name}",
            "description": tool.description or tool.name,
            "requires_parameter": bool(
                tool.inputSchema.get("properties")
            )
        })

    return capabilities
