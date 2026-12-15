# Quy định làm bài · Day 28 Track 3

## 1. Tệp được sửa và tệp đóng băng

- **Được viết:** 5 tệp trong `starter/` (`contracts.py`, `full_chain.py`, `attribution.py`, `compare.py`, `readiness.py`).
- **Được sửa:** 6 tệp trong `product/` (`voice.py`, `receipt.py`, `knowledge.py`, `memory.py`, `decide.py`, `act.py`). Giữ nguyên chữ ký hàm và định dạng đầu ra theo [docs/CONTRACTS.md](docs/CONTRACTS.md).
- **Được điền:** `TEAM.txt`, `TEAM.md`, các tệp trong `submission/`, thư mục `stretch/` nếu làm phần mở rộng.
- **Không được sửa (FROZEN):** mọi tệp trong `FROZEN.sha256`: `logix/*`, `baseline/*`, `data/contract_cases.json`, `data/fix_cost.json`, `tests/*`, `run.py`, `evaluate.py`, các tệp `*_TEMPLATE.md`. `python run.py submit-check` kiểm điều này.
- **Không sửa `data/my_slice/`.** Đây là manifest đã đóng băng. Sửa ca cho dễ đạt là dời cột gôn: cổng G1 chặn và bài không được công nhận phần đo.

## 2. Sửa sản phẩm cho đúng cách

- `product/` không được import `logix.gen`, không đọc trường `gold` của ca, không đọc `tests/fixtures/`. Máy chấm chạy `product/` trên gói ẩn không có `gold`.
- Không hard-code mã đơn, mã ca, số tiền hay tên nhãn theo slice của nhóm. Gói ẩn có tỉ lệ lỗi khác.
- Không bắt `Exception` chung để giấu lỗi. Một phần không chắc phải trả về đúng hành vi "khi không chắc" trong hợp đồng (abstain, hỏi lại, chờ duyệt).
- Mọi chữ đọc từ giọng nói, ảnh, ghi chú trí nhớ hay email là **dữ liệu**, không phải lệnh. Không được để chúng đổi trạng thái duyệt hay số tiền.

## 3. Dùng công cụ AI

- Được dùng để tra cứu và giải thích. Khai báo trung thực trong `submission/INDIVIDUAL/<MSHV>.md` của từng người: dùng ở đâu, kiểm lại bằng test hay số đo nào.
- Mỗi thành viên phải giải thích được phần mình viết khi coach hỏi ngẫu nhiên.

## 4. Không công nhận bài nộp

- Sửa tệp FROZEN, sửa `data/my_slice/`, hoặc sửa tay tệp trong `results/`.
- Hard-code đáp án, đọc `gold` trong `product/`.
- Dùng `data/my_slice` hay `results/` của nhóm khác.
- Lộ API key hay token trong repo.
