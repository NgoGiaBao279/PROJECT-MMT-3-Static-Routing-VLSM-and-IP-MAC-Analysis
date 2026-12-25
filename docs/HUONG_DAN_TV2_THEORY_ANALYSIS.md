# 🧠 Hướng Dẫn Chi Tiết & Lưu Ý Cho TV2 — Ngô Gia Bảo (`25127279`)

- **Vai trò**: Design & Theory Lead *(Vai B)* | **Nhánh Git**: `Design-&-Theory-Lead` | **Đóng góp**: `34%`
- **Vùng file được phép sửa**: `docs/notes/part1_vlsm.md`, `docs/notes/cli_commands.md`, `docs/notes/part2_q1_q5.md`, `docs/notes/part3_q1_q7.md`.
- **Ưu điểm**: Bạn có thể hoàn thành **90% công việc ngay từ đầu** mà không cần chờ TV1 làm xong `Lab.pkt`; đến khi TV1 đẩy `raw_tables.md` + ảnh gốc lên `main`, bạn chỉ cần gắn đúng IP DHCP / MAC / TTL thật vào câu trả lời Part 3 cho khớp 100%.

---

## 1. Quy Trình Git Trước Khi Làm & Khi Push

```bash
git checkout Design-&-Theory-Lead
git pull origin main
# ... viết lời giải trong docs/notes/ ...
git add .
git commit -m "[THEORY] Hoan thien Part 1 VLSM va loi giai Part 2 Q1-Q5"
git push origin Design-&-Theory-Lead
# Sau do len GitHub tao Pull Request (PR) merge vao main
```

---

## 2. Hướng Dẫn Làm Từng Bước

### Bước 1: Kiểm Tra & Chốt Phần 1 (`docs/notes/part1_vlsm.md`) + Bộ Lệnh CLI (`docs/notes/cli_commands.md`)
- File `part1_vlsm.md` và `cli_commands.md` đã có bản khung chuẩn cho nhóm `XX = 21` (`192.168.21.0/24`).
- Bạn rà soát lại 1 lượt trước khi TV1 bắt tay cấu hình:
  - Phép tính `XX = 9 + 5 + 7 = 21` đặt ngay đầu bài.
  - Bảng VLSM 7 subnet ghi **đầy đủ 4 octet** (`192.168.21.1 – 192.168.21.126`...), không đưa địa chỉ network/broadcast vào cột `Host range` (tránh bị trừ `-0.25đ`/lần).
  - Kiểm tra bảng `index.html` trong `cli_commands.md` khớp đúng tỷ lệ **`25127279` (34%) – `25127325` (33%) – `25127527` (33%)**.

### Bước 2: Viết Trọn Bộ 5 Câu Hỏi Part 2 (`docs/notes/part2_q1_q5.md`) — *Làm ngay từ đầu*
Mỗi câu chiếm **`0.25đ`** và bắt buộc có **bằng chứng kèm theo**:
1. **Câu 1**:
   - Khẳng định mỗi router (`R1`, `R2`, `R3`) cần **4 static routes** (vì tổng có 7 subnet, mỗi router nối trực tiếp 3 subnet nên còn 4 subnet ở xa).
   - Giải thích vì sao `R1` vẫn cần route tới link `R2–R3` (`192.168.21.252/30`) dù không có PC: khi `PC-S1` ping cổng `R3 Fa0/1` (`192.168.21.254`) hoặc nhận gói ICMP Time Exceeded / lỗi từ giao diện đó, nếu R1 không có route tới `.252/30` thì R1 sẽ drop gói tin ngay tại R1. *(Chú thích chỗ chèn ảnh `p2_q1_ping_fail.png` của TV1.)*
2. **Câu 2**:
   - Nếu thay 2 route Sales (`/25`) và IT (`/27`) trên `R2` bằng 1 route `ip route 192.168.21.0 255.255.255.0 192.168.21.249`, mạng **vẫn hoạt động đúng** cho Sales, IT, Marketing, HR.
   - Giải thích bằng **Longest Prefix Match**: gói đi Marketing (`192.168.21.128/26`) và HR (`192.168.21.224/28`) khớp cả `/24` lẫn `/26` (hoặc `/28`), nhưng router chọn prefix dài hơn (`/26 > /24`, `/28 > /24`) nên vẫn chuyển đúng về phía `R3` (`192.168.21.254`). *(Lưu ý thêm: các IP trong `.0/24` không thuộc subnet nào khác hoặc nếu link R3 đứt có thể bị đẩy nhầm về R1 gây routing loop nhẹ — nêu thêm ý này sẽ rất ghi điểm.)*
3. **Câu 3**:
   - Trích nguyên văn thông báo lỗi từ ảnh `p2_q3_overlap.png` của TV1 (`% 192.168.21.0 overlaps with FastEthernet0/0`).
   - Giải thích: Router làm nhiệm vụ định tuyến giữa các mạng (broadcast domain) khác nhau; nếu 2 cổng cùng 1 subnet thì bảng định tuyến không thể phân biệt phải đẩy gói tin ra cổng nào để tới đích trong subnet đó.
4. **Câu 4**:
   - Lập bảng so sánh gói **DHCP Discover** trước và sau khi đi qua `R1` (dẫn chứng ảnh `p2_q4_discover_before.png` & `p2_q4_discover_after.png`):
     - **Trước R1**: `Source IP = 0.0.0.0`, `Destination IP = 255.255.255.255` (broadcast), `giaddr = 0.0.0.0`.
     - **Sau R1 (nhờ `ip helper-address 192.168.21.242`)**: `Source IP = 192.168.21.1` (IP cổng `R1 Fa0/0`), `Destination IP = 192.168.21.242` (unicast tới DHCP Server), `giaddr = 192.168.21.1`.
   - Giải thích cách server chọn pool: DHCP Server đọc trường **`giaddr`** (`192.168.21.1`), so khớp với dải mạng/Default Gateway của các pool và chọn đúng pool **`Sales`** (`192.168.21.0/25`).
5. **Câu 5**:
   - Liệt kê đúng thứ tự giao thức, tầng (Layer) và cổng (Port) theo **Kurose Ch. 2 & Ch. 3** khi PC mở `http://www.nhom21.lab`:
     1. *(Nếu chưa có MAC Gateway)* **ARP** (Link Layer — L2) hỏi MAC của Default Gateway.
     2. **DNS Query / Response** (Application Layer — L7, chạy trên **UDP port 53** ở Transport Layer — L4) tới `192.168.21.242` để phân giải `www.nhom21.lab` → `192.168.21.243`.
     3. **TCP 3-Way Handshake** (`SYN → SYN-ACK → ACK`, Transport Layer — L4, **TCP port 80** đích, ephemeral port nguồn) tới `192.168.21.243`.
     4. **HTTP Request (`GET /`) & HTTP Response (`200 OK` + HTML)** (Application Layer — L7, qua kết nối TCP port 80).

### Bước 3: Viết Khung & Hoàn Thiện 7 Câu Hỏi Part 3 (`docs/notes/part3_q1_q7.md`)
*(Soạn sẵn phần giải thích lý thuyết ngay từ đầu; sau khi TV1 push `docs/notes/raw_tables.md`, điền đúng số liệu thật IP/MAC/TTL vào các chỗ trống.)*

1. **Câu 1 (0.25đ)**: `PC-S1` gửi ARP cho IP của **Default Gateway (`192.168.21.1`)**, không phải `PC-M1`. Trình bày rõ phép **AND** nhị phân giữa:
   - `IP(PC-S1) AND 255.255.255.128 = 192.168.21.0`
   - `IP(PC-M1) AND 255.255.255.128 = 192.168.21.128`
   - Vì hai địa chỉ mạng khác nhau ⇒ khác subnet ⇒ gửi tới Gateway.
2. **Câu 2 (0.25đ)**: Đếm chính xác số cặp ARP Request/Reply trong lần ping đầu (thường là **4 cặp** trên 4 subnet dọc đường đi: `Sales`, `Link R1–R2`, `Link R2–R3`, `Marketing` — đối chiếu lại đúng số cặp quan sát được trên `Lab.pkt`). Giải thích gói ping đầu hay `Request timed out` vì mất thời gian chờ ARP phân giải MAC qua nhiều chặng vượt quá timeout của gói ICMP đầu tiên; đến gói thứ 2 các bảng ARP đã được cache sẵn nên thành công ngay.
3. **Câu 3 (0.25đ)**: Ghi đúng số `TTL` trong dòng Reply ở Realtime mode (thường PC Packet Tracer khởi tạo `TTL = 128`, đi qua 3 router `R3 → R2 → R1` ở chiều về nên trừ 3 còn **`125`** — kiểm tra khớp ảnh `p3_q3_ping_ttl.png` của TV1!).
4. **Câu 4 (0.25đ)**: Dựa vào ảnh `p3_q4_tracert.png`, giải thích `tracert` gửi chuỗi gói thăm dò với `TTL = 1, 2, 3, 4...`: mỗi router giảm TTL đi 1, khi `TTL = 0` thì hủy gói và trả về **`ICMP Time Exceeded`** chứa IP của chính router đó cho tới khi chạm đích `PC-M1` (Kurose Ch. 5).
5. **Câu 5 (0.25đ)**: Liệt kê đúng các entry từ ảnh `p3_q5_sw1_mac.png` (`SW1`) và `p3_q5_r2_arp.png` (`R2`). Giải thích vì sao bảng ARP của `R2` **không có MAC của `PC-S1`**: ARP hoạt động ở tầng Link Layer trong phạm vi từng broadcast domain (chỉ các thiết bị nối trực tiếp cùng subnet với R2 là `R1 Fa0/1` và `R3 Fa0/1`); `PC-S1` nằm ở subnet `Sales` phía sau `R1` nên R2 chỉ thấy MAC của `R1 Fa0/1`.
6. **Câu 6 (0.25đ)**: So sánh trực tiếp 2 giá trị MAC thật ở bảng 3.3 Scenario B (`Dst MAC` của chặng `PC-S1 → R1 Fa0/0` là MAC của `R1 Fa0/0`; `Src MAC` của chặng `R1 Fa1/0 → PC-IT1` là MAC của `R1 Fa1/0`) → **khác nhau**, chứng tỏ mỗi cổng (interface) của router có một địa chỉ MAC riêng biệt.
7. **Câu 7 — Kết luận (0.5đ — CỰC QUAN TRỌNG)**:
   - Tổng hợp rõ bảng/ý cho **Switch** (không đổi IP, không đổi MAC, không đổi TTL) vs **Router** (giữ nguyên `Source IP` & `Destination IP`; **đổi** `Source MAC` thành MAC cổng ra & `Destination MAC` thành MAC hop kế tiếp; **giảm `TTL` đi 1**).
   - **BẮT BUỘC**: Với mỗi nhận định, **trích dẫn đúng tên hàng & cột cụ thể trong bảng 3.3 và bảng 3.4** làm bằng chứng (vd: *"Tại bảng 3.4, từ Hop 1 sang Hop 2, Source IP giữ nguyên `...` và Destination IP giữ nguyên `...`, trong khi Source MAC đổi từ `...` sang `...` và TTL giảm từ `128` xuống `127`."*).

---

## 3. Lưu Ý Chống Mất Điểm Cho TV2

- **Không bịa số liệu trước**: Mọi chỗ cần IP DHCP, MAC thật, TTL thật ở Part 3 hãy đánh dấu `[ĐIỀN TỪ raw_tables.md]` khi viết nháp, sau đó đối chiếu từng ký tự với file của TV1 để **tránh tuyệt đối lỗi mâu thuẫn dữ liệu (0 điểm Q7 / 0 điểm mục lệch)**.
- **Luôn kèm nhãn ảnh dẫn chứng**: Cuối mỗi câu trả lời, ghi rõ `(Xem Hình: p2_q4_discover_before.png, p2_q4_discover_after.png)` để TV3 biết chính xác ảnh nào gắn vào câu nào khi ráp `Report.pdf`.
