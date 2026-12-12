from pathlib import Path
import pymupdf

def read_resume(pdf_path):
    resume_text = ""

    with pymupdf.open(pdf_path) as doc:
        for page in doc:
            resume_text += page.get_text() + "\n"

    return resume_text


if __name__ == "__main__":
    resume_folder = Path("data/data/data/INFORMATION-TECHNOLOGY")

    pdf_files = list(resume_folder.glob("*.pdf"))

    print("Total PDFs found:", len(pdf_files))
   