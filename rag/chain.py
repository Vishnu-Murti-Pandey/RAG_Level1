# This is RAG chain.

from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate

from rag.retriever import get_retriever

from core.config import OPENAI_API_KEY


def get_llm():
    return ChatOpenAI(
        model="gpt-4.1-mini",
        api_key=OPENAI_API_KEY,
        temperature=0
    )

prompt = ChatPromptTemplate.from_template(
    """
You are a helpful assistant.

Answer only from the supplied context.

If answer is not present,
say "I could not find that in the document."

Context:
{context}

Question:
{question}
"""
)


def ask_question(question: str):
    
    llm = get_llm()

    retriever = get_retriever()

    docs = retriever.invoke(question)

    context = "\n\n".join(
        doc.page_content
        for doc in docs
    )

    response = llm.invoke(
        prompt.format(
            context=context,
            question=question
        )
    )

    return {
        "answer": response.content,
        "sources": [
            {
                "page": doc.metadata.get("page")
            }
            for doc in docs
        ],
        "retrieved_chunks": [
            doc.page_content[:300]
            for doc in docs
        ]
    }