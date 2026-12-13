from langchain_ollama import OllamaEmbeddings


def get_embedding_model():
    """
    Create and return the Ollama embedding model.
    """

    embedding_model = OllamaEmbeddings(
        model="all-minilm",
        base_url="http://127.0.0.1:11434"
    )

    return embedding_model