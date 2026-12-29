# Phần 3: Trả Lời 7 Câu Hỏi & Kết Luận IP/MAC/TTL

> **Phụ trách**: Vai B — Ngô Gia Bảo (`25127279`) | Nhánh `Design-&-Theory-Lead`  
> **Trạng thái**: Đã soạn sẵn toàn bộ khung phân tích lý thuyết. Sau khi TV1 push `docs/notes/raw_tables.md` + ảnh gốc `part3/`, chỉ cần thay thế các ô `[ĐIỀN TỪ raw_tables.md]` bằng **giá trị thật 100%** để tránh mâu thuẫn dữ liệu.

---

## Tóm tắt Kịch bản A: Cùng subnet (`PC-S1` ping `PC-S2`)
- **Địa chỉ IP trong ARP Request**: `PC-S1` hỏi địa chỉ MAC tương ứng với IP **`[ĐIỀN IP DHCP PC-S2]`** (vì sau phép AND với mask `/25`, cả `PC-S1` và `PC-S2` đều thuộc subnet `192.168.21.0/25`).
- **Destination MAC của khung ICMP**: Là địa chỉ MAC của chính **`PC-S2`** (`[ĐIỀN MAC PC-S2]`).
- **Gói tin có đi qua `R1` không?**: **Không**. Khung Ethernet chỉ đi trực tiếp `PC-S1 → SW1 → PC-S2` ở tầng Link Layer (L2) trong cùng broadcast domain `Sales`. *(Xem ảnh: `p3_scenA_arp.png`, `p3_scenA_icmp.png`.)*

---

## Câu 1 (0.25đ)
> *Trong Scenario C (`PC-S1` ping `PC-M1`), `PC-S1` gửi ARP request cho IP của `PC-M1` hay của Gateway? Dựa trên cơ sở nào (gợi ý: phép AND giữa IP và subnet mask)?*

### Trả lời
- **`PC-S1` gửi ARP request cho IP của Default Gateway (`192.168.21.1`)**, **KHÔNG** gửi ARP request cho IP của `PC-M1`.
- **Cơ sở quyết định (phép toán AND bit giữa IP và Subnet Mask của `PC-S1` là `255.255.255.128` `/25`)**:
  - **IP của `PC-S1`**: `[ĐIỀN IP DHCP PC-S1]` *(dạng nhị phân octet cuối: `[ĐIỀN]`)*
    - `AND` Subnet Mask `255.255.255.128` (`11111111.11111111.11111111.10000000`)
    - ⇒ **Địa chỉ mạng của `PC-S1`**: **`192.168.21.0`**
  - **IP của `PC-M1`**: `[ĐIỀN IP DHCP PC-M1]` *(dạng nhị phân octet cuối: `[ĐIỀN]`)*
    - `AND` Subnet Mask `255.255.255.128` (`11111111.11111111.11111111.10000000`)
    - ⇒ **Địa chỉ mạng của `PC-M1`** *(theo góc nhìn của `PC-S1`)*: **`192.168.21.128`**
- **Kết luận**: Vì `192.168.21.0 ≠ 192.168.21.128`, `PC-S1` xác định `PC-M1` nằm ở **mạng con khác** nên không thể giao tiếp trực tiếp ở tầng L2; nó bắt buộc đóng gói khung gửi tới **Default Gateway (`192.168.21.1`)** và phát ARP Request hỏi MAC của `192.168.21.1`.

---

## Câu 2 (0.25đ)
> *Có bao nhiêu cặp ARP request/reply xảy ra trong lần ping đầu tiên, và trên những subnet nào? Vì sao gói đầu tiên thường báo `Request timed out` còn lần ping thứ hai thì không?*

### Trả lời
- **Số cặp ARP Request/Reply trong lần ping đầu tiên (khi mọi bảng ARP đã xóa sạch)**: Xảy ra tổng cộng **4 cặp ARP Request/Reply** *(kiểm chứng khớp số cặp thực tế trên `Lab.pkt`)*, lần lượt trên **4 subnet** dọc đường đi của gói tin:
  1. **Subnet `Sales` (`192.168.21.0/25`)**: `PC-S1` hỏi MAC của `R1 Fa0/0` (`192.168.21.1`).
  2. **Subnet `Link R1–R2` (`192.168.21.248/30`)**: `R1` hỏi MAC của `R2 Fa0/0` (`192.168.21.250`).
  3. **Subnet `Link R2–R3` (`192.168.21.252/30`)**: `R2` hỏi MAC của `R3 Fa0/1` (`192.168.21.254`).
  4. **Subnet `Marketing` (`192.168.21.128/26`)**: `R3` hỏi MAC của `PC-M1` (`[ĐIỀN IP DHCP PC-M1]`).
  - *(Chiều về không phát thêm ARP mới vì trên mỗi subnet hai đầu đã học sẵn MAC của nhau qua gói ARP Request/Reply chiều đi.)*
- **Vì sao gói ping đầu tiên thường báo `Request timed out` còn lần thứ hai thì không?**
  - Trước khi gửi được gói `ICMP Echo Request`, mỗi thiết bị (`PC-S1`, `R1`, `R2`, `R3`) phải tạm giữ gói IP để chờ hoàn tất quá trình **ARP Request/Reply** ở từng chặng. Tổng thời gian chờ phân giải ARP qua 4 subnet vượt quá thời gian chờ (timeout) của gói ping đầu tiên nên `PC-S1` báo `Request timed out` (hoặc trên Packet Tracer gói đầu có thể bị hủy trong lúc đợi ARP).
  - Sang **lần ping thứ hai**, toàn bộ địa chỉ MAC cần thiết đã được lưu sẵn trong **ARP Cache** của `PC-S1`, `R1`, `R2`, `R3` nên gói tin được đóng khung và chuyển tiếp ngay lập tức → trả về `Reply` thành công.

---

## Câu 3 (0.25đ)
> *Chạy `ping` ở Realtime mode, ghi lại giá trị `TTL` trong dòng Reply và giải thích con số đó.*

### Trả lời
- **Giá trị `TTL` ghi nhận trong dòng `Reply`**: **`[ĐIỀN TTL THẬT TỪ p3_q3_ping_ttl.png — dự kiến 125]`**.
- **Giải thích**:
  - Máy tính đích (`PC-M1`) trong Cisco Packet Tracer khởi tạo gói `ICMP Echo Reply` với giá trị **TTL mặc định = `128`**.
  - Trên đường quay về `PC-S1`, gói tin đi qua đúng **3 router** (`R3 → R2 → R1`). Mỗi router khi chuyển tiếp (forward) gói IP đều **giảm trường TTL đi `1` đơn vị** (`128 → 127 → 126 → 125`).
  - Do đó `PC-S1` nhận được dòng Reply với `TTL = 125` (nếu có khác số `128` gốc trên bản Packet Tracer đang chạy, sửa lại đúng theo ảnh `p3_q3_ping_ttl.png`).
- **Bằng chứng đính kèm**: *(Chèn ảnh `p3_q3_ping_ttl.png` — highlight `TTL=...`.)*

---

## Câu 4 (0.25đ)
> *Chạy `tracert` từ `PC-S1` tới `PC-M1`. Giải thích cách `tracert` dùng `TTL` và bản tin `ICMP Time Exceeded` để khám phá từng hop (Kurose Ch. 5).*

### Trả lời
- **Kết quả `tracert` ghi nhận từ `PC-S1` tới `PC-M1`** *(đối chiếu ảnh `p3_q4_tracert.png`)*:
  - Hop 1: `192.168.21.1` (`R1 Fa0/0`)
  - Hop 2: `192.168.21.250` (`R2 Fa0/0`)
  - Hop 3: `192.168.21.254` (`R3 Fa0/1`)
  - Hop 4: `[ĐIỀN IP DHCP PC-M1]` (`PC-M1`)
- **Cơ chế hoạt động (Kurose & Ross Ch. 5)**:
  - `tracert` gửi lần lượt các gói tin thăm dò với giá trị **TTL tăng dần `1, 2, 3, 4...`**:
    1. **TTL = 1**: Gói tới **`R1`**, `R1` giảm `TTL` về `0` → hủy gói và trả về bản tin **`ICMP Time Exceeded`** với địa chỉ nguồn là `192.168.21.1` → phát hiện Hop 1.
    2. **TTL = 2**: Gói qua `R1` (`TTL = 1`), tới **`R2`**, `R2` giảm `TTL` về `0` → trả về **`ICMP Time Exceeded`** từ `192.168.21.250` → phát hiện Hop 2.
    3. **TTL = 3**: Gói qua `R1`, `R2`, tới **`R3`**, `R3` giảm `TTL` về `0` → trả về **`ICMP Time Exceeded`** từ `192.168.21.254` → phát hiện Hop 3.
    4. **TTL = 4**: Gói đi qua cả 3 router và đến đích **`PC-M1`** → `PC-M1` trả về **`ICMP Echo Reply`** → `tracert` kết thúc.
- **Bằng chứng đính kèm**: *(Chèn ảnh `p3_q4_tracert.png` — highlight 4 hop.)*

---

## Câu 5 (0.25đ)
> *Sau Scenario C, chạy `show mac address-table` trên `SW1` và `show arp` trên `R2`. Mỗi bảng chứa những entry nào, và vì sao bảng ARP của `R2` không chứa địa chỉ MAC của `PC-S1`?*

### Trả lời
- **Các entry trong `show mac address-table` trên `SW1`** *(điền đúng theo ảnh `p3_q5_sw1_mac.png`)*:
  - Cổng `Fa0/1`: `[ĐIỀN MAC PC-S1]` (`PC-S1`)
  - Cổng `Fa0/24`: `[ĐIỀN MAC R1 Fa0/0]` (`R1 Fa0/0`)
  - *(Ghi thêm nếu có entry khác như `PC-S2`)*
- **Các entry trong `show arp` trên `R2`** *(điền đúng theo ảnh `p3_q5_r2_arp.png`)*:
  - `192.168.21.249` (`R1 Fa0/1`) → `[ĐIỀN MAC R1 Fa0/1]` (qua `Fa0/0`)
  - `192.168.21.250` (`R2 Fa0/0`) → `[ĐIỀN MAC R2 Fa0/0]` (`—`, interface của chính `R2`)
  - `192.168.21.253` (`R2 Fa0/1`) → `[ĐIỀN MAC R2 Fa0/1]` (`—`, interface của chính `R2`)
  - `192.168.21.254` (`R3 Fa0/1`) → `[ĐIỀN MAC R3 Fa0/1]` (qua `Fa0/1`)
  - `192.168.21.241` (`R2 Fa1/0`) → `[ĐIỀN MAC R2 Fa1/0]` (`—`, interface của chính `R2`)
- **Vì sao bảng ARP của `R2` KHÔNG chứa địa chỉ MAC của `PC-S1`?**
  - **ARP** là giao thức ở **tầng Link Layer (L2)**, chỉ có tác dụng trong phạm vi **một subnet / một broadcast domain** và **không đi qua router**.
  - Khi gói tin từ `PC-S1` tới `R2`, khung Ethernet đã được `R1` **đóng gói lại (re-encapsulate)** với `Source MAC = MAC(R1 Fa0/1)`. Do đó, `R2` chỉ thấy và học địa chỉ MAC của **next-hop nối trực tiếp** với nó (`R1 Fa0/1`), hoàn toàn không nhìn thấy MAC gốc của `PC-S1`.
- **Bằng chứng đính kèm**: *(Chèn ảnh `p3_q5_sw1_mac.png` và `p3_q5_r2_arp.png`.)*

---

## Câu 6 (0.25đ)
> *Trong Scenario B (`PC-S1` ping `PC-IT1`), `Destination MAC` của khung `PC-S1` gửi đi và `Source MAC` của khung giao cho `PC-IT1` có giống nhau không? Điều này cho thấy gì về địa chỉ MAC của các cổng router?*

### Trả lời
- **So sánh trực tiếp từ bảng 3.3 (Scenario B)**:
  - `Destination MAC` của chặng `PC-S1 → R1 Fa0/0`: **`[ĐIỀN MAC R1 Fa0/0]`**
  - `Source MAC` của chặng `R1 Fa1/0 → PC-IT1`: **`[ĐIỀN MAC R1 Fa1/0]`**
  - ⇒ Hai địa chỉ MAC này **KHÁC NHAU**.
- **Kết luận về địa chỉ MAC của router**:
  - **Mỗi cổng (interface) của router là một card/giao diện mạng độc lập thuộc một subnet riêng, nên có một địa chỉ MAC duy nhất riêng biệt** (router không dùng chung một địa chỉ MAC cho tất cả các cổng).
- **Bằng chứng đính kèm**: *(Chèn ảnh `p3_scenB_seg1.png` và `p3_scenB_seg2.png` — highlight `DEST ADDR` và `SRC ADDR`.)*

---

## Câu 7 — Kết luận (0.5đ)
> *Dựa trên dữ liệu từ cả 3 kịch bản, rút ra kết luận: khi một gói tin đi qua **switch** và qua **router**, `Source IP`, `Destination IP`, `Source MAC`, `Destination MAC` và `TTL` thay đổi hay giữ nguyên, thay đổi ở đâu và vì sao? **Mỗi nhận định phải trỏ vào các ô cụ thể trong bảng làm bằng chứng.***

### Kết luận tổng hợp

| Trường thông tin | Khi đi qua **Switch** (L2) | Khi đi qua **Router** (L3) | Vì sao? | Bằng chứng cụ thể từ bảng 3.3 & 3.4 |
| :--- | :-: | :-: | :--- | :--- |
| **`Source IP`** | **Giữ nguyên** | **Giữ nguyên** | Địa chỉ IP định danh **đầu cuối (end-to-end)** từ máy gửi đến máy nhận (không có NAT trong lab). | Bảng 3.3: cả 2 chặng đều là `[ĐIỀN IP PC-S1]`.<br>Bảng 3.4: từ Hop 1 → Hop 4 đều giữ nguyên `[ĐIỀN IP PC-S1]`. |
| **`Destination IP`** | **Giữ nguyên** | **Giữ nguyên** | Router cần IP đích để tra bảng định tuyến ở mỗi chặng cho tới đúng máy đích. | Bảng 3.3: cả 2 chặng đều là `[ĐIỀN IP PC-IT1]`.<br>Bảng 3.4: từ Hop 1 → Hop 4 đều giữ nguyên `[ĐIỀN IP PC-M1]`. |
| **`Source MAC`** | **Giữ nguyên** | **THAY ĐỔI** | Switch chỉ chuyển tiếp khung L2; Router gỡ header Ethernet cũ và **đóng khung mới** với `Src MAC` là MAC cổng ra của router đó. | Bảng 3.3: chặng 1 `[ĐIỀN MAC PC-S1]` → chặng 2 `[ĐIỀN MAC R1 Fa1/0]`.<br>Bảng 3.4: Hop 1 `[ĐIỀN]` → Hop 2 `[ĐIỀN]` → Hop 3 `[ĐIỀN]` → Hop 4 `[ĐIỀN]`. |
| **`Destination MAC`** | **Giữ nguyên** | **THAY ĐỔI** | Router đặt `Dst MAC` của khung mới thành MAC của **hop kế tiếp** (router kế tiếp hoặc máy đích ở chặng cuối). | Bảng 3.3: chặng 1 `[ĐIỀN MAC R1 Fa0/0]` → chặng 2 `[ĐIỀN MAC PC-IT1]`.<br>Bảng 3.4: Hop 1 `[ĐIỀN]` → Hop 2 `[ĐIỀN]` → Hop 3 `[ĐIỀN]` → Hop 4 `[ĐIỀN]`. |
| **`TTL`** | **Giữ nguyên** | **GIẢM ĐI 1** *(mỗi router)* | Switch không xử lý IP header; Router **giảm TTL đi 1** để chống vòng lặp định tuyến (routing loop). | Bảng 3.3: chặng 1 `[ĐIỀN TTL1]` → chặng 2 `[ĐIỀN TTL2]`.<br>Bảng 3.4: Hop 1 `[ĐIỀN]` → Hop 2 `[ĐIỀN]` → Hop 3 `[ĐIỀN]` → Hop 4 `[ĐIỀN]`. |

- **Lưu ý kiểm tra chéo cho TV2 & TV3 trước khi nộp**: Đảm bảo 100% giá trị trích dẫn trong bảng Kết luận Q7 **khớp từng ký tự** với bảng 3.3 và bảng 3.4 (lệch dữ liệu sẽ bị **`0 điểm` câu 7**).
