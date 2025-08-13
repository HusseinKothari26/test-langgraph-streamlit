import chromadb
from langchain.vectorstores import Chroma
from langchain.embeddings import HuggingFaceEmbeddings

class MemoryManager:
    def __init__(self, persist_directory="./chroma_db"):
        self.persist_directory = persist_directory
        self.embedding = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")
        self.client = chromadb.PersistentClient(path=persist_directory)
        self.vectorstore = Chroma(client=self.client, embedding_function=self.embedding)

    def save_message(self, message, metadata=None):
        self.vectorstore.add_texts([message], metadatas=[metadata or {}])

    def get_similar(self, query, k=5):
        return self.vectorstore.similarity_search(query, k=k)
