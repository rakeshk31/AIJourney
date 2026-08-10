from command_parser import CommandParser
from tool_registry import TOOLS


class ToolManager:

    def __init__(self):
        self.parser = CommandParser()

    def execute(self, command):

        if command is None:
            return None

        tool_name = command.get("tool")

        if tool_name not in TOOLS:
            return f"Unknown tool: {tool_name}"

        tool = TOOLS[tool_name]
        function = tool["function"]

        try:

            if tool["requires_parameter"]:

                parameter = command.get("parameter")

                if parameter is None:
                    return (
                        f"Tool '{tool_name}' requires "
                        f"a parameter."
                    )

                return function(parameter)

            return function()

        except Exception as error:

            return (
                f"Tool '{tool_name}' failed: "
                f"{error}"
            )