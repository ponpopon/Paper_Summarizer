"""Dataclasses and helpers for representing figure metadata."""
from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class FigureData:
    """Container for a figure number and its caption."""

    number: int
    caption: str

    def as_bullet(self) -> str:
        """Render the figure as a bullet item suitable for prompts."""

        return f"Figure {self.number}: {self.caption.strip()}"
