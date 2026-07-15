from agent import chat

print("=" * 50)
print("Genesis Agent v0.1")
print("Type 'exit' to quit.")
print("=" * 50)

while True:
    user_input = input("\nYou: ")

    if user_input.lower() == "exit":
        print("Goodbye!")
        break

    response = chat(user_input)

    print("\nAgent:", response)