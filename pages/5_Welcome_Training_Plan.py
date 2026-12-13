import json
import streamlit as st

from src.config import EMPLOYEE_FILE
from src.training_generator import generate_training_plan


st.set_page_config(
    page_title="Welcome & Training Plan",
    page_icon="🎓",
    layout="wide"
)

st.title("🎓 Welcome Message & Training Plan Generator")

st.write(
    "Generate a personalized welcome message "
    "and five-day training plan for new employees."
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


# Get selected employee
employee = next(
    emp for emp in employees
    if emp["name"] == selected_name
)


# Display employee details
st.subheader("Employee Details")

col1, col2 = st.columns(2)

with col1:
    st.write("**Name:**", employee["name"])
    st.write("**Department:**", employee["department"])

with col2:
    st.write("**Role:**", employee["role"])
    st.write("**Experience:**", employee["experience_level"])


st.divider()


# Generate welcome message and training plan
if st.button("Generate Welcome & Training Plan", type="primary"):

    with st.spinner("Generating personalized training plan..."):

        try:
            result = generate_training_plan(employee)

            st.subheader("Your Welcome Message & Training Plan")

            st.markdown(result)

        except Exception as e:
            st.error(f"Something went wrong: {e}")
