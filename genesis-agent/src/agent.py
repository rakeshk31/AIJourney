import ollama

MODEL = "qwen3.5:2b"

def chat(messages):

    print("\nSending to Ollama...")
    response = ollama.chat(
        model=MODEL,
        messages=messages
    )

    print("\nRaw Response:")
    print(response)

    return response["message"]["content"]