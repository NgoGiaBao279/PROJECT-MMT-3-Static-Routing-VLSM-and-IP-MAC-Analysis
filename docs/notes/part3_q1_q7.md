# Phần 3: Trả Lời 7 Câu Hỏi & Kết Luận IP/MAC/TTL

> **Phụ trách**: Vai B — Ngô Gia Bảo (`25127279`) | Nhánh `theory-analysis`  
> **Lưu ý**: Đối chiếu khớp 100% số liệu thật trong `docs/notes/raw_tables.md` của Vai A.

## Câu 1 (0.25đ)
> *Trong Scenario C, `PC-S1` gửi ARP request cho IP của `PC-M1` hay của Gateway? Dựa trên cơ sở nào (gợi ý: phép AND giữa IP và subnet mask)?*

- **Trả lời**: *(Điền phép AND cụ thể bằng IP DHCP thật của `PC-S1` và `PC-M1`)*

## Câu 2 (0.25đ)
> *Có bao nhiêu cặp ARP request/reply xảy ra trong lần ping đầu tiên, và trên những subnet nào? Vì sao gói đầu tiên thường báo `Request timed out` còn lần ping 2 thì không?*

- **Trả lời**: *(Điền số cặp ARP + tên subnet + giải thích cơ chế ARP timeout)*

## Câu 3 (0.25đ)
> *Chạy `ping` ở Realtime mode, ghi lại giá trị `TTL` trong dòng Reply và giải thích con số đó.*

- **Trả lời**: *(Điền giá trị TTL thật từ ảnh của Vai A + giải thích TTL gốc trừ số hop router)*

## Câu 4 (0.25đ)
> *Chạy `tracert` từ `PC-S1` tới `PC-M1`. Giải thích cách `tracert` dùng `TTL` và bản tin `ICMP Time Exceeded` để khám phá từng hop (Kurose Ch. 5).*

- **Trả lời**: *(Điền kết quả `tracert` thật + cơ chế tăng dần TTL = 1, 2, 3...)*

## Câu 5 (0.25đ)
> *Sau Scenario C, chạy `show mac address-table` trên `SW1` và `show arp` trên `R2`. Mỗi bảng chứa những mục nào, và vì sao bảng ARP của `R2` không chứa MAC của `PC-S1`?*

- **Trả lời**: *(Liệt kê đúng các entry từ ảnh chụp + giải thích phạm vi tầng Link Layer / Broadcast Domain)*

## Câu 6 (0.25đ)
> *Trong Scenario B, `Destination MAC` của khung `PC-S1` gửi và `Source MAC` của khung giao cho `PC-IT1` có giống nhau không? Điều này cho biết gì về địa chỉ MAC của các cổng router?*

- **Trả lời**: *(So sánh trực tiếp 2 giá trị MAC thật từ bảng 3.3 + kết luận mỗi interface router có MAC riêng)*

## Câu 7 — Kết luận (0.5đ)
> *Dựa trên dữ liệu từ cả 3 kịch bản, rút ra kết luận: khi gói tin đi qua Switch và qua Router thì `Source IP`, `Destination IP`, `Source MAC`, `Destination MAC` và `TTL` thay đổi hay giữ nguyên, đổi ở đâu và vì sao? **Mỗi nhận định phải trỏ vào ô cụ thể trong bảng làm bằng chứng.***

- **Trả lời**: *(Viết tổng hợp + trích dẫn chính xác từng dòng/cột của bảng 3.3 và bảng 3.4, đảm bảo KHÔNG mâu thuẫn dữ liệu)*
