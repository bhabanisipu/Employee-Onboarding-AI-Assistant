# 🤝 AI-Powered Employee Onboarding Assistant

An AI-powered Employee Onboarding Assistant built using **Generative AI, LangChain, Retrieval-Augmented Generation (RAG), Groq Qwen, Ollama, ChromaDB, and Streamlit**.

The application helps organizations simplify the employee onboarding process by providing instant HR policy assistance, personalized onboarding guidance, task management, multilingual support, and AI-generated training plans.

---

## 📌 Business Problem

Employee onboarding is an important process in every organization. However, HR teams often spend significant time answering repetitive employee questions, explaining company policies, tracking onboarding tasks, and preparing training plans.

This manual process can be time-consuming and may create communication gaps for new employees.

To solve this problem, this project provides an AI-powered virtual HR assistant that automates and simplifies different onboarding activities.

## 🎯 Project Objectives

- Reduce repetitive HR workload.
- Provide instant answers to employee HR policy questions.
- Deliver personalized onboarding guidance.
- Track employee onboarding tasks and progress.
- Support employees in multiple languages.
- Generate personalized welcome messages and training plans.

## ✨ Key Features

### 1. 📚 HR Policy Q&A Assistant (RAG)

- Allows employees to ask questions about company HR policies.
- Loads and processes HR policy PDF documents.
- Splits documents into smaller chunks.
- Generates embeddings using Ollama.
- Stores document embeddings in ChromaDB.
- Retrieves relevant information using semantic search.
- Generates context-based answers using Groq Qwen.
- Displays source document names and page numbers.

### 2. 👤 Personalized Onboarding Guidance

- Provides onboarding guidance based on employee information.
- Uses employee name, department, role, experience level, and onboarding day.
- Retrieves relevant HR policy context.
- Generates personalized guidance using Groq Qwen.

### 3. ✅ Onboarding Task Management & Progress Tracking

- Displays employee-specific onboarding tasks.
- Shows completed and pending tasks.
- Allows employees to mark tasks as completed.
- Automatically calculates task completion percentage.
- Stores updated task information in JSON files.

### 4. 🌐 Multilingual HR Assistant

- Allows employees to select their preferred response language.
- Supports English, Hindi, and Odia responses.
- Uses HR policy context to generate answers.
- Helps employees understand company policies in their preferred language.

**Note:** The current implementation works best with English questions because the HR policy documents are in English. Multilingual query translation or multilingual embeddings can be added to improve retrieval for Hindi and Odia questions.

### 5. 🎓 AI Welcome Message & Personalized Training Plan Generator

- Generates a personalized welcome message.
- Creates a five-day training plan.
- Considers employee role, department, and experience level.
- Provides learning recommendations for freshers.
- Generates role-oriented training recommendations for experienced employees.

The generated training plans are suggestions, not official company requirements.

---

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| LangChain | LLM application development |
| Generative AI | AI-powered response generation |
| Groq Qwen | Large Language Model |
| Ollama (all-minilm) | Text embedding generation |
| ChromaDB | Vector database |
| RAG | Context-based question answering |
| PyPDF | PDF document loading |
| Streamlit | Web application frontend |
| JSON | Employee and task data storage |
| LangSmith | LLM application tracing and monitoring |

## 🏗️ Project Architecture

```text
Employee_Onboarding_AI_Assistant/
│
├── app.py
│
├── pages/
│   ├── 1_HR_Policy_Assistant.py
│   ├── 2_Personalized_Onboarding.py
│   ├── 3_My_Onboarding_Tasks.py
│   ├── 4_Multilingual_HR_Assistant.py
│   └── 5_Welcome_Training_Plan.py
│
├── src/
│   ├── __init__.py
│   ├── config.py
│   ├── llm_config.py
│   ├── document_loader.py
│   ├── text_splitter.py
│   ├── embeddings.py
│   ├── vector_store.py
│   ├── rag_pipeline.py
│   ├── personalization.py
│   ├── task_manager.py
│   ├── multilingual.py
│   └── training_generator.py
│
├── notebooks/
│
├── data/
│   ├── hr_documents/
│   └── sample_employee_data/
│
├── vectorstore/
│
├── .env
├── .gitignore
└── requirements.txt
```

## ⚙️ Installation & Setup
cd Employee_Onboarding_AI_Assistant
```

### 2. Create a Virtual Environment

```bash
python -m venv employee_env
```

Activate the environment.

**Windows PowerShell:**

```bash
.\employee_env\Scripts\Activate.ps1
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Install and Configure Ollama



Ensure the Ollama service is running.

### 5. Configure Environment Variables


### 6. Prepare HR Documents

Place your HR policy PDF documents inside:

```text
data/hr_documents/
```

### 7. Create the Vector Database

Run the document processing and vector store creation workflow to:

1. Load HR policy PDFs.
2. Split documents into chunks.
3. Generate embeddings.
4. Store embeddings in ChromaDB.

Run this process once when creating the vector database. Avoid repeatedly inserting the same documents.

### 8. Run the Application

```bash
streamlit run app.py
```

The application will open in your browser.

---

## 🔄 Application Workflow

```text
Employee
   |
   v
Streamlit Application
   |
   ├── HR Policy Assistant
   |       |
   |       v
   |   RAG Pipeline
   |       |
   |   ChromaDB + Ollama
   |       |
   |   Groq Qwen
   |
   ├── Personalized Onboarding
   |       |
   |   Employee Details + HR Context
   |       |
   |   Groq Qwen
   |
   ├── Onboarding Task Management
   |       |
   |   JSON Storage
   |
   ├── Multilingual HR Assistant
   |       |
   |   HR Context + Language Selection
   |       |
   |   Groq Qwen
   |
   └── Welcome & Training Plan
           |
       Employee Details
           |
       Groq Qwen
```

## 🚀 Future Enhancements

- Add multilingual query translation for better retrieval.
- Implement employee authentication and role-based access.
- Add an HR Admin Dashboard.
- Integrate a production database.
- Add document upload functionality for HR administrators.
- Implement employee onboarding notifications.
- Add analytics for onboarding completion and employee progress.

## 👨‍💻 Author

**Bhabani Sankar Sahoo**

B.Tech – Computer Science and Engineering (AI & ML)
