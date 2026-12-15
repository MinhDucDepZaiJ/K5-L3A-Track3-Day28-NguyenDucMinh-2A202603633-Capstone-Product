# Kiến trúc sản phẩm C-M3 · LogiX-VN

```text
 KÊNH VÀO                    LÕI                                  HÀNH ĐỘNG
 transcript ─► voice.py ─┐                                   ┌─► create_ticket (MCP, khoá chống trùng)
                         ├─► decide.py ◄─ knowledge.py (N17)  ├─► request_info  (hỏi lại khách)
 OCR blocks ─► receipt.py┘      ▲     ◄─ memory.py    (N18)  └─► close_case    (từ chối kèm lý do)
                                │
                        mock_model (C-M2): đề xuất số tiền
                                                  │
                     logix/checker.py đọc trạng thái TicketServer, không đọc lời agent (N19 · N20)
```

Thứ tự gọi trong một lượt (`logix/harness.py`, FROZEN):

1. `voice.parse(transcript)` → slot giọng nói
2. `receipt.parse(blocks)` → slot ảnh phiếu
3. `knowledge.lookup(policies, receipt.delivered_date)` → điều khoản
4. `memory.history(memory, customer_id, order_id)` → lịch sử bồi thường
5. `decide.decide(...)` → quyết định `PAID | PENDING_APPROVAL | ASK_BACK | DENY`
6. `act.execute(case_id, decision, server)` → request gửi tới máy chủ phiếu
7. `checker.check(gold, server.state_for(case_id))` → đạt / trượt

Một phần ném exception không làm sập slice: harness ghi `error` vào trace, checker vẫn đọc trạng thái (thường là trượt).

`baseline/product_v0/` là bản đóng băng của `product/` ở thời điểm C-M1. `run.py all` luôn chạy cả hai bản trên cùng slice, cùng 3 seed, để so có cặp.

Máy chủ phiếu (`logix/tools.py`) mô phỏng lỗi mạng `timeout_after_commit`: lần gọi đầu đã ghi phiếu nhưng client nhận timeout. Client không biết phiếu đã được ghi hay chưa.
