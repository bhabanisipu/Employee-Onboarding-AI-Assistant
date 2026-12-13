# This feature allows employees to ask HR policy questions and receive answers in their preferred language:
# - English
# - Hindi
# - Odia
# We will use ChromaDB for retrieving HR information and Groq Qwen for generating answers in the selected language.

from src.llm_config import llm
from src.rag_pipeline import retriever,format_docs
from langchain_core.prompts import ChatPromptTemplate

multilingual_prompt = ChatPromptTemplate.from_template("""
You are a multilingual AI HR assistant.

Answer the employee's question using only the
HR policy context provided below.

Employee Question:
{question}

HR Policy Context:
{context}

Required Response Language:
{language}

Instructions:
1. Answer completely in the selected language.
2. Use simple and easy-to-understand language.
3. Do not invent HR rules or policies.
4. If the answer is not available in the context,
   explain that the employee should contact HR.
5. Keep the answer clear and helpful.
""")

def ask_multilingual_question(question, language):
    retrieved_docs = retriever.invoke(question)
    context = format_docs(retrieved_docs)
    prompt_value = multilingual_prompt.invoke({
        "question": question,
        "context": context,
        "language": language
    })
    response = llm.invoke(prompt_value)
    return response.content