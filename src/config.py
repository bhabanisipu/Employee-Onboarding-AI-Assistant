from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

DATA_DIR = BASE_DIR / "data"

HR_DOCUMENT_DIR = DATA_DIR / "hr_document"

EMPLOYEE_DATA_DIR = DATA_DIR / "sample_employee_data"

VECTORSTORE_DIR = BASE_DIR / "vectorstore"

EMPLOYEE_FILE = EMPLOYEE_DATA_DIR / "employees.json"

TASK_FILE = EMPLOYEE_DATA_DIR / "onboarding_tasks.json"