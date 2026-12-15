# Nộp bài · Day 28 Track 3

## 1. Hồ sơ nhóm

| Chặng | Tệp phải có | Người giữ |
| --- | --- | --- |
| CP0 | `TEAM.md`, `TEAM.txt`, `data/my_slice/` (commit một lần) | P5 |
| CP1 | `starter/contracts.py`, `results/cp1_contracts.json` | P1 |
| CP2 | `starter/full_chain.py`, `results/cp2_chain.json`, `results/traces_*.jsonl` | P2 |
| CP3 | `starter/attribution.py`, `results/cp3_attribution.json` | P3 |
| CP4 | `product/*.py`, `starter/compare.py`, `results/cp4_compare.json` | P4, P2 |
| CP5 | `starter/readiness.py`, `submission/READINESS.md`, `results/cp5_readiness.json` | P5 |
| CP6 | `submission/REPORT.md`, `submission/DEMO_SCRIPT.md`, `results/run_status.json` | Cả nhóm |
| CP6 | `submission/INDIVIDUAL/<MSHV>.md`, chép từ `INDIVIDUAL_TEMPLATE.md` | Từng thành viên |

Mỗi thành viên ghi trong `TEAM.md` (cột MSHV) phải có đúng một tệp `submission/INDIVIDUAL/<MSHV>.md`. `submit-check` kiểm điều này. Lát cắt phân tích cá nhân chọn theo chữ số cuối MSHV, nên hai người trong nhóm có thể trùng lát cắt; khi đó mỗi người đọc một trace khác nhau.

## 2. Hai mốc tag

**Phút 125**: bảng quy lỗi của bản v0, trước khi sửa:

```bash
python run.py all
git add -- starter/ results/ submission/
git commit -m "CP3: failure attribution (v0)"
git tag quyloi-d28 && git push origin quyloi-d28
```

**Phút 240**: hồ sơ cuối:

```bash
python run.py all
python evaluate.py
python run.py submit-check          # chỉ nộp khi in SẴN SÀNG NỘP
git add -- TEAM.md TEAM.txt data/my_slice/ starter/ product/ results/ submission/
git status
git commit -m "CP6: readiness dossier and demo"
git tag nop-d28
git push origin nop-d28
git push origin HEAD
git rev-parse HEAD                   # SHA 40 ký tự để dán lên LMS
```

Kiểm `git diff --cached --name-only` trước khi commit. Không commit `.venv/`, `results/score_public.json`.

## 3. Nộp link lên LMS

Mỗi thành viên nộp URL repo nhóm kèm SHA 40 ký tự của commit ở tag `nop-d28`. Hạn và mục nộp theo thông báo của Key Coach (giờ GMT+7).
