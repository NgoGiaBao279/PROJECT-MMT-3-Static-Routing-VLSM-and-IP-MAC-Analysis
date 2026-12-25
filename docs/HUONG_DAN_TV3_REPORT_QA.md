# 📄 Hướng Dẫn Chi Tiết & Lưu Ý Cho TV3 — Đàng Minh Hạo (`25127325`)

- **Vai trò**: Report, Highlight & QA Lead *(Vai C)* | **Nhánh Git**: `Report,-Highlight-&-QA-Lead` | **Đóng góp**: `33%`
- **Vùng file được phép sửa**: `docs/screenshots_highlighted/`, `docs/report_src/`, `README.md`, `submission/25127279_25127325_25127527/Report.pdf`.
- **Ưu điểm**: Bạn có thể dựng sẵn toàn bộ khung báo cáo + bảng biểu ngay từ đầu mà không cần chờ TV1/TV2; khi TV1 push ảnh gốc và TV2 push chữ thì chỉ việc highlight và ráp vào.

---

## 1. Quy Trình Git Trước Khi Làm & Khi Push

```bash
git checkout Report,-Highlight-&-QA-Lead
git pull origin main
# ... dựng khung báo cáo, highlight ảnh, xuất Report.pdf ...
git add .
git commit -m "[REPORT] Mo ta ngan gon viec vua hoan thanh"
git push origin Report,-Highlight-&-QA-Lead
# Sau do len GitHub tao Pull Request (PR) merge vao main
```

---

## 2. Cấu Trúc Chuẩn Của `Report.pdf` (Khớp 100% Barem 8 Mục)

> **Quy tắc ngôn ngữ**: Dùng **thống nhất 1 ngôn ngữ duy nhất** suốt báo cáo (khuyên dùng **Tiếng Việt**), các thuật ngữ kỹ thuật giữ nguyên tiếng Anh (`subnet mask`, `next-hop`, `TTL`, `giaddr`, `broadcast`, `ARP`...).

1. **Trang 1 — Thông tin nhóm & Tỷ lệ đóng góp**:
   - Tiêu đề: `PROJECT 3: Static Routing, VLSM and IP/MAC Analysis`
   - Bảng 3 cột **bắt buộc khớp 100% với `index.html` trên WEB server**:
     - `25127279` | Ngô Gia Bảo | `34%`
     - `25127325` | Đàng Minh Hạo | `33%`
     - `25127527` | Lê Minh Trí | `33%`
     - Tổng: **`100%`**
   - **Phép tính `XX` ngay đầu báo cáo**: $XX = 9 + 5 + 7 = 21 \Rightarrow$ Block mạng `192.168.21.0/24`, tên miền `www.nhom21.lab`.
2. **Phần 1: Thiết kế địa chỉ VLSM & Sơ đồ mạng Logical (`2.0đ`)**:
   - **Yêu cầu 1 (`1.0đ`)**: Công thức & bước tính bit host $h$ cho 7 subnet + Bảng VLSM 7 dòng **ghi đầy đủ 4 octet** (lấy từ `docs/notes/part1_vlsm.md`).
   - **Yêu cầu 2 (`1.0đ`)**: Ảnh sơ đồ mạng Logical toàn cảnh (+ ảnh zoom nếu cần) đã cập nhật IP DHCP của PC; giải thích gắn module `NM-1FE-TX`.
3. **Phần 2: Cấu hình IP, Static Routing & Dịch vụ mạng (`5.75đ`)**:
   - **Lệnh CLI đã sử dụng**: Đưa trọn bộ lệnh từ `docs/notes/cli_commands.md` (đề yêu cầu bắt buộc ghi lại lệnh cấu hình trong báo cáo).
   - **Yêu cầu 1 (`1.0đ`)**: Ảnh `show ip interface brief` cả 3 router (`R1`, `R2`, `R3`) đã highlight `FastEthernet1/0` và `up/up`.
   - **Yêu cầu 2 (`1.5đ`)**: Ảnh `show ip route` cả 3 router (highlight đủ 7 subnet, không có `0.0.0.0/0`) + Bảng Ping **15 ô đều `OK`** (lấy từ `raw_tables.md`).
   - **Yêu cầu 3 (`2.0đ`)**: Ảnh `show running-config | include helper` (R1, R3), bảng IP DHCP 6 PC nhận được, và ảnh kiểm chứng `ipconfig /all`, `nslookup www.nhom21.lab`, Web Browser `http://www.nhom21.lab` trên **đủ 4 LAN**.
   - **5 Câu hỏi Part 2 (`1.25đ`)**: Nội dung từ `docs/notes/part2_q1_q5.md` kèm ảnh bằng chứng đã highlight cho từng câu.
4. **Phần 3: Phân tích IP, MAC và TTL qua từng chặng (`2.75đ`)**:
   - **3.1 Chuẩn bị**: Bảng MAC thật của 9 cổng router & 6 PC (từ `raw_tables.md`).
   - **3.2 Scenario A**: Trả lời 3 ý + ảnh PDU Details ARP & ICMP đã highlight.
   - **3.3 Scenario B & 3.4 Scenario C (`0.75đ`)**: Bảng 2 chặng & 4 chặng ghi **giá trị thật từ PDU Details** (không ghi tên thiết bị) + ảnh PDU Details từng chặng đã highlight.
   - **7 Câu hỏi Part 3 (`2.0đ`)**: Nội dung từ `docs/notes/part3_q1_q7.md` kèm ảnh `ping` Realtime (TTL), `tracert`, `show mac address-table` (SW1), `show arp` (R2) và **Kết luận Q7 (0.5đ)** có trích dẫn rõ ô bảng 3.3 & 3.4.

---

## 3. Quy Tắc Highlight Ảnh (BẮT BUỘC — KHÔNG HIGHLIGHT = KHÔNG TÍNH ĐIỂM)

Đề bài ghi rõ: *"Every screenshot in the report must highlight the exact field that supports the answer... Screenshots without a highlighted field do not count as evidence."*

Khi xử lý ảnh từ `docs/screenshots_raw/` sang `docs/screenshots_highlighted/`, bạn khoanh khung đỏ rõ nét vào đúng trường sau:

| Loại ảnh | Trường bắt buộc khoanh đỏ / highlight |
| :--- | :--- |
| `show ip interface brief` (R1–R3) | Cổng `FastEthernet1/0`, cột `IP-Address` và trạng thái `up / up` |
| `show ip route` (R1–R3) | Đủ 7 dòng subnet (`C` và `S`), không có `S* 0.0.0.0/0` |
| `show running-config \| include helper` | 4 dòng `ip helper-address 192.168.21.242` trên R1 và R3 |
| Kiểm chứng DHCP (`ipconfig /all`) | `IPv4 Address`, `Subnet Mask`, `Default Gateway`, `DNS Servers` |
| Kiểm chứng DNS (`nslookup`) | Tên miền `www.nhom21.lab` và IP trả về `192.168.21.243` |
| Kiểm chứng Web Browser | URL `http://www.nhom21.lab` và bảng 3 thành viên (tổng 100%) |
| Part 2 Q1, Q3, Q4 | Lỗi ping mất route (Q1); dòng báo `overlaps` (Q3); `SRC IP`, `DST IP`, `GIADDR` của DHCP Discover (Q4) |
| Part 3 PDU Details (Scenario A/B/C) | `DEST ADDR` (Dst MAC), `SRC ADDR` (Src MAC), `SRC IP`, `DST IP`, `TTL` |
| Part 3 Q3, Q4, Q5 | Giá trị `TTL=...` trong Reply (Q3); danh sách 4 hop `tracert` (Q4); các dòng MAC trong SW1 & ARP trong R2 (Q5) |

---

## 4. Checklist QA Chống 3 Lỗi Trừ Điểm Nặng & Đóng Gói Nộp Bài

Trước khi nén file `.zip` nộp bài, kiểm tra lại từng dòng:
- [ ] **Lỗi 1 (`-0.25đ`/lần)**: Trong bảng VLSM và toàn báo cáo, không có octet nào ngoài `0–255`; mọi IP đều ghi **đủ 4 octet**; cột `Host range` tuyệt đối không chứa địa chỉ Network hay Broadcast.
- [ ] **Lỗi 2 (`0đ` Q7)**: Đọc lại kết luận Part 3 Q7 — từng ô trích dẫn từ bảng 3.3 và 3.4 phải khớp 100% số liệu trong bảng, không mâu thuẫn.
- [ ] **Lỗi 3 (`0đ` mục lệch)**: Mở `Config/R1.txt`, `R2.txt`, `R3.txt` và `Lab.pkt` đối chiếu lại IP, MAC, TTL, lệnh CLI, bảng đóng góp trong `Report.pdf` → phải khớp 100%.
- [ ] **Kiểm tra 3 file `.txt`**: Đủ `hostname`, cấu hình 3 cổng, 4 dòng `ip route`, và `ip helper-address` (trên R1 và R3).
- [ ] **Đóng gói chuẩn**: Nén thư mục `submission/25127279_25127325_25127527/` thành **`25127279_25127325_25127527.zip`**. Giải nén thử ra thư mục tạm để chắc chắn bên trong là:
  ```text
  25127279_25127325_25127527/
  ├── Config/
  │   ├── Lab.pkt
  │   ├── R1.txt
  │   ├── R2.txt
  │   └── R3.txt
  └── Report.pdf
  ```
