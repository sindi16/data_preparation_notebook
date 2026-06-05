import ollama

response = ollama.chat(
    model="llama3",
    messages=[
        {"role": "user", "content": "Say hello like a chef"}
    ]
)

print(response["message"]["content"])
