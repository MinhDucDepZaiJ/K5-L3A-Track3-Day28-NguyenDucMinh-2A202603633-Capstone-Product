"""CP2 · Chạy trọn chuỗi và đo. Định nghĩa: docs/METRICS.md."""
import math

import pytest

from starter.full_chain import (cost_per_solved, pass_at_1, pass_hat_k, percentile, runs_by_case,
                                summarize_runs, wilson_interval)


def test_pass_metrics():
    by = {"a": [True, True, True], "b": [True, False, True], "c": [False, False, False]}
    assert pass_hat_k(by) == pytest.approx(1 / 3)
    assert pass_at_1(by) == pytest.approx(5 / 9)
    assert pass_hat_k({}) == 0.0


def test_runs_by_case_keeps_order():
    tr = [{"case_id": "x", "checker": {"pass": True}}, {"case_id": "y", "checker": {"pass": False}},
          {"case_id": "x", "checker": {"pass": False}}]
    assert runs_by_case(tr) == {"x": [True, False], "y": [False]}


@pytest.mark.parametrize("s,n,lo,hi", [(37, 40, 0.8014, 0.9742), (0, 30, 0.0, 0.1135), (40, 40, 0.9124, 1.0), (20, 40, 0.3520, 0.6480)])
def test_wilson(s, n, lo, hi):
    a, b = wilson_interval(s, n)
    assert a == pytest.approx(lo, abs=1e-4) and b == pytest.approx(hi, abs=1e-4)


def test_wilson_empty():
    assert wilson_interval(0, 0) == (0.0, 1.0)


def test_cost_and_percentile():
    assert cost_per_solved(10.0, 4) == 2.5
    assert math.isinf(cost_per_solved(10.0, 0))
    assert percentile([5, 1, 3, 2, 4], 50) == 3.0
    assert percentile([1, 2, 3, 4, 5, 6, 7, 8, 9, 10], 95) == 10.0
    assert percentile([], 95) == 0.0


def test_summarize_matches_reference(pack_name, before_traces, expected):
    got = summarize_runs(before_traces[pack_name])
    exp = expected[pack_name]["summary_before"]
    for key in ("n_cases", "k", "n_runs", "pass_at_1", "pass_hat_k", "pass_hat_k_ci95", "total_cost_vnd",
                "cost_per_solved_vnd", "latency_p50_ms", "latency_p95_ms", "by_kind", "case_pass_hat_k"):
        assert got[key] == pytest.approx(exp[key]) if isinstance(exp[key], float) else got[key] == exp[key], key
