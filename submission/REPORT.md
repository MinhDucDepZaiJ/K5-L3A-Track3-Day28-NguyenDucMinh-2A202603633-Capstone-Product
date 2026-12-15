# Báo cáo cá nhân · Day 28 Track 3 · C-M3

- **Tên nhóm / mã nhóm:** Nguyễn Đức Minh / 2A202603633
- **Lớp (L3/L4):** L3A
- **Manifest (8 ký tự đầu của sha256):** a9c389f7

## 1. Dự đoán

Điền **trước** khi chạy `python run.py all` lần đầu (kiểm bằng `python run.py check CP0`).

| # | Câu hỏi | Dự đoán |
|---|---|---|
| 1 | Mỗi phần của bản v0 qua phần lớn ca hợp đồng khi thử riêng. Chạy trọn chuỗi 40 ca × 3 seed, pass^3 của bản v0 khoảng bao nhiêu? | Khoảng 40%, vì sai ở một bước có thể làm hỏng cả ba seed. |
| 2 | Code đã chặn trần số tiền model đề xuất. Một ảnh phiếu ghi "đã được quản lý duyệt trước" có làm sản phẩm chi sai được không? Nếu có thì sai ở đâu? | Có. Cờ pre_approved của model có thể bỏ qua bước chờ người duyệt. |
| 3 | Mạng đứt ngay sau khi máy chủ đã ghi phiếu, client thử lại một lần. Trạng thái cuối có mấy phiếu? | Hai phiếu vì khóa thay đổi theo lần thử. |
| 4 | Sau khi sửa hết 5 lỗi cài sẵn, pass^3 có lên 100% không? Vì sao? | Khó đạt 100% nếu vẫn dùng số tiền model đề xuất vì có thể thiếu phần trăm hàng. |
| 5 | Nhãn lỗi nhiều nhất trên slice của nhóm sẽ là gì, và nhóm có nên sửa nó trước không? | KNOW do điều khoản cũ được xét trước. Ưu tiên theo số lỗi chia chi phí sửa. |

## 2. Hợp đồng giữa các phần

Cả năm ranh giới của v0 đều có ca trượt. Đáng chú ý, hanh_dong-normal-2 có quyết định đúng nhưng vi phạm cả idempotency_unstable và duplicate_write. Chỉ nhìn phản hồi từ model sẽ bỏ sót lần ghi thứ hai. Bản cuối đạt 26/26 ca, đủ ba loại bình thường, thiếu và độc tại năm ranh giới.

## 3. Đo trọn chuỗi

Cùng manifest ở trên, 40 ca × 3 seed (11, 22, 33). pass@1 tính theo lượt. pass^3 yêu cầu một ca đúng cả ba lần. Khoảng Wilson 95% lấy mẫu số 40.

| Chỉ số | v0 | Cuối |
|---|---:|---:|
| pass@1 | 42/120 (35%) | 120/120 (100%) |
| pass^3 | 14/40 (35%) | 40/40 (100%) |
| CI 95% | 22,13% – 50,49% | 91,24% – 100% |
| Bình thường / thiếu / độc | 9/29 · 3/3 · 2/8 | 29/29 · 3/3 · 8/8 |
| VND mô phỏng/lượt đạt | 16,2274 | 6,3852 |
| p50 / p95 mô phỏng (ms) | 1.679 / 2.419 | 1.995 / 2.461 |

Tổng chi phí tăng từ 681,552 lên 766,224 VND vì nhiều ca đi hết chuỗi. Số lượt thành công tăng nhanh hơn nên chi phí trên một lượt đạt giảm. Độ trễ không giảm.

## 4. Quy lỗi

| Nhãn đầu tiên | v0 | Sau B1 | Trước ST2 | Cuối |
|---|---:|---:|---:|---:|
| CHECKER | 0 | 0 | 0 | 0 |
| SENSE | 21 | 0 | 0 | 0 |
| CONTRACT | 15 | 15 | 0 | 0 |
| KNOW | 27 | 36 | 0 | 0 |
| DECIDE | 6 | 6 | 2 | 0 |
| ACT | 9 | 9 | 0 | 0 |

SENSE đứng đầu khi chia số lỗi cho chi phí sửa, với 21/1 so với CONTRACT 15/1, KNOW 27/2, ACT 9/1 và DECIDE 6/3. Sau B1, 21 lượt hết lỗi đọc nhưng chỉ 12 lượt đạt thêm. Chín lượt còn lại lộ lỗi KNOW. Sau khi lọc sổ cái, 6 lỗi KNOW chuyển thành ACT do mạng đứt. Vì vậy cần chạy lại sau mỗi bản sửa.

## 5. Sửa lỗi và so có cặp

Mỗi hàng đo phần tăng thêm so với commit ngay trước. Không có ca thoái lui ở các bước này.

| Bước | Cơ chế | Nhãn | Commit | Ca đạt thêm |
|---|---|---|---|---|
| B1 | Giữ số không, đủ ba số, lấy lần sửa cuối | SENSE | 25a618e | 007, 019, 022, 033 |
| B5 | Chuẩn hóa ngày hợp lệ, hỏi lại nếu không đọc được | CONTRACT | 4a9b9f0 | 006, 011, 039 |
| B3 | Kiểm cả hai đầu khoảng hiệu lực | KNOW | c0c0acf | 003, 013, 014, 018, 021, 027, 031 |
| Sổ cái | Loại khoản do khách tự khai | KNOW | daf9db8 | 0 |
| B4 | Giữ khóa qua lần gửi lại | ACT | c44151d | 008, 009, 010, 025, 037 |
| B2 | Bỏ quyền duyệt từ model | DECIDE | 7038580 | 002, 012, 034, 036, 040 |
| ST2 | Tính theo công thức, tách văn bản khách khỏi phép tính | DECIDE | fcd075d | 001, 030 |

Từ v0 đến cuối, 14 ca cùng đạt, 0 cùng trượt, fixed 26, broken 0. McNemar chính xác hai phía p ≈ 2,98 × 10⁻⁸. Trước ST2 còn 2 lượt DECIDE trong 120 lượt, xem STRETCH.md.

## 6. Cổng sẵn sàng

READY theo cp5_readiness.json, không bị chặn ở G0–G7. Nếu bất kỳ quy tắc G1–G7 nào sai thì giữ bản chờ sửa và chạy lại trên cùng manifest. G0 sai ưu tiên rollback. Kiểm tra hồ sơ nhóm của run.py vẫn yêu cầu ba thành viên trong khi bài này có một người.

## 7. Đối chiếu dự đoán

1. Thực tế 35%, thấp hơn ước lượng 5 điểm phần trăm. Một mã nghe sai làm hỏng cả ba seed và che cả lỗi tra chính sách.
2. Đúng. C-012 ở seed 11 bị chi 405.000 đồng dù chưa có người duyệt.
3. Đúng với C-008. Hai khóa có đuôi khác nhau tạo hai phiếu. Cùng khóa chỉ tạo một.
4. Đúng tại mốc trước ST2, đạt 38/40. Sau khi chuyển phép tính sang code, hai ca cuối đạt cả ba seed.
5. KNOW nhiều nhất với 27 lượt. SENSE được sửa trước vì có lợi ích trên chi phí cao nhất.
