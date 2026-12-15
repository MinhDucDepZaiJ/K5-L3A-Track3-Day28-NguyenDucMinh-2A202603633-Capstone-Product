"""So khớp từ khóa đơn giản."""

from __future__ import annotations

import re

_WORD = re.compile(r"\w+", re.UNICODE)


def tokenize(text: str) -> list[str]:
    """Tách từ Unicode, chữ thường."""
    return _WORD.findall(text.lower())


def keyword_overlap_score(query: str, text: str) -> float:
    """Tỉ lệ |q∩t|/|q| (q rỗng → 0)."""
    q = set(tokenize(query))
    if not q:
        return 0.0
    return len(q & set(tokenize(text))) / len(q)
