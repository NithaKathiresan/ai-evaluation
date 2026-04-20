from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.llms import Ollama
from langchain.chains import RetrievalQA

# Load embeddings
embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

# Load FAISS DB
db = FAISS.load_local(
    "faiss_db",
    embeddings,
    allow_dangerous_deserialization=True
)

# Connect to running Ollama model
llm = Ollama(model="llama3")

# Create RAG chain
qa = RetrievalQA.from_chain_type(
    llm=llm,
    chain_type="stuff",
    retriever=db.as_retriever(search_kwargs={"k": 3}),
    return_source_documents=True
)

print("📘 Research Paper RAG Assistant Ready")

while True:
    query = input("\n❓ Ask a question (or type 'exit'): ")
    if query.lower() == "exit":
        break

    result = qa(query)
    print("\n🧠 Answer:\n", result["result"])

    print("\n📄 Sources:")
    for doc in result["source_documents"]:
        print("-", doc.metadata.get("source", "unknown"))
