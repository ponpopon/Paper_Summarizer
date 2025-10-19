"""High-level package for summarizing research PDFs with figure context."""

from .figures import FigureData
from .pdf_processing import extract_figures_with_captions, extract_pdf_text
from .summarizer import prepare_summary_prompt, summarize_pdf_with_figures

__all__ = [
    "FigureData",
    "extract_figures_with_captions",
    "extract_pdf_text",
    "prepare_summary_prompt",
    "summarize_pdf_with_figures",
]
