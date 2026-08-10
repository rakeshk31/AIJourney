import ollama


MODEL = "qwen3:4b"


def chat(messages, response_format=None):

    print("\nSending to Ollama...")

    request = {
        "model": MODEL,
        "messages": messages,
        "options": {
            "temperature": 0
        }
    }

    if response_format is not None:
        request["format"] = response_format

    response = ollama.chat(**request)

    print("\nRaw Response:")
    print(response)

    return response["message"]["content"]