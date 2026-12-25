# 📊 Số Liệu Thật Thu Thập Từ Packet Tracer (`Lab.pkt`)

> **Phụ trách**: Vai A — Lê Minh Trí (`25127527`) | Nhánh `Packet-Tracer-Lead`  
> **Quy tắc**: Ghi **giá trị thật 100%** từ Packet Tracer (không ghi tên thiết bị trong bảng Hop).

---

## 1. Bảng kiểm tra Ping 15 ô (Part 2 Req 2 — Khi PC dùng IP tĩnh tạm)

| Ping from \ to | PC-S2 | PC-IT1 | PC-M1 | PC-HR1 | DHCP-DNS | WEB |
| :--- | :-: | :-: | :-: | :-: | :-: | :-: |
| **PC-S1** | | | | | | |
| **PC-IT1** | — | — | | | | |
| **PC-M2** | — | — | — | | | |
| **PC-HR1** | — | — | — | — | | |

---

## 2. Địa chỉ IP thật nhận từ DHCP (Part 2 Req 3)

| Thiết bị | LAN | IP nhận từ DHCP | Subnet Mask | Default Gateway | DNS Server |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `PC-S1` | Sales | | `255.255.255.128` | `192.168.21.1` | `192.168.21.242` |
| `PC-S2` | Sales | | `255.255.255.128` | `192.168.21.1` | `192.168.21.242` |
| `PC-IT1` | IT | | `255.255.255.224` | `192.168.21.193` | `192.168.21.242` |
| `PC-M1` | Marketing | | `255.255.255.192` | `192.168.21.129` | `192.168.21.242` |
| `PC-M2` | Marketing | | `255.255.255.192` | `192.168.21.129` | `192.168.21.242` |
| `PC-HR1` | HR | | `255.255.255.240` | `192.168.21.225` | `192.168.21.242` |

---

## 3. Bảng Địa chỉ MAC thật (Part 3.1 Preparation)

| Thiết bị / Cổng | Địa chỉ IP | Địa chỉ MAC thật |
| :--- | :--- | :--- |
| `R1 Fa0/0` | `192.168.21.1` | |
| `R1 Fa1/0` | `192.168.21.193` | |
| `R1 Fa0/1` | `192.168.21.249` | |
| `R2 Fa0/0` | `192.168.21.250` | |
| `R2 Fa0/1` | `192.168.21.253` | |
| `R2 Fa1/0` | `192.168.21.241` | |
| `R3 Fa0/0` | `192.168.21.129` | |
| `R3 Fa1/0` | `192.168.21.225` | |
| `R3 Fa0/1` | `192.168.21.254` | |
| `PC-S1` | *(IP DHCP)* | |
| `PC-S2` | *(IP DHCP)* | |
| `PC-IT1` | *(IP DHCP)* | |
| `PC-M1` | *(IP DHCP)* | |
| `PC-M2` | *(IP DHCP)* | |
| `PC-HR1` | *(IP DHCP)* | |

---

## 4. Bảng Scenario B: `PC-S1` ping `PC-IT1` (Part 3.3)

| Segment | Source MAC | Destination MAC | Source IP | Destination IP | TTL |
| :--- | :--- | :--- | :--- | :--- | :-: |
| `PC-S1 → R1 Fa0/0` | | | | | |
| `R1 Fa1/0 → PC-IT1` | | | | | |

---

## 5. Bảng Scenario C: `PC-S1` ping `PC-M1` — First ICMP Echo Request (Part 3.4)

| Hop | Source MAC | Destination MAC | Source IP | Destination IP | TTL |
| :--- | :--- | :--- | :--- | :--- | :-: |
| `1. PC-S1 → SW1 → R1 Fa0/0` | | | | | |
| `2. R1 Fa0/1 → R2 Fa0/0` | | | | | |
| `3. R2 Fa0/1 → R3 Fa0/1` | | | | | |
| `4. R3 Fa0/0 → SW3 → PC-M1` | | | | | |
