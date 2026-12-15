from product.knowledge import lookup as select
from stretch.textmatch import keyword_overlap_score


def lookup(policies: list[dict], day: str | None) -> dict:
    # Rank only trusted documents for the late-delivery intent.
    db = [p for p in policies if p.get("source") == "policy_db"]
    ranked = sorted(db, key=lambda p: keyword_overlap_score("giao trễ", p.get("text", "")), reverse=True)
    return select(ranked, day)
