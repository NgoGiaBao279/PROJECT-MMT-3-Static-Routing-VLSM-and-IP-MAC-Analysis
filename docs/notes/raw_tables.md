# 📊 Số Liệu Thật Thu Thập Từ Packet Tracer (`Lab.pkt`)

> **Phụ trách**: Vai A — Lê Minh Trí (`25127527`) | Nhánh `Packet-Tracer-Lead`  
> **Quy tắc**: Ghi **giá trị thật 100%** từ Packet Tracer (không ghi tên thiết bị trong bảng Hop).

---

## 1. Bảng kiểm tra Ping 15 ô (Part 2 Req 2 — Khi PC dùng IP tĩnh tạm)

| Ping from \ to | PC-S2 | PC-IT1 | PC-M1 | PC-HR1 | DHCP-DNS | WEB |
| :--- | :-: | :-: | :-: | :-: | :-: | :-: |
| **PC-S1** | OK | OK | OK | OK | OK | OK |
| **PC-IT1** | — | — | OK | OK | OK | OK |
| **PC-M2** | — | — | — | OK | OK | OK |
| **PC-HR1** | — | — | — | — | OK | OK |

---

## 2. Địa chỉ IP thật nhận từ DHCP (Part 2 Req 3)

| Thiết bị | LAN | IP nhận từ DHCP | Subnet Mask | Default Gateway | DNS Server |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `PC-S1` | Sales | `192.168.21.4` | `255.255.255.128` | `192.168.21.1` | `192.168.21.242` |
| `PC-S2` | Sales | `192.168.21.3` | `255.255.255.128` | `192.168.21.1` | `192.168.21.242` |
| `PC-IT1` | IT | `192.168.21.194` | `255.255.255.224` | `192.168.21.193` | `192.168.21.242` |
| `PC-M1` | Marketing | `192.168.21.130` | `255.255.255.192` | `192.168.21.129` | `192.168.21.242` |
| `PC-M2` | Marketing | `192.168.21.131` | `255.255.255.192` | `192.168.21.129` | `192.168.21.242` |
| `PC-HR1` | HR | `192.168.21.226` | `255.255.255.240` | `192.168.21.225` | `192.168.21.242` |

---

## 3. Bảng Địa chỉ MAC thật (Part 3.1 Preparation)

| Thiết bị / Cổng | Địa chỉ IP | Địa chỉ MAC thật |
| :--- | :--- | :--- |
| `R1 Fa0/0` | `192.168.21.1` | `0001.426A.E101` |
| `R1 Fa1/0` | `192.168.21.193` | `0006.2A6D.A6E4` |
| `R1 Fa0/1` | `192.168.21.249` | `0001.426A.E102` |
| `R2 Fa0/0` | `192.168.21.250` | `0090.2BE0.7C01` |
| `R2 Fa0/1` | `192.168.21.253` | `0090.2BE0.7C02` |
| `R2 Fa1/0` | `192.168.21.241` | `0060.4792.1D96` |
| `R3 Fa0/0` | `192.168.21.129` | `00D0.BC40.BD01` |
| `R3 Fa1/0` | `192.168.21.225` | `000D.BDA6.6952` |
| `R3 Fa0/1` | `192.168.21.254` | `00D0.BC40.BD02` |
| `PC-S1` | `192.168.21.4` | `000D.BD7A.342B` |
| `PC-S2` | `192.168.21.3` | `0090.0CC6.5E9D` |
| `PC-IT1` | `192.168.21.194` | `0060.5C75.EC69` |
| `PC-M1` | `192.168.21.130` | `0002.162D.DEE3` |
| `PC-M2` | `192.168.21.131` | `0001.4301.2ECC` |
| `PC-HR1` | `192.168.21.226` | `0050.0FD8.0C74` |

---

## 4. Bảng Scenario B: `PC-S1` ping `PC-IT1` (Part 3.3)

| Segment | Source MAC | Destination MAC | Source IP | Destination IP | TTL |
| :--- | :--- | :--- | :--- | :--- | :-: |
| `PC-S1 → R1 Fa0/0` | `000D.BD7A.342B` | `0001.426A.E101` | `192.168.21.4` | `192.168.21.194` | `128` |
| `R1 Fa1/0 → PC-IT1` | `0006.2A6D.A6E4` | `0060.5C75.EC69` | `192.168.21.4` | `192.168.21.194` | `127` |

---

## 5. Bảng Scenario C: `PC-S1` ping `PC-M1` — First ICMP Echo Request (Part 3.4)

| Hop | Source MAC | Destination MAC | Source IP | Destination IP | TTL |
| :--- | :--- | :--- | :--- | :--- | :-: |
| `1. PC-S1 → SW1 → R1 Fa0/0` | `000D.BD7A.342B` | `0001.426A.E101` | `192.168.21.4` | `192.168.21.130` | `128` |
| `2. R1 Fa0/1 → R2 Fa0/0` | `0001.426A.E102` | `0090.2BE0.7C01` | `192.168.21.4` | `192.168.21.130` | `127` |
| `3. R2 Fa0/1 → R3 Fa0/1` | `0090.2BE0.7C02` | `00D0.BC40.BD02` | `192.168.21.4` | `192.168.21.130` | `126` |
| `4. R3 Fa0/0 → SW3 → PC-M1` | `00D0.BC40.BD01` | `0002.162D.DEE3` | `192.168.21.4` | `192.168.21.130` | `125` |

---

## 6. Part 2 Q4: DHCP Discover Before and After R1

| Capture point | Source IP | Destination IP | Relay Agent Address (`giaddr`) | UDP ports |
| :--- | :--- | :--- | :--- | :--- |
| Before R1, outbound from PC-S1 | `0.0.0.0` | `255.255.255.255` | `0.0.0.0` | `68 → 67` |
| After R1, inbound at R2 | `192.168.21.1` | `192.168.21.242` | `192.168.21.1` | `68 → 67` |
