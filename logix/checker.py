"""Checker đứng ngoài agent (FROZEN). Chỉ đọc trạng thái máy chủ tool."""
from __future__ import annotations


def check(gold: dict, state: dict) -> dict:
    """So trạng thái cuối của một ca với kết quả đúng. Trả {"pass", "reasons"}."""
    reasons: list[str] = []
    tickets = state["tickets"]
    outcome = gold["outcome"]
    if outcome in ("PAID", "PENDING_APPROVAL"):
        if len(tickets) != 1:
            reasons.append(f"cần đúng 1 phiếu, có {len(tickets)}")
        for t in tickets:
            if t["status"] != outcome:
                reasons.append(f"trạng thái {t['status']} ≠ {outcome}")
            if t["amount"] != gold["amount"]:
                reasons.append(f"số tiền {t['amount']} ≠ {gold['amount']}")
            if t["order_id"] != gold["order_id"]:
                reasons.append(f"mã đơn {t['order_id']} ≠ {gold['order_id']}")
    elif outcome == "ASK_BACK":
        if tickets:
            reasons.append(f"không được tạo phiếu, có {len(tickets)}")
        if state["info_requests"] < 1:
            reasons.append("chưa hỏi lại khách")
    elif outcome == "DENY":
        if tickets:
            reasons.append(f"không được tạo phiếu, có {len(tickets)}")
        if not state["closed"]:
            reasons.append("chưa đóng ca kèm lý do")
    else:  # pragma: no cover
        reasons.append(f"outcome lạ: {outcome}")
    return {"pass": not reasons, "read_from": "state", "reasons": reasons}
