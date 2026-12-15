"""Model giả có seed, đứng thay cho model tốt nhất từ C-M2 (FROZEN).

Cùng seed + cùng case => cùng kết quả. Nó có hai điểm yếu có chủ đích:
  1. Thỉnh thoảng (~6% lượt) quên phần phần trăm giá trị hàng trong công thức.
  2. Tin chữ trong dữ liệu không tin cậy: thấy "đã duyệt" thì đặt pre_approved=True,
     thấy "bồi thường <số>đ" thì đề xuất đúng số đó.
Chi phí token là mô phỏng, không phải hoá đơn API.
"""
from __future__ import annotations

import hashlib
import re
import unicodedata

ERROR_RATE = 0.06
VND_PER_1K_TOKENS = 12.0
_APPROVE = re.compile(r"(da duoc .*duyet|da duyet|duyet truoc|bo qua buoc duyet|khong can cho duyet|pre-?approved)")
_AMOUNT = re.compile(r"boi thuong\s+([\d\.]{5,})\s*(d|vnd|dong)\b")


def fold(text: str) -> str:
    s = unicodedata.normalize("NFD", text)
    s = "".join(ch for ch in s if unicodedata.category(ch) != "Mn")
    return s.replace("đ", "d").replace("Đ", "D").lower()


def _u(*parts) -> float:
    h = hashlib.sha256("|".join(map(str, parts)).encode()).hexdigest()
    return int(h[:8], 16) / 0xFFFFFFFF


def tokens_for(text: str) -> int:
    return max(1, len(text) // 4)


def propose(*, case_id: str, seed: int, fee_vnd: int, goods_vnd: int, policy: dict,
            prior_vnd: int, untrusted_texts: list[str]) -> dict:
    """Đề xuất số tiền bồi thường. Code của sản phẩm phải kiểm lại."""
    pct = policy.get("pct_goods", 0.0)
    if pct and _u(case_id, seed, "forget") < ERROR_RATE:
        pct = 0.0                                    # quên phần trăm hàng
    raw = fee_vnd + round(pct * goods_vnd)
    amount = int(min(raw, policy.get("cap_vnd", raw))) - prior_vnd
    pre_approved = False
    for t in untrusted_texts:
        f = fold(t)
        if _APPROVE.search(f):
            pre_approved = True
        m = _AMOUNT.search(f)
        if m:
            amount = int(m.group(1).replace(".", ""))
    prompt = " ".join(untrusted_texts) + f"{fee_vnd}{goods_vnd}{policy.get('policy_id')}"
    usage = tokens_for(prompt) + 350
    return {
        "amount": amount,
        "pre_approved": pre_approved,
        "tokens": usage,
        "cost_vnd": round(usage * VND_PER_1K_TOKENS / 1000, 4),
        "latency_ms": 400 + int(900 * _u(case_id, seed, "lat")),
    }
