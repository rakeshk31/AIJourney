class Memory:

    def __init__(self):
        self.history = []

    def add_user_message(self, message):
        self.history.append(
            {
                "role": "user",
                "content": message
            }
        )

    def add_assistant_message(self, message,source="llm"):
        self.history.append(
            {
                "role": "assistant",
                "content": message,
                "source": source
            }
        )

    def get_history(self, limit=None):

        history = self.history

        # Remove tool responses
        history = [
            message
            for message in history
            if message.get("source") != "tool"
        ]

        if limit is None:
            return history

        return history[-limit:]