from __future__ import annotations

from pathlib import Path

from document_intelligence.schemas import OCRResult


class TextFixtureOCR:
    engine = "text-fixture"

    def extract(self, path: Path) -> OCRResult:
        text = path.read_text(encoding="utf-8")
        confidence = 0.99 if len(text.strip()) > 40 else 0.75
        return OCRResult(text=text, engine=self.engine, confidence=confidence)


class TesseractOCR:
    engine = "tesseract"

    def extract(self, path: Path) -> OCRResult:
        try:
            import pytesseract
            from PIL import Image
        except ImportError as exc:
            raise RuntimeError('Install OCR extras for Tesseract path: pip install -e ".[ocr]"') from exc
        text = pytesseract.image_to_string(Image.open(path))
        return OCRResult(text=text, engine=self.engine, confidence=0.75)


def extract_text(path: Path) -> OCRResult:
    if path.suffix.lower() == ".txt":
        return TextFixtureOCR().extract(path)
    return TesseractOCR().extract(path)
