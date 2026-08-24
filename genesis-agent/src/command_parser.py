class CommandParser:

    def parse(self, message):

        message = message.lower().strip()

        if "time" in message:
            return {
                "tool": "time",
                "parameter": None
            }

        if message.startswith("calculate"):
            return {
                "tool": "calculate",
                "parameter": message[len("calculate"):].strip()
            }

        if message.startswith("list files"):
            return {
                "tool": "list files",
                "parameter": None
            }

        if message.startswith("read file"):
            return {
                "tool": "read file",
                "parameter": message[len("read file"):].strip()
            }

        if message.startswith("create folder"):
            return {
                "tool": "create folder",
                "parameter": message[len("create folder"):].strip()
            }

        if message.startswith("count files"):
            return {
                "tool": "count files",
                "parameter": None
            }

        if message.startswith("search knowledge"):
            return {
                "tool": "search knowledge",
                "parameter": message[
                    len("search knowledge"):
                ].strip()
            }

        return None

    def parse_task(self, task):

        task = task.lower().strip()

        tool_map = {
            "time": "time",
            "calculate": "calculate",
            "list files": "list files",
            "read file": "read file",
            "create folder": "create folder",
            "count files": "count files",
            "search knowledge": "search knowledge"
        }

        if task in tool_map:

            return {
                "tool": tool_map[task],
                "parameter": None
            }

        return None