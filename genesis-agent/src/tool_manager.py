from command_parser import CommandParser
from tool_registry import TOOLS


class ToolManager:

    def __init__(self):
        self.parser = CommandParser()

    def execute(self, user_message):

        command = self.parser.parse(user_message)

        if command is None:
            return None

        tool = TOOLS[command["tool"]]

        function = tool["function"]

        if tool["requires_parameter"]:
            return function(command["parameter"])

        return function()