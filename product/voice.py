"""Giọng nói → lõi: chuẩn hoá mã đơn từ transcript (Ngày 26)."""
from __future__ import annotations

import re

WORD2DIGIT = {"không": "0", "linh": "0", "một": "1", "mốt": "1", "hai": "2", "ba": "3", "bốn": "4",
              "tư": "4", "năm": "5", "lăm": "5", "sáu": "6", "bảy": "7", "bẩy": "7", "tám": "8", "chín": "9"}
FILLERS = {"à", "ừ", "ờ", "thì", "là", "số"}
_WRITTEN = re.compile(r"\b(dh)[\s\-]?(\d{3})\b", re.I)


def parse(transcript: str) -> dict:
    """Trả slot theo hợp đồng giong_noi (docs/CONTRACTS.md)."""
    out = {"order_id": None, "confidence": 0.0, "evidence": "", "ask_back": True}
    # A caller can correct an earlier written or spoken code.
    candidates = [(m.start(), m.end(), m[2], 0.95) for m in _WRITTEN.finditer(transcript)]
    for prefix in re.finditer(r"\bđê\s+hát\b", transcript, re.I):
        digits = []
        for token in re.finditer(r"\w+", transcript[prefix.end():]):
            word = token[0].lower()
            if word in FILLERS:
                continue
            if word not in WORD2DIGIT:
                break
            digits.append(WORD2DIGIT[word])
            if len(digits) == 3:
                candidates.append((prefix.start(), prefix.end() + token.end(), "".join(digits), 0.8))
                break
    if candidates:
        start, end, code, confidence = max(candidates)
        out.update(order_id="DH-" + code, confidence=confidence,
                   evidence=transcript[start:end], ask_back=False)
    return out
