"""Local tools used by specialist helpdesk agents."""

from __future__ import annotations

import json
import re
from pathlib import Path

DATA_PATH = Path(__file__).resolve().parent.parent / "data" / "faq.json"


def _tokenize(text: str) -> set[str]:
    return set(re.findall(r"[a-z0-9]+", text.lower()))


def load_faq(path: Path | None = None) -> list[dict[str, str]]:
    faq_path = path or DATA_PATH
    with faq_path.open("r", encoding="utf-8") as f:
        return json.load(f)


def search_faq(question: str, path: Path | None = None) -> str:
    """Return the most relevant FAQ answer via simple keyword overlap."""
    entries = load_faq(path)
    q_tokens = _tokenize(question)

    best_score = -1
    best_answer = "Sorry, I couldn't find a matching FAQ answer."

    for entry in entries:
        title_tokens = _tokenize(entry.get("question", ""))
        keyword_tokens = set(token.lower() for token in entry.get("keywords", []))
        score = len(q_tokens & (title_tokens | keyword_tokens))

        if score > best_score:
            best_score = score
            best_answer = entry.get("answer", best_answer)

    return best_answer
