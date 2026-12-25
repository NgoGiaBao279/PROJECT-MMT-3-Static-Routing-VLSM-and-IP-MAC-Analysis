# 📌 Yêu Cầu Môi Trường, Công Cụ & Đề Bài — Project 3 (Team3p)

Tài liệu tóm tắt toàn bộ yêu cầu về **phần mềm/môi trường**, **thiết bị mô phỏng**, **ràng buộc kỹ thuật** và **quy cách nộp bài** theo đặc tả `PROJECT 3: Static Routing, VLSM and IP/MAC Analysis`.

---

## 1. Yêu Cầu Phần Mềm & Công Cụ (Cả 3 thành viên)

| Công cụ | Phiên bản tối thiểu | Mục đích | Ai cần cài |
| :--- | :--- | :--- | :--- |
| **Cisco Packet Tracer** | **8.2 trở lên** *(khuyến nghị cả nhóm dùng cùng 1 bản)* | Dựng mạng, cấu hình thiết bị, chạy Simulation Mode mở `Lab.pkt` | **Bắt buộc Vai A**, khuyến nghị cả 3 |
| **Git** | 2.30+ | Quản lý phiên bản, push/PR 3 nhánh trên GitHub | Cả 3 thành viên |
| **Trình chỉnh sửa ảnh / Highlight** | Snipping Tool / Paint / Canva / PowerPoint / Python Pillow | Khoanh đỏ & chú thích trường bằng chứng trên 100% ảnh chụp | **Bắt buộc Vai C** |
| **Trình biên soạn Báo cáo PDF** | LaTeX (Overleaf / TeX Live) hoặc Microsoft Word | Biên tập và xuất `Report.pdf` chuẩn đẹp | **Bắt buộc Vai C** |

---

## 2. Yêu Cầu Thiết Bị & Đấu Nối Trong `Lab.pkt`

- **Routers**: `3` × **Cisco 2811** (`R1`, `R2`, `R3`) + gắn thêm `3` module **`NM-1FE-TX`** (tắt nguồn trước khi kéo module vào khe NM, sau đó bật lại).
  - *Chỉ dùng cổng FastEthernet (`Fa0/0`, `Fa0/1`, `Fa1/0`) — **KHÔNG** dùng `GigabitEthernet` hay `Serial`.*
- **Switches**: `5` × **Cisco 2960** (`SW1`–`SW5`) — giữ cấu hình mặc định, **chỉ đặt `hostname`**.
- **PCs**: `6` PC (`PC-S1`, `PC-S2`, `PC-IT1`, `PC-M1`, `PC-M2`, `PC-HR1`).
- **Servers**: `2` Server (`DHCP-DNS` và `WEB`).
- **Cáp kết nối**:
  - **Crossover**: `R1 Fa0/1 ↔ R2 Fa0/0` và `R2 Fa0/1 ↔ R3 Fa0/1`.
  - **Straight-through**: Toàn bộ kết nối Router ↔ Switch (`Fa0/24`) và Switch ↔ PC/Server (`Fa0/1`, `Fa0/2`).

---

## 3. Ràng Buộc Kỹ Thuật Bắt Buộc

1. **Block địa chỉ riêng của nhóm**: `192.168.21.0/24` ($XX = 9 + 5 + 7 = 21$, trình bày rõ ngay đầu báo cáo).
2. **CẤM sử dụng**: `VLAN`, giao thức định tuyến động (`RIP`, `OSPF`, `EIGRP`), và `default route (0.0.0.0/0)`.
3. **Định tuyến tĩnh**: `show ip route` trên cả 3 router phải hiện đủ **7 subnet** (`3 C` + `4 S`), kể cả link `/30` ở xa; bảng Ping **15/15 ô `OK`** trước khi sang bước dịch vụ.
4. **Dịch vụ mạng**:
   - `ip helper-address 192.168.21.242` trên đủ **4 cổng**: `R1 Fa0/0`, `R1 Fa1/0`, `R3 Fa0/0`, `R3 Fa1/0`.
   - 4 DHCP pool (`Sales`, `Marketing`, `IT`, `HR`) bắt đầu từ `network + 2`, không chứa gateway và không vượt broadcast.
   - DNS A record `www.nhom21.lab` → `192.168.21.243`.
   - Web `index.html` có bảng HTML 3 cột (`Student ID – Full name – Contribution (%)`, tổng `100%`) khớp trang 1 `Report.pdf`.
   - **Mỗi server chỉ bật dịch vụ của mình** (`DHCP-DNS` tắt HTTP; `WEB` tắt DHCP & DNS); cả 2 server đều điền DNS = `192.168.21.242`.
5. **Cập nhật sơ đồ**: Sau khi PC nhận IP từ DHCP, **cập nhật lại nhãn IP của 6 PC trên sơ đồ Logical** trong `Lab.pkt` cho khớp thực tế.
6. **Part 3**: Làm sau khi hoàn tất Part 2 (khi PC đã có IP DHCP); xóa ARP/MAC trước khi đo; Simulation Mode chỉ lọc `ARP` & `ICMP`; ghi **giá trị thật từ PDU Details** (không ghi tên thiết bị).

---

## 4. Yêu Cầu Đóng Gói & Chống Trừ Điểm

- **Cấu trúc file nộp**: `25127279_25127325_25127527.zip` giải nén ra đúng:
  ```text
  25127279_25127325_25127527/
  ├── Config/
  │   ├── Lab.pkt
  │   ├── R1.txt
  │   ├── R2.txt
  │   └── R3.txt
  └── Report.pdf
  ```
- **Ngôn ngữ**: Thống nhất 1 ngôn ngữ (Tiếng Việt, giữ nguyên thuật ngữ kỹ thuật tiếng Anh).
- **Ảnh chụp**: **100% ảnh chụp** phải khoanh đỏ / highlight đúng trường chứng minh (không highlight = không tính bằng chứng).
- **Các lỗi trừ điểm nặng**:
  - Octet ngoài `0–255` hoặc ghi network/broadcast vào cột `Host range`: **`-0.25đ`/lần**.
  - Kết luận Part 3 Q7 mâu thuẫn với số liệu bảng hop: **`0đ` Q7**.
  - Số liệu trong `Report.pdf` không khớp với `Lab.pkt` nộp lên: **`0đ` mục đó**.
