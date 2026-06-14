import os
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import Chroma
from google import genai

api_key = os.getenv("GOOGLE_API_KEY")
if not api_key:
    raise ValueError("Missing GOOGLE_API_KEY environment variable")

# Gemini Client
client = genai.Client(api_key=api_key)

# Embedding Model
embedding_model = HuggingFaceEmbeddings(
    model_name="sentence-transformers/paraphrase-MiniLM-L3-v2"
)

# Load Existing Database
vector_db = Chroma(
    persist_directory="./db",
    embedding_function=embedding_model
)

retriever = vector_db.as_retriever(
    search_kwargs={"k": 3}
)

print("\n=================================")
print(" RAG CHATBOT READY")
print("=================================\n")
print("Type 'exit' to quit.\n")

while True:
    query = input("Ask Question: ")

    if query.lower() == "exit":
        print("\nGoodbye!")
        break

    docs = retriever.get_relevant_documents(query)

    context = "\n".join(
        [doc.page_content for doc in docs]
    )

    prompt = f"""
You are an intelligent and helpful AI assistant.

The information provided in the CONTEXT section is your primary source of knowledge. Carefully analyze the context and answer the user's question in a natural, detailed, and easy-to-understand manner.

Instructions:
- Use the context as the source of truth.
- Combine information from multiple context chunks when needed.
- Explain concepts clearly with examples if appropriate.
- Do not mention the context or documents unless asked.
- Do not make up information that is not supported by the context.
- If the answer is not available in the context, respond exactly with:
  "I could not find enough information in the provided documents."

CONTEXT:
{context}

QUESTION:
{query}

ANSWER:
"""

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )

    print("\n================ ANSWER ================\n")
    print(response.text)
    print("\n========================================\n")