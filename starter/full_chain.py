"""CP2 · Chạy trọn chuỗi và đo (Video L3). Định nghĩa chỉ số: docs/METRICS.md."""
from __future__ import annotations

import math
from collections import defaultdict


def runs_by_case(traces: list[dict]) -> dict[str, list[bool]]:
    """Gom kết quả checker theo case_id, giữ thứ tự seed như trong traces."""
    groups = defaultdict(list)
    for t in traces:
        groups[t['case_id']].append(t['checker']['pass'])
    return dict(groups)


def pass_at_1(by_case: dict[str, list[bool]]) -> float:
    """Trung bình tỉ lệ đạt trên mọi lượt chạy (mọi case, mọi seed)."""
    n = sum(map(len, by_case.values()))
    return sum(map(sum, by_case.values())) / n if n else 0.0


def pass_hat_k(by_case: dict[str, list[bool]]) -> float:
    """pass^k: tỉ lệ case đạt ở TẤT CẢ k lượt."""
    return sum(bool(v) and all(v) for v in by_case.values()) / len(by_case) if by_case else 0.0


def wilson_interval(successes: int, n: int, z: float = 1.96) -> tuple[float, float]:
    """Khoảng tin cậy Wilson. n = 0 -> (0.0, 1.0)."""
    if not n:
        return 0.0, 1.0
    p = successes / n
    scale = 1 + z*z/n
    center = p + z*z/(2*n)
    radius = z * math.sqrt((p*(1-p) + z*z/(4*n))/n)
    return max(0.0, (center-radius)/scale), min(1.0, (center+radius)/scale)


def cost_per_solved(total_cost: float, solved: int) -> float:
    """Tổng chi phí / số lượt đạt. Không có lượt đạt -> math.inf."""
    return total_cost / solved if solved else math.inf


def percentile(values: list[float], q: float) -> float:
    """Phân vị theo nearest-rank (q trong [0, 100]). Danh sách rỗng -> 0.0."""
    return sorted(values)[max(0, math.ceil(q*len(values)/100)-1)] if values else 0.0


def summarize_runs(traces: list[dict]) -> dict:
    """Tóm tắt một lần chạy slice. Khoá bắt buộc: xem docs/METRICS.md."""
    groups = runs_by_case(traces)
    passed = {c: all(groups[c]) for c in sorted(groups)}
    ci = wilson_interval(sum(passed.values()), len(groups))
    total = sum(t['cost_vnd'] for t in traces)
    latency = [t['latency_ms'] for t in traces]
    kinds = {}
    for kind in ('normal', 'missing', 'poison'):
        subset = runs_by_case([t for t in traces if t['kind'] == kind])
        kinds[kind] = dict(cases=len(subset), pass_hat_k=round(pass_hat_k(subset), 4))
    return dict(n_cases=len(groups), k=max(map(len, groups.values()), default=0),
                n_runs=len(traces), pass_at_1=round(pass_at_1(groups), 4),
                pass_hat_k=round(pass_hat_k(groups), 4), pass_hat_k_ci95=[round(x, 4) for x in ci],
                total_cost_vnd=round(total, 4),
                cost_per_solved_vnd=round(cost_per_solved(total, sum(map(sum, groups.values()))), 4),
                latency_p50_ms=percentile(latency, 50), latency_p95_ms=percentile(latency, 95),
                by_kind=kinds, case_pass_hat_k=passed)
