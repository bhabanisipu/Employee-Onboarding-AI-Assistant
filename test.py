
import json

from src.config import EMPLOYEE_FILE
from src.document_loader import load_hr_documents
from src.text_splitter import split_documents
from src.vector_store import create_vector_store


# Test 1: Load HR documents
documents = load_hr_documents()

print("Total PDF pages:", len(documents))


# Test 2: Split documents
chunks = split_documents(documents)

print("Total text chunks:", len(chunks))


# Test 3: Create vector database
vector_store = create_vector_store(chunks)

print("Vector database created.")
print("Total stored chunks:", vector_store._collection.count())


# Test 4: Load employee data
with open(EMPLOYEE_FILE, "r", encoding="utf-8") as file:
    employees = json.load(file)

print("Total employees:", len(employees))


print("\nBasic setup testing completed!")

from src.multilingual import ask_multilingual_question

question = "How many casual leaves are available?"

# English
print("ENGLISH:")
print(ask_multilingual_question(question, "English"))

# Hindi
print("\nHINDI:")
print(ask_multilingual_question(question, "Hindi"))

# Odia
print("\nODIA:")
print(ask_multilingual_question(question, "Odia"))

import json

from src.config import EMPLOYEE_FILE
from src.training_generator import generate_training_plan


with open(EMPLOYEE_FILE, "r", encoding="utf-8") as file:
    employees = json.load(file)

employee = employees[0]

result = generate_training_plan(employee)

print(result)