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

