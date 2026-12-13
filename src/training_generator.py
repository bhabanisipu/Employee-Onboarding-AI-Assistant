# AI Welcome Message and Personalized Training Plan Generator.

# This feature generates:
# 1. A personalized welcome message for a new employee.
# 2. A five-day training plan based on their role, department, and experience level.
# For example, a Software Developer Fresher and an experienced HR Executive will receive different training plans.

from langchain_core.prompts import ChatPromptTemplate

from src.llm_config import llm

training_prompt = ChatPromptTemplate.from_template("""
You are an AI Employee Onboarding Assistant.

Generate a personalized welcome message and
a five-day training plan for the employee.

Employee Details:
Name: {name}
Department: {department}
Role: {role}
Experience Level: {experience_level}
Onboarding Day: {onboarding_day}

Instructions:

1. Start with a friendly welcome message.
2. Create a five-day training plan.
3. Customize the plan according to the employee's role.
4. For freshers, focus on fundamentals and learning.
5. For experienced employees, focus on company
   workflows, tools, and responsibilities.
6. Use simple and professional language.
7. Present the training plan as recommendations,
   not official company requirements.

Output Format:

Welcome Message:
[Write welcome message]

Five-Day Training Plan:
Day 1:
Day 2:
Day 3:
Day 4:
Day 5:
""")


def generate_training_plan(employee):

    prompt_value = training_prompt.invoke({
        "name": employee["name"],
        "department": employee["department"],
        "role": employee["role"],
        "experience_level": employee["experience_level"],
        "onboarding_day": employee["onboarding_day"]
    })

    # Generate welcome message and training plan
    response = llm.invoke(prompt_value)

    return response.content
