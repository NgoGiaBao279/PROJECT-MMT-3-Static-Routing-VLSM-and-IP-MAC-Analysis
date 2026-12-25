# 🛠️ Hướng Dẫn Chi Tiết & Lưu Ý Cho TV1 — Lê Minh Trí (`25127527`)

- **Vai trò**: Packet Tracer Lead *(Vai A)* | **Nhánh Git**: `Packet-Tracer-Lead` | **Đóng góp**: `33%`
- **Vùng file được phép sửa**: `submission/25127279_25127325_25127527/Config/`, `docs/screenshots_raw/`, `docs/notes/raw_tables.md`.
- **Nguyên tắc vàng**: Bạn là **người duy nhất** chỉnh sửa `Lab.pkt` từ đầu đến cuối để tránh xung đột binary trên GitHub và đảm bảo 100% IP/MAC/TTL trong báo cáo khớp `Lab.pkt`.

---

## 1. Quy Trình Git Trước Khi Làm & Khi Push

```bash
git checkout Packet-Tracer-Lead
git pull origin main
# ... làm bài, lưu Lab.pkt, R1-R3.txt, ảnh vào docs/screenshots_raw/ và raw_tables.md ...
git add .
git commit -m "[PT] Mo ta ngan gon viec vua hoan thanh"
git push origin Packet-Tracer-Lead
# Sau do len GitHub tao Pull Request (PR) merge vao main
```

---

## 2. Hướng Dẫn Làm Từng Bước Trên Cisco Packet Tracer 8.2+

### Bước 1: Dựng Topology & Gắn Module Router (Part 1 Req 2)
1. Kéo ra đúng thiết bị:
   - **3 Router `2811`**: `R1`, `R2`, `R3`
   - **5 Switch `2960`**: `SW1`, `SW2`, `SW3`, `SW4`, `SW5`
   - **6 PC**: `PC-S1`, `PC-S2`, `PC-IT1`, `PC-M1`, `PC-M2`, `PC-HR1`
   - **2 Server**: `DHCP-DNS`, `WEB`
2. **Gắn module `NM-1FE-TX` cho cả 3 router** *(tạo thêm cổng `FastEthernet1/0`)*:
   - Click Router → tab **Physical** → **tắt công tắc nguồn** (đèn xanh tắt).
   - Kéo **`NM-1FE-TX`** thả vào khe NM trống → **bật lại nguồn** và đợi router boot xong.
   - *(Cấm dùng `GigabitEthernet` hoặc `Serial`.)*
3. **Đấu cáp đúng từng cổng** *(rất dễ nhầm cổng `R3`!)*:
   - `R1 Fa0/0` ↔ `SW1 Fa0/24` *(Straight-through — Sales)*
   - `R1 Fa1/0` ↔ `SW2 Fa0/24` *(Straight-through — IT)*
   - `R1 Fa0/1` ↔ `R2 Fa0/0` (**Crossover** — Link R1–R2 `/30`)
   - `R2 Fa0/1` ↔ **`R3 Fa0/1`** (**Crossover** — Link R2–R3 `/30` — *lưu ý R3 dùng `Fa0/1`, KHÔNG phải `Fa0/0`*)
   - `R2 Fa1/0` ↔ `SW5 Fa0/24` *(Straight-through — Server)*
   - `R3 Fa0/0` ↔ `SW3 Fa0/24` *(Straight-through — Marketing)*
   - `R3 Fa1/0` ↔ `SW4 Fa0/24` *(Straight-through — HR)*
   - `SW1 Fa0/1, Fa0/2` ↔ `PC-S1, PC-S2` *(Straight-through)*
   - `SW2 Fa0/1` ↔ `PC-IT1` *(Straight-through)*
   - `SW5 Fa0/1, Fa0/2` ↔ `DHCP-DNS, WEB` *(Straight-through)*
   - `SW3 Fa0/1, Fa0/2` ↔ `PC-M1, PC-M2` *(Straight-through)*
   - `SW4 Fa0/1` ↔ `PC-HR1` *(Straight-through)*
4. Dùng **Place Note (phím `N`)** + **Draw Rectangle** ghi chú rõ trên sơ đồ:
   - Tên tất cả thiết bị khớp hostname (`R1–R3`, `SW1–SW5`, PCs, `DHCP-DNS`, `WEB`).
   - Địa chỉ mạng + prefix cả 7 subnet (vd: `Sales: 192.168.21.0/25`).
   - Tên cổng + IP từng cổng router (vd: `Fa0/0: 192.168.21.1`).
   - IP từng PC và từng Server.

### Bước 2: Cấu Hình IP & Định Tuyến Tĩnh (Part 2 Req 1–2)
1. Mở sẵn file `docs/notes/cli_commands.md` (TV2 đã soạn sẵn lệnh chuẩn) để copy/paste.
2. **Switches (`SW1`–`SW5`)**: Chỉ đặt `hostname`, **không** gán IP, **không** tạo VLAN.
3. **Routers (`R1`–`R3`)**: Đặt `hostname`, gán IP/Mask + `no shutdown` toàn bộ cổng.
   - Chạy `show ip interface brief` trên cả 3 router → chụp ảnh thấy rõ `FastEthernet1/0` và `up/up`.
4. **Servers (`DHCP-DNS`, `WEB`)**: Gán IP tĩnh, Mask `255.255.255.248`, Gateway `192.168.21.241`, **DNS Server = `192.168.21.242`** cho **cả 2 server**.
5. **6 PC (tạm thời)**: Gán IP tĩnh tạm (`network + 10` và `network + 11`) theo bảng mục 5.2 trong `cli_commands.md`.
6. **Static Routing**: Nhập 4 dòng `ip route` cho mỗi router (tuyệt đối **không** dùng `0.0.0.0/0`, không dùng RIP/OSPF).
   - Chạy `show ip route` trên cả 3 router → kiểm tra mỗi router hiện đủ **7 subnet** (`3 C` + `4 S`) → chụp ảnh cả 3 router.
7. **Test Ping 15 ô**: Ping đủ 15 cặp trong bảng mục 1 của `docs/notes/raw_tables.md`. **Chỉ chuyển sang Bước 3 khi 15/15 ô đều `OK`.**

### Bước 3: Dịch Vụ DHCP, DNS, Web (Part 2 Req 3)
1. **DHCP Relay**: Thêm `ip helper-address 192.168.21.242` vào đúng **4 cổng**: `R1 Fa0/0`, `R1 Fa1/0`, `R3 Fa0/0`, `R3 Fa1/0`. Chụp `show running-config | include helper` trên `R1` và `R3`.
2. **Server `DHCP-DNS` (`192.168.21.242`)**:
   - Tab Services → **DHCP** → `On` → tạo đủ 4 pool (`Sales`, `Marketing`, `IT`, `HR`) đúng bảng mục 6.1 trong `cli_commands.md`.
   - Tab Services → **DNS** → `On` → tạo A Record `www.nhom21.lab` → `192.168.21.243`.
   - Tab Services → **HTTP & HTTPS** → **`Off`** *(mỗi server chỉ chạy đúng dịch vụ của mình)*.
3. **Server `WEB` (`192.168.21.243`)**:
   - Tab Services → **HTTP** → `On` → sửa `index.html` bằng đúng code HTML mục 6.3 trong `cli_commands.md` (`25127279` 34%, `25127325` 33%, `25127527` 33%).
   - Tab Services → **DHCP & DNS** → **`Off`**.
4. **Chuyển cả 6 PC sang DHCP**:
   - Desktop → IP Configuration → chọn **DHCP** (nếu chưa nhận, mở Command Prompt gõ `ipconfig /renew`).
   - Ghi IP thật từng PC nhận được vào bảng mục 2 của `docs/notes/raw_tables.md`.
   - **QUAN TRỌNG**: Quay ra sơ đồ Logical, **sửa lại nhãn Place Note IP của 6 PC** cho khớp IP DHCP thực tế → chụp ảnh sơ đồ toàn cảnh (+ ảnh zoom từng vùng nếu chữ nhỏ).
5. **Kiểm chứng dịch vụ trên đủ 4 LAN** (chọn ít nhất 1 PC mỗi LAN: vd `PC-S1`, `PC-IT1`, `PC-M1`, `PC-HR1`):
   - Chụp `ipconfig /all`
   - Chụp `nslookup www.nhom21.lab`
   - Chụp Desktop → Web Browser → `http://www.nhom21.lab` (thấy bảng 3 thành viên)

### Bước 4: Làm Thực Nghiệm Câu Hỏi Part 2 & Xuất File Config
1. **Chụp bằng chứng Part 2 Q1–Q4**:
   - **Q1**: Trên `R1`, tạm xóa `no ip route 192.168.21.252 255.255.255.252 192.168.21.250` → từ `PC-S1` ping `192.168.21.254` chụp lỗi → **thêm lại route ngay lập tức**.
   - **Q3**: Trên `R1`, vào `int fa1/0` thử gõ `ip address 192.168.21.2 255.255.255.128` → chụp câu báo lỗi `% ... overlaps with FastEthernet0/0` *(router tự từ chối, không lưu)*.
   - **Q4**: Bật Simulation Mode → Edit Filters chỉ chọn **`DHCP`** → trên `PC-S1` chạy `ipconfig /release` rồi `ipconfig /renew` → bấm Capture/Forward chụp PDU Details gói **Discover trước khi vào R1** và **sau khi ra khỏi R1**.
2. **Lưu cấu hình & Xuất `R1.txt`, `R2.txt`, `R3.txt`** *(CHỈ LÀM SAU KHI ĐÃ KHÔI PHỤC SẠCH Q1)*:
   - Trên cả `R1`, `R2`, `R3`: chạy `copy running-config startup-config` (bấm Enter xác nhận).
   - **Cách 1 (khuyên dùng)**: Click Router → tab **Config** → **Settings** (dưới GLOBAL) → dòng Running Config bấm **Export...** → lưu thành `R1.txt`, `R2.txt`, `R3.txt` trong `submission/25127279_25127325_25127527/Config/`.
   - **Cách 2 (nếu không có nút Export)**: Trong CLI chạy `terminal length 0` rồi `show running-config`, copy toàn bộ dán vào Notepad lưu dạng **UTF-8**.
   - **Bắt buộc mở từng file `.txt` kiểm tra đủ 4 phần**: `hostname`, cấu hình đủ 3 cổng (`Fa0/0`, `Fa0/1`, `Fa1/0`), 4 dòng `ip route`, và 2 dòng `ip helper-address` (trên `R1` và `R3`).
3. Lưu `Lab.pkt` vào `submission/25127279_25127325_25127527/Config/Lab.pkt` — **từ đây KHÔNG sửa cấu hình nữa!**

### Bước 5: Chạy Part 3 (Simulation Mode) & Ghi Số Liệu Thật
1. **3.1 Preparation**:
   - Xóa cache: `arp -d` trên PC (hoặc lưu file rồi đóng mở lại), `clear arp-cache` trên R1–R3, `clear mac address-table dynamic` trên SW1–SW5.
   - Ghi toàn bộ **MAC thật** của 9 cổng router (`show interfaces faX/X | include address`) và 6 PC (`ipconfig /all`) vào bảng mục 3 của `docs/notes/raw_tables.md`.
   - Chuyển sang **Simulation Mode** → Edit Filters chỉ giữ **`ARP`** và **`ICMP`**.
2. **3.2 Scenario A** (`PC-S1` ping `PC-S2`): Step Capture/Forward, chụp PDU Details ARP Request & ICMP frame.
3. **3.3 Scenario B** (`PC-S1` ping `PC-IT1`): Click phong bì mở **Inbound/Outbound PDU Details** ở 2 chặng (`PC-S1 → R1 Fa0/0` và `R1 Fa1/0 → PC-IT1`), điền **giá trị thật** vào mục 4 `raw_tables.md` + chụp PDU Details.
4. **3.4 Scenario C** (`PC-S1` ping `PC-M1`): Theo dõi gói **ICMP Echo Request đầu tiên** qua cả 4 hop, điền **giá trị thật** vào mục 5 `raw_tables.md` + chụp PDU Details cả 4 hop.
5. **Chụp thêm bằng chứng Part 3 Q3, Q4, Q5**:
   - **Q3**: Chuyển sang **Realtime Mode**, ping `PC-S1 → PC-M1`, chụp dòng Reply có `TTL=...`.
   - **Q4**: Chạy `tracert <IP_PC-M1>` trên `PC-S1`, chụp kết quả.
   - **Q5**: Ngay sau khi chạy Scenario C, mở `SW1` chạy `show mac address-table` và mở `R2` chạy `show arp`, chụp cả 2 kết quả.

---

## 3. Quy Ước Đặt Tên Ảnh Gốc (Để TV3 Dễ Ráp & Highlight)

Lưu ảnh rõ nét (`.png`) vào đúng 3 thư mục:
- **`docs/screenshots_raw/part1/`**: `p1_topology_full.png`, `p1_topology_zoom_*.png`, `p1_r1_brief.png`, `p1_r2_brief.png`, `p1_r3_brief.png`
- **`docs/screenshots_raw/part2/`**: `p2_r1_route.png`, `p2_r2_route.png`, `p2_r3_route.png`, `p2_helper_r1_r3.png`, `p2_dhcp_<lan>.png`, `p2_dns_<lan>.png`, `p2_web_<lan>.png`, `p2_q1_ping_fail.png`, `p2_q3_overlap.png`, `p2_q4_discover_before.png`, `p2_q4_discover_after.png`
- **`docs/screenshots_raw/part3/`**: `p3_scenA_arp.png`, `p3_scenA_icmp.png`, `p3_scenB_seg1.png`, `p3_scenB_seg2.png`, `p3_scenC_hop1.png`..`hop4.png`, `p3_q3_ping_ttl.png`, `p3_q4_tracert.png`, `p3_q5_sw1_mac.png`, `p3_q5_r2_arp.png`
