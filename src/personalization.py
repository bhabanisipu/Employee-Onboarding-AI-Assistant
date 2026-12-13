# This feature provides onboarding guidance based on an employee's:
# - Name
# - Department
# - Job role
# - Experience level
# - Onboarding day
# For example, a Software Developer Fresher and an experienced HR Executive should receive different onboarding guidance.
from langchain_core.prompts import ChatPromptTemplate
from src.llm_config import llm
from src.rag_pipeline import retriever,format_docs

guidance_prompt = ChatPromptTemplate.from_template("""
You are an AI Employee Onboarding Assistant.

Provide personalized onboarding guidance using the
employee details and HR policy context.

Employee Details:
Name: {name}
Department: {department}
Role: {role}
Experience Level: {experience_level}
Onboarding Day: {onboarding_day}

Relevant HR Policy Context:
{context}

Instructions:
1. Give guidance according to the employee's role.
2. Consider the employee's experience level.
3. Consider their current onboarding day.
4. Use simple and friendly language.
5. Do not invent official company policies.
6. Clearly label general suggestions as recommendations.

Provide practical guidance for the employee.
""")

def get_personalized_guidance(employee):
    query = (
        f"Onboarding guidance for {employee['role']} "
        f"in {employee['department']}, "
        f"experience level {employee['experience_level']}"
    )

    retrieved_docs = retriever.invoke(query)
    context = format_docs(retrieved_docs)
    prompt_value = guidance_prompt.invoke({
        "name": employee["name"],
        "department": employee["department"],
        "role": employee["role"],
        "experience_level": employee["experience_level"],
        "onboarding_day": employee["onboarding_day"],
        "context": context
    })
    response = llm.invoke(prompt_value)
    return response.content
