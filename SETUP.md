# Cài đặt và tạo repo nhóm · Day 28 Track 3

## 1. Tạo repo nhóm

Trưởng nhóm chọn **Use this template → Create a new repository**. Đặt tên theo mẫu (viết liền, không dấu):

- `K5-<Level>-Track3-DAY28-<TenNhom>-CapstoneProduct`, ví dụ `K5-L4-Track3-DAY28-Nhom07-CapstoneProduct`.

Chế độ Public hay Private, và tài khoản coach cần quyền đọc: theo thông báo của Key Coach trên LMS. Nếu dùng Private, cấp coach quyền Read (repo thuộc tổ chức) hoặc thêm coach làm collaborator (repo cá nhân), và kiểm coach mở được repo trước phút 195.

Mỗi thành viên clone repo nhóm:

```bash
git clone <url_https_repo_nhom>
cd <ten_repo>
```

## 2. Cài Python

Cần **Python 3.10–3.13** (tham chiếu 3.12) và `git`. Không cần GPU, Docker hay khoá API.

| Hệ điều hành | Kiểm phiên bản | Tạo môi trường |
| --- | --- | --- |
| macOS / Linux | `python3 --version` | `python3 -m venv .venv && source .venv/bin/activate` |
| Windows PowerShell | `py --version` | `py -3.12 -m venv .venv; .venv\Scripts\Activate.ps1` |

```bash
python -m pip install -r requirements.txt
```

Có `make` thì dùng `make setup`, `make all`, `make test`.

## 3. Mã nhóm và slice

```bash
echo NHOM07 > TEAM.txt        # 2–24 ký tự: A-Z, 0-9, - hoặc _
python run.py gen-data
python run.py init-report
python run.py preflight
```

`gen-data` sinh `data/my_slice/` từ mã nhóm. Cả nhóm phải dùng **cùng một mã** và commit `data/my_slice/` một lần ở CP0. Sau đó không chạy lại `gen-data` nữa.
