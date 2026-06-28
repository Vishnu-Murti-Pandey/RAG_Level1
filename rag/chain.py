from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate

from rag.retriever import get_retriever

from core.config import (
    OPENAI_API_KEY,
    MODEL_NAME
)


def get_llm():

    return ChatOpenAI(
        model=MODEL_NAME,
        api_key=OPENAI_API_KEY,
        temperature=0
    )


prompt = ChatPromptTemplate.from_template(
"""
You are a helpful assistant.

Answer only from the supplied context.

If the answer is not found,
say "I could not find that in the document."

Context:
{context}

Question:
{question}
"""
)


def ask_question(question: str):

    retriever = get_retriever()

    docs = retriever.invoke(question)

    context = "\n\n".join(
        doc.page_content
        for doc in docs
    )

    response = get_llm().invoke(
        prompt.format(
            context=context,
            question=question
        )
    )

    return {
        "answer": response.content,
        "sources": [
            {
                "file": doc.metadata["source"],
                "page": doc.metadata["page"]
            }
            for doc in docs
        ],
        "retrieved_chunks": [
            {
                "file": doc.metadata["source"],
                "page": doc.metadata["page"],
                "content": doc.page_content[:300]
            }
            for doc in docs
        ]
    }