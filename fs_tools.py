import os
from pathlib import Path
import fitz
from docx import Document


def read_file(filepath: str):

    try:
        path = Path(filepath)

        if not path.exists():
            return {"status": "error", "message": "file not found"}

        text = ""

        if path.suffix == ".pdf":

            pdf = fitz.open(filepath)

            for page in pdf:
                text += page.get_text()

        elif path.suffix == ".docx":

            doc = Document(filepath)

            for para in doc.paragraphs:
                text += para.text + "\n"

        elif path.suffix == ".txt":

            with open(filepath, "r", encoding="utf-8") as f:
                text = f.read()

        else:

            return {"status": "error", "message": "unsupported file"}


        return {
            "status": "success",
            "file_name": path.name,
            "content": text
        }

    except Exception as e:

        return {"status": "error", "message": str(e)}



def list_files(directory: str, extension=None):

    try:

        path = Path(directory)

        files = []

        for file in path.iterdir():

            if file.is_file():

                if extension:

                    if file.suffix != extension:
                        continue

                files.append(file.name)

        return files

    except Exception as e:

        return str(e)



def write_file(filepath: str, content: str):

    try:

        os.makedirs(os.path.dirname(filepath), exist_ok=True)

        with open(filepath, "w") as f:

            f.write(content)

        return "file created"

    except Exception as e:

        return str(e)



def search_in_file(filepath: str, keyword: str):

    data = read_file(filepath)

    text = data["content"].lower()

    keyword = keyword.lower()

    matches = []

    for line in text.split("\n"):

        if keyword in line:

            matches.append(line)

    return matches