from retriever import retrieve
from ollama_client import ask_llm

print("="*60)
print("Capstone AI Document Assistant")
print("="*60)

while True:

    question = input("\nAsk a question (or type exit): ")

    if question.lower()=="exit":
        break

    from agent import run_agent

    answer,citations=run_agent(question)

    print("\nAnswer:\n")

    print(answer)

    print("\nSources Used:\n")

    for c in citations:

        print("-",c)