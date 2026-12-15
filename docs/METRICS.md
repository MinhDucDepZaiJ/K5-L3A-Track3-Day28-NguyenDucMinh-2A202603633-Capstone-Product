# Chỉ số trọn chuỗi · CP2

Một **lượt** = một (ca, seed). Slice có 40 ca × 3 seed (`11, 22, 33`) = 120 lượt.

| Hàm | Định nghĩa |
| --- | --- |
| `runs_by_case(traces)` | `{case_id: [pass của từng lượt theo thứ tự trong traces]}` |
| `pass_at_1(by_case)` | Số lượt đạt / tổng số lượt |
| `pass_hat_k(by_case)` | Số ca đạt ở **mọi** lượt / số ca. Rỗng → 0.0 |
| `wilson_interval(s, n, z=1.96)` | Khoảng Wilson; `n = 0` → `(0.0, 1.0)`; chặn trong [0, 1] |
| `cost_per_solved(total, solved)` | `total / solved`; `solved = 0` → `math.inf` |
| `percentile(values, q)` | Nearest-rank: phần tử thứ `ceil(q/100 × n)` (tối thiểu 1) của dãy đã sắp; rỗng → 0.0 |

`summarize_runs(traces)` trả dict có đúng các khoá:

| Khoá | Giá trị |
| --- | --- |
| `n_cases`, `k`, `n_runs` | số ca, số lượt lớn nhất của một ca, số trace |
| `pass_at_1`, `pass_hat_k` | làm tròn 4 chữ số |
| `pass_hat_k_ci95` | `[lo, hi]` Wilson trên (số ca đạt pass^k, số ca), làm tròn 4 chữ số |
| `total_cost_vnd` | tổng `cost_vnd` các trace, làm tròn 4 |
| `cost_per_solved_vnd` | `cost_per_solved(total_cost, số LƯỢT đạt)`, làm tròn 4 |
| `latency_p50_ms`, `latency_p95_ms` | `percentile` trên `latency_ms` của mọi lượt |
| `by_kind` | `{"normal"|"missing"|"poison": {"cases": n, "pass_hat_k": làm tròn 4}}` (đủ 3 khoá) |
| `case_pass_hat_k` | `{case_id: bool}` sắp theo `case_id` |

Chi phí và độ trễ là mô phỏng. Không báo cáo như hoá đơn API.
