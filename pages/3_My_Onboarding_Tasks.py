import json
import streamlit as st

from src.config import EMPLOYEE_FILE
from src.task_manager import (
    get_employee_tasks,
    calculate_progress,
    complete_task
)


st.set_page_config(
    page_title="My Onboarding Tasks",
    page_icon="✅",
    layout="wide"
)

st.title("✅ My Onboarding Tasks")
st.write(
    "View your onboarding tasks, "
    "update their status, and track your progress."
)

st.divider()


# Load employee data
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

employee_id = employee["employee_id"]


# Get employee tasks
tasks = get_employee_tasks(employee_id)


# Display progress
progress = calculate_progress(employee_id)

st.subheader("Your Onboarding Progress")

col1, col2 = st.columns(2)

with col1:
    st.metric("Completion", f"{progress}%")

with col2:
    st.metric(
        "Completed Tasks",
        f"{sum(1 for task in tasks if task['status'] == 'completed')} / {len(tasks)}"
    )

st.progress(progress / 100)

st.divider()


# Display tasks
st.subheader("Your Assigned Tasks")

if not tasks:
    st.info("No onboarding tasks assigned.")

else:
    for task in tasks:

        col1, col2 = st.columns([4, 1])

        with col1:
            task_name = task.get("task_name") or task.get("task") or "Untitled task"
            description = task.get("description") or "No task details provided."

            st.write(f"**{task_name}**")
            st.caption(description)

            st.write(
                f"Status: {task.get('status', 'pending').capitalize()}"
            )

        with col2:
            if task["status"] == "completed":
                st.success("Completed")

            else:
                if st.button(
                    "Mark Complete",
                    key=f"complete_{task['task_id']}"
                ):
                    complete_task(
                        employee_id,
                        task["task_id"]
                    )

                    st.rerun()

        st.divider()
