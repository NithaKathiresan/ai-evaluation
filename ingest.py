from langchain_community.document_loaders import PyPDFLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
import os

DATA_PATH = "data"
DB_PATH = "faiss_db"

documents = []

for file in os.listdir(DATA_PATH):
    if file.endswith(".pdf"):
        print(f"📄 Loading {file}")
        loader = PyPDFLoader(os.path.join(DATA_PATH, file))
        docs = loader.load()
        print(f"   → Pages loaded: {len(docs)}")
        documents.extend(docs)

print(f"\n📚 Total documents loaded: {len(documents)}")

text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=800,
    chunk_overlap=200
)

chunks = text_splitter.split_documents(documents)
print(f"✂️ Total chunks created: {len(chunks)}")

if len(chunks) == 0:
    raise ValueError("❌ No text chunks created. Check PDF content.")

embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

db = FAISS.from_documents(chunks, embeddings)
db.save_local(DB_PATH)

print("✅ Documents ingested and vector DB created")
