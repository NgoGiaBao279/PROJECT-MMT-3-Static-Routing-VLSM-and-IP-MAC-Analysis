# Phần 2: Trả Lời 5 Câu Hỏi (Có Bằng Chứng)

> **Phụ trách**: Vai B — Ngô Gia Bảo (`25127279`) | Nhánh `Design-&-Theory-Lead`  
> **Lưu ý**: Mỗi câu chiếm `0.25đ` và **bắt buộc kèm ảnh chụp đã highlight** trong `Report.pdf`.  
> **Trạng thái**: Hoàn thiện ~90% phần lý thuyết & phân tích; chỉ cần đối chiếu lại chi tiết nhỏ với ảnh của TV1 ở **Câu 3** và **Câu 4** trước khi chốt.

---

## Câu 1 (0.25đ)
> *Mỗi router cần bao nhiêu static route để mạng hội tụ? Vì sao R1 vẫn cần route đến link R2–R3 dù không có PC nào trên link này? (Gợi ý: thử ping cổng của R3 trên link đó từ PC-S1 khi thiếu route này.)*

### Trả lời
- **Số static route mỗi router cần**: Tổng toàn mạng có **7 subnet**. Mỗi router kết nối trực tiếp (`C` — Directly Connected) với **3 subnet** (2 LAN + 1 link `/30` đối với `R1`/`R3`, hoặc 1 LAN Server + 2 link `/30` đối với `R2`). Vì vậy, mỗi router cần đúng **4 static route** (`S`) để `show ip route` hiển thị đầy đủ cả 7 subnet:
  - **`R1`** (trực tiếp: `Sales`, `IT`, `Link R1–R2`): cần 4 route tới `Marketing` (`192.168.21.128/26`), `HR` (`192.168.21.224/28`), `Server` (`192.168.21.240/29`), và `Link R2–R3` (`192.168.21.252/30`) — tất cả qua next-hop `192.168.21.250` (`R2 Fa0/0`).
  - **`R2`** (trực tiếp: `Server`, `Link R1–R2`, `Link R2–R3`): cần 4 route tới `Sales` (`192.168.21.0/25`), `IT` (`192.168.21.192/27`) qua next-hop `192.168.21.249` (`R1 Fa0/1`), và `Marketing` (`192.168.21.128/26`), `HR` (`192.168.21.224/28`) qua next-hop `192.168.21.254` (`R3 Fa0/1`).
  - **`R3`** (trực tiếp: `Marketing`, `HR`, `Link R2–R3`): cần 4 route tới `Sales` (`192.168.21.0/25`), `IT` (`192.168.21.192/27`), `Server` (`192.168.21.240/29`), và `Link R1–R2` (`192.168.21.248/30`) — tất cả qua next-hop `192.168.21.253` (`R2 Fa0/1`).

- **Vì sao `R1` vẫn cần route tới link `R2–R3` (`192.168.21.252/30`) dù không có PC nào trên link này?**
  - Dù không có PC đầu cuối, trên link `R2–R3` vẫn tồn tại **2 địa chỉ IP thực tế của cổng router**: `R2 Fa0/1` (`192.168.21.253`) và `R3 Fa0/1` (`192.168.21.254`).
  - Nếu thiếu route tới `192.168.21.252/30` trên `R1`:
    1. Khi `PC-S1` `ping` tới cổng `R3 Fa0/1` (`192.168.21.254`), gói tin đi tới `R1` nhưng `R1` không có mục khớp trong bảng định tuyến nên lập tức **hủy gói (drop)** và trả về `Destination host unreachable` (hoặc timeout).
    2. Ngoài ra, khi `R3` gửi bản tin **ICMP** (ví dụ `ICMP Time Exceeded` trong lệnh `tracert` hoặc lỗi định tuyến) có địa chỉ nguồn là `192.168.21.254`, việc có route tới `192.168.21.252/30` đảm bảo khả năng kiểm tra/chẩn đoán (troubleshooting) thông suốt toàn mạng giữa `R1` và mọi cổng của `R3`.
  - **Bằng chứng đính kèm**: *(Chèn ảnh `p2_r1_route.png`, `p2_r2_route.png`, `p2_r3_route.png` và `p2_q1_ping_fail.png` — TV1 đã tạm xóa route `.252/30` trên `R1` rồi ping `192.168.21.254` từ `PC-S1` báo lỗi).*

---

## Câu 2 (0.25đ)
> *Nếu thay 2 route tới Sales và IT trên R2 bằng 1 route duy nhất `ip route 192.168.21.0 255.255.255.0 <next-hop R1>`, mạng có còn hoạt động đúng không? Gói tin đi tới Marketing và HR sẽ theo route nào? Giải thích bằng quy tắc Longest Prefix Match.*

### Trả lời
- **Kết luận**: Mạng **vẫn hoạt động đúng** cho việc truyền thông giữa tất cả các subnet hiện có (`Sales`, `IT`, `Marketing`, `HR`, `Server`, `Link R1–R2`, `Link R2–R3`).
- **Gói tin đi tới `Marketing` và `HR` theo route nào?**
  - Gói tới **`Marketing`** (`192.168.21.128/26`) **vẫn đi về phía `R3`** theo route `192.168.21.128/26` (next-hop `192.168.21.254`).
  - Gói tới **`HR`** (`192.168.21.224/28`) **vẫn đi về phía `R3`** theo route `192.168.21.224/28` (next-hop `192.168.21.254`).
- **Giải thích bằng quy tắc Longest Prefix Match (Khớp tiền tố dài nhất)**:
  - Khi router tra cứu bảng định tuyến, nếu địa chỉ IP đích khớp với **nhiều** route cùng lúc, router **luôn ưu tiên route có độ dài prefix (subnet mask) dài nhất / cụ thể nhất** (nhiều bit `1` nhất).
  - Xét một gói tin đích là `PC-M1` thuộc subnet `Marketing` (`192.168.21.128/26`):
    - Khớp route `192.168.21.0/24` (via `R1` — `192.168.21.249`) → độ dài prefix = **24 bit**.
    - Khớp route `192.168.21.128/26` (via `R3` — `192.168.21.254`) → độ dài prefix = **26 bit**.
    - Vì **`/26 > /24`**, `R2` chọn route `/26` đẩy sang `R3`.
  - Tương tự, gói tới `HR` khớp cả `/24` và **`/28`** ⇒ **`/28 > /24`** nên `R2` vẫn chọn route `/28` sang `R3`.
  - Các gói tới `Server` (`/29`), `Link R1–R2` (`/30`), `Link R2–R3` (`/30`) đều có route trực tiếp `C` với prefix `/29`, `/30` dài hơn `/24` nên không bị ảnh hưởng.
  - Chỉ các gói tới `Sales` (`/25`) và `IT` (`/27`) không khớp route cụ thể nào khác trên `R2` nên mới khớp route `/24` và đi đúng về `R1` (`192.168.21.249`).
- **Bằng chứng đính kèm**: *(Chèn ảnh `p2_r2_route.png` — highlight các prefix `/26`, `/28`, `/29`, `/30` cụ thể hơn `/24` trên bảng định tuyến `R2`.)*

---

## Câu 3 (0.25đ)
> *Thử gán cho cổng `Fa1/0` của R1 một địa chỉ IP cùng subnet với `Fa0/0`. Router báo gì? Vì sao hai cổng của cùng một router bắt buộc phải thuộc hai subnet khác nhau?*

### Trả lời
- **Thông báo lỗi trên Router `R1`**:
  - Khi gõ thử `ip address 192.168.21.2 255.255.255.128` trên `FastEthernet1/0` (trong khi `Fa0/0` đang dùng `192.168.21.1/25`), Cisco IOS **từ chối lệnh** và in ra thông báo:
    ```text
    % 192.168.21.0 overlaps with FastEthernet0/0
    ```
    *(Đối chiếu nguyên văn dòng báo lỗi trong ảnh `p2_q3_overlap.png` của TV1 để chắc chắn khớp từng ký tự.)*
- **Vì sao hai cổng của cùng một router phải thuộc hai subnet khác nhau?**
  1. Router hoạt động ở **Network Layer (Layer 3)** với chức năng **định tuyến giữa các mạng (broadcast domain) khác nhau**. Mỗi interface đại diện cho một subnet độc lập.
  2. Nếu hai interface của cùng một router mang địa chỉ thuộc cùng một subnet, **bảng định tuyến (routing table) sẽ bị mơ hồ (ambiguous)**: khi có gói tin gửi tới một host trong subnet đó, router không biết phải đẩy gói tin ra `Fa0/0` hay `Fa1/0` và không thể phát ARP Request chính xác vì hai cổng nằm trên hai miền broadcast vật lý tách biệt.
- **Bằng chứng đính kèm**: *(Chèn ảnh `p2_q3_overlap.png` — khoanh đỏ dòng `% ... overlaps with FastEthernet0/0`.)*

---

## Câu 4 (0.25đ)
> *Trong Simulation mode, lọc giao thức DHCP và bắt gói tin Discover trước và sau khi đi qua R1. `Source IP`, `Destination IP` và trường `giaddr` thay đổi như thế nào? DHCP Server quyết định chọn pool nào bằng cách nào?*

### Trả lời
- **Sự thay đổi của gói `DHCP Discover` khi đi qua `R1` (đã cấu hình `ip helper-address 192.168.21.242` trên `R1 Fa0/0`)**:

| Trường trong gói tin | Trước khi qua `R1` (`PC-S1 → R1 Fa0/0`) | Sau khi qua `R1` (`R1 Fa0/1 → R2 → DHCP-DNS`) | Giải thích |
| :--- | :--- | :--- | :--- |
| **`Source IP`** | `0.0.0.0` | `192.168.21.1` *(IP cổng `R1 Fa0/0` — đối chiếu lại ảnh `p2_q4_discover_after.png`)* | PC chưa có IP nên gửi từ `0.0.0.0`; `R1` đóng gói lại gửi đi với tư cách Relay Agent. |
| **`Destination IP`** | `255.255.255.255` *(Broadcast)* | `192.168.21.242` *(Unicast tới `DHCP-DNS`)* | Router không forward broadcast nên `R1` chuyển thành unicast tới địa chỉ trong `ip helper-address`. |
| **`giaddr`** *(Gateway IP Address)* | `0.0.0.0` | `192.168.21.1` *(IP cổng `R1 Fa0/0`)* | `R1` ghi IP cổng nhận được gói Discover vào trường `giaddr` để đánh dấu subnet gốc của client. |

- **Cách `DHCP-DNS` server chọn đúng pool để cấp IP**:
  - Khi nhận được gói DHCP Discover dạng unicast từ `R1`, máy chủ DHCP đọc trường **`giaddr`** (`192.168.21.1`).
  - Server so khớp giá trị `giaddr` này với dải mạng / `Default Gateway` của 4 pool đã cấu hình (`Sales`, `Marketing`, `IT`, `HR`).
  - Vì `192.168.21.1` khớp với subnet **`Sales` (`192.168.21.0/25`, gateway `192.168.21.1`)**, server lập tức lấy một địa chỉ IP còn trống trong pool **`Sales`** (từ `192.168.21.2` trở đi) để trả về `DHCP Offer` qua `R1` cho `PC-S1`.
- **Bằng chứng đính kèm**: *(Chèn ảnh `p2_q4_discover_before.png` và `p2_q4_discover_after.png` — highlight `SRC IP`, `DST IP`, `GIADDR`.)*

---

## Câu 5 (0.25đ)
> *Khi một PC mở `http://www.nhom21.lab`, những giao thức nào diễn ra, theo thứ tự nào, ở tầng nào và trên cổng nào (Kurose & Ross Ch. 2 & Ch. 3)?*

### Trả lời
Giả sử cache DNS và bảng ARP trên PC ban đầu đều trống, trình tự các giao thức diễn ra như sau:

| Bước | Giao thức / Thông điệp | Tầng (Layer) | Giao thức vận chuyển & Cổng (Port) | Mục đích |
| :-: | :--- | :--- | :--- | :--- |
| **1** | **ARP** *(Request / Reply)* | Link Layer (L2) | Không dùng port (chạy trực tiếp trong khung Ethernet, EtherType `0x0806`) | PC phân giải địa chỉ IP của **Default Gateway** (vd `192.168.21.1`) thành địa chỉ MAC để gửi gói tin ra khỏi LAN. |
| **2** | **DNS** *(Query / Response)* | Application Layer (L7) | **UDP**, Destination Port **`53`** (Source Port động / ephemeral) | PC hỏi máy chủ `DHCP-DNS` (`192.168.21.242`) để phân giải tên miền `www.nhom21.lab` → IP `192.168.21.243` (bản ghi `A`). |
| **3** | **TCP 3-Way Handshake** *(`SYN → SYN-ACK → ACK`)* | Transport Layer (L4) | **TCP**, Destination Port **`80`** (Source Port động / ephemeral) | Thiết lập kết nối tin cậy (connection-oriented) giữa PC và máy chủ `WEB` (`192.168.21.243`) trước khi truyền dữ liệu web. |
| **4** | **HTTP** *(`GET /` → `200 OK` + nội dung `index.html`)* | Application Layer (L7) | Chạy trên kết nối **TCP Port `80`** đã thiết lập | Trình duyệt gửi yêu cầu tải trang và máy chủ `WEB` trả về mã HTML hiển thị bảng thông tin 3 thành viên. |
| **5** | **TCP Teardown** *(`FIN / ACK`)* *(nếu không giữ keep-alive)* | Transport Layer (L4) | **TCP**, Port **`80`** | Đóng kết nối TCP sạch sẽ sau khi tải xong trang web. |

- *(Lưu ý: `ICMP` không tham gia vào quá trình mở trang web bình thường. Trên các hop giữa router nếu bảng ARP chưa có MAC của next-hop thì từng hop sẽ chạy thêm **ARP** cục bộ ở L2 trước khi chuyển tiếp gói IP.)*
- **Bằng chứng đính kèm**: *(Chèn ảnh `p2_dns_<lan>.png` và `p2_web_<lan>.png` minh chứng phân giải tên miền và tải thành công trang HTTP.)*
