# Phần 3: Trả Lời 7 Câu Hỏi & Kết Luận IP/MAC/TTL

> **Phụ trách**: Vai B — Ngô Gia Bảo (`25127279`) | Nhánh `Design-&-Theory-Lead`  
> **Trạng thái**: **Hoàn thiện 100%** — đã điền đầy đủ giá trị thật từ `docs/notes/raw_tables.md` và đối chiếu trực tiếp với ảnh chụp gốc `docs/screenshots_raw/part3/`.

---

## Tóm tắt Kịch bản A: Cùng subnet (`PC-S1` ping `PC-S2`)
- **Địa chỉ IP trong ARP Request**: `PC-S1` hỏi địa chỉ MAC tương ứng với IP **`192.168.21.3`** (`PC-S2`, vì sau phép AND với mask `/25`, cả `PC-S1` `192.168.21.4` và `PC-S2` `192.168.21.3` đều thuộc subnet `192.168.21.0/25`).
- **Destination MAC của khung ICMP**: Là địa chỉ MAC của chính **`PC-S2`** (`0090.0CC6.5E9D`).
- **Gói tin có đi qua `R1` không?**: **Không**. Khung Ethernet chỉ đi trực tiếp `PC-S1 → SW1 → PC-S2` ở tầng Link Layer (L2) trong cùng broadcast domain `Sales`. *(Xem ảnh: `p3_scenA_arp.png`, `p3_scenA_icmp.png`.)*

---

## Câu 1 (0.25đ)
> *Trong Scenario C (`PC-S1` ping `PC-M1`), `PC-S1` gửi ARP request cho IP của `PC-M1` hay của Gateway? Dựa trên cơ sở nào (gợi ý: phép AND giữa IP và subnet mask)?*

### Trả lời
- **`PC-S1` gửi ARP request cho IP của Default Gateway (`192.168.21.1`)**, **KHÔNG** gửi ARP request cho IP của `PC-M1` (`192.168.21.130`).
- **Cơ sở quyết định (phép toán AND bit giữa IP và Subnet Mask của `PC-S1` là `255.255.255.128` `/25`)**:
  - **IP của `PC-S1`**: `192.168.21.4` (octet cuối nhị phân: `00000100`)
    - `AND` Subnet Mask `255.255.255.128` (octet cuối nhị phân: `10000000`)
    - `00000100 AND 10000000 = 00000000` (`0`)
    - ⇒ **Địa chỉ mạng của `PC-S1`**: **`192.168.21.0`**
  - **IP của `PC-M1`**: `192.168.21.130` (octet cuối nhị phân: `10000010`)
    - `AND` Subnet Mask `255.255.255.128` (octet cuối nhị phân: `10000000`)
    - `10000010 AND 10000000 = 10000000` (`128`)
    - ⇒ **Địa chỉ mạng của `PC-M1`** *(theo góc nhìn của `PC-S1`)*: **`192.168.21.128`**
- **Kết luận**: Vì `192.168.21.0 ≠ 192.168.21.128`, `PC-S1` xác định `PC-M1` nằm ở **mạng con khác** nên không thể giao tiếp trực tiếp ở tầng L2; nó bắt buộc đóng gói khung gửi tới **Default Gateway (`192.168.21.1`)** và phát ARP Request hỏi MAC của `192.168.21.1`.

---

## Câu 2 (0.25đ)
> *Có bao nhiêu cặp ARP request/reply xảy ra trong lần ping đầu tiên, và trên những subnet nào? Vì sao gói đầu tiên thường báo `Request timed out` còn lần ping thứ hai thì không?*

### Trả lời
- **Số cặp ARP Request/Reply trong lần ping đầu tiên (khi mọi bảng ARP đã xóa sạch)**: Xảy ra tổng cộng **4 cặp ARP Request/Reply**, lần lượt trên **4 subnet** dọc đường đi của gói tin:
  1. **Subnet `Sales` (`192.168.21.0/25`)**: `PC-S1` hỏi MAC của `R1 Fa0/0` (`192.168.21.1`).
  2. **Subnet `Link R1–R2` (`192.168.21.248/30`)**: `R1` hỏi MAC của `R2 Fa0/0` (`192.168.21.250`).
  3. **Subnet `Link R2–R3` (`192.168.21.252/30`)**: `R2` hỏi MAC của `R3 Fa0/1` (`192.168.21.254`).
  4. **Subnet `Marketing` (`192.168.21.128/26`)**: `R3` hỏi MAC của `PC-M1` (`192.168.21.130`).
  - *(Chiều về không phát thêm ARP mới vì trên mỗi subnet hai đầu đã học sẵn MAC của nhau qua gói ARP Request/Reply chiều đi.)*
- **Vì sao gói ping đầu tiên thường báo `Request timed out` còn lần thứ hai thì không?**
  - Trước khi gửi được gói `ICMP Echo Request`, mỗi thiết bị (`PC-S1`, `R1`, `R2`, `R3`) phải tạm giữ gói IP để chờ hoàn tất quá trình **ARP Request/Reply** ở từng chặng. Tổng thời gian chờ phân giải ARP qua 4 subnet vượt quá thời gian chờ (timeout) của gói ping đầu tiên nên `PC-S1` báo `Request timed out` (hoặc trên Packet Tracer gói đầu có thể bị hủy trong lúc đợi ARP).
  - Sang **lần ping thứ hai**, toàn bộ địa chỉ MAC cần thiết đã được lưu sẵn trong **ARP Cache** của `PC-S1`, `R1`, `R2`, `R3` nên gói tin được đóng khung và chuyển tiếp ngay lập tức → trả về `Reply` thành công.

---

## Câu 3 (0.25đ)
> *Chạy `ping` ở Realtime mode, ghi lại giá trị `TTL` trong dòng Reply và giải thích con số đó.*

### Trả lời
- **Giá trị `TTL` ghi nhận trong dòng `Reply`**: **`TTL=125`** (`Reply from 192.168.21.130: bytes=32 ... TTL=125`, Sent = 4, Received = 4, Lost = 0 — 0% loss).
- **Giải thích**:
  - Máy tính đích (`PC-M1`) trong Cisco Packet Tracer khởi tạo gói `ICMP Echo Reply` với giá trị **TTL mặc định = `128`**.
  - Trên đường quay về `PC-S1`, gói tin đi qua đúng **3 router** (`R3 → R2 → R1`). Mỗi router khi chuyển tiếp (forward) gói IP đều **giảm trường TTL đi `1` đơn vị** (`128 → 127 → 126 → 125`).
  - Do đó `PC-S1` nhận được dòng Reply với **`TTL=125`**.
- **Bằng chứng đính kèm**: *(Xem ảnh `p3_q3_ping_ttl.png` — highlight `TTL=125`.)*

---

## Câu 4 (0.25đ)
> *Chạy `tracert` từ `PC-S1` tới `PC-M1`. Giải thích cách `tracert` dùng `TTL` và bản tin `ICMP Time Exceeded` để khám phá từng hop (Kurose Ch. 5).*

### Trả lời
- **Kết quả `tracert 192.168.21.130` ghi nhận từ `PC-S1`** *(khớp ảnh `p3_q4_tracert.png`)*:
  - Hop 1 (`0 ms / 0 ms / 6 ms`): **`192.168.21.1`** (`R1 Fa0/0`)
  - Hop 2 (`0 ms / 0 ms / 0 ms`): **`192.168.21.250`** (`R2 Fa0/0`)
  - Hop 3 (`0 ms / 0 ms / 0 ms`): **`192.168.21.254`** (`R3 Fa0/1`)
  - Hop 4 (`0 ms / 0 ms / 0 ms`): **`192.168.21.130`** (`PC-M1`)
- **Cơ chế hoạt động (Kurose & Ross Ch. 5)**:
  - `tracert` gửi lần lượt các gói tin thăm dò với giá trị **TTL tăng dần `1, 2, 3, 4...`**:
    1. **TTL = 1**: Gói tới **`R1`**, `R1` giảm `TTL` về `0` → hủy gói và trả về bản tin **`ICMP Time Exceeded`** với địa chỉ nguồn là `192.168.21.1` → phát hiện Hop 1.
    2. **TTL = 2**: Gói qua `R1` (`TTL = 1`), tới **`R2`**, `R2` giảm `TTL` về `0` → trả về **`ICMP Time Exceeded`** từ `192.168.21.250` → phát hiện Hop 2.
    3. **TTL = 3**: Gói qua `R1`, `R2`, tới **`R3`**, `R3` giảm `TTL` về `0` → trả về **`ICMP Time Exceeded`** từ `192.168.21.254` → phát hiện Hop 3.
    4. **TTL = 4**: Gói đi qua cả 3 router và đến đích **`PC-M1`** → `PC-M1` trả về **`ICMP Echo Reply`** → `tracert` hoàn tất (`Trace complete.`).
- **Bằng chứng đính kèm**: *(Xem ảnh `p3_q4_tracert.png` — highlight 4 hop.)*

---

## Câu 5 (0.25đ)
> *Sau Scenario C, chạy `show mac address-table` trên `SW1` và `show arp` trên `R2`. Mỗi bảng chứa những entry nào, và vì sao bảng ARP của `R2` không chứa địa chỉ MAC của `PC-S1`?*

### Trả lời
- **Các entry trong `show mac address-table` trên `SW1`** *(3 entry, khớp ảnh `p3_q5_sw1_mac.png`)*:
  - VLAN `1` | **`0001.426a.e101`** (`DYNAMIC`) | Cổng `Fa0/24` (`R1 Fa0/0`)
  - VLAN `1` | **`000d.bd7a.342b`** (`DYNAMIC`) | Cổng `Fa0/1` (`PC-S1`)
  - VLAN `1` | **`0090.0cc6.5e9d`** (`DYNAMIC`) | Cổng `Fa0/2` (`PC-S2`)
- **Các entry trong `show arp` trên `R2`** *(7 entry, khớp ảnh `p3_q5_r2_arp.png`)*:
  - `192.168.21.241` | Age `-` | **`0060.4792.1D96`** | `FastEthernet1/0` *(cổng của chính `R2`)*
  - `192.168.21.242` | Age `7` | **`0001.4282.45CE`** | `FastEthernet1/0` *(server `DHCP-DNS`)*
  - `192.168.21.243` | Age `7` | **`0001.4398.8214`** | `FastEthernet1/0` *(server `WEB`)*
  - `192.168.21.249` | Age `7` | **`0001.426A.E102`** | `FastEthernet0/0` *(`R1 Fa0/1`)*
  - `192.168.21.250` | Age `-` | **`0090.2BE0.7C01`** | `FastEthernet0/0` *(cổng của chính `R2`)*
  - `192.168.21.253` | Age `-` | **`0090.2BE0.7C02`** | `FastEthernet0/1` *(cổng của chính `R2`)*
  - `192.168.21.254` | Age `7` | **`00D0.BC40.BD02`** | `FastEthernet0/1` *(`R3 Fa0/1`)*
- **Vì sao bảng ARP của `R2` KHÔNG chứa địa chỉ MAC của `PC-S1`?**
  - **ARP** là giao thức ở **tầng Link Layer (L2)**, chỉ có tác dụng trong phạm vi **một subnet / một broadcast domain** và **không đi qua router**.
  - Khi gói tin từ `PC-S1` tới `R2`, khung Ethernet đã được `R1` **đóng gói lại (re-encapsulate)** với `Source MAC = 0001.426A.E102` (`R1 Fa0/1`). Do đó, `R2` chỉ thấy và học địa chỉ MAC của **next-hop nối trực tiếp** với nó (`R1 Fa0/1`), hoàn toàn không nhìn thấy MAC gốc của `PC-S1` (`000D.BD7A.342B`).
- **Bằng chứng đính kèm**: *(Xem ảnh `p3_q5_sw1_mac.png` và `p3_q5_r2_arp.png`.)*

---

## Câu 6 (0.25đ)
> *Trong Scenario B (`PC-S1` ping `PC-IT1`), `Destination MAC` của khung `PC-S1` gửi đi và `Source MAC` của khung giao cho `PC-IT1` có giống nhau không? Điều này cho thấy gì về địa chỉ MAC của các cổng router?*

### Trả lời
- **So sánh trực tiếp từ bảng 3.3 (Scenario B)**:
  - `Destination MAC` của chặng `PC-S1 → R1 Fa0/0`: **`0001.426A.E101`** *(MAC của `R1 Fa0/0`)*
  - `Source MAC` của chặng `R1 Fa1/0 → PC-IT1`: **`0006.2A6D.A6E4`** *(MAC của `R1 Fa1/0`)*
  - ⇒ Hai địa chỉ MAC này **KHÁC NHAU**.
- **Kết luận về địa chỉ MAC của router**:
  - **Mỗi cổng (interface) của router là một giao diện mạng độc lập thuộc một subnet riêng, nên sở hữu một địa chỉ MAC duy nhất riêng biệt** (router không dùng chung một địa chỉ MAC cho tất cả các cổng).
- **Bằng chứng đính kèm**: *(Xem ảnh `p3_scenB_seg1.png` và `p3_scenB_seg2.png` — highlight `DEST ADDR` và `SRC ADDR`.)*

---

## Câu 7 — Kết luận (0.5đ)
> *Dựa trên dữ liệu từ cả 3 kịch bản, rút ra kết luận: khi một gói tin đi qua **switch** và qua **router**, `Source IP`, `Destination IP`, `Source MAC`, `Destination MAC` và `TTL` thay đổi hay giữ nguyên, thay đổi ở đâu và vì sao? **Mỗi nhận định phải trỏ vào các ô cụ thể trong bảng làm bằng chứng.***

### Kết luận tổng hợp

| Trường thông tin | Khi đi qua **Switch** (L2) | Khi đi qua **Router** (L3) | Vì sao? | Bằng chứng cụ thể từ bảng 3.3 (Scenario B) & bảng 3.4 (Scenario C) |
| :--- | :-: | :-: | :--- | :--- |
| **`Source IP`** | **Giữ nguyên** | **Giữ nguyên** | Địa chỉ IP định danh **đầu cuối (end-to-end)** từ máy gửi đến máy nhận (không có NAT trong lab). | **Bảng 3.3**: cả 2 chặng (`PC-S1 → R1 Fa0/0` và `R1 Fa1/0 → PC-IT1`) đều giữ nguyên `192.168.21.4`.<br>**Bảng 3.4**: cả 4 hop (`Hop 1` → `Hop 4`) đều giữ nguyên `192.168.21.4`. |
| **`Destination IP`** | **Giữ nguyên** | **Giữ nguyên** | Router cần IP đích để tra bảng định tuyến ở mỗi chặng cho tới đúng máy đích. | **Bảng 3.3**: cả 2 chặng đều giữ nguyên `192.168.21.194`.<br>**Bảng 3.4**: cả 4 hop (`Hop 1` → `Hop 4`) đều giữ nguyên `192.168.21.130`. |
| **`Source MAC`** | **Giữ nguyên** | **THAY ĐỔI** | Switch chỉ chuyển tiếp khung L2; Router gỡ header Ethernet cũ và **đóng khung mới** với `Src MAC` là MAC cổng ra của router đó. | **Bảng 3.3**: chặng 1 `000D.BD7A.342B` → chặng 2 `0006.2A6D.A6E4`.<br>**Bảng 3.4**: Hop 1 `000D.BD7A.342B` → Hop 2 `0001.426A.E102` → Hop 3 `0090.2BE0.7C02` → Hop 4 `00D0.BC40.BD01`. |
| **`Destination MAC`** | **Giữ nguyên** | **THAY ĐỔI** | Router đặt `Dst MAC` của khung mới thành MAC của **hop kế tiếp** (router kế tiếp hoặc máy đích ở chặng cuối). | **Bảng 3.3**: chặng 1 `0001.426A.E101` → chặng 2 `0060.5C75.EC69`.<br>**Bảng 3.4**: Hop 1 `0001.426A.E101` → Hop 2 `0090.2BE0.7C01` → Hop 3 `00D0.BC40.BD02` → Hop 4 `0002.162D.DEE3`. |
| **`TTL`** | **Giữ nguyên** | **GIẢM ĐI 1** *(mỗi router)* | Switch không xử lý IP header; Router **giảm TTL đi 1** để chống vòng lặp định tuyến (routing loop). | **Bảng 3.3**: chặng 1 `128` → chặng 2 `127`.<br>**Bảng 3.4**: Hop 1 `128` → Hop 2 `127` → Hop 3 `126` → Hop 4 `125`. |

- **Đã đối chiếu chéo**: 100% giá trị trong bảng Kết luận Q7 khớp chính xác từng ký tự với `docs/notes/raw_tables.md`, ảnh chụp gốc `part3/` và `Report.pdf`.
