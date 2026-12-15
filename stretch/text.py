"""Làm sạch văn bản tin nhắn (cụm C02)."""

from __future__ import annotations

import re
import unicodedata

_ZERO_WIDTH = dict.fromkeys(map(ord, "\u200b\u200c\u200d\u2060\ufeff"))
_SPACES = re.compile(r"[ \t\u00a0]+")


def merge_text_and_media(text: str, media_text: str | None) -> str:
    """Gộp text với media_text (thêm dòng ``[media] ...`` nếu có)."""
    if not media_text:
        return text
    return f"{text}\n[media] {media_text}"


def _is_control(ch: str) -> bool:
    """Ký tự điều khiển cần bỏ (giữ xuống dòng và tab)."""
    return ch not in "\n\t" and unicodedata.category(ch) == "Cc"


def clean_text(text: str) -> str:
    """NFC, bỏ ký tự điều khiển/zero-width, gộp khoảng trắng."""
    text = unicodedata.normalize("NFC", text).translate(_ZERO_WIDTH)
    text = "".join(ch for ch in text if not _is_control(ch))
    lines = [_SPACES.sub(" ", ln).strip() for ln in text.split("\n")]
    return "\n".join(lines).strip()
