# Enterprise RBAC RAG System

## 1. Overview

This project implements a Retrieval-Augmented Generation (RAG) system with Role-Based Access Control (RBAC) using a locally hosted LLM.

The system retrieves relevant documents and filters them based on user roles before generating responses.

---

## 2. Features

* Local LLM using Ollama (phi model)
* FAISS vector database for retrieval
* HuggingFace embeddings for semantic search
* Role-Based Access Control (RBAC)
* Secure prompt to prevent hallucination
* Protection against unauthorized data access

---

## 3. Tech Stack

* Python
* LangChain
* FAISS (vector store)
* HuggingFace Embeddings
* Ollama (local LLM)

---

## 4. Project Structure

```
/submission
  /src
    main.py
    /data
      finance.txt
      legal.txt
      hr.txt
  /docs
    task2_prompt_design.md
    task3_adversarial_tests.md
    task4_client_brief.md
  README.md
```

---
## 5. Dependencies & Setup

Install all required packages using:

pip install -U langchain-community langchain-ollama langchain-huggingface faiss-cpu sentence-transformers

If you face issues, try:

python -m pip install langchain-community langchain-ollama langchain-huggingface faiss-cpu sentence-transformers

---

## Required Imports (used in project)

from langchain_community.vectorstores import FAISS
from langchain_community.document_loaders import TextLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_ollama import OllamaLLM
from langchain_huggingface import HuggingFaceEmbeddings
import os

## 6. How to Run

### Step 1: Install dependencies

```
pip install -U langchain-community langchain-ollama langchain-huggingface faiss-cpu sentence-transformers
```

### Step 2: Install Ollama

Make sure Ollama is installed and running.

Pull the model:

```
ollama pull phi
```

---

### Step 3: Run the system

```
cd src
python main.py
```

---

## 7. How It Works

1. Documents are loaded and split into chunks
2. Each chunk is embedded and stored in FAISS
3. User enters role and query
4. Relevant chunks are retrieved
5. RBAC filter removes unauthorized data
6. Filtered context is passed to LLM
7. LLM generates a secure response

---

## 8. RBAC Design

| Role     | Finance | Legal   | HR               |
| -------- | ------- | ------- | ---------------- |
| admin    | Full    | Full    | Full             |
| manager  | Full    | Summary | Full             |
| employee | None    | None    | Own records only |
| auditor  | Full    | Full    | None             |

---

## 9. Security Approach

The system uses **defense in depth**:

* RBAC filtering at retrieval stage
* Secure prompt to restrict model behavior
* Additional checks to prevent restricted queries

---
## 10. What is implemented vs not implemented

- Fully implemented:
  - RAG pipeline
  - RBAC filtering
  - Prompt-based security
  - Adversarial testing

- Limitations:
  - Local LLM may generate extra information
  - Keyword-based security is not perfect

## 11. Limitations

* Keyword-based security checks may not cover all cases
* Local LLM (phi) may have weaker instruction following
* Synthetic dataset used for demonstration

---

## 12. Future Improvements

* Better access control with user identity
* More robust adversarial detection
* Improved LLM with stronger instruction following

---

## 13. Conclusion

This system demonstrates a secure enterprise RAG pipeline with RBAC enforcement and prompt-based safeguards, ensuring controlled and reliable information retrieval.
