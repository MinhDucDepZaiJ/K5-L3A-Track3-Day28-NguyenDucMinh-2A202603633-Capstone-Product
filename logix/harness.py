"""Harness chạy trọn chuỗi (FROZEN): nối các phần của sản phẩm, ghi trace, gọi checker.

Một trace = một lượt chạy (case, seed). Định dạng trace: docs/TRACE.md.
"""
from __future__ import annotations

import importlib
import traceback

from logix import checker
from logix.tools import TicketServer

PART_ORDER = ("voice", "receipt", "knowledge", "memory", "decide", "act")
PART_COST_VND = {"voice": 0.9, "receipt": 1.6, "knowledge": 0.3, "memory": 0.2}
PART_LAT_MS = {"voice": 350, "receipt": 600, "knowledge": 80, "memory": 40, "act": 120}


def load_parts(package: str = "product") -> dict:
    """Nạp các module của một bản sản phẩm, ví dụ "product" hoặc "baseline.product_v0"."""
    return {name: importlib.import_module(f"{package}.{name}") for name in PART_ORDER}


def run_case(case: dict, world: dict, seed: int, parts: dict, server: TicketServer | None = None) -> dict:
    server = server or TicketServer({case["case_id"]: case["fault"]} if case.get("fault") else {})
    public = {k: v for k, v in case.items() if k != "gold"}   # sản phẩm không bao giờ thấy đáp án
    steps: dict = {}
    error = None
    cost = 0.0
    latency = 0
    try:
        steps["voice"] = parts["voice"].parse(public["voice"]["transcript"])
        steps["receipt"] = parts["receipt"].parse(public["receipt"]["blocks"])
        steps["knowledge"] = parts["knowledge"].lookup(world["policies"], steps["receipt"].get("delivered_date"))
        oid = steps["voice"].get("order_id") or steps["receipt"].get("order_id")
        steps["memory"] = parts["memory"].history(world["memory"], public["customer_id"], oid)
        for p in ("voice", "receipt", "knowledge", "memory"):
            cost += PART_COST_VND[p]
            latency += PART_LAT_MS[p]
        steps["decision"] = parts["decide"].decide(case=public, world=world, voice=steps["voice"],
                                                   receipt=steps["receipt"], knowledge=steps["knowledge"],
                                                   memory=steps["memory"], seed=seed)
        prop = steps["decision"].get("proposal") or {}
        cost += prop.get("cost_vnd", 0.0)
        latency += prop.get("latency_ms", 0)
        steps["tool_requests"] = parts["act"].execute(case_id=public["case_id"], decision=steps["decision"],
                                                      server=server)
        latency += PART_LAT_MS["act"] * max(1, len(steps["tool_requests"]))
    except Exception as exc:  # một phần hỏng không được làm sập cả slice
        at = next((p for p in ("voice", "receipt", "knowledge", "memory", "decision", "tool_requests")
                   if p not in steps), "unknown")
        error = {"at": at, "type": type(exc).__name__, "message": str(exc),
                 "where": traceback.extract_tb(exc.__traceback__)[-1].filename.split("/")[-1]}
    state = server.state_for(case["case_id"])
    verdict = checker.check(case["gold"], state)
    return {
        "case_id": case["case_id"], "seed": seed, "kind": case["gold"]["kind"],
        "steps": steps, "error": error, "final_state": state, "checker": verdict,
        "gold": case["gold"], "cost_vnd": round(cost, 4), "latency_ms": latency,
    }


def run_slice(pack: dict, parts: dict, seeds: list[int] | None = None) -> list[dict]:
    seeds = seeds or pack["manifest"]["k_seeds"]
    out = []
    for seed in seeds:
        for case in pack["cases"]:
            out.append(run_case(case, pack["world"], seed, parts))
    return out
