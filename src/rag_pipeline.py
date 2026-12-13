# this feature is used for hr policy question answering. like company casual leave,sick leave etc...

from pathlib import Path
from src.vector_store import load_vector_store
from langchain_core.prompts import ChatPromptTemplate

from src.llm_config import llm

vector_store = load_vector_store()

retriever = vector_store.as_retriever(
    search_kwargs={"k": 3}
)

hr_prompt = ChatPromptTemplate.from_template("""
You are an AI Employee HR Assistant.

Answer the employee's question using only the
HR policy context provided below.

If the answer is not available in the context,
say:
"I could not find this information in the
available HR policies. Please contact HR."

Do not invent company rules or policies.

HR Policy Context:
{context}

Employee Question:
{question}

Provide a clear and simple answer.
""")

def format_docs(docs):
    return "\n\n".join(
        doc.page_content for doc in docs
    )

def ask_hr_question(question):
    retriever_docs = retriever.invoke(question)
    context = format_docs(retriever_docs)
    prompt_values = hr_prompt.invoke({
        "question":question,
        "context":context
    })

    response = llm.invoke(prompt_values)

    sources = []

    for doc in retriever_docs:
        source = Path(
            doc.metadata.get("source", "Unknown")
        ).name

        page = doc.metadata.get("page", "Unknown")

        if isinstance(page, int):
            page += 1

        source_info = {
            "document": source,
            "page": page
        }

        if source_info not in sources:
            sources.append(source_info)

    return {
        "answer": response.content,
        "sources": sources
    }