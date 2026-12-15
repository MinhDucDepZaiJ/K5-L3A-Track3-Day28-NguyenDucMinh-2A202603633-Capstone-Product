# Xử lý sự cố

| Triệu chứng | Cách xử lý |
| --- | --- |
| `ModuleNotFoundError: starter` / `logix` | Chạy lệnh từ thư mục gốc repo (thư mục có `run.py`) |
| `python run.py all` báo `Chưa có data/my_slice` | `python run.py gen-data` sau khi đã ghi `TEAM.txt` |
| `preflight` báo slice không khớp `TEAM.txt` | Ai đó đổi mã nhóm. Thống nhất một mã, `git checkout -- data/my_slice TEAM.txt` |
| `submit-check` báo tệp FROZEN bị đổi | `git checkout -- <tệp>`; trên Windows kiểm `core.autocrlf` (so sánh đã bỏ khác biệt CRLF) |
| `submit-check` báo manifest bị sửa | Khôi phục `data/my_slice/` từ commit CP0 |
| `CHƯA LÀM CPn: ...` | Hàm còn `raise NotImplementedError` |
| `BỎ QUA CP3` | CP2 chưa chạy được; sửa CP2 trước |
| Test CP4 trượt dù đã sửa | Đọc tên test: mỗi test ứng với một lỗi B1–B5 và chỉ đọc đúng một phần của `product/` |
| Windows in chữ Việt lỗi | `chcp 65001` hoặc đặt `PYTHONUTF8=1` |
