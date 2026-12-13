from langchain_community.document_loaders import PyPDFLoader

from src.config import HR_DOCUMENT_DIR

def load_hr_documents():
    """
    Load all HR policy PDF files.
    """
    documents = []

    pdf_files = list(HR_DOCUMENT_DIR.glob("*.pdf"))

    for pdf_file in pdf_files:
        loader = PyPDFLoader(str(pdf_file))
        pages = loader.load()
        documents.extend(pages)

    return documents
