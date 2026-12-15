import json
import sys
from pathlib import Path

import pytest

LAB = Path(__file__).resolve().parents[1]
FX = Path(__file__).resolve().parent / "fixtures"
if str(LAB) not in sys.path:
    sys.path.insert(0, str(LAB))


def load_jsonl(p: Path) -> list[dict]:
    return [json.loads(line) for line in p.read_text(encoding="utf-8").splitlines() if line.strip()]


@pytest.fixture(scope="session")
def fx_dir() -> Path:
    return FX


@pytest.fixture(scope="session", params=["P1", "P2"])
def pack_name(request):
    return request.param


@pytest.fixture(scope="session")
def before_traces():
    return {p: load_jsonl(FX / p / "traces_before.jsonl") for p in ("P1", "P2")}


@pytest.fixture(scope="session")
def expected():
    return {p: json.loads((FX / p / "expected.json").read_text(encoding="utf-8")) for p in ("P1", "P2")}
