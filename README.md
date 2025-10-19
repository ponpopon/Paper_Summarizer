# Paper Summarizer

This project provides a minimal, test-driven prototype for summarizing academic PDFs with the help of Google's Gemini API while explicitly referencing figures.

## Features

- Extracts figure numbers and captions from PDFs (based on the pdffigures2 sample document).
- Builds Gemini prompts that include figure context so generated summaries can refer to figures accurately.
- Includes a lightweight Gemini API client implemented with `urllib` to avoid extra dependencies.
- Developed with test-driven development; all critical functionality is covered by unit tests.

## Project Structure

```
paper_summarizer/
├── figures.py           # Dataclass representing figure metadata
├── pdf_processing.py    # Logic for parsing PDFs and extracting figures
├── summarizer.py        # High-level orchestration for prompt creation and summarisation
└── gemini_client.py     # Minimal HTTP client for the Gemini API
```

Tests live under `tests/` and rely on the bundled `tests/test_doc.pdf`, which is a simplified PDF inspired by the pdffigures2 sample document.

## Running the Tests

```bash
python -m pytest
```

## Summarizing a PDF

```python
from pathlib import Path

from paper_summarizer import summarizer
from paper_summarizer.gemini_client import GeminiClient

pdf_path = Path("tests/test_doc.pdf")
client = GeminiClient(api_key="YOUR_GEMINI_API_KEY")
summary = summarizer.summarize_pdf_with_figures(pdf_path, client)
print(summary)
```

> **Note:** The included unit tests use a dummy Gemini client to avoid external API calls. Replace `YOUR_GEMINI_API_KEY` with a valid key to obtain real summaries.

## Development

Install the project in editable mode with optional test dependencies:

```bash
pip install -e .[dev]
```

Then run the tests as shown above.
