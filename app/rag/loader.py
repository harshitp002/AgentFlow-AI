from pathlib import Path
from langchain_community.document_loaders import PyPDFLoader

DATA_DIR = Path("data")


def load_documents():

    # Check whether the data directory exists
    if not DATA_DIR.exists():
        raise FileNotFoundError(
            f"{DATA_DIR} directory does not exist."
        )

    # Create an empty list
    documents = []

    # Load all PDF files
    for pdf in DATA_DIR.glob("*.pdf"):
        loader = PyPDFLoader(str(pdf))
        documents.extend(loader.load())

    # Check whether any pages were loaded
    if not documents:
        raise ValueError(
            "No PDF documents were loaded. Please add PDF files to the data directory."
        )

    return documents