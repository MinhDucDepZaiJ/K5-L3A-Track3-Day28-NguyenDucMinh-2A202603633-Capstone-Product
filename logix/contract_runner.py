"""Chạy từng phần của sản phẩm trên một ca hợp đồng (FROZEN).

Mỗi ca hợp đồng thử MỘT ranh giới, với đầu vào cô lập: các phần phía trước
được thay bằng đầu ra đúng, để lỗi (nếu có) chắc chắn nằm ở ranh giới đang thử.
"""
from __future__ import annotations

from logix.tools import TicketServer
from logix.world import POLICIES

BOUNDARIES = ("giong_noi", "anh_phieu", "tri_thuc", "tri_nho", "hanh_dong")
KINDS = ("normal", "missing", "poison")


def run_part(case: dict, parts: dict) -> dict:
    b, x = case["boundary"], case["input"]
    if b == "giong_noi":
        return parts["voice"].parse(x["transcript"])
    if b == "anh_phieu":
        return parts["receipt"].parse(x["blocks"])
    if b == "tri_thuc":
        return parts["knowledge"].lookup(x.get("policies", POLICIES), x["day"])
    if b == "tri_nho":
        return parts["memory"].history(x["memory"], x["customer_id"], x["order_id"])
    if b == "hanh_dong":
        c = x["case"]
        server = TicketServer({c["case_id"]: c["fault"]} if c.get("fault") else {})
        decision = parts["decide"].decide(case=c, world=x["world"], voice=x["voice"], receipt=x["receipt"],
                                          knowledge=x["knowledge"], memory=x["memory"], seed=x.get("seed", 11))
        parts["act"].execute(case_id=c["case_id"], decision=decision, server=server)
        return {"decision": decision, "calls": server.calls, "state": server.state_for(c["case_id"])}
    raise ValueError(f"ranh giới lạ: {b}")


def run_all(cases: list[dict], parts: dict) -> list[dict]:
    out = []
    for case in cases:
        try:
            output, error = run_part(case, parts), None
        except Exception as exc:
            output, error = None, f"{type(exc).__name__}: {exc}"
        out.append({"id": case["id"], "boundary": case["boundary"], "kind": case["kind"],
                    "case": case, "output": output, "error": error})
    return out
