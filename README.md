# Multi-Document Research Assistant (Advanced RAG)

An AI-powered research assistant capable of answering questions from multiple documents using Retrieval Augmented Generation (RAG).

This project runs **fully locally using Ollama**, meaning no paid APIs are required.


#  Overview

Large Language Models often hallucinate when they lack knowledge.

This project solves that problem using **Retrieval Augmented Generation (RAG)**.

The system retrieves relevant information from documents and provides accurate answers using a local LLM.


# Architecture

Documents  
↓  
Text Chunking  
↓  
Sentence Embeddings  
↓  
FAISS Vector Database  
↓  
Semantic Retrieval  
↓  
Ollama LLM Response  


# Features

• Multi-document ingestion  
• Semantic search using embeddings  
• FAISS vector database  
• Conversation memory  
• Answer citations  
• Fully local LLM using Ollama  
• Streamlit web interface  

# Tech Stack

Python  
Sentence Transformers  
FAISS  
Streamlit  
LangChain  
Ollama  


# Project Structure


multi-doc-research-assistant/
│
├── app.py
├── ingest.py
├── rag_pipeline.py
├── memory.py
├── requirements.txt
├── README.md
│
├── data/
│ └── sample_ai_ml_notes.pdf
│
├── vectorstore/
│
└── screenshots/


# Installation

Clone the repository


git clone https://github.com/Manu07-design/multi-doc-research-assistant.git

cd multi-doc-research-assistant


Install dependencies


pip install -r requirements.txt


# Install Ollama

Download and install Ollama:

https://ollama.com

Pull a model


ollama pull llama3


# Run the Project

Step 1 — Build vector database


python ingest.py


Step 2 — Run the Streamlit app

streamlit run app.py

Open browser

http://localhost:8501


# Example Questions


What is machine learning?

Explain gradient descent.

What are neural networks used for?


# Demo

Screenshots of the interface are available in the screenshots folder.


# Author

MANOHAR  
BTech CSE (AIML)  
Exploring NLP, Vector Databases, and Generative AI