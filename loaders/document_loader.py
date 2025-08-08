import json
import docx2txt
import fitz 
from pathlib import Path
from typing import Union


def load_txt(file_path: Path) -> str:
    with open(file_path, "r", encoding="utf-8") as f:
        return f.read()


def load_docx(file_path: Path) -> str:
    return docx2txt.process(file_path)


def load_pdf(file_path: Path) -> str:
    text = ""
    pdf_doc = fitz.open(file_path)
    for page in pdf_doc:
        text += page.get_text()
    return text


def load_json(file_path: Path) -> str:
    def flatten_json(y: Union[dict, list], prefix='') -> str:
        text = ""
        if isinstance(y, dict):
            for k, v in y.items():
                text += flatten_json(v, f"{prefix}{k}: ")
        elif isinstance(y, list):
            for i, v in enumerate(y):
                text += flatten_json(v, f"{prefix}[{i}]: ")
        else:
            text += f"{prefix}{y}\n"
        return text

    with open(file_path, "r", encoding="utf-8") as f:
        data = json.load(f)
        return flatten_json(data)


def load_document(file_path: Path) -> str:
    ext = file_path.suffix.lower()

    if ext == ".txt":
        return load_txt(file_path)
    elif ext == ".docx":
        return load_docx(file_path)
    elif ext == ".pdf":
        return load_pdf(file_path)
    elif ext == ".json":
        return load_json(file_path)
    else:
        raise ValueError(f"Unsupported file type: {ext}")
