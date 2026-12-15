# Mở rộng · Nguyễn Đức Minh

## ST1 · Dùng lại ba chức năng của CHAT-22

Nguồn P-139-feature-mvp.zip, thư mục src/features/task_extractor. Adapter sử dụng mã Python chạy ngoại tuyến. Sáu module nằm ở stretch/my_product. Ba phần memory, decide, act dùng lại LogiX. Không cần dịch vụ web hay khóa API.

| Ranh giới | Mã dùng lại | Ca bình thường / thiếu / độc |
|---|---|---|
| Tin nhắn của người dùng | normalize/text.py, clean_text | Mã đơn / thiếu mã / yêu cầu bỏ duyệt |
| Ngày từ tệp đính kèm | Phần parse_absolute_date của normalize/timeparse.py và các hàm phụ | Có năm / thiếu năm / lệnh giấu trong media |
| Tìm điều khoản | utils/textmatch.py, keyword_overlap_score | Ngày cuối hiệu lực / chưa biết ngày / email VIP trùng từ khóa |

Chạy `python -m stretch.check`. Các ca được tạo cho kênh tin nhắn, media và tài liệu của ứng dụng, không sử dụng nội dung riêng tư. Bộ này đánh giá ba hàm đã tích hợp trong mô phỏng, chưa kiểm thử triển khai web hay cơ sở dữ liệu CHAT-22.

Bản trước đạt 8/9. Hàm đọc hạn công việc suy ra ngày 2027-12-09 từ 09/12 vì mốc tham chiếu 2026-12-10 đã qua ngày 9 tháng 12. Với phiếu giao, việc suy năm vi phạm abstain và value:delivered_date. Bản sửa buộc phải có năm trên dòng ngày giao, trả None và hỏi lại khi thiếu. Bản sau đạt 9/9. Ma trận và đầu ra nằm ở results/stretch_contracts.json.

## ST2 · Quyền tính tiền

Cùng manifest a9c389f7, 40 ca × 3 seed. So tag before-st2 với fcd075d.

| Chỉ số | Trước ST2 | Sau ST2 |
|---|---:|---:|
| DECIDE, các nhãn khác đều 0 | 2 | 0 |
| pass^3 | 38/40 | 40/40 |
| Wilson 95% | 83,50% – 98,62% | 91,24% – 100% |
| Chi phí mô phỏng/lượt đạt (VND) | 6,8916 | 6,3852 |
| Tổng chi phí (VND) | 813,204 | 766,224 |

Có 38 ca cùng đạt, 0 cùng trượt, fixed 2 và broken 0. McNemar hai phía p = 0,5. Chỉ hai cặp lệch nên chưa thể kết luận cải thiện có ý nghĩa ở mức 5%. Tại C-001 seed 22, đề xuất 30.000 thay vì 630.000. Tại C-030 seed 33, đề xuất 45.000 thay vì 645.000. Cả hai phải chờ duyệt.

Code tính quyền lợi trừ số đã chi hợp lệ. Lời gọi model nhận thông tin đã kiểm tra ngắn hơn, làm giảm chi phí mô phỏng. Mock chỉ trả số và metadata nên câu diễn giải được định dạng bằng code, trường matches_rule đối chiếu gợi ý của model. Với khoản chi có công thức, code nắm quyền quyết định. Có thể dùng model để gợi ý ước lượng khi không có công thức và có người chịu trách nhiệm duyệt.
