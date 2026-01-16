import PyPDF2
from docx import Document
import os

def read_pdf(file_path):
    print(f"--- Reading {file_path} ---")
    try:
        with open(file_path, 'rb') as file:
            reader = PyPDF2.PdfReader(file)
            # Read first few pages
            num_pages = min(len(reader.pages), 3)
            for i in range(num_pages):
                page = reader.pages[i]
                text = page.extract_text()
                print(f"Page {i+1}:\n{text}\n")
    except Exception as e:
        print(f"Error reading PDF: {e}")

def read_docx(file_path):
    print(f"--- Reading {file_path} ---")
    try:
        doc = Document(file_path)
        # Print first 10 paragraphs
        for i, para in enumerate(doc.paragraphs[:10]):
            print(f"Para {i+1}: {para.text}")
    except Exception as e:
        print(f"Error reading DOCX: {e}")

base_path = "g:\\3D_Objects\\Python_Works\\TPE INF 355 - FunQuizz"
pdf_path = os.path.join(base_path, "Projets TPE INF355.pdf")
docx_path = os.path.join(base_path, "TPE INF 355 - GROUPE 27 - FunQuizz.docx")

if os.path.exists(pdf_path):
    read_pdf(pdf_path)
else:
    print(f"File not found: {pdf_path}")

if os.path.exists(docx_path):
    read_docx(docx_path)
else:
    print(f"File not found: {docx_path}")
