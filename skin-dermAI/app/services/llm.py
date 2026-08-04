# import requests

# OLLAMA_URL = "http://localhost:11434/api/generate"

# MODEL = "phi3:latest"


# def generate_answer(question, chunks):

#     context = "\n\n".join(
#         [c["text"] for c in chunks]
#     )

#     context = context[:1000]

#     prompt = f"""
# You are DERMAI, a skincare assistant.

# Use ONLY the information in CONTEXT.

# If the answer is not found in CONTEXT, say:

# "I could not find reliable information about that."

# CONTEXT:
# {context}

# QUESTION:
# {question}

# ANSWER:
# """

#     try:

#         response = requests.post(
#             OLLAMA_URL,
#             json={
#                 "model": MODEL,
#                 "prompt": prompt,
#                 "stream": False
#             },
#             timeout=120
#         )

#         response.raise_for_status()

#         data = response.json()

#         return data.get(
#             "response",
#             "No response generated."
#         )

#     except Exception as e:

#         return f"LLM ERROR: {str(e)}"
import requests

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL = "phi3:latest"


def generate_answer(question, chunks, user_context="", chat_history=None, force_routine_format=False):
    chat_history = chat_history or []

    kb_context = "\n\n".join([
        c["text"] if isinstance(c, dict) else str(c)
        for c in chunks
    ])[:600]

    history_text = "\n".join([
        f"User: {item.get('question', '')}\nAssistant: {item.get('answer', '')}"
        for item in chat_history[-6:]
    ])[:400]

    routine_instruction = ""
    if force_routine_format:
        routine_instruction = """
If the user is asking for a skincare routine, return:
AM:
1. ...
2. ...
3. ...

PM:
1. ...
2. ...
3. ...

Keep it practical, concise, and personalized to the user's skin type, main concern, and latest scan if available.
"""

    prompt = f"""
You are DERMAI, a skincare assistant for a skincare website.

You should answer using:
1. KNOWLEDGE BASE for factual skincare guidance
2. USER PROFILE for personalization
3. CHAT HISTORY for continuity

If the knowledge base does not contain enough information, say so clearly, but still use the user profile to give safe, general guidance when possible.

Do not mention internal fields like "USER PROFILE" or "CHAT HISTORY" in your answer.

{routine_instruction}

USER PROFILE:
{user_context or "No user profile available."}

RECENT CHAT HISTORY:
{history_text or "No prior chat history."}

KNOWLEDGE BASE:
{kb_context or "No relevant knowledge retrieved."}

QUESTION:
{question}

ANSWER:
""".strip()

    try:
        response = requests.post(
            OLLAMA_URL,
            json={
                "model": MODEL,
                "prompt": prompt,
                "stream": False
            },
            timeout=600
        )
        response.raise_for_status()
        data = response.json()
        return data.get("response", "No response generated.").strip()

    except Exception as e:
        return f"LLM ERROR: {str(e)}"