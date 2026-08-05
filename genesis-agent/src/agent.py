import ollama

MODEL = "phi:latest"

def chat(messages):

    print("\nSending to Ollama...")
    response = ollama.chat(
        model=MODEL,
        messages=messages
    )

    print("\nRaw Response:")
    print(response)

    return response["message"]["content"]