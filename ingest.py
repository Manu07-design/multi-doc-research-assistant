from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import CharacterTextSplitter
from sentence_transformers import SentenceTransformer
import faiss
import numpy as np
import os

model = SentenceTransformer("all-MiniLM-L6-v2")

all_texts = []

for file in os.listdir("data"):
    if file.endswith(".pdf"):
        loader = PyPDFLoader(f"data/{file}")
        pages = loader.load()

        splitter = CharacterTextSplitter(
            chunk_size=500,
            chunk_overlap=50
        )

        docs = splitter.split_documents(pages)

        for d in docs:
            all_texts.append(d.page_content)

embeddings = model.encode(all_texts)

dimension = embeddings.shape[1]

index = faiss.IndexFlatL2(dimension)
index.add(np.array(embeddings))

os.makedirs("vectorstore", exist_ok=True)

np.save("vectorstore/texts.npy", all_texts)
faiss.write_index(index, "vectorstore/index.faiss")

print("Vector database created successfully.")