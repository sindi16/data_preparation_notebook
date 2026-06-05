import ollama


class OllamaLLM:
    def __init__(self, model="phi3"):
        self.model = model

    def generate(self, query, recipes):

        # ⚡ IMPORTANT: keep context small
        recipes = recipes[:2]

        context = "\n\n".join(recipes)

        prompt = f"""
You are a cooking assistant chatbot.

User question:
{query}

Retrieved recipes:
{context}

Instructions:
- Use ONLY the retrieved recipes
- Recommend the best matching recipe
- Explain why it matches
- Summarize ingredients simply
- Summarize steps simply
- If no good match exists, say: "I couldn't find a good recipe"
- Keep response short and natural
"""

        try:
            response = ollama.chat(
                model=self.model,
                messages=[
                    {
                        "role": "user",
                        "content": prompt
                    }
                ],
                options={
                    "temperature": 0.5,
                    "num_ctx": 1024   # ⚡ lighter for phi3
                }
            )

            return response["message"]["content"]

        except Exception as e:
            return f"LLM Error: {str(e)}"