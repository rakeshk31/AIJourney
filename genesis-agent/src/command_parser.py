class CommandParser:

    def parse(self, message):

        message = message.lower()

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

        return None