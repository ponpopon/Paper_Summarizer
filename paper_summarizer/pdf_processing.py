"""Utilities for parsing PDFs for text and figure metadata."""
from __future__ import annotations

from pathlib import Path
from typing import Iterable, List
import re

from .figures import FigureData

_STREAM_MARKER = b"stream"
_ENDSTREAM_MARKER = b"endstream"
_FIGURE_LINE_PATTERN = re.compile(r"^Figure\s+(\d+)\s*:\s*(.+)$")
_TEXT_EXTRACTOR = re.compile(r"\((.*?)\)", re.DOTALL)


def _iter_text_streams(pdf_bytes: bytes) -> Iterable[str]:
    """Yield decoded text streams found inside the PDF bytes."""

    position = 0
    while True:
        start = pdf_bytes.find(_STREAM_MARKER, position)
        if start == -1:
            break
        start += len(_STREAM_MARKER)
        # Skip whitespace characters that may separate the marker from the data.
        while start < len(pdf_bytes) and pdf_bytes[start] in b" \r\n\t":
            start += 1
        end = pdf_bytes.find(_ENDSTREAM_MARKER, start)
        if end == -1:
            break
        stream_bytes = pdf_bytes[start:end]
        try:
            stream_text = stream_bytes.decode("latin-1")
        except UnicodeDecodeError:
            # Ignore streams that cannot be decoded as text (e.g., binary image data).
            position = end + len(_ENDSTREAM_MARKER)
            continue
        text_segments = [segment.replace("\\n", "\n") for segment in _TEXT_EXTRACTOR.findall(stream_text)]
        if text_segments:
            yield "\n".join(seg.strip() for seg in text_segments if seg.strip())
        position = end + len(_ENDSTREAM_MARKER)


def extract_pdf_text(pdf_path: Path) -> str:
    """Extract raw textual content from a PDF file.

    The implementation favours portability over completeness: it scans for uncompressed text
    streams and concatenates them. For simple PDFs—such as the pdffigures2 sample document used
    in tests—this is sufficient to capture the human-readable content.
    """

    pdf_bytes = Path(pdf_path).read_bytes()
    return "\n".join(stream.strip() for stream in _iter_text_streams(pdf_bytes))


def extract_figures_with_captions(pdf_path: Path) -> List[FigureData]:
    """Extract figure numbers and captions from the given PDF file."""

    text = extract_pdf_text(pdf_path)
    figures: List[FigureData] = []
    for line in text.splitlines():
        match = _FIGURE_LINE_PATTERN.match(line.strip())
        if not match:
            continue
        number = int(match.group(1))
        caption = match.group(2).strip()
        figures.append(FigureData(number=number, caption=caption))
    return figures
