# Phần 2: Trả Lời 5 Câu Hỏi (Có Bằng Chứng)

> **Phụ trách**: Vai B — Ngô Gia Bảo (`25127279`) | Nhánh `theory-analysis`  
> **Lưu ý**: Mỗi câu chiếm `0.25đ` và **phải có bằng chứng ảnh chụp đã highlight** đi kèm trong `Report.pdf`.

## Câu 1
> *Mỗi router cần bao nhiêu static route để mạng hội tụ? Vì sao R1 vẫn cần route đến link R2–R3 dù không có PC nào trên link này?*

- **Trả lời**: *(Điền lời giải chi tiết + dẫn chứng ảnh ping `192.168.21.254` từ `PC-S1` khi tạm xóa route R2–R3 trên R1)*

## Câu 2
> *Nếu thay 2 route tới Sales và IT trên R2 bằng 1 route `ip route 192.168.21.0 255.255.255.0 192.168.21.249`, mạng có hoạt động đúng không? Gói đi Marketing và HR theo route nào? Giải thích bằng Longest Prefix Match.*

- **Trả lời**: *(Điền lời giải chi tiết + dẫn chứng bảng `show ip route` trên R2)*

## Câu 3
> *Thử gán cho cổng `Fa1/0` của R1 một IP cùng subnet với `Fa0/0`. Router báo gì? Vì sao 2 cổng của cùng 1 router phải thuộc 2 subnet khác nhau?*

- **Trả lời**: *(Điền thông báo lỗi chính xác từ ảnh chụp của Vai A + giải thích)*

## Câu 4
> *Trong Simulation mode, lọc DHCP và bắt gói Discover trước và sau khi qua R1. `Source IP`, `Destination IP` và `giaddr` thay đổi thế nào? Server chọn pool bằng cách nào?*

- **Trả lời**: *(Điền so sánh trước/sau R1 kèm dẫn chứng ảnh PDU Details từ Vai A)*

## Câu 5
> *Khi một PC mở `http://www.nhom21.lab`, những giao thức nào diễn ra, theo thứ tự nào, ở tầng nào và trên cổng nào (Kurose Ch. 2 & Ch. 3)?*

- **Trả lời**: *(Trình bày theo thứ tự: ARP → DNS UDP 53 → TCP 3-way handshake port 80 → HTTP GET/Response)*
