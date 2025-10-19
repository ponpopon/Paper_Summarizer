"""High level orchestration for summarising PDFs with Gemini."""
from __future__ import annotations

from pathlib import Path
from typing import Sequence

from .figures import FigureData
from . import pdf_processing


def prepare_summary_prompt(text: str, figures: Sequence[FigureData]) -> str:
    """Create a prompt that instructs Gemini to summarise the document."""

    figure_section = "\n".join(f"- {figure.as_bullet()}" for figure in figures) or "(No figures detected)"
    return (
        "You are an expert research assistant. Summarize the following document.\n"\
        "Highlight the role of each referenced figure and keep the response concise.\n\n"
        f"Document excerpt:\n{text.strip()}\n\n"
        "Figure details:\n"
        f"{figure_section}\n\n"
        "Produce a structured summary that references figures by their number."
    )


def summarize_pdf_with_figures(pdf_path: Path, gemini_client) -> str:
    """Extract content from a PDF and request a Gemini summary."""

    text = pdf_processing.extract_pdf_text(pdf_path)
    figures = pdf_processing.extract_figures_with_captions(pdf_path)
    prompt = prepare_summary_prompt(text, figures)
    return gemini_client.generate_summary(prompt)
