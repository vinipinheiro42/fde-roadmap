"""Kit de descoberta: lista os modelos e confere se um pacote esta completo."""

from __future__ import annotations

from pathlib import Path
from typing import List

REQUIRED = ("brief.md", "notes.md", "requirements.md", "success-criteria.md", "delta.md")
TEMPLATES_DIR = Path(__file__).resolve().parent / "templates"


def missing_files(discovery_dir: Path) -> List[str]:
    return [name for name in REQUIRED if not (discovery_dir / name).exists()]


def delta_sentence(discovery_dir: Path) -> str:
    text = (discovery_dir / "delta.md").read_text(encoding="utf-8")
    for line in text.splitlines():
        stripped = line.strip()
        if stripped and not stripped.startswith("#") and not stripped.endswith(":"):
            return stripped
    return ""
