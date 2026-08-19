from memory_store import MemoryStore


store = MemoryStore(
    "test_genesis.db"
)


# Create conversation
conversation_id = store.create_conversation()

print(
    f"Conversation ID: {conversation_id}"
)


# Save user message
store.save_message(
    conversation_id,
    "user",
    "My project is Genesis",
    "user"
)


# Save assistant message
store.save_message(
    conversation_id,
    "assistant",
    "Understood.",
    "llm"
)


# Load messages
messages = store.load_messages(
    conversation_id
)


print("\nLoaded messages:")

for message in messages:
    print(message)


store.close()