import numpy as np
import faiss
from sentence_transformers import SentenceTransformer
import ollama
from memory import get_memory, update_memory

# Load stored text chunks
texts = np.load("vectorstore/texts.npy", allow_pickle=True)

# Load FAISS index
index = faiss.read_index("vectorstore/index.faiss")

# Embedding model
embed_model = SentenceTransformer("all-MiniLM-L6-v2")


def answer_query(query):

    # Convert query to embedding
    query_embedding = embed_model.encode(query)

    query_vector = np.array([query_embedding])

    # Retrieve top 3 similar chunks
    distances, indices = index.search(query_vector, 3)

    context = ""
    citations = []

    for i in indices[0]:
        context += texts[i] + "\n"
        citations.append(i)

    # Retrieve conversation memory
    memory_context = get_memory()

    prompt = f"""
You are a helpful research assistant.

Use the provided context to answer the question.

Context:
{context}

Conversation history:
{memory_context}

Question:
{query}

Provide a clear answer and reference the information source if possible.
"""

    # Generate response using Ollama
    response = ollama.chat(
        model="llama3",
        messages=[
            {"role": "user", "content": prompt}
        ]
    )

    answer = response["message"]["content"]

    # Update conversation memory
    update_memory(query, answer)

    return answer, citations