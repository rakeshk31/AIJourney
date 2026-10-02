
from mcp.server.fastmcp import FastMCP


# Create the MCP server
mcp = FastMCP("Genesis MCP Server")


@mcp.tool()
def greet(name: str) -> str:
    """Greet a person by name."""
    return f"Hello, {name}! Greetings from the Genesis MCP server."


if __name__ == "__main__":
    mcp.run(transport="stdio")
