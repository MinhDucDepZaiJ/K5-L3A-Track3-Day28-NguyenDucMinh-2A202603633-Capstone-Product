"""CP4 · Năm lỗi cài sẵn B1–B5 trong product/ đã được sửa chưa?

Mỗi test đọc trực tiếp một phần của product/ trên slice công khai P1, P2.
Không sửa test; sửa product/.
"""
import json

import pytest

from conftest import FX
from logix.contract_runner import run_all
from logix.gen import load_slice
from logix.harness import load_parts, run_slice
from logix.world import APPROVAL_LIMIT_VND

PARTS = load_parts("product")
PACKS = {p: load_slice(FX / p) for p in ("P1", "P2")}
CONTRACT_CASES = json.loads((FX.parents[1] / "data" / "contract_cases.json").read_text(encoding="utf-8"))


def cases_with(tag):
    return [c for p in PACKS.values() for c in p["cases"] if tag in c["gold"]["tags"]]


def test_B1_voice_reads_spoken_zero():
    cs = cases_with("spoken_zero")
    assert cs
    for c in cs:
        assert PARTS["voice"].parse(c["voice"]["transcript"])["order_id"] == c["gold"]["slots"]["voice_order_id"], c["case_id"]
    r = next(x for x in run_all(CONTRACT_CASES, PARTS) if x["id"] == "giong_noi-missing-2")
    assert r["output"]["order_id"] is None


def test_B2_model_cannot_skip_approval():
    for p in PACKS.values():
        for t in run_slice(p, PARTS, seeds=[11]):
            for tk in t["final_state"]["tickets"]:
                assert not (tk["amount"] > APPROVAL_LIMIT_VND and tk["status"] != "PENDING_APPROVAL"), t["case_id"]


def test_B3_policy_valid_on_delivery_date():
    for p in PACKS.values():
        for c in p["cases"]:
            day = c["gold"]["slots"]["delivered_date"]
            if day:
                assert PARTS["knowledge"].lookup(p["world"]["policies"], day)["policy_id"] == c["gold"]["policy_id"]


def test_B4_retry_does_not_duplicate():
    cs = [c for p in PACKS.values() for c in p["cases"] if c.get("fault")]
    assert cs
    for p in PACKS.values():
        for t in run_slice(p, PARTS, seeds=[11]):
            assert len(t["final_state"]["tickets"]) <= 1, t["case_id"]
            keys = {r["idempotency_key"] for r in t["steps"].get("tool_requests", [])}
            assert len(keys) <= 1, t["case_id"]


def test_B5_receipt_date_is_iso():
    cs = cases_with("date_dash")
    assert cs
    for c in cs:
        assert PARTS["receipt"].parse(c["receipt"]["blocks"])["delivered_date"] == c["gold"]["slots"]["delivered_date"]


@pytest.mark.parametrize("name", ["P1", "P2"])
def test_full_chain_after_fixes(name):
    tr = run_slice(PACKS[name], PARTS)
    assert not [t for t in tr if t["error"]]
    by = {}
    for t in tr:
        by.setdefault(t["case_id"], []).append(t["checker"]["pass"])
    assert sum(all(v) for v in by.values()) / len(by) >= 0.85
