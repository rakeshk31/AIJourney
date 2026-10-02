
import asyncio
import sys
from pathlib import Path

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


SERVER_PATH = Path(__file__).resolve().parent / "mcp_server.py"


async def _list_tools():
    params = StdioServerParameters(
        command=sys.executable,
        args=[str(SERVER_PATH)],
    )

    async with stdio_client(params) as (read_stream, write_stream):
        async with ClientSession(read_stream, write_stream) as session:
            await session.initialize()
            result = await session.list_tools()
            return result.tools


async def _call_tool(name, arguments):
    params = StdioServerParameters(
        command=sys.executable,
        args=[str(SERVER_PATH)],
    )

    async with stdio_client(params) as (read_stream, write_stream):
        async with ClientSession(read_stream, write_stream) as session:
            await session.initialize()
            return await session.call_tool(name, arguments=arguments)


def list_tools():
    return asyncio.run(_list_tools())


def call_tool(name, arguments):
    return asyncio.run(_call_tool(name, arguments))


def main():
    tools = list_tools()

    print("Discovered MCP tools:")
    for tool in tools:
        print(f"- {tool.name}: {tool.description}")

    result = call_tool("greet", {"name": "Genesis"})

    print("\nTool result:")
    for content in result.content:
        if hasattr(content, "text"):
            print(content.text)


if __name__ == "__main__":
    main()
