from pathlib import Path
from pypdf import PdfReader
from docx import Document


class DocumentProcessor:

    SUPPORTED_FORMATS = [".txt", ".pdf", ".docx"]

    def extract_text(self, file_path: str) -> str:

        path = Path(file_path)

        if not path.exists():
            raise FileNotFoundError(
                f"File not found: {file_path}"
            )

        extension = path.suffix.lower()

        if extension not in self.SUPPORTED_FORMATS:
            raise ValueError(
                f"Unsupported file format: {extension}"
            )

        if extension == ".txt":
            text = path.read_text(encoding="utf-8")

        elif extension == ".pdf":
            reader = PdfReader(str(path))
            text = "\n".join(
                page.extract_text() or ""
                for page in reader.pages
            )

        elif extension == ".docx":
            document = Document(str(path))
            text = "\n".join(
                paragraph.text
                for paragraph in document.paragraphs
            )

        return text.strip()


document_processor = DocumentProcessor()