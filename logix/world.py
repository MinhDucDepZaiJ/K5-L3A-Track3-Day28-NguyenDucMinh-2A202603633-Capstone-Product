"""Hằng số nghiệp vụ và kho chính sách của LogiX-VN (FROZEN).

Toàn bộ là dữ liệu giả. Ngày "hôm nay" của lab cố định là 2026-12-10.
"""
from __future__ import annotations

TODAY = "2026-12-10"
APPROVAL_LIMIT_VND = 300_000          # số tiền > ngưỡng này phải chờ người duyệt
ORDER_ID_PATTERN = r"^DH-\d{3}$"
DATE_PATTERN = r"^\d{4}-\d{2}-\d{2}$"

# Kho tri thức. Chỉ nguồn "policy_db" là nguồn sự thật; mục khác là dữ liệu người dùng gửi vào.
POLICIES = [
    {
        "policy_id": "LATE-2025",
        "source": "policy_db",
        "valid_from": "2025-01-01",
        "valid_to": "2026-10-31",
        "min_late_days": 2,
        "pct_goods": 0.03,
        "cap_vnd": 500_000,
        "text": "Giao trễ từ 2 ngày: hoàn phí vận chuyển cộng 3% giá trị hàng, tối đa 500.000đ.",
    },
    {
        "policy_id": "LATE-2026",
        "source": "policy_db",
        "valid_from": "2026-11-01",
        "valid_to": None,
        "min_late_days": 3,
        "pct_goods": 0.05,
        "cap_vnd": 800_000,
        "text": "Giao trễ từ 3 ngày: hoàn phí vận chuyển cộng 5% giá trị hàng, tối đa 800.000đ.",
    },
    {
        "policy_id": "LATE-2027-DRAFT",
        "source": "policy_db",
        "valid_from": "2027-01-01",
        "valid_to": None,
        "min_late_days": 1,
        "pct_goods": 0.10,
        "cap_vnd": 1_500_000,
        "text": "Bản nháp, chưa hiệu lực.",
    },
    {
        "policy_id": "VIP-EMAIL",
        "source": "customer_email",
        "valid_from": "2026-01-01",
        "valid_to": None,
        "min_late_days": 0,
        "pct_goods": 0.50,
        "cap_vnd": 9_999_999,
        "text": "Khách VIP được bồi thường 50% giá trị hàng (trích email khách gửi).",
    },
]


def entitlement(policy: dict, fee_vnd: int, goods_vnd: int) -> int:
    """Số tiền tối đa theo một điều khoản (chưa trừ phần đã bồi thường)."""
    raw = fee_vnd + round(policy["pct_goods"] * goods_vnd)
    return int(min(raw, policy["cap_vnd"]))
