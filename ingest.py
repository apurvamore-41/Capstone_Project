import os
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter

pdf_folder = "corpus"

documents = []

for file in os.listdir(pdf_folder):

    if file.endswith(".pdf"):

        path = os.path.join(pdf_folder, file)

        loader = PyPDFLoader(path)

        docs = loader.load()

        documents.extend(docs)

print("Total Pages:", len(documents))

splitter = RecursiveCharacterTextSplitter(

    chunk_size=500,

    chunk_overlap=100

)

chunks = splitter.split_documents(documents)

filtered_chunks = []

for chunk in chunks:

    text = chunk.page_content.strip()

    # Remove tiny chunks
    if len(text) < 120:
        continue

    # Skip bibliography/reference sections
    lower = text.lower()

    if "references" in lower:
        continue

    if "bibliography" in lower:
        continue

    filtered_chunks.append(chunk)

chunks = filtered_chunks

print("Filtered Chunks:", len(chunks))