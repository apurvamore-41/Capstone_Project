from retriever import retrieve

def retrieval_tool(question):

    docs = retrieve(question)

    return docs


def save_question(question):

    with open("questions.log","a",encoding="utf8") as f:

        f.write(question+"\n")

    return "Question saved."