import faiss
import pickle

from sentence_transformers import SentenceTransformer

embedder = SentenceTransformer("all-MiniLM-L6-v2")

index = faiss.read_index("index/faiss.index")

with open("index/chunks.pkl", "rb") as f:
    chunks = pickle.load(f)