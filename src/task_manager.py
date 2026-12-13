# Onboarding Task Management & Progress Tracking.

# This feature allows employees to:
# - View their assigned onboarding tasks.
# - Check completed and pending tasks.
# - Mark tasks as completed.
# - Track their onboarding progress.
# Unlike the previous features, this feature does not require an LLM or RAG. We will use Python and JSON.

import json

from src.config import TASK_FILE


def _normalize_task(task):
    """Return a task dict with compatibility fields used by the UI."""
    if not isinstance(task, dict):
        return task

    normalized = dict(task)
    normalized["task_name"] = normalized.get("task_name") or normalized.get("task") or "Untitled task"
    normalized["description"] = normalized.get("description") or normalized.get("task_details") or (
        f"Complete: {normalized['task_name']}"
    )

    if "task" not in normalized:
        normalized["task"] = normalized["task_name"]

    return normalized


def load_tasks():
    """Load onboarding tasks from JSON."""
    with open(TASK_FILE,"r",encoding="utf-8") as f:
        return json.load(f)


def get_employee_tasks(employee_id):
    """Get tasks for a particular employee."""

    tasks_data = load_tasks()
    employee_tasks = tasks_data.get(employee_id, [])

    return [_normalize_task(task) for task in employee_tasks]

def calculate_progress(employee_id):
    """Calculate employee task completion percentage."""

    tasks = get_employee_tasks(employee_id)

    if not tasks:
        return 0

    completed_tasks = sum(
        1 for task in tasks
        if task["status"] == "completed"
    )

    progress = (completed_tasks / len(tasks)) * 100

    return round(progress, 2)

def complete_task(employee_id,task_id):
    """Mark an employee task as completed."""

    tasks_data = load_tasks()

    employee_tasks = tasks_data.get(employee_id, [])

    for task in employee_tasks:
        if task["task_id"] == task_id:
            task["status"] = "completed"

            with open(TASK_FILE, "w", encoding="utf-8") as file:
                json.dump(tasks_data, file, indent=4)

            return True

    return False