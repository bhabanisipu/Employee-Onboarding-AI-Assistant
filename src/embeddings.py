from langchain_ollama import OllamaEmbeddings


def get_embedding_model():
    """
    Create and return the Ollama embedding model.
    """

    embedding_model = OllamaEmbeddings(
        model="all-minilm",
        base_url=""
    )

    return embedding_model