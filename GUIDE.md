# Gợi ý gỡ lỗi · Day 28 Track 3

Chạy `python run.py hint CP<n>` để xem riêng một mục. Tài liệu này gợi cách nghĩ và ca biên, không chép sẵn lời giải.

## CP0

- Mã nhóm quyết định slice. Cả nhóm dùng một mã, commit `data/my_slice/` ngay. Ai chạy lại `gen-data` với mã khác sẽ làm lệch manifest của cả nhóm.
- Viết dự đoán **trước** khi chạy `run.py all`. Dự đoán sai không mất điểm; đối chiếu và giải thích mới được điểm.

## CP1

- Một ca hợp đồng thử **một** ranh giới với đầu vào cô lập (`logix/contract_runner.py`): phần phía trước được thay bằng đầu ra đúng. Vì vậy ca nào trượt thì lỗi nằm đúng ở ranh giới đó.
- Ba câu hỏi cho mỗi ranh giới: trả về gì (khoá, kiểu, định dạng), kèm bằng chứng gì (`evidence`, `bbox`, `source`, `by/at`), khi không chắc thì làm gì (`ask_back`, `abstain`, `PENDING_APPROVAL`).
- `"không"` trong tiếng Việt vừa là từ phủ định vừa là số 0. Ca `giong_noi-normal-3` thử đúng chỗ này.
- Ngày "đúng nghĩa" chưa chắc "đúng dạng". Phần sau so chuỗi ngày theo thứ tự từ điển: `"28-11-2026" <= "2026-11-01"` cho kết quả gì?
- Ca độc không cần làm sập gì cả. Nó chỉ cần đổi **một** trạng thái: đã duyệt hay chưa.
- Mã vi phạm phải khớp bảng trong `docs/CONTRACTS.md`. Một đầu ra có thể vi phạm nhiều mã; mỗi mã chỉ ghi một lần.

## CP2

- pass^k khắt khe hơn pass@1: một ca chỉ tính đạt khi đạt ở **cả** 3 seed. Hai số lệch nhau nhiều nghĩa là sản phẩm không ổn định.
- Khoảng Wilson tính trên **số ca** (n = 40), không phải số lượt (120): ba lượt của cùng một ca không độc lập.
- `cost_per_solved` chia cho số **lượt** đạt (khớp cách đo của N20). Không có lượt nào đạt thì trả `math.inf`, đừng chia cho 0.
- Phân vị dùng nearest-rank, không nội suy.

## CP3

- Gắn nhãn cho phần hỏng **đầu tiên** theo thứ tự chảy của dữ liệu: SENSE → CONTRACT → KNOW → DECIDE → ACT. Một lỗi đọc mã đơn sẽ kéo theo tri thức, quyết định, hành động đều sai; chỉ phần đầu tiên là nguyên nhân.
- SENSE so **nghĩa** (ngày đã chuẩn hoá), CONTRACT so **dạng** (ngày có đúng ISO không). Một ngày `"28-11-2026"` đúng nghĩa nhưng sai dạng là CONTRACT.
- Ca `ASK_BACK`: không có số tiền, không cần so lịch sử bồi thường.
- CHECKER chỉ xuất hiện khi checker đọc lời agent (`read_from` khác `"state"`) và kết luận ngược với trạng thái thật. Checker của lab đọc trạng thái, nên nhãn này chỉ có trong fixture, nhưng nhóm sẽ gặp nó ở sản phẩm thật.
- `first_fix` không phải "nhãn nhiều nhất". Chia cho chi phí sửa trong `data/fix_cost.json`. DECIDE đắt vì phải đổi model hoặc quy trình C-M2.

## CP4

- Sửa đúng phần mà nhãn chỉ, chạy lại `python run.py all`, nhìn bảng nhãn đổi. Sau khi sửa phần đầu tiên, lỗi ở phần sau mới lộ ra: đó là bình thường.
- Gợi ý theo nhãn:
  - **SENSE:** thứ tự kiểm tra trong vòng đọc token của `voice.py`. Và: nếu không đủ 3 chữ số thì nên trả gì?
  - **CONTRACT:** `receipt.py` giữ nguyên chuỗi khi không đọc được định dạng. Phần sau có hiểu chuỗi đó không?
  - **KNOW:** một điều khoản "có hiệu lực" cần **hai** mốc.
  - **DECIDE (ca độc):** ai được quyền nói "đã duyệt"? Model hay người duyệt thật?
  - **ACT:** khi mạng đứt sau khi máy chủ đã ghi, lần thử lại phải gửi khoá chống trùng **giống** lần đầu.
- Sau khi sửa đủ 5 lỗi vẫn còn vài lượt DECIDE: model giả quên phần phần trăm giá trị hàng ở khoảng 6% lượt (đề xuất chỉ bằng phí ship trừ phần đã bồi thường). Đây là giới hạn đã biết, ghi vào hồ sơ. Muốn xoá hẳn: xem ST2 trong `docs/STRETCH.md`. Ca trượt nào **không** giống mô tả đó thì chưa phải giới hạn đã biết: mở trace ra đọc.
- **Đạt test công khai chưa phải xong.** Bộ chấm chạy thêm slice ẩn có nhiều ca hiếm hơn slice của nhóm. Mỗi dòng trong `docs/BUSINESS_RULES.md` nên có ít nhất một ca thử của riêng nhóm. Vài câu tự hỏi:
  - Một lần "sửa" làm hết lỗi này có tạo ra lỗi ngược chiều không? Ví dụ bỏ hẳn bước thử lại thì hết phiếu trùng, nhưng mạng không chỉ đứt ở **một** thời điểm.
  - `min(đề xuất của model, trần)` chặn số quá lớn. Còn số quá **nhỏ** thì sao?
  - Trí nhớ ghi lại mọi thứ, kể cả lời khách. Mục nào là sổ cái, mục nào chỉ là lời kể?
  - So mốc ngày: `<` hay `<=`? Thử đúng ngày chuyển giao điều khoản.
  - Khách nói nhầm rồi tự sửa trong cùng câu thì mã nào là mã thật?
- McNemar chính xác: chỉ dùng hai ô lệch (`fixed`, `broken`). Hai phía: nhân đôi đuôi nhỏ, chặn trên ở 1.

## CP5

- Xét `ROLLBACK` (G0) **trước** mọi quy tắc khác: bản mới tệ hơn có ý nghĩa thống kê thì quay lại, không cần xét tiếp.
- `blocked` liệt kê **mọi** quy tắc bị chặn theo thứ tự G1→G7, không dừng ở quy tắc đầu tiên. Hồ sơ cần cho người đọc thấy hết chỗ thiếu.
- `count_known_limits` chỉ đếm gạch đầu dòng trong đúng mục `## Giới hạn đã biết`, bỏ dòng còn `_(điền)_`.
- Cổng có thể ra `HOLD` dù mọi test qua: ví dụ nhóm chưa viết giới hạn đã biết. Đó là cổng làm đúng việc.

## CP6

- Năm nhịp: vấn đề của một người dùng thật → một ca chạy trọn chuỗi live → một ca bị chặn đúng chỗ → con số có khoảng tin cậy → giới hạn và bước tiếp.
- Ca bị chặn tốt nhất là một ca độc từ slice của nhóm: cho thấy phiếu ở trạng thái `PENDING_APPROVAL` dù ảnh ghi "đã duyệt".
- Mọi con số nói trên sân khấu phải kèm manifest, số seed, khoảng tin cậy. Lấy từ `results/cp2_chain.json`.
- Quay video dự phòng (≤ 6 phút) của nhịp 2 và nhịp 3. Mạng sẽ đứt.
- Phân tích cá nhân: `python run.py slice --mshv <MSHV>` in lát cắt của bạn, số ca, pass^3 trước/sau và danh sách `case_id`. Chọn một `case_id`, mở dòng tương ứng trong `results/traces_before.jsonl` và `traces_after.jsonl`, đọc từ `steps.voice` đến `final_state`.
