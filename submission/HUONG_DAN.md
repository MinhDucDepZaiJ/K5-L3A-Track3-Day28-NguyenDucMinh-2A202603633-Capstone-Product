# Chạy Day 28 trên Windows

Mở thư mục chứa run.py trong VS Code. Trong PowerShell chạy lần lượt các lệnh dưới đây. Nếu máy chỉ nhận python, thay py bằng python. Dùng Python 3.10 đến 3.13.

```powershell
py -m venv .venv
$env:PYTHONUTF8 = "1"
$python = ".\.venv\Scripts\python.exe"
& $python -m pip install -r requirements.txt
& $python run.py preflight
& $python run.py all
& $python -m pytest -q
& $python evaluate.py
& $python run.py slice --mshv 2A202603633
& $python -m stretch.check
& $python -m stretch.demo
& $python run.py submit-check
```

Không sinh lại data/my_slice. Mã 2A202603633 được giữ trong TEAM.txt. Trình kiểm tra tự bỏ chữ A khi đọc lát cắt nên tệp phân tích là INDIVIDUAL/2202603633.md. CP0 và submit-check yêu cầu tối thiểu ba người. Cần lớp xác nhận ngoại lệ cho bài cá nhân. Video có trong repo, link ChatGPT riêng không cấp quyền cho coach.

## Khôi phục lịch sử

ZIP có thư mục mã nguồn và tệp Day28.bundle bên cạnh. Để giữ các commit và tag khi đưa lên GitHub, chạy ở thư mục chứa tệp bundle sau khi giải nén.

```powershell
git clone .\Day28.bundle Day28-Git
Set-Location Day28-Git
git tag --list
git rev-parse nop-d28
```

Bản clone trỏ origin về tệp bundle cục bộ. Chỉ sau khi có repo GitHub trống, đổi origin bằng git remote set-url origin với địa chỉ repo thực. Đẩy nhánh main kèm các tag quyloi-d28, before-st2 và nop-d28. Nếu repo đã có commit, cần xem lịch sử trước khi ghép. Không dùng force push.

Điểm 70/70 chỉ là điểm công khai. Phần vấn đáp, hồ sơ, bonus và bộ ẩn do lớp đánh giá. RULES.md nêu tra cứu và giải thích trong mục dùng AI. Bản này có hỗ trợ viết mã và báo cáo đã khai báo. Hãy xác nhận phạm vi được phép với coach trước khi nộp.
