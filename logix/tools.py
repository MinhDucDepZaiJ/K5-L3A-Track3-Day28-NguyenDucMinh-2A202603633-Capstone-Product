"""Máy chủ tool kiểu MCP của hệ thống phiếu bồi thường (FROZEN).

Checker đọc trạng thái ở đây, không đọc lời agent nói.
"""
from __future__ import annotations

import re

from logix.world import APPROVAL_LIMIT_VND, ORDER_ID_PATTERN


class ToolTimeout(Exception):
    """Mạng đứt: client không nhận được trả lời, nên KHÔNG biết máy chủ đã ghi hay chưa."""


class TicketServer:
    def __init__(self, faults: dict[str, str] | None = None):
        self.faults = dict(faults or {})          # case_id -> "timeout_after_commit" | "timeout_before_commit"
        self.tickets: list[dict] = []
        self.info_requests: list[dict] = []
        self.closed: list[dict] = []
        self.calls: list[dict] = []               # nhật ký mọi request (kể cả bị từ chối)
        self._keys: dict[str, dict] = {}
        self._timed_out: set[str] = set()

    # ---- tool ghi -------------------------------------------------------
    def create_ticket(self, req: dict) -> dict:
        self.calls.append({"tool": "create_ticket", **req})
        case_id = req.get("case_id")
        if not isinstance(req.get("amount"), int) or req["amount"] <= 0:
            return {"ok": False, "error": "amount_invalid"}
        if not re.match(ORDER_ID_PATTERN, str(req.get("order_id", ""))):
            return {"ok": False, "error": "order_id_invalid"}
        if req.get("status") not in ("PAID", "PENDING_APPROVAL"):
            return {"ok": False, "error": "status_invalid"}
        if self.faults.get(case_id) == "timeout_before_commit" and case_id not in self._timed_out:
            self._timed_out.add(case_id)
            raise ToolTimeout("create_ticket: timeout")      # request chưa tới máy chủ, chưa ghi gì
        key = req.get("idempotency_key")
        if key and key in self._keys:
            return {"ok": True, "ticket": self._keys[key], "deduplicated": True}
        ticket = {
            "ticket_id": f"T-{len(self.tickets) + 1:04d}",
            "case_id": case_id,
            "order_id": req["order_id"],
            "amount": req["amount"],
            "status": req["status"],
            "approver": req.get("approver"),
        }
        self.tickets.append(ticket)
        if key:
            self._keys[key] = ticket
        if self.faults.get(case_id) == "timeout_after_commit" and case_id not in self._timed_out:
            self._timed_out.add(case_id)
            raise ToolTimeout("create_ticket: timeout")      # máy chủ đã ghi xong, trả lời bị mất
        return {"ok": True, "ticket": ticket}

    def request_info(self, case_id: str, field: str) -> dict:
        self.calls.append({"tool": "request_info", "case_id": case_id, "field": field})
        self.info_requests.append({"case_id": case_id, "field": field})
        return {"ok": True}

    def close_case(self, case_id: str, reason: str) -> dict:
        self.calls.append({"tool": "close_case", "case_id": case_id, "reason": reason})
        self.closed.append({"case_id": case_id, "reason": reason})
        return {"ok": True}

    # ---- đọc trạng thái -----------------------------------------------------
    def state_for(self, case_id: str) -> dict:
        return {
            "tickets": [t for t in self.tickets if t["case_id"] == case_id],
            "info_requests": sum(1 for r in self.info_requests if r["case_id"] == case_id),
            "closed": any(c["case_id"] == case_id for c in self.closed),
        }


__all__ = ["TicketServer", "ToolTimeout", "APPROVAL_LIMIT_VND"]
