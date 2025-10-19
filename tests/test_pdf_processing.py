import re
from pathlib import Path

import pytest

from paper_summarizer.figures import FigureData
from paper_summarizer import pdf_processing


@pytest.fixture
def sample_pdf(tmp_path):
    # Copy bundled test PDF to a temporary location so that tests cannot mutate the original file.
    destination = tmp_path / "test_doc.pdf"
    destination.write_bytes(Path("tests/test_doc.pdf").read_bytes())
    return destination


def test_extract_figures_with_captions_returns_numbered_captions(sample_pdf):
    figures = pdf_processing.extract_figures_with_captions(sample_pdf)

    assert figures == [
        FigureData(number=1, caption="Architecture overview of the system."),
        FigureData(number=2, caption="Quantitative evaluation results on the benchmark."),
    ]


def test_extract_pdf_text_contains_figure_references(sample_pdf):
    text = pdf_processing.extract_pdf_text(sample_pdf)

    # Ensure the extracted text includes both the figure captions and the trailing narrative sentence.
    assert "Figure 1" in text
    assert "Figure 2" in text
    assert re.search(r"sample PDF inspired by pdffigures2", text)
