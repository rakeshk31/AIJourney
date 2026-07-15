import ollama


MODEL = "qwen3.5:2b"


def chat(user_message: str) -> str:

    response = ollama.chat(
        model=MODEL,
        messages=[
            {
                "role": "user",
                "content": user_message
            }
        ]
    )

    return response["message"]["content"]