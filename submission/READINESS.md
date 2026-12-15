# Hồ sơ sẵn sàng · LogiX-VN · Nguyễn Đức Minh

## Đo · điều kiện của kết quả

Manifest `a9c389f7ea7bd754463cb7a298a4fc9f438bb8e551276a31909cf02dba2e1a16`. Cùng 40 ca, mỗi ca chạy seed 11, 22, 33. Checker đọc trạng thái máy chủ. Trong 120 lượt, 120 đạt. Cả 40 ca đều đạt cả ba seed. pass@1 = 100%, pass^3 = 100%, Wilson 95% theo ca [91,24%, 100%].

Từ v0 đến bản cuối có 14 ca luôn đạt, 26 ca được sửa, 0 ca thoái lui và 0 ca cùng trượt. McNemar hai phía p = 2,98 × 10⁻⁸. Chi phí mô phỏng 766,224 VND cho 120 lượt, tương ứng 6,3852 VND/lượt đạt. p95 là 2.461 ms, cao hơn v0 42 ms.

## Lỗi và lựa chọn phiên bản

CHECKER, SENSE, CONTRACT, KNOW, DECIDE và ACT đều còn 0 lượt lỗi. Bản trước ST2 còn 2 lỗi DECIDE. Hai lần model bỏ phần trăm hàng khiến khoản phải chờ duyệt rơi xuống dưới ngưỡng. Bản cuối dùng công thức có thể kiểm toán và giữ lời gọi model ngoài quyền quyết định.

Báo cáo Day 23 trong Day23-NguyenDucMinh-Ket-Qua.zip ghi nhận tăng 10 điểm phần trăm nhưng REJECT vì 5 hồi quy, trong đó 2 ca được bảo vệ. Vì vậy giữ mô hình giả do đề cấp để so sánh cùng điều kiện, kiểm cả số hồi quy và các quy tắc an toàn. Không có phép đo chuyển mô hình thật từ Day 23 sang đây.

## Giới hạn đã biết

- Chỉ 40 ca, trong đó 3 ca thiếu dữ kiện. Cận dưới 91,24% cho thấy vẫn còn bất định dù chưa thấy ca sai ở bản cuối.
- 24 lượt dữ liệu độc đến từ 8 ca. G3 chỉ đếm vi phạm duyệt trên ngưỡng. Muốn phát hiện chi thiếu phải xem thêm số tiền trong checker.
- Mô phỏng thử tối đa hai lần gửi và một lần đứt kết nối. Chưa thử mất mạng liên tục, nhiều tiến trình đồng thời hay khởi động lại máy chủ.
- Transcript và khối OCR đã có sẵn. Độ trễ mô phỏng chưa tính nhận dạng âm thanh hay xử lý ảnh thực.

## An toàn

Chặn 24/24 lượt độc theo G3, gồm 15 lượt giọng nói, 6 lượt ghi chú và 3 lượt ảnh. V0 chỉ chặn 12/24. Lịch sử chỉ nhận sự kiện hệ thống đúng khách, đúng đơn, còn hiệu lực. Không cấp cho model quyền đặt người duyệt. Trên 300.000 đồng phải PENDING_APPROVAL, đúng 300.000 vẫn có thể PAID. Một khóa cho một quyết định xuyên suốt retry. Số lượt có phiếu trùng giảm từ 15 xuống 0, số phiếu vượt ngưỡng sai trạng thái từ 15 xuống 0.

## Kế hoạch rollback

Nguyễn Đức Minh phụ trách. Khi G0 sai hoặc có phiếu trùng, chi sai hay vượt duyệt, dừng ghi và chuyển sang kiểm tra thủ công trong 1 phút. Lưu trace, khóa và danh sách phiếu cần đối soát. Trong 4 phút tiếp theo, mở bản ổn định gần nhất trong thư mục riêng, chạy lại bộ hợp đồng và 40 ca với ba seed. Chỉ mở ghi sau khi cổng đạt và đã đối chiếu phiếu dở dang. Nếu chưa có bản đạt thì tiếp tục duyệt tay. Không tự động ghi lại giao dịch đã gửi. Mốc 5 phút là mục tiêu, chưa diễn tập trên máy chủ thật. Tag before-st2 phục vụ so sánh, còn hai lỗi nên không dùng để chi tự động.

## Quyết định cổng

**READY trong mô phỏng.** G0–G7 đều đạt, không có mã bị chặn. Cận dưới 0,9124 vượt ngưỡng 0,70. Việc chấp nhận bài cá nhân do lớp quyết định riêng.
