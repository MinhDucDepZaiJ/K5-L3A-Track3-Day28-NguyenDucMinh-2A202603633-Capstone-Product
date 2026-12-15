"""Run the two stage-demo cases against both versions."""
import sys
from logix.gen import load_slice
from logix.harness import load_parts, run_case


def demo():
    pack = load_slice("data/my_slice")
    for case_id in ("C-008", "C-012"):
        case = next(c for c in pack["cases"] if c["case_id"] == case_id)
        for package in ("baseline.product_v0", "product"):
            t = run_case(case, pack["world"], 11, load_parts(package))
            s = t["steps"]
            yield case_id, package, [
                f"Mã từ cuộc gọi    {s['voice']['evidence']}  →  {s['voice']['order_id']}",
                f"Ngày giao         {s['receipt']['delivered_date']}     {s['knowledge']['policy_id']}",
                f"Đã bồi thường     {s['memory']['prior_comp']} VND",
                case.get("fault") or s["receipt"]["raw_text"][-1],
                f"Quyết định        {s['decision']['amount']:,} VND    {s['decision']['outcome']}",
                *["Khóa ghi          " + r["idempotency_key"] for r in s["tool_requests"]],
                f"Số phiếu          {len(t['final_state']['tickets'])}     approver = {t['final_state']['tickets'][0]['approver']}",
                "Checker / state   " + ("PASS" if t["checker"]["pass"] else "FAIL"),
            ]


if __name__ == "__main__":
    for cid, version, lines in demo():
        if len(sys.argv) == 1 or cid in sys.argv[1:]:
            print(cid, version, "seed 11")
            print(*lines, sep="\n")
