from pathlib import Path
import fitz

class PDFLoader:
    def load(self, pdf_path: Path) -> list[dict]:
        document = fitz.open(pdf_path)
        pages = []
        for page in document:
            text = page.get_text("text")
            pages.append({"page": page.number, "text": text, "source": pdf_path.name})
        document.close()
        return pages