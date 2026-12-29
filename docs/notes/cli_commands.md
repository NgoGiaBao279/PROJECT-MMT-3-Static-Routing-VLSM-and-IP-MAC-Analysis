# ⌨️ Bộ Lệnh CLI & Cấu Hình Chuẩn — Nhóm 21 (`192.168.21.0/24`)

> **Tác giả**: Vai B (`Design-&-Theory-Lead`) | **Người thực thi**: Vai A (`Packet-Tracer-Lead`)  
> **Lưu ý**: Không dùng `0.0.0.0/0` (default route), không dùng RIP/OSPF, không dùng VLAN.

---

## 1. Cấu hình Switches (`SW1` – `SW5`) — Chỉ đặt Hostname

```ios
enable
configure terminal
hostname SW1
end
copy running-config startup-config
```
*(Lặp lại tương tự với `SW2`, `SW3`, `SW4`, `SW5`.)*

---

## 2. Cấu hình Router `R1` (IP + Static Routes + DHCP Relay)

- `Fa0/0` → Sales (`192.168.21.1/25`)
- `Fa1/0` → IT (`192.168.21.193/27`) *(cổng trên module `NM-1FE-TX`)*
- `Fa0/1` → Link R1–R2 (`192.168.21.249/30`), next-hop sang R2 là `192.168.21.250`

```ios
enable
configure terminal
hostname R1

interface FastEthernet0/0
 ip address 192.168.21.1 255.255.255.128
 ip helper-address 192.168.21.242
 no shutdown
exit

interface FastEthernet1/0
 ip address 192.168.21.193 255.255.255.224
 ip helper-address 192.168.21.242
 no shutdown
exit

interface FastEthernet0/1
 ip address 192.168.21.249 255.255.255.252
 no shutdown
exit

! 4 Static Routes toi 4 subnet khong ket noi truc tiep (Marketing, HR, Server, Link R2-R3)
ip route 192.168.21.128 255.255.255.192 192.168.21.250
ip route 192.168.21.224 255.255.255.240 192.168.21.250
ip route 192.168.21.240 255.255.255.248 192.168.21.250
ip route 192.168.21.252 255.255.255.252 192.168.21.250

end
copy running-config startup-config
```

> **Lưu ý thứ tự làm bài**: Ở Part 2 Req 1–2, có thể chạy trước phần IP + `ip route` (chưa cần `ip helper-address`), test 15/15 ô Ping `OK`, rồi sang Req 3 mới thêm `ip helper-address 192.168.21.242` vào `Fa0/0` và `Fa1/0`.

---

## 3. Cấu hình Router `R2` (IP + Static Routes)

- `Fa0/0` → Link R1–R2 (`192.168.21.250/30`), next-hop sang R1 là `192.168.21.249`
- `Fa0/1` → Link R2–R3 (`192.168.21.253/30`), next-hop sang R3 là `192.168.21.254`
- `Fa1/0` → Server LAN (`192.168.21.241/29`) *(cổng trên module `NM-1FE-TX`)*

```ios
enable
configure terminal
hostname R2

interface FastEthernet0/0
 ip address 192.168.21.250 255.255.255.252
 no shutdown
exit

interface FastEthernet0/1
 ip address 192.168.21.253 255.255.255.252
 no shutdown
exit

interface FastEthernet1/0
 ip address 192.168.21.241 255.255.255.248
 no shutdown
exit

! 4 Static Routes toi 4 subnet khong ket noi truc tiep (Sales, IT qua R1; Marketing, HR qua R3)
ip route 192.168.21.0 255.255.255.128 192.168.21.249
ip route 192.168.21.192 255.255.255.224 192.168.21.249
ip route 192.168.21.128 255.255.255.192 192.168.21.254
ip route 192.168.21.224 255.255.255.240 192.168.21.254

end
copy running-config startup-config
```

---

## 4. Cấu hình Router `R3` (IP + Static Routes + DHCP Relay)

- `Fa0/0` → Marketing (`192.168.21.129/26`)
- `Fa1/0` → HR (`192.168.21.225/28`) *(cổng trên module `NM-1FE-TX`)*
- `Fa0/1` → Link R2–R3 (`192.168.21.254/30`), next-hop sang R2 là `192.168.21.253`

```ios
enable
configure terminal
hostname R3

interface FastEthernet0/0
 ip address 192.168.21.129 255.255.255.192
 ip helper-address 192.168.21.242
 no shutdown
exit

interface FastEthernet1/0
 ip address 192.168.21.225 255.255.255.240
 ip helper-address 192.168.21.242
 no shutdown
exit

interface FastEthernet0/1
 ip address 192.168.21.254 255.255.255.252
 no shutdown
exit

! 4 Static Routes toi 4 subnet khong ket noi truc tiep (Sales, IT, Server, Link R1-R2)
ip route 192.168.21.0 255.255.255.128 192.168.21.253
ip route 192.168.21.192 255.255.255.224 192.168.21.253
ip route 192.168.21.240 255.255.255.248 192.168.21.253
ip route 192.168.21.248 255.255.255.252 192.168.21.253

end
copy running-config startup-config
```

---

## 5. Cấu hình 2 Server & 6 PC tĩnh tạm (Req 1–2)

### 5.1. IP tĩnh 2 Server
| Server | IP Address | Subnet Mask | Default Gateway | DNS Server | Dịch vụ BẬT | Dịch vụ TẮT |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `DHCP-DNS` | `192.168.21.242` | `255.255.255.248` | `192.168.21.241` | `192.168.21.242` | DHCP, DNS | HTTP, HTTPS |
| `WEB` | `192.168.21.243` | `255.255.255.248` | `192.168.21.241` | `192.168.21.242` | HTTP | DHCP, DNS |

### 5.2. IP tĩnh tạm cho 6 PC (chỉ dùng để test Req 2, sau đó chuyển sang DHCP ở Req 3)
| PC | Subnet | IP tĩnh tạm | Subnet Mask | Default Gateway |
| :--- | :--- | :--- | :--- | :--- |
| `PC-S1` | Sales | `192.168.21.10` | `255.255.255.128` | `192.168.21.1` |
| `PC-S2` | Sales | `192.168.21.11` | `255.255.255.128` | `192.168.21.1` |
| `PC-IT1` | IT | `192.168.21.202` | `255.255.255.224` | `192.168.21.193` |
| `PC-M1` | Marketing | `192.168.21.138` | `255.255.255.192` | `192.168.21.129` |
| `PC-M2` | Marketing | `192.168.21.139` | `255.255.255.192` | `192.168.21.129` |
| `PC-HR1` | HR | `192.168.21.234` | `255.255.255.240` | `192.168.21.225` |

---

## 6. Cấu hình DHCP, DNS và Web (Part 2 Req 3)

### 6.1. 4 DHCP Pool trên `DHCP-DNS` (`192.168.21.242`)
| Pool Name | Default Gateway | DNS Server | Start IP Address | Subnet Mask | Max Users |
| :--- | :--- | :--- | :--- | :--- | :-: |
| `Sales` | `192.168.21.1` | `192.168.21.242` | `192.168.21.2` | `255.255.255.128` | `100` |
| `Marketing` | `192.168.21.129` | `192.168.21.242` | `192.168.21.130` | `255.255.255.192` | `50` |
| `IT` | `192.168.21.193` | `192.168.21.242` | `192.168.21.194` | `255.255.255.224` | `25` |
| `HR` | `192.168.21.225` | `192.168.21.242` | `192.168.21.226` | `255.255.255.240` | `12` |

### 6.2. DNS A Record trên `DHCP-DNS`
- **Name**: `www.nhom21.lab`
- **Type**: `A Record`
- **Address**: `192.168.21.243`

### 6.3. Nội dung `index.html` trên máy chủ `WEB` (`192.168.21.243`)
```html
<html>
<head>
  <title>Nhom 21 - MMT Project 3</title>
</head>
<body>
  <h2>Thong tin Nhom 21 - Project 3 (MMT)</h2>
  <table border="1" cellpadding="6" cellspacing="0">
    <tr>
      <th>Student ID</th>
      <th>Full name</th>
      <th>Contribution (%)</th>
    </tr>
    <tr>
      <td>25127279</td>
      <td>Ngo Gia Bao</td>
      <td>34%</td>
    </tr>
    <tr>
      <td>25127325</td>
      <td>Dang Minh Hao</td>
      <td>33%</td>
    </tr>
    <tr>
      <td>25127527</td>
      <td>Le Minh Tri</td>
      <td>33%</td>
    </tr>
  </table>
</body>
</html>
```

---

## 7. Lệnh Kiểm Tra & Chuẩn Bị Part 3

```ios
! Kiem tra tren Router
show ip interface brief
show ip route
show running-config | include ip route
show running-config | include helper
show interfaces fa0/0 | include address
show interfaces fa0/1 | include address
show interfaces fa1/0 | include address

! Xoa cache truoc khi do Part 3
clear arp-cache                    ! Tren Router
clear mac address-table dynamic    ! Tren Switch
```
```cmd
:: Tren PC
ipconfig /all
ipconfig /renew
nslookup www.nhom21.lab
arp -d
tracert <IP_PC-M1>
```
