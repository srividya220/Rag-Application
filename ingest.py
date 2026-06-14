from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import Chroma
# Load PDF
loader = PyPDFLoader("data/os_notes.pdf")
documents = loader.load()
print(f"\nLoaded {len(documents)} pages")
# Chunking
splitter = RecursiveCharacterTextSplitter(
chunk_size=500,
chunk_overlap=50
)
chunks = splitter.split_documents(documents)
print(f"Created {len(chunks)} chunks")
# Embedding Model
embedding_model = HuggingFaceEmbeddings(
model_name="sentence-transformers/paraphrase-MiniLM-L3-v2"
)
# Store in ChromaDB
vector_db = Chroma.from_documents(
documents=chunks,
embedding=embedding_model,
persist_directory="./db"
)
print("\nEmbeddings stored successfully!")
print("Database created inside ./db")