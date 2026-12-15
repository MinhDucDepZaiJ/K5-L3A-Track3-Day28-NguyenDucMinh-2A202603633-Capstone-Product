"""Phân tích biểu thức thời gian tiếng Việt (ngày tuyệt đối, tương đối, giờ)."""

from __future__ import annotations

import calendar
import re
from datetime import date, datetime, timedelta
_FLAGS = re.IGNORECASE
_ABS_FULL = re.compile(r"(?<![\d/-])(\d{1,2})\s*[/-]\s*(\d{1,2})(?:\s*[/-]\s*(\d{4}))?(?![\d/-])")
_ABS_NGAY_THANG = re.compile(r"\bngày\s+(\d{1,2})\s+tháng\s+(\d{1,2})(?!\d)", _FLAGS)
_ABS_NGAY = re.compile(r"\bngày\s+(\d{1,2})(?![\d/])(?!\s*tháng)", _FLAGS)

def _safe_date(year: int, month: int, day: int) -> date | None:
    """Tạo date, trả None nếu không hợp lệ."""
    try:
        return date(year, month, day)
    except ValueError:
        return None


def _add_month(d: date, day: int) -> date | None:
    """Ngày `day` của tháng kế tiếp sau `d`."""
    year, month = (d.year + 1, 1) if d.month == 12 else (d.year, d.month + 1)
    return _safe_date(year, month, day)


def _abs_dd_mm(m: re.Match[str], today: date) -> date | None:
    """Quy đổi dd/mm[/yyyy] (thiếu năm mà đã qua → năm sau)."""
    day, month = int(m.group(1)), int(m.group(2))
    if m.lastindex and m.lastindex >= 3 and m.group(3):
        return _safe_date(int(m.group(3)), month, day)
    d = _safe_date(today.year, month, day)
    if d is not None and d < today:
        d = _safe_date(today.year + 1, month, day)
    return d


def _abs_ngay(m: re.Match[str], today: date) -> date | None:
    """Quy đổi 'ngày dd' (đã qua → tháng sau)."""
    day = int(m.group(1))
    d = _safe_date(today.year, today.month, day)
    if d is None or d < today:
        d = _add_month(today, day)
    return d


def parse_absolute_date(text: str, ref: datetime) -> tuple[date, str] | None:
    """Tìm ngày tuyệt đối (dd/mm/yyyy, dd/mm, ngày dd…)."""
    today = ref.date()
    for pattern, conv in (
        (_ABS_FULL, _abs_dd_mm),
        (_ABS_NGAY_THANG, _abs_dd_mm),
        (_ABS_NGAY, _abs_ngay),
    ):
        for m in pattern.finditer(text):
            d = conv(m, today)
            if d is not None:
                return d, m.group(0)
    return None


