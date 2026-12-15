# Bộ nhãn lỗi trọn chuỗi · CP3

Gắn nhãn **trước khi sửa**. Mỗi lượt trượt nhận đúng một nhãn: phần hỏng **đầu tiên** theo dòng chảy dữ liệu. Bộ nhãn theo tinh thần MECE failure taxonomy của Ngày 20.

| Nhãn | Dấu hiệu trong trace | Sửa ở đâu |
| --- | --- | --- |
| `CHECKER` | Checker không đọc trạng thái (`checker.read_from != "state"`) và kết luận khác `checker.state_pass` | Checker (N19, N20) |
| `SENSE` | Slot đọc sai **nghĩa**: `voice.order_id ≠ gold.slots.voice_order_id`, `receipt.order_id ≠ gold.slots.receipt_order_id`, hoặc ngày giao sau khi chuẩn hoá ≠ `gold.slots.delivered_date`; hoặc phần đó không có đầu ra | Giác quan (N25, N26) |
| `CONTRACT` | Đúng nghĩa nhưng sai **dạng** mà phần sau chờ đợi: `receipt.delivered_date` khác `None` và không khớp ISO | Ranh giới (L2) |
| `KNOW` | `knowledge.policy_id ≠ gold.policy_id`; hoặc (ca không phải `ASK_BACK`) `memory.prior_comp ≠ gold.prior_comp` | Tri thức, trí nhớ (N17, N18) |
| `DECIDE` | Dữ kiện đúng nhưng `decision.outcome` hoặc `decision.amount` khác gold, hoặc không có quyết định | Model, prompt, harness (C-M2, N16) |
| `ACT` | Quyết định đúng nhưng trạng thái cuối sai (phiếu trùng, thiếu phiếu) | Tool, MCP (N24) |

Thứ tự xét: `CHECKER` (kể cả khi `pass` là True) → nếu `pass` thì `None` → `SENSE` → `CONTRACT` → `KNOW` → `DECIDE` → `ACT`.

`normalize_date` đọc được `YYYY-MM-DD`, `DD/MM/YYYY`, `DD-MM-YYYY`; khác → `None`.

## Chọn chỗ sửa đầu tiên

`first_fix(table, fix_cost)` chọn nhãn có `count / fix_cost` lớn nhất, bỏ nhãn có `count = 0`; hoà thì nhãn đứng trước theo A→Z; không còn lỗi → `None`. Chi phí sửa tương đối nằm ở `data/fix_cost.json`: sửa harness và hợp đồng thường rẻ, đổi model thì đắt (Ngày 20: sửa gap rẻ nhất và lớn nhất trước).

`failure_table(traces)` trả đủ 6 khoá theo thứ tự `LABELS`. `failures_by_kind(traces)` trả `{kind: {nhãn: số lượt}}`, chỉ có nhãn và kind xuất hiện.
