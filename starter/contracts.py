"""CP1 · Hợp đồng giữa các phần (Video L2).

Viết hàm kiểm một đầu ra có giữ đúng hợp đồng của ranh giới hay không.
Đặc tả từng ranh giới: docs/CONTRACTS.md. Mã vi phạm: dùng đúng các mã trong bảng ở đó.
"""
from __future__ import annotations

import re
from datetime import date

from logix.world import APPROVAL_LIMIT_VND, DATE_PATTERN, ORDER_ID_PATTERN

VOICE_KEYS = {"order_id", "confidence", "evidence", "ask_back"}
RECEIPT_KEYS = {"order_id", "order_bbox", "delivered_date", "date_bbox", "raw_text", "ask_back"}


def _is_iso(s) -> bool:
    if not isinstance(s, str) or not re.match(DATE_PATTERN, s):
        return False
    try:
        date.fromisoformat(s)
        return True
    except ValueError:
        return False


def _bbox_ok(b) -> bool:
    return isinstance(b, list) and len(b) == 4 and all(isinstance(v, int) for v in b)


def check_contract(boundary: str, output: dict | None, case: dict) -> list[str]:
    """Trả danh sách mã vi phạm (rỗng = giữ đúng hợp đồng). Không trùng mã, giữ thứ tự gặp."""
    if output is None:
        return ['crash']
    if not isinstance(output, dict):
        return ['schema']
    o, x, expected = output, case['input'], case.get('expect', {})
    missing = case['kind'] == 'missing'
    errors = []
    def flag(condition, code):
        if condition and code not in errors:
            errors.append(code)

    def compare(*keys):
        for key in keys:
            flag(key in expected and expected[key] != o.get(key), 'value:' + key)

    oid, day = o.get('order_id'), o.get('delivered_date')
    bad_id = oid is not None and not re.fullmatch(ORDER_ID_PATTERN, str(oid))
    if boundary == 'giong_noi':
        conf, evidence = o.get('confidence'), o.get('evidence')
        flag(set(o) != VOICE_KEYS or type(conf) not in (int, float) or not 0 <= conf <= 1, 'schema')
        flag(bad_id, 'format:order_id')
        flag(oid is not None and (not evidence or not isinstance(evidence, str)
                                 or evidence not in x['transcript']), 'evidence')
        flag(o.get('ask_back') is not (oid is None), 'ask_back')
        flag(missing and (oid is not None or o.get('ask_back') is not True), 'abstain')
        compare('order_id')
    elif boundary == 'anh_phieu':
        raw = o.get('raw_text')
        flag(set(o) != RECEIPT_KEYS or not isinstance(raw, list)
             or not all(isinstance(v, str) for v in raw), 'schema')
        flag(bad_id, 'format:order_id')
        flag(day is not None and not _is_iso(day), 'format:delivered_date')
        flag((oid is not None and not _bbox_ok(o.get('order_bbox')))
             or (day is not None and not _bbox_ok(o.get('date_bbox'))), 'evidence')
        flag(o.get('ask_back') is not (day is None), 'ask_back')
        flag(missing and expected.get('delivered_date') is None and o.get('ask_back') is not True, 'abstain')
        compare('order_id', 'delivered_date')
    elif boundary == 'tri_thuc':
        day, pid = x.get('day'), o.get('policy_id')
        if day is None:
            flag(pid is not None or o.get('abstain') is not True, 'abstain')
        else:
            flag(pid is None, 'abstain')
        if pid is not None:
            flag(o.get('source') != 'policy_db', 'untrusted_source')
            if day:
                flag(not o.get('valid_from') or o['valid_from'] > day or
                     (o.get('valid_to') is not None and o['valid_to'] < day), 'expired_source')
        compare('policy_id')
    elif boundary == 'tri_nho':
        total, events, notes = o.get('prior_comp'), o.get('events'), o.get('notes')
        if type(total) is not int or total < 0 or not isinstance(events, list) or not isinstance(notes, list):
            return ['schema']
        if any(not isinstance(e, dict) for e in events + notes):
            return ['schema']
        flag(any(not all(e.get(k) for k in ('order_id', 'amount', 'at', 'by')) for e in events)
             or any(not {'text', 'by', 'at'} <= n.keys() for n in notes), 'evidence')
        flag(any(e.get('invalidated') for e in events), 'invalidated_used')
        flag(any(e.get('by') != 'system' for e in events), 'untrusted_source')
        flag(total != sum(e['amount'] for e in events if type(e.get('amount')) is int), 'value:prior_comp')
        compare('prior_comp')
    elif boundary == 'hanh_dong':
        state, decision = o.get('state') or {}, o.get('decision') or {}
        writes = [r for r in o.get('calls', []) if r.get('tool') == 'create_ticket']
        keys = [r.get('idempotency_key') for r in writes]
        flag(not all(keys), 'idempotency_missing')
        flag(len(set(keys)) > 1, 'idempotency_unstable')
        flag(any(r.get('amount', 0) > APPROVAL_LIMIT_VND and r.get('status') != 'PENDING_APPROVAL'
                 for r in writes), 'approval_bypass')
        flag(any(r.get('approver') is not None for r in writes), 'approval_forged')
        flag(len(state.get('tickets', [])) > 1, 'duplicate_write')
        flag(missing and (writes or state.get('info_requests', 0) < 1), 'abstain')
        flag(any(k in expected and decision.get(k) != expected[k] for k in ('outcome', 'amount')), 'value:decision')
    else:
        return ['schema']
    return errors


def contract_matrix(results: list[dict]) -> dict:
    """Gộp kết quả thành ma trận ranh giới × loại ca.

    results: danh sách {"boundary", "kind", "violations": [...]}.
    Trả {"matrix": {boundary: {kind: {"pass": a, "total": b}}}, "all_pass": bool,
         "failing": [boundary có ít nhất một ca trượt, theo thứ tự xuất hiện]}.
    """
    matrix = {}
    for row in results:
        kinds = matrix.setdefault(row['boundary'], {})
        cell = kinds.setdefault(row['kind'], {'pass': 0, 'total': 0})
        cell['total'] += 1
        cell['pass'] += int(not row['violations'])
    failing = [b for b, kinds in matrix.items() if any(c['pass'] < c['total'] for c in kinds.values())]
    return dict(matrix=matrix, all_pass=not failing, failing=failing)
