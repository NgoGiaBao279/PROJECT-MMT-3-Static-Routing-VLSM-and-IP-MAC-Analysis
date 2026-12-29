# 🌐 Project 3: Static Routing, VLSM and IP/MAC Analysis — Team3p

Đồ án thực hành môn **Mạng Máy Tính** trên **Cisco Packet Tracer 8.2+**: xây dựng mạng công ty gồm **3 Router (`R1–R3`)** và **7 Subnet**, quy hoạch địa chỉ IP bằng **VLSM**, cấu hình **Static Routing** kết hợp dịch vụ **DHCP (qua Relay Agent), DNS, Web**, và phân tích **IP / MAC / TTL** qua từng chặng ở **Simulation Mode**.

---

## 1. Thông Số Cố Định Của Nhóm (`Team3p-MangMayTinh`)

| MSSV | Họ và tên | Vai trò Project 3 | Nhánh Git | Đóng góp |
| :--- | :--- | :--- | :--- | :-: |
| `25127279` | **Ngô Gia Bảo** | Design & Theory Lead *(Vai B)* | `Design-&-Theory-Lead` | **34%** |
| `25127325` | **Đàng Minh Hạo** | Report, Highlight & QA Lead *(Vai C)* | `Report,-Highlight-&-QA-Lead` | **33%** |
| `25127527` | **Lê Minh Trí** | Packet Tracer Lead *(Vai A)* | `Packet-Tracer-Lead` | **33%** |
| **Tổng** | | | | **100%** |

> [!IMPORTANT]
> - **Phép tính `XX` (bắt buộc ghi ngay đầu báo cáo)**: $9 + 5 + 7 = 21$ (từ chữ số cuối của `25127279`, `25127325`, `25127527`).
> - **Block IP của nhóm**: `192.168.21.0/24`
> - **Tên miền DNS / Web**: `www.nhom21.lab` (`http://www.nhom21.lab`)
> - **Tên file nộp bài**: `25127279_25127325_25127527.zip`
> - **Bảng đóng góp** trên trang 1 `Report.pdf` và trang `index.html` trên máy chủ `WEB` phải **khớp nhau 100%** và có tổng đúng **100%**.

---

## 2. Cấu Trúc Thư Mục Dự Án

```text
PROJECT-MMT-3-Static-Routing-VLSM-and-IP-MAC-Analysis/
├── README.md                                  # Quy tắc nhóm, thông số XX=21, hướng dẫn Git & checklist nộp bài
├── REQUIREMENTS.md                            # Yêu cầu phần mềm, thiết bị, ràng buộc kỹ thuật & chống trừ điểm
├── .gitignore                                 # Bỏ qua file tạm OS/LaTeX/zip
├── docs/
│   ├── TODO_LIST.md                           # Bảng phân công chi tiết & checklist theo barem đề bài
│   ├── HUONG_DAN_TV1_PACKET_TRACER.md         # [TV1 - Trí] Hướng dẫn làm từng bước Packet Tracer & quy ước đặt tên ảnh
│   ├── HUONG_DAN_TV2_THEORY_ANALYSIS.md       # [TV2 - Bảo] Hướng dẫn làm VLSM, 12 câu hỏi Part 2–3 & đối chiếu số liệu
│   ├── HUONG_DAN_TV3_REPORT_QA.md             # [TV3 - Hạo] Hướng dẫn dựng Report.pdf, Highlight ảnh & QA đóng gói
│   ├── notes/
│   │   ├── cli_commands.md                    # [Vai B] Bộ lệnh CLI chuẩn R1–R3, SW1–SW5, DHCP, DNS, HTML
│   │   ├── part1_vlsm.md                      # [Vai B] Tính XX, công thức bit host h & bảng VLSM 4 octet
│   │   ├── part2_q1_q5.md                     # [Vai B] Lời giải chi tiết 5 câu hỏi Part 2
│   │   ├── part3_q1_q7.md                     # [Vai B] Lời giải 7 câu hỏi Part 3 & Kết luận Q7
│   │   └── raw_tables.md                      # [Vai A] Số liệu thật từ Packet Tracer (Ping 15 ô, DHCP, MAC, Hop)
│   ├── screenshots_raw/                       # [Vai A] Ảnh chụp gốc từ Cisco Packet Tracer
│   │   ├── part1/                             # Sơ đồ Logical (toàn cảnh + zoom), show ip interface brief
│   │   ├── part2/                             # show ip route, Ping, DHCP/DNS/Web 4 LAN, thực nghiệm Q1–Q4
│   │   └── part3/                             # PDU Details Scenario A/B/C, ping Realtime, tracert, MAC/ARP
│   ├── screenshots_highlighted/               # [Vai C] 100% ảnh ĐÃ KHOANH ĐỎ / HIGHLIGHT đúng trường bằng chứng
│   └── report_src/                            # [Vai C] Mã nguồn báo cáo (LaTeX / Word)
└── submission/
    └── 25127279_25127325_25127527/            # Nén nguyên thư mục này thành 25127279_25127325_25127527.zip
        ├── Config/
        │   ├── Lab.pkt                        # [Vai A] File Packet Tracer hoàn chỉnh hết Part 2 (đã save startup-config)
        │   ├── R1.txt                         # [Vai A] Output show running-config của R1 (UTF-8)
        │   ├── R2.txt                         # [Vai A] Output show running-config của R2 (UTF-8)
        │   └── R3.txt                         # [Vai A] Output show running-config của R3 (UTF-8)
        └── Report.pdf                         # [Vai C] Báo cáo hoàn chỉnh
```

---

## 3. Quy Tắc Git & Phân Nhánh (0% Conflict `Lab.pkt`)

### 3.1. Mô hình 2 tầng nhánh
- **`main`**: Nhánh ổn định cao nhất để đóng gói nộp bài. **Không commit trực tiếp lên `main`**, mọi thay đổi đi qua Pull Request (PR).
- **3 nhánh cố định theo vai trò (3 vùng file tách biệt hoàn toàn)**:
  1. `Packet-Tracer-Lead` *(Vai A — Lê Minh Trí)*: **Người duy nhất** chỉnh sửa `submission/.../Config/` (`Lab.pkt`, `R1.txt–R3.txt`), `docs/screenshots_raw/`, `docs/notes/raw_tables.md`.
  2. `Design-&-Theory-Lead` *(Vai B — Ngô Gia Bảo)*: Chỉnh sửa `docs/notes/part1_vlsm.md`, `cli_commands.md`, `part2_q1_q5.md`, `part3_q1_q7.md`.
  3. `Report,-Highlight-&-QA-Lead` *(Vai C — Đàng Minh Hạo)*: Chỉnh sửa `docs/screenshots_highlighted/`, `docs/report_src/`, `README.md`, `submission/.../Report.pdf`.

> [!WARNING]
> **Quy tắc Single-Writer cho `Lab.pkt`:** Vì `Lab.pkt` là file nhị phân (binary) và địa chỉ MAC thay đổi nếu dựng lại thiết bị, **chỉ duy nhất Vai A (`Packet-Tracer-Lead`) được phép chỉnh sửa và push `Lab.pkt`**. Vai B và Vai C chỉ mở `Lab.pkt` ở chế độ xem/kiểm tra sau khi Vai A merge bản Final lên `main`.

### 3.2. Chuẩn Commit Message
Cú pháp: `[Tag] Mô tả ngắn gọn việc vừa làm`
- `[INIT]` — Khởi tạo cấu trúc repo, README, TODO_LIST
- `[PT]` — Dựng sơ đồ, cấu hình Packet Tracer, xuất `R1–R3.txt`, ảnh gốc (`Packet-Tracer-Lead`)
- `[THEORY]` — Tính VLSM, soạn lệnh CLI, giải câu hỏi Part 2 & Part 3 (`Design-&-Theory-Lead`)
- `[REPORT]` — Highlight ảnh, biên tập LaTeX/Word, xuất `Report.pdf` (`Report,-Highlight-&-QA-Lead`)
- `[QA]` — Rà soát đối chiếu số liệu, sửa lỗi trước khi đóng gói nộp bài
- `[DOCS]` — Cập nhật tài liệu hướng dẫn, checklist

### 3.3. Quy trình Push & Mở PR mỗi phiên làm việc
```bash
# 1. Đồng bộ mới nhất từ main về nhánh cá nhân
git checkout <ten-nhanh-cua-ban>
git pull origin main

# 2. Lưu thay đổi & đẩy lên nhánh cá nhân
git add .
git commit -m "[Tag] Mô tả ngắn gọn"
git push origin <ten-nhanh-cua-ban>

# 3. Lên GitHub mở Pull Request (PR) vào main để thành viên khác kiểm tra & Merge
```

---

## 4. Quy Hoạch VLSM Chốt (`192.168.21.0/24`)

| Subnet | Vị trí | Hosts cần | Bit host ($h$) | Prefix / Mask | Network | Host range (đủ 4 octet) | Broadcast | Gateway |
| :--- | :--- | :-: | :-: | :--- | :--- | :--- | :--- | :--- |
| **Sales** | `R1 Fa0/0` | 100 | 7 | `/25` (`255.255.255.128`) | `192.168.21.0` | `192.168.21.1 – 192.168.21.126` | `192.168.21.127` | `192.168.21.1` |
| **Marketing** | `R3 Fa0/0` | 50 | 6 | `/26` (`255.255.255.192`) | `192.168.21.128` | `192.168.21.129 – 192.168.21.190` | `192.168.21.191` | `192.168.21.129` |
| **IT** | `R1 Fa1/0` | 25 | 5 | `/27` (`255.255.255.224`) | `192.168.21.192` | `192.168.21.193 – 192.168.21.222` | `192.168.21.223` | `192.168.21.193` |
| **HR** | `R3 Fa1/0` | 12 | 4 | `/28` (`255.255.255.240`) | `192.168.21.224` | `192.168.21.225 – 192.168.21.238` | `192.168.21.239` | `192.168.21.225` |
| **Server** | `R2 Fa1/0` | 5 | 3 | `/29` (`255.255.255.248`) | `192.168.21.240` | `192.168.21.241 – 192.168.21.246` | `192.168.21.247` | `192.168.21.241` |
| **Link R1–R2** | Point-to-point | 2 | 2 | `/30` (`255.255.255.252`) | `192.168.21.248` | `192.168.21.249 – 192.168.21.250` | `192.168.21.251` | `—` (`R1 Fa0/1=.249`, `R2 Fa0/0=.250`) |
| **Link R2–R3** | Point-to-point | 2 | 2 | `/30` (`255.255.255.252`) | `192.168.21.252` | `192.168.21.253 – 192.168.21.254` | `192.168.21.255` | `—` (`R2 Fa0/1=.253`, `R3 Fa0/1=.254`) |

- **Servers (tĩnh)**: `DHCP-DNS = 192.168.21.242`, `WEB = 192.168.21.243` (Gateway `192.168.21.241`, DNS `192.168.21.242`).
- **Ràng buộc cấm**: Không `VLAN`, không `RIP`/`OSPF`, không `default route (0.0.0.0/0)`, không `GigabitEthernet`/`Serial`.

---

## 5. Checklist Nghiệm Thu Trước Khi Nén Nộp Bài

- [ ] Giải nén `25127279_25127325_25127527.zip` ra đúng thư mục `25127279_25127325_25127527/` chứa `Config/{Lab.pkt, R1.txt, R2.txt, R3.txt}` và `Report.pdf`.
- [ ] `R1.txt`, `R2.txt`, `R3.txt` có đủ `hostname`, cấu hình 3 cổng, các dòng `ip route`, và `ip helper-address` (trên `R1` và `R3`).
- [ ] Trang 1 `Report.pdf` khớp 100% bảng `index.html` trên máy chủ `WEB` (`25127279` 34%, `25127325` 33%, `25127527` 33%).
- [ ] Mọi IP trong bảng VLSM ghi **đủ 4 octet**, không có octet ngoài `0–255`, không ghi network/broadcast vào cột `Host range`.
- [ ] **100% ảnh chụp** trong `Report.pdf` đã được **khoanh đỏ / highlight** đúng trường bằng chứng.
- [ ] Toàn bộ IP, MAC, TTL, lệnh cấu hình trong `Report.pdf` khớp tuyệt đối với `Lab.pkt` và kết luận Part 3 Q7 không mâu thuẫn bảng hop.
