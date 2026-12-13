import json
import streamlit as st

from src.config import EMPLOYEE_FILE
from src.personalization import get_personalized_guidance

st.set_page_config(
    page_title="Personalized Onboarding",
    page_icon="👤",
    layout="wide"
)

st.title("👤 Personalized Onboarding")
st.write(
    "Get personalized onboarding guidance "
    "based on your employee profile."
)

st.divider()

with open(EMPLOYEE_FILE, "r", encoding="utf-8") as file:
    employees = json.load(file)


# Select employee
employee_names = [
    employee["name"] for employee in employees
]

selected_name = st.selectbox(
    "Select Employee",
    employee_names
)

employee = next(
    emp for emp in employees
    if emp["name"] == selected_name
)

st.subheader("Employee Details")

col1, col2, col3 = st.columns(3)

with col1:
    st.write("**Name:**", employee["name"])
    st.write("**Department:**", employee["department"])

with col2:
    st.write("**Role:**", employee["role"])
    st.write("**Experience:**", employee["experience_level"])

with col3:
    st.write("**Onboarding Day:**", employee["onboarding_day"])


st.divider()


# Generate personalized guidance
if st.button("Generate My Guidance", type="primary"):

    with st.spinner("Generating personalized guidance..."):

        try:
            guidance = get_personalized_guidance(employee)

            st.subheader("Your Personalized Guidance")
            st.write(guidance)

        except Exception as e:
            st.error(f"Something went wrong: {e}")
