#!/usr/bin/env python3
"""QA audit & submission packaging script for Project 3 (Vai C - Report & QA Lead).

Checks:
1. VLSM table IPv4 validity (4 octets, 0..255, no network/broadcast in Host range).
2. Submission Config/{Lab.pkt, R1.txt, R2.txt, R3.txt} & Report.pdf presence.
3. Router config files: hostname, 3 FastEthernet interfaces, 4 static routes,
   no 0.0.0.0/0, no RIP/OSPF, ip helper-address on R1 & R3.
4. raw_tables.md completeness (Ping 15 cells, 6 DHCP IPs, 15 MACs, Scenario B & C).
5. Highlighted screenshots coverage vs screenshots_raw/.
6. Optional --package flag to build and verify 25127279_25127325_25127527.zip.
"""

from __future__ import annotations

import argparse
import ipaddress
import re
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SUB_DIR = ROOT / "submission" / "25127279_25127325_25127527"
CONFIG_DIR = SUB_DIR / "Config"
RAW_DIR = ROOT / "docs" / "screenshots_raw"
HIGHLIGHT_DIR = ROOT / "docs" / "screenshots_highlighted"
NOTES_DIR = ROOT / "docs" / "notes"


def check_vlsm() -> list[str]:
    errors: list[str] = []
    vlsm_file = NOTES_DIR / "part1_vlsm.md"
    if not vlsm_file.exists():
        return ["Missing docs/notes/part1_vlsm.md"]

    text = vlsm_file.read_text(encoding="utf-8")
    for line in text.splitlines():
        if not line.strip().startswith("|") or "Network" in line or "---" in line:
            continue
        cells = [c.strip().replace("`", "") for c in line.strip()[1:-1].split("|")]
        if len(cells) < 7:
            continue
        subnet, _, mask_col, net_str, range_str, bcast_str, gw_str = cells[:7]
        ips = re.findall(r"\b\d+(?:\.\d+){3}\b", " ".join([net_str, range_str, bcast_str, gw_str]))
        for ip in ips:
            try:
                ipaddress.IPv4Address(ip)
            except ipaddress.AddressValueError:
                errors.append(f"VLSM [{subnet}]: invalid IPv4 '{ip}'")
        if net_str in range_str.split() or bcast_str in range_str.split():
            errors.append(f"VLSM [{subnet}]: Host range contains network/broadcast!")
    return errors


def check_configs() -> list[str]:
    issues: list[str] = []
    if not (CONFIG_DIR / "Lab.pkt").exists():
        issues.append("Missing Config/Lab.pkt (waiting for Vai A)")

    for r in ("R1", "R2", "R3"):
        txt = CONFIG_DIR / f"{r}.txt"
        if not txt.exists():
            issues.append(f"Missing Config/{r}.txt (waiting for Vai A)")
            continue
        content = txt.read_text(encoding="utf-8", errors="replace")
        if f"hostname {r}" not in content:
            issues.append(f"{r}.txt: missing 'hostname {r}'")
        for iface in ("FastEthernet0/0", "FastEthernet0/1", "FastEthernet1/0"):
            if iface not in content:
                issues.append(f"{r}.txt: missing {iface}")
        routes = re.findall(r"^ip route\s+", content, flags=re.MULTILINE)
        if len(routes) < 4:
            issues.append(f"{r}.txt: expected 4 static routes, found {len(routes)}")
        if "0.0.0.0 0.0.0.0" in content:
            issues.append(f"{r}.txt: FORBIDDEN default route 0.0.0.0/0 found!")
        if re.search(r"router\s+(rip|ospf|eigrp)", content, flags=re.IGNORECASE):
            issues.append(f"{r}.txt: FORBIDDEN dynamic routing protocol found!")
        if r in ("R1", "R3") and content.count("ip helper-address 192.168.21.242") < 2:
            issues.append(f"{r}.txt: expected 2 'ip helper-address 192.168.21.242' lines")
    return issues


def check_raw_tables() -> list[str]:
    issues: list[str] = []
    raw_file = NOTES_DIR / "raw_tables.md"
    if not raw_file.exists():
        return ["Missing docs/notes/raw_tables.md"]
    empty_cells = 0
    for line in raw_file.read_text(encoding="utf-8").splitlines():
        if line.strip().startswith("|") and "---" not in line:
            cells = [c.strip() for c in line.strip()[1:-1].split("|")]
            empty_cells += sum(1 for c in cells if c == "")
    if empty_cells > 0:
        issues.append(f"raw_tables.md: {empty_cells} empty cell(s) still waiting for Vai A data")
    return issues


def check_screenshots() -> list[str]:
    issues: list[str] = []
    raw_imgs = [p for p in RAW_DIR.rglob("*.png") if p.is_file()]
    if not raw_imgs:
        issues.append("docs/screenshots_raw/: no .png screenshots uploaded yet (waiting for Vai A)")
        return issues
    hl_names = {p.name for p in HIGHLIGHT_DIR.rglob("*.png") if p.is_file()}
    missing = [p.name for p in raw_imgs if p.name not in hl_names]
    if missing:
        issues.append(f"Missing highlighted screenshots ({len(missing)}): {', '.join(missing[:10])}")
    return issues


def package_zip() -> None:
    zip_path = ROOT / "submission" / "25127279_25127325_25127527.zip"
    with zipfile.ZipFile(zip_path, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        for file_path in sorted(SUB_DIR.rglob("*")):
            if file_path.is_file() and file_path.name != ".gitkeep":
                arcname = file_path.relative_to(ROOT / "submission")
                zf.write(file_path, arcname)
    print(f"Created {zip_path.relative_to(ROOT)}")
    with zipfile.ZipFile(zip_path, "r") as zf:
        print("Zip contents:")
        for name in zf.namelist():
            print(f"  - {name}")


def main() -> None:
    parser = argparse.ArgumentParser(description="QA audit for Project 3 submission.")
    parser.add_argument("--package", action="store_true", help="Create submission zip after audit")
    args = parser.parse_args()

    print("=== PROJECT 3 QA AUDIT ===")
    vlsm_errs = check_vlsm()
    cfg_errs = check_configs()
    tbl_errs = check_raw_tables()
    img_errs = check_screenshots()
    pdf_ok = (SUB_DIR / "Report.pdf").exists()

    print(f"[{'OK' if not vlsm_errs else 'FAIL'}] VLSM Table Check")
    for e in vlsm_errs:
        print(f"  - {e}")

    print(f"[{'OK' if pdf_ok else 'FAIL'}] Report.pdf Presence")

    for label, errs in [
        ("Config Files (Vai A)", cfg_errs),
        ("Raw Tables (Vai A)", tbl_errs),
        ("Highlighted Screenshots (Vai A -> Vai C)", img_errs),
    ]:
        status = "OK" if not errs else "PENDING/WARN"
        print(f"[{status}] {label}")
        for e in errs:
            print(f"  - {e}")

    if args.package:
        if cfg_errs or tbl_errs or img_errs or vlsm_errs or not pdf_ok:
            print("\n[WARN] Packaging anyway, but submission is NOT complete until all PENDING/FAIL items are resolved.")
        package_zip()


if __name__ == "__main__":
    main()
