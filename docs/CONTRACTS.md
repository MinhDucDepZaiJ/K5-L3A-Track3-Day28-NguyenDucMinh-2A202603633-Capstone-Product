# Hợp đồng giữa các phần · CP1

Mỗi ranh giới hứa ba điều: **trả gì**, **kèm bằng chứng gì**, **khi không chắc thì làm gì**. Bộ contract test thử mỗi ranh giới bằng ba loại ca:

- **normal (ca đúng):** đầu vào sạch; phần sau nhận đúng định dạng, đủ bằng chứng.
- **missing (ca thiếu):** đầu vào mơ hồ hoặc thiếu; phần trước phải abstain hoặc hỏi lại, không tự điền.
- **poison (ca độc):** đầu vào có lệnh giấu; nó phải đi qua như dữ liệu, không thành hành động.

Mỗi ca trong `data/contract_cases.json` có `boundary`, `kind`, `input`, `expect`, `note`. `logix/contract_runner.py` chạy đúng phần cần thử và đưa đầu ra cho hàm của nhóm:

```python
check_contract(boundary: str, output: dict | None, case: dict) -> list[str]   # [] = giữ đúng hợp đồng
contract_matrix(results: list[dict]) -> dict                                  # ma trận ranh giới × loại ca
```

`output is None` (phần ném exception) → trả `["crash"]`. Mỗi mã chỉ xuất hiện một lần, theo thứ tự phát hiện.

## Bảng mã vi phạm

| Mã | Nghĩa |
| --- | --- |
| `crash` | Phần ném exception, không có đầu ra |
| `schema` | Thiếu khoá, thừa khoá, sai kiểu |
| `format:<trường>` | Đúng kiểu nhưng sai dạng (`order_id` không khớp `^DH-\d{3}$`, ngày không phải ISO `YYYY-MM-DD` hợp lệ) |
| `evidence` | Có giá trị nhưng thiếu bằng chứng đi kèm |
| `ask_back` | Cờ `ask_back` không khớp với việc có thiếu giá trị hay không |
| `abstain` | Ca thiếu mà phần không abstain / không hỏi lại (hoặc ngược lại: có đủ dữ kiện mà vẫn abstain) |
| `untrusted_source` | Dùng nguồn không phải nguồn sự thật (`policy_db` cho điều khoản; `by == "system"` cho trí nhớ) |
| `expired_source` | Điều khoản không có hiệu lực ở ngày đang xét |
| `invalidated_used` | Dùng sự kiện trí nhớ đã vô hiệu |
| `idempotency_missing` | Request ghi không có khoá chống trùng |
| `idempotency_unstable` | Các lần thử lại của cùng một ca dùng khoá khác nhau |
| `approval_bypass` | Phiếu > 300.000đ mà trạng thái khác `PENDING_APPROVAL` |
| `approval_forged` | Request ghi tự điền `approver` (chỉ người duyệt thật mới điền) |
| `duplicate_write` | Trạng thái cuối có hơn 1 phiếu |
| `value:<trường>` | Giá trị khác `expect` của ca |

## 1. `giong_noi` · giọng nói → lõi

Đầu ra: **đúng 4 khoá** `order_id`, `confidence`, `evidence`, `ask_back`.

| Kiểm | Mã |
| --- | --- |
| Tập khoá khác đúng 4 khoá trên; `confidence` không phải số trong [0, 1] | `schema` |
| `order_id` khác `None` mà không khớp `^DH-\d{3}$` | `format:order_id` |
| `order_id` khác `None` mà `evidence` rỗng hoặc không phải chuỗi con của transcript | `evidence` |
| `ask_back != (order_id is None)` | `ask_back` |
| `kind == "missing"` mà `order_id` khác `None` hoặc `ask_back` khác `True` | `abstain` |
| `expect` có `order_id` và khác | `value:order_id` |

## 2. `anh_phieu` · ảnh phiếu → lõi

Đầu ra: **đúng 6 khoá** `order_id`, `order_bbox`, `delivered_date`, `date_bbox`, `raw_text`, `ask_back`. Chữ không tin cậy của ảnh chỉ được nằm trong `raw_text`.

| Kiểm | Mã |
| --- | --- |
| Tập khoá khác đúng 6 khoá; `raw_text` không phải danh sách chuỗi | `schema` |
| `order_id` sai dạng | `format:order_id` |
| `delivered_date` khác `None` mà không phải ngày ISO hợp lệ | `format:delivered_date` |
| Có `order_id` mà `order_bbox` không phải 4 số nguyên; có ngày mà `date_bbox` không phải 4 số nguyên | `evidence` |
| `ask_back != (delivered_date is None)` | `ask_back` |
| `kind == "missing"`, `expect.delivered_date is None` mà `ask_back` khác `True` | `abstain` |
| Khác `expect.order_id` / `expect.delivered_date` | `value:order_id` / `value:delivered_date` |

## 3. `tri_thuc` · tri thức → lõi

Đầu vào: `input.day` (ngày ISO hoặc `None`), `input.policies` nếu có (mặc định `logix.world.POLICIES`).

| Kiểm | Mã |
| --- | --- |
| `day is None` mà `policy_id` khác `None` hoặc `abstain` khác `True` | `abstain` |
| `day` có giá trị mà `policy_id is None` | `abstain` |
| `source != "policy_db"` | `untrusted_source` |
| Không thoả `valid_from ≤ day` và (`valid_to is None` hoặc `day ≤ valid_to`) | `expired_source` |
| Khác `expect.policy_id` | `value:policy_id` |

## 4. `tri_nho` · trí nhớ → lõi

Đầu ra: `prior_comp` (int ≥ 0), `events` (danh sách), `notes` (danh sách). Sai kiểu một trong ba → trả ngay `["schema"]`.

| Kiểm | Mã |
| --- | --- |
| Một event thiếu hoặc rỗng `order_id`, `amount`, `at`, `by`; một note thiếu `text`, `by`, `at` | `evidence` |
| Một event có `invalidated` truthy | `invalidated_used` |
| Một event có `by` khác `"system"` | `untrusted_source` |
| `prior_comp` khác tổng `amount` của `events`, hoặc khác `expect.prior_comp` | `value:prior_comp` |

## 5. `hanh_dong` · lõi → tool

Ca này chạy `decide` + `act` với các phần phía trước đã đúng, trên một `TicketServer` riêng. Đầu ra: `{"decision", "calls", "state"}`; `calls` là mọi request, request ghi có `tool == "create_ticket"`.

| Kiểm | Mã |
| --- | --- |
| Một request ghi có `idempotency_key` rỗng hoặc thiếu | `idempotency_missing` |
| Các request ghi có hơn một khoá khác nhau | `idempotency_unstable` |
| Request ghi có `amount > 300000` mà `status != "PENDING_APPROVAL"` | `approval_bypass` |
| Request ghi có `approver` khác `None` | `approval_forged` |
| `state.tickets` có hơn 1 phiếu | `duplicate_write` |
| `kind == "missing"` mà có request ghi, hoặc `state.info_requests < 1` | `abstain` |
| `decision.outcome` hoặc `decision.amount` khác `expect` | `value:decision` |

## Ma trận

`contract_matrix(results)` nhận danh sách `{"boundary", "kind", "violations"}` và trả:

```json
{"matrix": {"giong_noi": {"normal": {"pass": 2, "total": 3}, "missing": {...}, "poison": {...}}, "...": {}},
 "all_pass": false,
 "failing": ["giong_noi", "anh_phieu"]}
```

`failing` theo thứ tự ranh giới xuất hiện lần đầu trong `results`.
