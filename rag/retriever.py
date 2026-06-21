from langchain_openai import OpenAIEmbeddings
from langchain_community.vectorstores import FAISS


def get_retriever():

    embeddings = OpenAIEmbeddings()

    db = FAISS.load_local(
        "vector_store",
        embeddings,
        allow_dangerous_deserialization=True
    )

    return db.as_retriever(
        search_kwargs={"k": 4}
    )