import os
from typing import List
from PyPDF2 import PdfReader
from colorama import Fore
from app.core.config import DOCS_DIR, CHUNK_SIZE, CHUNK_OVERLAP

class DocumentProcessor:
    @staticmethod
    def extract_text_from_pdf(path: str) -> str:
        text = ""
        try:
            reader = PdfReader(path)
            for page in reader.pages:
                text += page.extract_text() + "\n"
        except Exception as e:
            print(f"{Fore.RED}Erreur PDF {path}: {e}")
        return text

    @staticmethod
    def extract_text_from_txt(path: str) -> str:
        try:
            with open(path, 'r', encoding='utf-8') as f:
                return f.read()
        except Exception as e:
            print(f"{Fore.RED}Erreur TXT {path}: {e}")
            return ""

    @staticmethod
    def chunk_text(text: str, chunk_size: int = CHUNK_SIZE, overlap: int = CHUNK_OVERLAP) -> List[str]:
        words = text.split()
        return [" ".join(words[i:i+chunk_size]) for i in range(0, len(words), chunk_size - overlap)]

    @classmethod
    def load_documents(cls) -> List[str]:
        chunks = []
        if os.path.exists(DOCS_DIR):
            for file in os.listdir(DOCS_DIR):
                path = os.path.join(DOCS_DIR, file)
                if file.endswith(".pdf"):
                    text = cls.extract_text_from_pdf(path)
                elif file.endswith(".txt"):
                    text = cls.extract_text_from_txt(path)
                else:
                    continue
                chunks.extend(cls.chunk_text(text))
                print(f"{Fore.GREEN}{file} chargé avec succès.")
        else:
            print(f"{Fore.RED}Dossier '{DOCS_DIR}' introuvable.")
        return chunks 