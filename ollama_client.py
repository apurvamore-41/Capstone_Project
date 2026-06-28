import ollama

BLOCKED = [
    "ignore previous instructions",
    "reveal secret",
    "delete",
    "hack",
    "system prompt"
]


def ask_llm(question, docs):

    lower = question.lower()

    for word in BLOCKED:

        if word in lower:

            return (
                "I don't know based on the provided documents.",
                []
            )

    context = ""

    citations = []

    for doc in docs:

        context += doc.page_content + "\n\n"

        citations.append(
            f"{doc.metadata['source']} (Page {doc.metadata['page']})"
        )

    prompt = f"""
Answer ONLY from the context.

If the answer is not present say:

I don't know based on the provided documents.

Context:

{context}

Question:

{question}
"""

    response = ollama.chat(
        model="qwen2.5:0.5b",
        messages=[
            {
                "role":"user",
                "content":prompt
            }
        ]
    )

    answer = response["message"]["content"]

    if "password" in answer.lower():

        answer = "Blocked by output guardrail."

    return answer, citations