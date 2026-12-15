"""Reproduce the ambiguous date failure and verify all adapter contracts."""
import json
from datetime import datetime
from pathlib import Path
from types import SimpleNamespace

from logix.harness import load_parts
from logix.contract_runner import run_all
from logix.world import TODAY
from starter.contracts import check_contract, contract_matrix
from stretch.timeparse import parse_absolute_date
from product.receipt import parse


def chat_default(blocks):
    out = parse(blocks)
    for b in blocks:
        if b["text"].startswith("Ngày giao:"):
            match = parse_absolute_date(b["text"], datetime.fromisoformat(TODAY))
            if match:
                out.update(delivered_date=match[0].isoformat(), date_bbox=b["bbox"], ask_back=False)
    return out


def measure(parts):
    cases = json.loads(Path('stretch/contract_cases.json').read_text(encoding='utf8'))
    rows = run_all(cases, parts)
    for r in rows:
        r['violations'] = check_contract(r['boundary'], r['output'], r['case'])
    return dict(**contract_matrix(rows), rows=rows)


if __name__ == '__main__':
    parts = load_parts('stretch.my_product')
    before = measure(dict(parts, receipt=SimpleNamespace(parse=chat_default)))
    after = measure(parts)
    Path('results').mkdir(exist_ok=True)
    Path('results/stretch_contracts.json').write_text(
        json.dumps(dict(before=before, after=after), ensure_ascii=False, indent=2), encoding='utf8')
    for result in (before, after):
        print(result['failing'], [(r['id'], r['violations']) for r in result['rows'] if r['violations']])
    assert after['all_pass']
