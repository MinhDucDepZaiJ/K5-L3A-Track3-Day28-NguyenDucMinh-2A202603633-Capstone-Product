# Chặng và điểm tự kiểm · Day 28 Track 3

Hai mốc cứng: **phút 125** (tag `quyloi-d28`: bảng quy lỗi bản v0 trước khi sửa) và **phút 240** (tag `nop-d28`).

| Checkpoint | Phút | Việc cần làm | Tệp | Tự kiểm | Commit gợi ý |
| --- | --- | --- | --- | --- | --- |
| **CP0** | 0–15 | Điền `TEAM.md`, ghi `TEAM.txt`, `gen-data`, `init-report`, viết 5 dự đoán | `TEAM.md`, `TEAM.txt`, `data/my_slice/`, `submission/REPORT.md` | `python run.py check CP0` | `CP0: team, slice, predictions` |
| **CP1** | 15–55 | Viết `check_contract` cho 5 ranh giới và `contract_matrix`; chạy `python run.py contracts` trên bản v0, ghi ranh giới gãy vào REPORT mục 2 | `starter/contracts.py` | `python run.py check CP1` | `CP1: contract tests` |
| **CP2** | 55–90 | Viết các chỉ số trong `full_chain.py`; `python run.py all` để có số của bản v0 | `starter/full_chain.py` | `python run.py check CP2` | `CP2: full-chain metrics` |
| **CP3** | 90–125 | Viết `tag_failure`, `failure_table`, `first_fix`, `failures_by_kind`; chạy `all`; điền REPORT mục 4 | `starter/attribution.py` | `python run.py check CP3` | `CP3: failure attribution` + tag `quyloi-d28` |
| **CP4** | 125–170 | Sửa B1–B5 trong `product/` theo thứ tự bảng quy lỗi gợi ý, chạy lại `all` sau mỗi lần sửa; viết `compare.py` | `product/*.py`, `starter/compare.py` | `python run.py check CP4` | Mỗi lỗi một commit: `CP4: fix B? (<nhãn>)` |
| **CP5** | 170–195 | Viết `readiness.py`; điền `submission/READINESS.md`; `all` để ra quyết định cổng | `starter/readiness.py`, `submission/READINESS.md` | `python run.py check CP5` | `CP5: readiness gate` |
| **CP6** | 195–240 | Diễn tập demo năm nhịp trong nhóm, quay video dự phòng, điền `DEMO_SCRIPT.md`, REPORT; mỗi người viết `submission/INDIVIDUAL/<MSHV>.md` (dùng `python run.py slice --mshv`); nộp | `submission/*`, `results/*` | `python run.py all && python evaluate.py && python run.py submit-check` → `SẴN SÀNG NỘP` | `CP6: readiness dossier and demo` + tag `nop-d28` |

## Khi bị chậm

- Mỗi checkpoint có test độc lập. Kẹt một hàm quá 15 phút: `python run.py hint CP<n>`, rồi hỏi coach.
- `run.py all` vẫn chạy khi một bước chưa xong: bước đó báo `CHƯA LÀM`, các bước sau phụ thuộc thì `BỎ QUA`.
- Ưu tiên ở CP4: sửa theo thứ tự `first_fix` gợi ý, chạy lại `all` sau mỗi lỗi. Đừng sửa cả 5 lỗi một lần rồi mới đo: nhóm sẽ không biết lỗi nào cứu bao nhiêu ca.
- Ở CP6, nếu thiếu thời gian, ưu tiên nhịp 2 (một ca live) và nhịp 3 (một ca bị chặn) của demo.
