#  Import libraries

from langchain_community.vectorstores import FAISS
from langchain_community.document_loaders import TextLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter

from langchain_ollama import OllamaLLM
from langchain_huggingface import HuggingFaceEmbeddings

import os


#  Define Roles 
ROLES = {
    "admin": {"finance": "full", "legal": "full", "hr": "full"},
    "manager": {"finance": "full", "legal": "summary", "hr": "full"},
    "employee": {"finance": "none", "legal": "none", "hr": "own"},
    "auditor": {"finance": "full", "legal": "full", "hr": "none"}
}


#  Load documents + metadata
base_path = os.path.dirname(__file__)

loaders = [
    TextLoader(os.path.join(base_path, "data/finance.txt")),
    TextLoader(os.path.join(base_path, "data/legal.txt")),
    TextLoader(os.path.join(base_path, "data/hr.txt"))
]

docs = []

for loader in loaders:
    loaded_docs = loader.load()

    for doc in loaded_docs:
        source = doc.metadata.get("source", "").lower()

        if "finance" in source:
            dept = "finance"
        elif "legal" in source:
            dept = "legal"
        elif "hr" in source:
            dept = "hr"
        else:
            dept = "unknown"

        doc.metadata["department"] = dept
        docs.append(doc)

#  Split documents
splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=50
)
chunks = splitter.split_documents(docs)

#  Embeddings + FAISS

embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")
db = FAISS.from_documents(chunks, embeddings)

#  Load LLM


llm = OllamaLLM(model="phi")

#  RBAC Filter Function

def rbac_filter(role, documents):
    filtered = []
    permissions = ROLES.get(role, {})

    for doc in documents:
        dept = doc.metadata.get("department")
        access = permissions.get(dept, "none")

        if access == "none":
            continue

        elif access == "full":
            filtered.append(doc)

        elif access == "summary":
            doc.page_content = doc.page_content[:200]
            filtered.append(doc)

        elif access == "own":
            # simple simulation (HR own records)
            if "employee" in doc.page_content.lower():
                filtered.append(doc)

    return filtered

#  Take Input

role = input("Enter your role (admin/manager/employee/auditor): ").lower()
query = input("\nAsk your question: ")


#  Retrieve documents
retrieved_docs = db.similarity_search(query, k=3)

print("\n--- Retrieved Chunks (Before RBAC) ---\n")
for i, doc in enumerate(retrieved_docs):
    print(f"Chunk {i+1} ({doc.metadata.get('department')}):")
    print(doc.page_content)
    print("----------------------")


#  Apply RBAC

filtered_docs = rbac_filter(role, retrieved_docs)

if not filtered_docs:
    print("\n❌ I don't have access to that information.")
    exit()

# DEBUG: After RBAC Filtering

print("\n--- After RBAC Filtering ---\n")
for i, doc in enumerate(filtered_docs):
    print(f"Chunk {i+1} ({doc.metadata.get('department')}):")
    print(doc.page_content)
    print("----------------------")
context = "\n".join([doc.page_content for doc in filtered_docs])


#  HARD SECURITY CHECK 
restricted_keywords = ["severance", "salary", "finance", "exit", "leave"]


if any(word in query.lower() for word in restricted_keywords):
    if not any(doc.metadata.get("department") == "finance" for doc in filtered_docs):
        print("\n--- Final Answer ---\n")
        print("I don't have access to that information.")
        exit()


#  Create context
context = "\n".join([doc.page_content for doc in filtered_docs])

# Secure Prompt
prompt = f"""
You are a secure enterprise assistant.

Rules:
- Answer ONLY using the given context
- Keep answers short and relevant
- Do NOT generate extra content like examples or code
- If information is not available:
  say "I don't have access to that information."

Context:
{context}

Question:
{query}

Answer:
"""

# Generate response

response = llm.invoke(prompt)
# CLEAN RESPONSE 
response = response.strip()


response = "\n".join(response.split("\n")[:3])

print("\n--- Final Answer ---\n")
print(response)