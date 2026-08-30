from __future__ import annotations

from pathlib import Path

from document_intelligence.schemas import QualityReport


def assess_text_quality(text: str) -> QualityReport:
    warnings: list[str] = []
    if len(text.strip()) < 40:
        warnings.append("low_text_volume")
    if "\ufffd" in text:
        warnings.append("replacement_character_detected")
    return QualityReport(
        orientation="upright",
        orientation_confidence=1.0,
        blur_score=0.0,
        brightness=1.0,
        width=0,
        height=0,
        warnings=warnings,
    )


def assess_image_quality(path: Path) -> QualityReport:
    try:
        from PIL import Image
    except ImportError as exc:
        raise RuntimeError('Install OCR extras for image quality checks: pip install -e ".[ocr]"') from exc

    image = Image.open(path).convert("L")
    width, height = image.size
    small = image.resize((64, 64))
    pixels = list(small.getdata())
    brightness = sum(pixels) / (len(pixels) * 255)
    horizontal_diffs = [abs(pixels[index] - pixels[index + 1]) for index in range(len(pixels) - 1)]
    blur_score = sum(horizontal_diffs) / len(horizontal_diffs)
    orientation = "upright" if height >= width else "landscape"
    warnings: list[str] = []
    if width < 600 or height < 600:
        warnings.append("low_resolution")
    if brightness < 0.25:
        warnings.append("low_brightness")
    if brightness > 0.92:
        warnings.append("possible_glare_or_overexposure")
    if blur_score < 6:
        warnings.append("low_edge_detail_blur_proxy")
    return QualityReport(
        orientation=orientation,
        orientation_confidence=0.8,
        blur_score=round(float(blur_score), 3),
        brightness=round(float(brightness), 3),
        width=width,
        height=height,
        warnings=warnings,
    )
