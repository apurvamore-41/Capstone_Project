from retriever import retrieve

docs = retrieve("What is Artificial Intelligence?")

for i, doc in enumerate(docs, start=1):

    print("=" * 60)

    print(f"Result {i}")

    print(doc.page_content)

    print("\nMetadata:")

    print(doc.metadata)
    