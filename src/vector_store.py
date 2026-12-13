from langchain_chroma import Chroma

from src.config import VECTORSTORE_DIR
from src.embeddings import get_embedding_model

COLLECTION_NAME = "employee_hr_policies"

def create_vector_store(chunks):
    """
    Create and save the HR policy vector store.
    """
    embedding_model = get_embedding_model()

    vector_store = Chroma.from_documents(
        documents=chunks,
        embedding=embedding_model,
        collection_name=COLLECTION_NAME,
        persist_directory=str(VECTORSTORE_DIR)
    )

    return vector_store

def load_vector_store():
    """
    Load the existing HR policy vector store.
    """
    embedding_model = get_embedding_model()
    vector_store = Chroma(
        collection_name=COLLECTION_NAME,
        embedding_function=embedding_model,
        persist_directory=str(VECTORSTORE_DIR)
    )
    return vector_store