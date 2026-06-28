from storage.vector_store import VectorStore
vector_store = VectorStore()


def get_retriever():
    return vector_store.get_retriever()