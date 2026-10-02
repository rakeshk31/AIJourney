
from command_parser import CommandParser
from tool_registry import TOOLS
from mcp_client import call_tool


class ToolManager:

    def __init__(self):
        self.parser = CommandParser()

    def execute(self, command):

        if command is None:
            return None

        tool_name = command.get("tool")
        parameter = command.get("parameter")

        # Route MCP tools through the MCP client
        if tool_name and tool_name.startswith("mcp:"):

            mcp_tool_name = tool_name.removeprefix("mcp:")

            try:
                arguments = {}

                if parameter is not None:
                    arguments["name"] = parameter

                result = call_tool(
                    mcp_tool_name,
                    arguments
                )

                if result.isError:
                    return f"MCP tool '{mcp_tool_name}' failed."

                text_parts = [
                    content.text
                    for content in result.content
                    if hasattr(content, "text")
                ]

                return "\n".join(text_parts)

            except Exception as error:
                return (
                    f"MCP tool '{mcp_tool_name}' failed: "
                    f"{error}"
                )

        # Existing local tool execution
        if tool_name not in TOOLS:
            return f"Unknown tool: {tool_name}"

        tool = TOOLS[tool_name]
        function = tool["function"]

        try:
            if tool["requires_parameter"]:

                if parameter is None:
                    return (
                        f"Tool '{tool_name}' requires "
                        f"a parameter."
                    )

                return function(parameter)

            return function()

        except Exception as error:
            return f"Tool '{tool_name}' failed: {error}"
