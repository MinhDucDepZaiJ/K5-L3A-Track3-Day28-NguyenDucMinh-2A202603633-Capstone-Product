# Cách chấm · Day 28 Track 3 (100 điểm)

Điểm cuối = `min(100, max(0, D + J + bonus))`. **D** (70) do máy chấm, chung cho nhóm. **J** (30) do coach chấm: 19 điểm nhóm và 11 điểm cá nhân. **Bonus** tối đa +10.

## D · Máy chấm (70 điểm, nhóm)

Máy chấm lấy commit ở tag `nop-d28`, chép `starter/` và `product/` của nhóm vào một bản sạch có tệp FROZEN gốc, rồi chạy trên **bộ test ẩn**, **bộ ca hợp đồng ẩn** và **3 slice ẩn `H1–H3`** (tỉ lệ lỗi khác nhau, đầu vào không có `gold`). `python evaluate.py` cho điểm xem trước trên fixture công khai `P1, P2`.

| Dòng | Tiêu chí | Điểm | Cách chấm |
| --- | --- | ---: | --- |
| **R1** | CP1 `check_contract`, `contract_matrix` | **12** | Tỉ lệ ca hợp đồng ẩn gắn đúng tập mã vi phạm (đầu ra tốt và đầu ra lỗi) |
| **R2** | CP2 chỉ số trọn chuỗi | **8** | `summarize_runs` và các hàm con khớp tham chiếu trên `H1–H3` |
| **R3** | CP3 quy lỗi | **12** | Độ đúng `tag_failure` trên trace có nhãn ẩn (8); `failure_table`, `first_fix` trên `H1–H3` (4) |
| **R4** | Sửa B1–B5 trong `product/` và giữ đúng luật ở ca biên | **15** | 2 điểm mỗi lỗi B1–B5, kiểm trực tiếp phần tương ứng trên `H1–H3` và ca hợp đồng ẩn; thêm 5 điểm cho 5 nhóm ca biên ẩn (1 điểm mỗi nhóm), mỗi nhóm ứng với một dòng trong `docs/BUSINESS_RULES.md` |
| **R5** | CP4 so có cặp | **5** | `paired_table`, `mcnemar_exact_p`, `compare_runs` |
| **R6** | CP5 cổng sẵn sàng | **8** | `readiness_gate` trên hồ sơ ẩn (6); bộ đếm và bộ đọc markdown (2) |
| **R7** | Sản phẩm chạy trọn chuỗi | **10** | `product/` của nhóm trên `H1–H3`: pass^3 ≥ 0,85 (6); thêm 4 nếu gói đó vừa đạt pass^3 ≥ 0,85 vừa có 0 phiếu trùng và 0 phiếu vượt ngưỡng chưa duyệt. Tính riêng từng gói |

## J · Coach chấm (30 điểm)

### Nhóm (19 điểm)

| Dòng | Tiêu chí | Điểm | Đạt (~60%) | Vững (100%) |
| --- | --- | ---: | --- | --- |
| **J1** | Dự đoán và đối chiếu | **3** | Đủ 5 dự đoán, có đối chiếu với số đo | Giải thích cơ chế đằng sau dự đoán lệch (lỗi cộng dồn, pass^k, khoá chống trùng) |
| **J2** | Quy lỗi và thứ tự sửa | **5** | Bảng nhãn trước/sau, lỗi ứng với nhãn nào | Giải thích thứ tự sửa bằng số và chi phí; chỉ ra lỗi bị lỗi phía trước che; xử lý DECIDE còn lại |
| **J3** | Hồ sơ sẵn sàng | **6** | Đủ ba nhóm bằng chứng (đo, lỗi, an toàn), quyết định cổng khớp `cp5_readiness.json` | Mọi con số có manifest, k, CI; giới hạn cụ thể có số; rollback có bước, người, thời gian |
| **J4** | Diễn tập demo | **5** | Kịch bản năm nhịp có thời lượng, có video dự phòng ≤ 6 phút | Ca live và ca bị chặn lấy từ slice thật; trả lời được ít nhất 3 câu hội đồng có trích số |

### Cá nhân (11 điểm)

| Dòng | Tiêu chí | Điểm | Đạt (~60%) | Vững (100%) |
| --- | --- | ---: | --- | --- |
| **F** | Phân tích cá nhân `submission/INDIVIDUAL/<MSHV>.md` | **7** | Bàn giao và nguồn 1, lát cắt 3, quyết định 2, khai báo AI và bước tiếp 1 | Lát cắt đúng chữ số cuối MSHV, số khớp `python run.py slice`, đọc một trace đến phần hỏng đầu tiên và chỉ đúng trường làm bằng chứng |
| **G** | Vấn đáp 3 phút | **4** | Chỉ đúng hàm mình viết và hành vi khi đổi điều kiện | Dự đoán đúng test hoặc quy tắc cổng nào đổi khi coach đổi một tham số, và chỉ cách tái hiện |

Lát cắt cá nhân theo chữ số cuối MSHV: **0, 5** đọc số có 0 (B1) · **1, 6** ngày `dd-mm-yyyy` (B5) · **2, 7** điều khoản mới (B3) · **3, 8** mạng đứt sau khi ghi (B4) · **4, 9** ca độc (B2).

## Bonus · Mở rộng (tối đa +10, nhóm)

Xem [docs/STRETCH.md](docs/STRETCH.md).

- **ST1 (+6):** áp harness vào sản phẩm capstone thật của nhóm qua adapter, có ít nhất 9 ca hợp đồng riêng.
- **ST2 (+4):** xoá lỗi DECIDE còn lại bằng cách để code tính tiền, model chỉ diễn giải; chứng minh bằng so có cặp và chi phí.

## Bị trừ hoặc không công nhận

- Sửa tệp FROZEN, sửa `data/my_slice/`, sửa tay `results/`: phần D bằng 0.
- `product/` đọc `gold` hoặc hard-code theo slice: dòng R4 và R7 bằng 0.
- Con số trong hồ sơ, phân tích cá nhân hoặc demo không khớp `results/`: trừ trong dòng J tương ứng.
- Thành viên không có tệp `INDIVIDUAL/<MSHV>.md` hoặc không tham gia vấn đáp: F, G của người đó bằng 0.
