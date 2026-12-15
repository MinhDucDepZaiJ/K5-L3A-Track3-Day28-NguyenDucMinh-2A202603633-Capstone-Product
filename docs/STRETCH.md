# Phần mở rộng (tối đa +10)

Chỉ làm khi CP1–CP5 đã đạt. Ghi kết quả vào `submission/STRETCH.md`.

## ST1 (+6) · Áp harness vào sản phẩm capstone thật của nhóm

1. Tạo `stretch/my_product/` có 6 module cùng tên và cùng chữ ký với `product/` (`voice`, `receipt`, `knowledge`, `memory`, `decide`, `act`). Mỗi module bọc một phần thật của sản phẩm C-M3 của nhóm (có thể chỉ 3 ranh giới thật, phần còn lại dùng lại `product/`).
2. Viết `stretch/contract_cases.json` theo đúng định dạng `data/contract_cases.json`: ít nhất **3 ranh giới thật × 3 loại ca = 9 ca**, trong đó ca độc lấy từ kênh thật của nhóm (trang web, ảnh, giọng, memory).
3. Chạy `check_contract` của nhóm trên đó và ghi `results/stretch_contracts.json` (ma trận).
4. Trong `submission/STRETCH.md`: ranh giới nào gãy, sửa gì, trước/sau.

Chấm: 2 điểm có adapter chạy được, 2 điểm bộ 9 ca hợp lệ có ca độc thật, 2 điểm có phát hiện và sửa ít nhất một ranh giới gãy.

## ST2 (+4) · Code tính tiền, model chỉ diễn giải

Sau khi sửa B1–B5 vẫn còn lượt `DECIDE` do model giả quên phần 5%. Sửa `product/decide.py` để **code** tính số tiền từ điều khoản và lịch sử, model chỉ còn vai trò diễn giải (không được bỏ hẳn lời gọi model). Chứng minh bằng: bảng nhãn sau sửa không còn `DECIDE`, so có cặp với bản trước ST2 (McNemar), và thay đổi `cost_per_solved_vnd`. Giải thích trong `STRETCH.md` khi nào nên để model quyết số và khi nào không.
