class ToolResult:

    def __init__(self, success, data=None, error=None):
        self.success = success
        self.data = data
        self.error = error

    def __repr__(self):
        return (
            f"ToolResult("
            f"success={self.success}, "
            f"data={self.data}, "
            f"error={self.error}"
            f")"
        )