from pathlib import Path

from paper_summarizer.figures import FigureData
from paper_summarizer import pdf_processing, summarizer


class DummyGeminiClient:
    def __init__(self):
        self.captured_prompt = None

    def generate_summary(self, prompt: str) -> str:
        self.captured_prompt = prompt
        return "Summary with figures"


def test_prepare_summary_prompt_includes_figures():
    text = "This is a sample paper. Figure 1 presents our model."
    figures = [
        FigureData(number=1, caption="Model overview."),
        FigureData(number=2, caption="Evaluation results."),
    ]

    prompt = summarizer.prepare_summary_prompt(text, figures)

    assert "Figure 1" in prompt
    assert "Model overview." in prompt
    assert "Evaluation results." in prompt
    assert "summarize" in prompt.lower()


def test_summarize_pdf_with_figures_uses_gemini_client(tmp_path):
    pdf_path = tmp_path / "test_doc.pdf"
    pdf_path.write_bytes(Path("tests/test_doc.pdf").read_bytes())

    client = DummyGeminiClient()
    summary = summarizer.summarize_pdf_with_figures(pdf_path, client)

    assert summary == "Summary with figures"
    assert "Architecture overview of the system." in client.captured_prompt
    assert "Quantitative evaluation results on the benchmark." in client.captured_prompt
