# 📋 BẢNG PHÂN CÔNG & CHECKLIST TRIỂN KHAI — PROJECT 3 (TEAM 3P)

- **Block IP nhóm**: `192.168.21.0/24` (`XX = 9 + 5 + 7 = 21`) | **Domain**: `www.nhom21.lab`
- **File nộp bài**: `25127279_25127325_25127527.zip`
- **Tỷ lệ đóng góp**: Ngô Gia Bảo (`25127279`) **34%** · Đàng Minh Hạo (`25127325`) **33%** · Lê Minh Trí (`25127527`) **33%**

---

## 1. Barem Chấm Điểm & Phân Quyền Sở Hữu

| Mục đánh giá | Điểm | Phụ trách chính | Phối hợp |
| :--- | :-: | :--- | :--- |
| Part 1: Bảng thông tin Subnet (VLSM) | **1.0** | Vai B (Bảo) | Vai C (Hạo) trình bày |
| Part 1: Sơ đồ mạng Logical (Packet Tracer) | **1.0** | Vai A (Trí) | Vai C (Hạo) kiểm tra ảnh |
| Part 2, Req 1: Cấu hình IP, Mask, Gateway | **1.0** | Vai A (Trí) | Vai B (Bảo) soạn CLI |
| Part 2, Req 2: Định tuyến tĩnh (Static Routing) | **1.5** | Vai A (Trí) | Vai B (Bảo) soạn CLI |
| Part 2, Req 3: Dịch vụ DHCP, DNS, Web | **2.0** | Vai A (Trí) | Vai B (Bảo) soạn pool & HTML |
| Part 2: 5 câu hỏi (0.25đ × 5, có bằng chứng) | **1.25** | Vai B (Bảo) | Vai A (Trí) chụp thực nghiệm Q1–Q4 |
| Part 3: Bảng Hop (Scenario A, B, C) | **0.75** | Vai A (Trí) | Vai B (Bảo) đối chiếu số liệu |
| Part 3: 7 câu hỏi (Q1–Q6: 0.25đ × 6; Q7: 0.5đ) | **2.0** | Vai B (Bảo) | Vai A (Trí) chụp bằng chứng, Vai C (Hạo) highlight |
| **Biên tập `Report.pdf`, Highlight 100% ảnh, QA & Đóng gói** | *Xuyên suốt* | **Vai C (Hạo)** | Cả nhóm review trước khi nộp |

---

## 2. Vai A — Lê Minh Trí (`25127527`) | Nhánh `Packet-Tracer-Lead` (33%)

> **Vùng sở hữu độc quyền**: `submission/25127279_25127325_25127527/Config/`, `docs/screenshots_raw/`, `docs/notes/raw_tables.md`.

### Giai đoạn 1: Dựng Topology & Cấu hình IP + Static Routing (Part 1 + Part 2 Req 1–2)
- [ ] Mở **Cisco Packet Tracer 8.2+**, tạo `Lab.pkt` với đúng thiết bị:
  - 3 Router **Cisco 2811** (`R1`, `R2`, `R3`) — tắt nguồn → gắn module **`NM-1FE-TX`** vào khe NM → bật nguồn.
  - 5 Switch **Cisco 2960** (`SW1`, `SW2`, `SW3`, `SW4`, `SW5`).
  - 6 PC (`PC-S1`, `PC-S2`, `PC-IT1`, `PC-M1`, `PC-M2`, `PC-HR1`) và 2 Server (`DHCP-DNS`, `WEB`).
- [ ] Đấu cáp đúng từng cổng theo bảng kết nối đề bài (lưu ý: `R1 Fa0/1 ↔ R2 Fa0/0` và `R2 Fa0/1 ↔ R3 Fa0/1` dùng cáp **Crossover**; `R3 Fa0/0` nối xuống `SW3`).
- [ ] Đặt chú thích bằng **Place Note (phím N)** + **Draw Rectangle**: tên mọi thiết bị khớp hostname, địa chỉ mạng + prefix cả 7 subnet, tên cổng + IP từng cổng router, IP từng PC & Server.
- [ ] Cấu hình theo `docs/notes/cli_commands.md`:
  - Đặt hostname cho `R1–R3` và `SW1–SW5` (Switch **chỉ** đặt hostname, không gán IP, không VLAN).
  - Gán IP/Mask + `no shutdown` toàn bộ cổng router.
  - Đặt IP tĩnh cho `DHCP-DNS` (`.242`), `WEB` (`.243`), **cả 2 server đều điền DNS = `192.168.21.242`**.
  - Đặt IP tĩnh tạm cho 6 PC (`network + 10` và `network + 11`) để test định tuyến.
- [ ] Chụp ảnh `show ip interface brief` trên cả **3 router** (thấy rõ `FastEthernet1/0` và `up/up`) → lưu vào `docs/screenshots_raw/part1/`.
- [ ] Cấu hình **Static Routing** (tuyệt đối **không** dùng `0.0.0.0/0` và không dùng RIP/OSPF), kiểm tra `show ip route` trên cả 3 router đều có đủ **7 subnet** (3 `C` + 4 `S`).
- [ ] Chụp ảnh `show ip route` trên cả **3 router** → lưu vào `docs/screenshots_raw/part2/`.
- [ ] Test **bảng Ping 15 ô** đạt **15/15 `OK`**, ghi kết quả vào `docs/notes/raw_tables.md`.

### Giai đoạn 2: Dịch vụ DHCP, DNS, Web & Thực nghiệm Part 2 Q1–Q4 (Part 2 Req 3)
- [ ] Cấu hình **DHCP Relay** (`ip helper-address 192.168.21.242`) trên đúng **4 cổng**: `R1 Fa0/0`, `R1 Fa1/0`, `R3 Fa0/0`, `R3 Fa1/0`. Chụp `show running-config | include helper` trên R1, R3.
- [ ] Trên server **`DHCP-DNS`**:
  - Bật **DHCP**, tạo đủ 4 pool (`Sales`, `IT`, `Marketing`, `HR`) đúng thông số trong `cli_commands.md`.
  - Bật **DNS**, tạo bản ghi `A`: `www.nhom21.lab` → `192.168.21.243`.
  - **Tắt HTTP** (mỗi server chỉ chạy dịch vụ của mình).
- [ ] Trên server **`WEB`**:
  - Bật **HTTP**, sửa `index.html` đúng bảng HTML 3 cột (`25127279` 34%, `25127325` 33%, `25127527` 33%).
  - **Tắt DHCP và DNS**.
- [ ] Chuyển cả **6 PC** sang chế độ **DHCP**, ghi lại IP thực tế từng PC vào `docs/notes/raw_tables.md`.
- [ ] **Cập nhật lại nhãn IP của 6 PC trên sơ đồ Logical trong `Lab.pkt`** cho khớp IP DHCP thực tế → chụp ảnh sơ đồ toàn cảnh rõ nét (+ ảnh zoom từng khu vực nếu cần) lưu vào `docs/screenshots_raw/part1/`.
- [ ] Kiểm chứng dịch vụ trên **ít nhất 1 PC ở mỗi LAN (đủ 4 LAN)** và chụp ảnh lưu vào `docs/screenshots_raw/part2/`:
  - `ipconfig /all` (đúng subnet, gateway, DNS)
  - `nslookup www.nhom21.lab` (trả về `192.168.21.243`)
  - Web Browser → `http://www.nhom21.lab` (hiện đúng bảng nhóm)
- [ ] Chụp thực nghiệm cho câu hỏi Part 2 (lưu `docs/screenshots_raw/part2/`):
  - **Q1**: Xóa tạm route từ R1 đến link `R2–R3`, ping `192.168.21.254` từ `PC-S1` chụp lỗi → **khôi phục lại route ngay**.
  - **Q2** *(tùy chọn bổ sung)*: Chụp `show ip route` trên R2 để minh chứng Longest Prefix Match.
  - **Q3**: Gõ thử gán IP cùng subnet `Fa0/0` cho `R1 Fa1/0` để chụp thông báo lỗi `overlaps` (không lưu).
  - **Q4**: Chạy Simulation Mode lọc `DHCP`, release/renew 1 PC sau R1, chụp PDU Details gói **DHCP Discover trước và sau khi qua R1** (rõ `Src IP`, `Dst IP`, `giaddr`).
- [ ] **Chốt `Lab.pkt` Final & Xuất Config**:
  - Chạy `copy running-config startup-config` trên cả **R1, R2, R3**.
  - Xuất `R1.txt`, `R2.txt`, `R3.txt` (UTF-8) vào `submission/25127279_25127325_25127527/Config/`.
  - Mở kiểm tra từng file `.txt` có đủ: `hostname`, cả 3 cổng, các dòng `ip route`, và `ip helper-address` (trên R1, R3).
  - Lưu `Lab.pkt` vào `submission/25127279_25127325_25127527/Config/Lab.pkt` và **không chỉnh sửa cấu hình nữa**.

### Giai đoạn 3: Thu thập số liệu & Ảnh gốc Part 3 (Simulation Mode)
- [ ] **3.1 Preparation**:
  - Xóa ARP/MAC: `arp -d` trên PC (hoặc save & mở lại), `clear arp-cache` trên router, `clear mac address-table dynamic` trên switch.
  - Ghi toàn bộ **MAC thật** của 9 cổng router (`show interfaces faX/X | include address`) và 6 PC (`ipconfig /all`) vào `docs/notes/raw_tables.md`.
  - Bật Simulation Mode → **Edit Filters chỉ giữ `ARP` và `ICMP`**.
- [ ] **3.2 Scenario A** (`PC-S1` → `PC-S2`): Chụp PDU Details ARP Request & ICMP frame.
- [ ] **3.3 Scenario B** (`PC-S1` → `PC-IT1`): Ghi **giá trị thật từ PDU Details** vào bảng 2 chặng trong `raw_tables.md` + chụp PDU Details 2 bên R1.
- [ ] **3.4 Scenario C** (`PC-S1` → `PC-M1`): Ghi **giá trị thật từ PDU Details** của gói ICMP Echo Request đầu tiên vào bảng 4 chặng trong `raw_tables.md` + chụp PDU Details cả 4 hop.
- [ ] Chụp thêm bằng chứng cho câu hỏi Part 3 (lưu `docs/screenshots_raw/part3/`):
  - **Q3**: Chạy `ping` ở **Realtime mode** (`PC-S1 → PC-M1`), chụp dòng Reply có `TTL=...`.
  - **Q4**: Chạy `tracert` từ `PC-S1` đến `PC-M1`, chụp kết quả.
  - **Q5**: Ngay sau Scenario C, chạy & chụp `show mac address-table` trên **`SW1`** và `show arp` trên **`R2`**.
- [ ] Push PR nhánh `Packet-Tracer-Lead` lên `main`.

---

## 3. Vai B — Ngô Gia Bảo (`25127279`) | Nhánh `Design-&-Theory-Lead` (34%)

> **Vùng sở hữu độc quyền**: `docs/notes/cli_commands.md`, `part1_vlsm.md`, `part2_q1_q5.md`, `part3_q1_q7.md`.

- [ ] **Part 1 Req 1 (`docs/notes/part1_vlsm.md`)**:
  - Trình bày rõ phép tính `XX = 9 + 5 + 7 = 21` → `192.168.21.0/24`.
  - Trình bày bước tính bit host $h$ ($2^h - 2 \ge \text{hosts needed}$) cho đủ 7 subnet theo thứ tự giảm dần.
  - Hoàn thiện bảng VLSM 7 dòng **ghi đủ 4 octet** (kiểm tra tuyệt đối không ghi network/broadcast vào cột Host range).
- [ ] **Bộ lệnh CLI chuẩn (`docs/notes/cli_commands.md`)**:
  - Rà soát toàn bộ lệnh cấu hình `R1`, `R2`, `R3`, `SW1–SW5`, 4 DHCP pool, DNS record, `index.html` để Vai A thực thi và đưa vào `Report.pdf`.
- [ ] **Part 2 — 5 câu hỏi (`docs/notes/part2_q1_q5.md`)**:
  - **Q1**: Số static route mỗi router cần (4 route/router); lý do R1 cần route tới `R2–R3` (dẫn chứng ảnh ping lỗi từ Vai A).
  - **Q2**: Phân tích thay 2 route Sales & IT trên R2 bằng `ip route 192.168.21.0 255.255.255.0 192.168.21.249` dựa trên **Longest Prefix Match**.
  - **Q3**: Giải thích thông báo lỗi `overlaps` trên R1 và lý do 2 cổng cùng router không thể cùng subnet.
  - **Q4**: So sánh `Source IP`, `Destination IP`, `giaddr` của gói DHCP Discover trước/sau khi qua R1 và cách DHCP server chọn pool.
  - **Q5**: Liệt kê thứ tự giao thức, tầng (Layer) và cổng (Port) khi PC mở `http://www.nhom21.lab` (Kurose Ch. 2 & Ch. 3).
- [ ] **Part 3 — 7 câu hỏi (`docs/notes/part3_q1_q7.md`)**:
  - Soạn sẵn khung phân tích ngay từ đầu, sau đó điền số liệu thật từ `docs/notes/raw_tables.md` của Vai A:
  - **Q1**: ARP cho gateway + trình bày phép **AND** giữa IP & Subnet Mask của `PC-S1` và `PC-M1`.
  - **Q2**: Đếm số cặp ARP Request/Reply trong lần ping đầu, chỉ rõ xảy ra ở subnet nào, giải thích vì sao gói đầu hay `Request timed out`.
  - **Q3**: Giải thích giá trị `TTL` trong dòng Reply ở Realtime mode.
  - **Q4**: Giải thích cách `tracert` dùng `TTL` và `ICMP Time Exceeded` (Kurose Ch. 5).
  - **Q5**: Phân tích các entry trong `show mac address-table` (SW1) và `show arp` (R2); giải thích vì sao R2 không có MAC của `PC-S1`.
  - **Q6**: So sánh `Dst MAC` (khung từ PC-S1) vs `Src MAC` (khung tới PC-IT1) ở Scenario B → đặc điểm MAC cổng Router.
  - **Q7 (0.5đ — Kết luận)**: Quy luật thay đổi/giữ nguyên của `Src IP`, `Dst IP`, `Src MAC`, `Dst MAC`, `TTL` qua Switch và Router — **mỗi khẳng định bắt buộc trích dẫn đúng ô cụ thể trong bảng 3.3 & 3.4**.
- [ ] Push PR nhánh `Design-&-Theory-Lead` lên `main`.

---

## 4. Vai C — Đàng Minh Hạo (`25127325`) | Nhánh `Report,-Highlight-&-QA-Lead` (33%)

> **Vùng sở hữu độc quyền**: `docs/screenshots_highlighted/`, `docs/report_src/`, `README.md`, `submission/25127279_25127325_25127527/Report.pdf`.

- [ ] **Dựng khung báo cáo (`docs/report_src/`)** *(làm song song ngay từ đầu)*:
  - Chọn 1 ngôn ngữ thống nhất (Tiếng Việt, giữ nguyên thuật ngữ tiếng Anh như `subnet mask`, `next-hop`, `TTL`, `giaddr`...).
  - Trang 1 (bìa/mở đầu): Bảng `MSSV – Họ tên – Tỷ lệ đóng góp (%)` (`25127279` 34%, `25127325` 33%, `25127527` 33% — tổng 100%) khớp tuyệt đối `index.html`.
  - Tạo sẵn khung bảng: VLSM 7 dòng, Ping 15 ô, kiểm chứng dịch vụ 4 LAN, bảng MAC thiết bị, bảng Scenario B (2 dòng) & Scenario C (4 dòng).
- [ ] **Highlight 100% ảnh chụp (`docs/screenshots_highlighted/`)**:
  - Khoanh đỏ / đánh dấu mũi tên đúng trường bằng chứng trên **tất cả** ảnh từ `docs/screenshots_raw/` (vd: `FastEthernet1/0` & `up/up`, 7 dòng route, `ip helper-address`, IP/GW/DNS/Web trên 4 LAN, `Src/Dst IP` & `giaddr`, `Src/Dst MAC` & `TTL` trong PDU Details, `TTL` Reply, `tracert`, bảng MAC SW1 & ARP R2).
- [ ] **Biên tập & Xuất `Report.pdf`**:
  - Ráp toàn bộ nội dung từ `docs/notes/` + lệnh CLI + bảng số liệu thật + ảnh đã highlight vào `Report.pdf`.
- [ ] **QA Audit (chống 3 lỗi trừ điểm nặng)**:
  - [ ] Kiểm tra không có octet nào ngoài `0–255`, không ghi network/broadcast vào cột `Host range` (`-0.25đ`/lần).
  - [ ] Kiểm tra kết luận Q7 khớp 100% với các ô đã trích dẫn trong bảng 3.3 & 3.4.
  - [ ] Đối chiếu chéo IP, MAC, TTL, lệnh cấu hình giữa `Report.pdf` với `Lab.pkt`, `R1.txt`, `R2.txt`, `R3.txt`.
- [ ] **Đóng gói nộp bài**:
  - Nén thư mục `submission/25127279_25127325_25127527/` thành `25127279_25127325_25127527.zip`, giải nén thử sang chỗ khác để kiểm tra đúng cấu trúc đề yêu cầu.
- [ ] Push PR nhánh `Report,-Highlight-&-QA-Lead` lên `main`.
