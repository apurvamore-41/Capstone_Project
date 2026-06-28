from model import *

def retrieve(query, k=5):

    query_embedding = embedder.encode(
        [query],
        convert_to_numpy=True
    )

    distances, indices = index.search(query_embedding, k)

    docs = []

    seen = set()

    for idx in indices[0]:

        doc = chunks[idx]

        text = doc.page_content.strip()

        if text not in seen:

            seen.add(text)

            docs.append(doc)

    return docs