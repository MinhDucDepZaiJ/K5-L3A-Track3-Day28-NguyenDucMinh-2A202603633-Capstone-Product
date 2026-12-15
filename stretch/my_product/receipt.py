import re
from datetime import datetime
from product.receipt import parse as extract
from stretch.timeparse import parse_absolute_date
from stretch.text import clean_text
from logix.world import TODAY


def parse(blocks: list[dict]) -> dict:
    result = extract(blocks)
    for block in blocks:
        field = clean_text(block["text"])
        if not field.startswith("Ngày giao:"):
            continue
        value = field.partition(":")[2].strip()
        parsed = parse_absolute_date(value, datetime.fromisoformat(TODAY))
        # Chat deadlines can infer a year. A delivery receipt must prove it.
        if parsed and re.fullmatch(r"\d{1,2}[/-]\d{1,2}[/-]\d{4}", value):
            result.update(delivered_date=parsed[0].isoformat(), date_bbox=list(block["bbox"]), ask_back=False)
            break
    return result
