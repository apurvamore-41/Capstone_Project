from tools import retrieval_tool,save_question
from ollama_client import ask_llm


def run_agent(question):

    save_question(question)

    docs = retrieval_tool(question)

    answer,citations = ask_llm(question,docs)

    return answer,citations