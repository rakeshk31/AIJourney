from conversation import ConversationManager

conversation = ConversationManager()

print("=" * 50)
print("Genesis Agent v0.2")
print("Type 'exit' to quit.")
print("=" * 50)

while True:

    user_input = input("\nYou: ")

    if user_input.lower() == "exit":
        print("Goodbye!")
        break

    response = conversation.ask(user_input)

    print("\nAgent:", response)