"""CP3 · Quy lỗi về phần hỏng đầu tiên. Bộ nhãn: docs/FAILURE_TAXONOMY.md."""
import pytest

from conftest import FX, load_jsonl
from starter.attribution import LABELS, failure_table, failures_by_kind, first_fix, normalize_date, tag_failure

LABELED = load_jsonl(FX / "labeled_traces.jsonl")


@pytest.mark.parametrize("t", LABELED, ids=lambda t: f"{t['case_id']}-s{t['seed']}-{t['label']}")
def test_tag_labeled_trace(t):
    assert tag_failure(t) == t["label"]


def test_passing_trace_has_no_label(before_traces):
    t = next(t for t in before_traces["P1"] if t["checker"]["pass"])
    assert tag_failure(t) is None


def test_normalize_date():
    assert normalize_date("2026-12-03") == "2026-12-03"
    assert normalize_date("03/12/2026") == "2026-12-03"
    assert normalize_date("03-12-2026") == "2026-12-03"
    assert normalize_date("▒▒/▒▒") is None and normalize_date(None) is None


def test_failure_table_matches_reference(pack_name, before_traces, expected):
    tb = failure_table(before_traces[pack_name])
    assert tuple(tb) == LABELS
    assert tb == expected[pack_name]["table_before"]
    assert failures_by_kind(before_traces[pack_name]) == expected[pack_name]["by_kind_before"]


def test_first_fix():
    cost = {"CHECKER": 2, "SENSE": 1, "CONTRACT": 1, "KNOW": 2, "DECIDE": 3, "ACT": 1}
    assert first_fix({"SENSE": 6, "KNOW": 10, "ACT": 0}, cost) == "SENSE"          # 6/1 > 10/2
    assert first_fix({"CONTRACT": 4, "ACT": 4, "SENSE": 0}, cost) == "ACT"         # hoà -> A→Z
    assert first_fix({lab: 0 for lab in cost}, cost) is None


def test_first_fix_matches_reference(pack_name, expected):
    import json
    cost = json.loads((FX.parents[1] / "data" / "fix_cost.json").read_text(encoding="utf-8"))
    assert first_fix(expected[pack_name]["table_before"], cost) == expected[pack_name]["first_fix_before"]
