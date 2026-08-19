from memory_store import MemoryStore


class Memory:

    def __init__(self, db_path="genesis.db"):

        # -------------------------------------------------
        # Persistent storage
        # -------------------------------------------------

        self.store = MemoryStore(db_path)

        # -------------------------------------------------
        # Load the latest conversation
        # -------------------------------------------------

        latest_conversation = (
            self.store.get_latest_conversation()
        )

        # -------------------------------------------------
        # Create a conversation if none exists
        # -------------------------------------------------

        if latest_conversation is None:

            self.conversation_id = (
                self.store.create_conversation()
            )

        else:

            self.conversation_id = (
                latest_conversation
            )

        # -------------------------------------------------
        # Load existing conversation history
        # -------------------------------------------------

        self.history = self.store.load_messages(
            self.conversation_id
        )

    # -------------------------------------------------
    # Add user message
    # -------------------------------------------------

    def add_user_message(self, message):

        message_data = {
            "role": "user",
            "content": message
        }

        # Add to current in-memory history
        self.history.append(
            message_data
        )

        # Persist to SQLite
        self.store.save_message(
            self.conversation_id,
            "user",
            message,
            "user"
        )

    # -------------------------------------------------
    # Add assistant message
    # -------------------------------------------------

    def add_assistant_message(
        self,
        message,
        source="llm"
    ):

        message_data = {
            "role": "assistant",
            "content": message,
            "source": source
        }

        # Add to current in-memory history
        self.history.append(
            message_data
        )

        # Persist to SQLite
        self.store.save_message(
            self.conversation_id,
            "assistant",
            message,
            source
        )

    # -------------------------------------------------
    # Get conversation history
    # -------------------------------------------------

    def get_history(self, limit=None):

        # Remove internal tool results
        history = [
            message
            for message in self.history
            if message.get("source") != "tool"
        ]

        # Return complete history
        if limit is None:
            return history

        # Return only the most recent messages
        return history[-limit:]

    # -------------------------------------------------
    # Close memory
    # -------------------------------------------------

    def close(self):

        self.store.close()