"""CP4 · So có cặp trên cùng manifest."""
import pytest

from starter.compare import compare_runs, mcnemar_exact_p, paired_table, same_manifest


def test_paired_table():
    b = {"a": True, "b": False, "c": False, "d": True, "e": True}
    a = {"a": True, "b": True, "c": False, "d": False, "f": True}
    assert paired_table(b, a) == {"both_pass": 1, "both_fail": 1, "fixed": 1, "broken": 1}


@pytest.mark.parametrize("f,br,p", [(0, 0, 1.0), (10, 0, 0.001953), (8, 2, 0.109375), (3, 3, 1.0), (0, 6, 0.03125)])
def test_mcnemar(f, br, p):
    assert mcnemar_exact_p(f, br) == pytest.approx(p, abs=1e-6)


def test_same_manifest():
    assert same_manifest("abc\n", "abc", "abc")
    assert not same_manifest("abc", "abd", "abc")


def test_compare_runs(expected):
    e = expected["P1"]
    out = compare_runs(e["summary_before"], e["summary_after_reference"], "s", "s", "s")
    assert out["same_manifest"] is True
    p = out["paired"]
    assert sum(p.values()) == e["summary_before"]["n_cases"]
    assert p["fixed"] > p["broken"]
    assert out["delta_pass_hat_k"] == pytest.approx(e["summary_after_reference"]["pass_hat_k"] - e["summary_before"]["pass_hat_k"], abs=1e-4)
    assert out["regressed_cases"] == sorted(c for c, ok in e["summary_before"]["case_pass_hat_k"].items()
                                            if ok and not e["summary_after_reference"]["case_pass_hat_k"][c])
