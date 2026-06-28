import os
import pickle
import faiss
import numpy as np

from sentence_transformers import SentenceTransformer

from ingest import chunks

# Load embedding model
embedder = SentenceTransformer("all-MiniLM-L6-v2")

print("Generating embeddings...")

texts = [chunk.page_content for chunk in chunks]

embeddings = embedder.encode(
    texts,
    convert_to_numpy=True,
    show_progress_bar=True
)

dimension = embeddings.shape[1]

index = faiss.IndexFlatL2(dimension)

index.add(embeddings)

os.makedirs("index", exist_ok=True)

faiss.write_index(index, "index/faiss.index")

with open("index/chunks.pkl", "wb") as f:
    pickle.dump(chunks, f)

print("FAISS index created successfully!")
print(f"Indexed {len(chunks)} chunks.")