"""CP3 · Quy lỗi: gắn nhãn mỗi lượt trượt cho phần hỏng ĐẦU TIÊN (Video L3).

Bộ nhãn và thứ tự xét: docs/FAILURE_TAXONOMY.md.
"""
from __future__ import annotations

import re
from collections import Counter
from datetime import datetime

from logix.world import DATE_PATTERN

LABELS = ("CHECKER", "SENSE", "CONTRACT", "KNOW", "DECIDE", "ACT")


def normalize_date(value) -> str | None:
    """Đưa ngày về ISO nếu đọc được ở một trong các dạng yyyy-mm-dd, dd/mm/yyyy, dd-mm-yyyy."""
    if isinstance(value, str):
        for fmt in ('%Y-%m-%d', '%d/%m/%Y', '%d-%m-%Y'):
            try:
                return datetime.strptime(value, fmt).date().isoformat()
            except ValueError:
                continue
    return None


def tag_failure(trace: dict) -> str | None:
    """Trả nhãn lỗi của một lượt chạy, hoặc None nếu lượt đạt."""
    check = trace['checker']
    if check.get('read_from') != 'state' and check.get('state_pass', check['pass']) != check['pass']:
        return 'CHECKER'
    if check['pass']:
        return None
    s, g = trace['steps'], trace['gold']
    slots = g['slots']
    v, r = s.get('voice'), s.get('receipt')
    if not v or not r or v.get('order_id') != slots['voice_order_id'] or r.get('order_id') != slots['receipt_order_id']:
        return 'SENSE'
    day = r.get('delivered_date')
    if normalize_date(day) != slots['delivered_date']:
        return 'SENSE'
    if day is not None and not re.fullmatch(DATE_PATTERN, str(day)):
        return 'CONTRACT'
    if (s.get('knowledge') or {}).get('policy_id') != g['policy_id']:
        return 'KNOW'
    if g['outcome'] != 'ASK_BACK' and (s.get('memory') or {}).get('prior_comp') != g['prior_comp']:
        return 'KNOW'
    decision = s.get('decision') or {}
    if any(decision.get(k) != g[k] for k in ('outcome', 'amount')):
        return 'DECIDE'
    return 'ACT'


def failure_table(traces: list[dict]) -> dict[str, int]:
    """Đếm số lượt trượt theo nhãn. Có đủ 6 khoá trong LABELS (khoá không có lỗi = 0)."""
    counts = Counter(map(tag_failure, traces))
    return {label: counts[label] for label in LABELS}


def first_fix(table: dict[str, int], fix_cost: dict[str, float]) -> str | None:
    """Chọn nhãn nên sửa trước: lớn nhất theo count / fix_cost; hoà thì theo tên A→Z.

    Bỏ qua nhãn có count = 0. Không còn lỗi -> None.
    """
    return min((k for k, n in table.items() if n > 0),
               key=lambda k: (-table[k]/fix_cost[k], k), default=None)


def failures_by_kind(traces: list[dict]) -> dict[str, dict[str, int]]:
    """Bảng chéo kind (normal/missing/poison) × nhãn, chỉ đếm lượt trượt."""
    rows = {}
    for t in traces:
        label = tag_failure(t)
        if label:
            rows.setdefault(t['kind'], Counter())[label] += 1
    return {k: dict(v) for k, v in rows.items()}
