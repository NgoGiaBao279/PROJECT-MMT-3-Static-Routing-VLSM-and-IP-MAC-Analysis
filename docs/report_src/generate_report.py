#!/usr/bin/env python3
"""Generate Report.pdf (via Pillow 200-DPI A4 rendering) and Report.html for Project 3.

Reads live data from docs/notes/raw_tables.md when populated, embeds
highlighted screenshots from docs/screenshots_highlighted/ when present,
and renders clear placeholders for any pending TV1/TV2 evidence.
"""

from __future__ import annotations

import html
import re
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[2]
NOTES_DIR = ROOT / "docs" / "notes"
HIGHLIGHT_DIR = ROOT / "docs" / "screenshots_highlighted"
OUTPUT_PDF = ROOT / "submission" / "25127279_25127325_25127527" / "Report.pdf"
OUTPUT_HTML = ROOT / "docs" / "report_src" / "Report.html"

# A4 at 150 DPI (1240 x 1754 px) — crisp, fast, reasonable PDF file size
PAGE_W, PAGE_H = 1240, 1754
MARGIN_X = 95
MARGIN_TOP = 95
MARGIN_BOT = 95
CONTENT_W = PAGE_W - 2 * MARGIN_X

PRIMARY = (27, 54, 93)
ACCENT = (43, 108, 176)
LIGHT_BG = (240, 244, 248)
WARN_BG = (255, 248, 225)
WARN_BORDER = (217, 119, 6)
BORDER = (203, 213, 225)
CODE_BG = (248, 250, 252)
TEXT_DARK = (30, 41, 59)
TEXT_MUTED = (100, 116, 139)
WHITE = (255, 255, 255)


def load_fonts() -> dict[str, ImageFont.FreeTypeFont]:
    paths = {
        "tnr": "/System/Library/Fonts/Supplemental/Times New Roman.ttf",
        "tnr_b": "/System/Library/Fonts/Supplemental/Times New Roman Bold.ttf",
        "tnr_i": "/System/Library/Fonts/Supplemental/Times New Roman Italic.ttf",
        "arial": "/System/Library/Fonts/Supplemental/Arial.ttf",
        "arial_b": "/System/Library/Fonts/Supplemental/Arial Bold.ttf",
        "mono": "/System/Library/Fonts/Supplemental/Courier New.ttf",
    }
    sizes = {
        "title": ("arial_b", 34),
        "subtitle": ("arial", 22),
        "h1": ("arial_b", 26),
        "h2": ("arial_b", 22),
        "body": ("tnr", 20),
        "body_b": ("tnr_b", 20),
        "caption": ("tnr_i", 18),
        "th": ("arial_b", 17),
        "td": ("tnr", 17),
        "code": ("mono", 16),
        "footer": ("arial", 16),
        "warn_b": ("arial_b", 18),
        "warn": ("tnr", 17),
    }
    return {k: ImageFont.truetype(paths[p], sz) for k, (p, sz) in sizes.items()}


def text_w(draw: ImageDraw.ImageDraw, text: str, font: ImageFont.FreeTypeFont) -> int:
    if not text:
        return 0
    box = draw.textbbox((0, 0), text, font=font)
    return box[2] - box[0]


def wrap_lines(draw: ImageDraw.ImageDraw, text: str, font: ImageFont.FreeTypeFont, max_w: int) -> list[str]:
    out: list[str] = []
    for para in text.split("\n"):
        if not para.strip():
            out.append("")
            continue
        words = para.split(" ")
        cur = ""
        for w in words:
            cand = f"{cur} {w}".strip() if cur else w
            if text_w(draw, cand, font) <= max_w:
                cur = cand
            else:
                if cur:
                    out.append(cur)
                cur = w
        if cur:
            out.append(cur)
    return out


class PdfRenderer:
    """Multi-page A4 Pillow renderer + parallel HTML builder."""

    def __init__(self) -> None:
        self.fonts = load_fonts()
        self.pages: list[Image.Image] = []
        self.html_parts: list[str] = []
        self._new_canvas()

    def _new_canvas(self) -> None:
        im = Image.new("RGB", (PAGE_W, PAGE_H), WHITE)
        self.pages.append(im)
        self.draw = ImageDraw.Draw(im)
        self.y = MARGIN_TOP

    def _draw_footer(self, page_idx: int, im: Image.Image) -> None:
        d = ImageDraw.Draw(im)
        f = self.fonts["footer"]
        d.text((MARGIN_X, PAGE_H - 55), "Nhóm 21 (Team3p) — Project 3: Static Routing, VLSM & IP/MAC Analysis", fill=TEXT_MUTED, font=f)
        p_str = f"Trang {page_idx}"
        pw = text_w(d, p_str, f)
        d.text((PAGE_W - MARGIN_X - pw, PAGE_H - 55), p_str, fill=TEXT_MUTED, font=f)

    def new_page(self) -> None:
        self._new_canvas()
        self.html_parts.append("<hr class='page-break'/>")

    def ensure_space(self, h: int) -> None:
        if self.y + h > PAGE_H - MARGIN_BOT:
            self._new_canvas()

    def spacer(self, h: int) -> None:
        self.y += h

    def centered(self, text: str, font_key: str, color: tuple[int, int, int], space_after: int = 12) -> None:
        f = self.fonts[font_key]
        lines = wrap_lines(self.draw, text, f, CONTENT_W)
        lh = int(f.size * 1.35)
        self.ensure_space(len(lines) * lh + space_after)
        for line in lines:
            w = text_w(self.draw, line, f)
            self.draw.text(((PAGE_W - w) // 2, self.y), line, fill=color, font=f)
            self.y += lh
        self.y += space_after
        tag = "h1" if font_key == "title" else "p"
        self.html_parts.append(f"<{tag} class='center'>{html.escape(text)}</{tag}>")

    def h1(self, text: str) -> None:
        self.ensure_space(60)
        self.y += 12
        self.draw.text((MARGIN_X, self.y), text, fill=PRIMARY, font=self.fonts["h1"])
        self.y += 34
        self.draw.line([(MARGIN_X, self.y), (PAGE_W - MARGIN_X, self.y)], fill=ACCENT, width=2)
        self.y += 16
        self.html_parts.append(f"<h2>{html.escape(text)}</h2>")

    def h2(self, text: str) -> None:
        self.ensure_space(45)
        self.y += 8
        self.draw.text((MARGIN_X, self.y), text, fill=ACCENT, font=self.fonts["h2"])
        self.y += 30
        self.html_parts.append(f"<h3>{html.escape(text)}</h3>")

    def body(self, text: str) -> None:
        f = self.fonts["body"]
        lh = int(f.size * 1.4)
        lines = wrap_lines(self.draw, text, f, CONTENT_W)
        for line in lines:
            self.ensure_space(lh)
            self.draw.text((MARGIN_X, self.y), line, fill=TEXT_DARK, font=f)
            self.y += lh
        self.y += 8
        self.html_parts.append(f"<p>{html.escape(text).replace(chr(10), '<br/>')}</p>")

    def code_block(self, text: str) -> None:
        f = self.fonts["code"]
        lines = text.strip("\n").splitlines()
        lh = 21
        pad = 14
        bh = len(lines) * lh + 2 * pad
        self.ensure_space(bh + 14)
        self.draw.rectangle([MARGIN_X, self.y, PAGE_W - MARGIN_X, self.y + bh], fill=CODE_BG, outline=BORDER, width=1)
        cy = self.y + pad
        for line in lines:
            self.draw.text((MARGIN_X + 14, cy), line, fill=TEXT_DARK, font=f)
            cy += lh
        self.y += bh + 14
        self.html_parts.append(f"<pre>{html.escape(text.strip())}</pre>")

    def table(self, rows: list[list[str]], col_widths: list[int], center_cols: set[int] | None = None) -> None:
        if not rows:
            return
        center_cols = center_cols or set()
        pad_x, pad_y = 8, 8
        lh = 22

        def measure(r_idx: int, row: list[str]) -> tuple[list[list[str]], int]:
            f = self.fonts["th"] if r_idx == 0 else self.fonts["td"]
            wrapped = []
            max_l = 1
            for ci, cell in enumerate(row):
                ls = wrap_lines(self.draw, cell, f, max(col_widths[ci] - 2 * pad_x, 20)) or [""]
                wrapped.append(ls)
                max_l = max(max_l, len(ls))
            return wrapped, max_l * lh + 2 * pad_y

        def draw_row(r_idx: int, wrapped: list[list[str]], rh: int) -> None:
            bg = PRIMARY if r_idx == 0 else (WHITE if r_idx % 2 == 1 else LIGHT_BG)
            fg = WHITE if r_idx == 0 else TEXT_DARK
            f = self.fonts["th"] if r_idx == 0 else self.fonts["td"]
            x = MARGIN_X
            for ci, ls in enumerate(wrapped):
                cw = col_widths[ci]
                self.draw.rectangle([x, self.y, x + cw, self.y + rh], fill=bg, outline=BORDER, width=1)
                cy = self.y + pad_y
                for line in ls:
                    if r_idx == 0 or ci in center_cols:
                        lw = text_w(self.draw, line, f)
                        self.draw.text((x + (cw - lw) // 2, cy), line, fill=fg, font=f)
                    else:
                        self.draw.text((x + pad_x, cy), line, fill=fg, font=f)
                    cy += lh
                x += cw
            self.y += rh

        hw, hh = measure(0, rows[0])
        self.ensure_space(hh + 40)
        draw_row(0, hw, hh)
        for r_idx, row in enumerate(rows[1:], start=1):
            w_lines, rh = measure(r_idx, row)
            if self.y + rh > PAGE_H - MARGIN_BOT:
                self._new_canvas()
                draw_row(0, hw, hh)
            draw_row(r_idx, w_lines, rh)
        self.y += 16

        html_rows = ["<table>"]
        for r_idx, row in enumerate(rows):
            tag = "th" if r_idx == 0 else "td"
            cells = "".join(f"<{tag}>{html.escape(c)}</{tag}>" for c in row)
            html_rows.append(f"<tr>{cells}</tr>")
        html_rows.append("</table>")
        self.html_parts.append("\n".join(html_rows))

    def image_or_placeholder(self, filename: str, caption: str, highlight_note: str, max_h: int = 380) -> None:
        img_path = find_highlighted_image(filename)
        if img_path:
            with Image.open(img_path).convert("RGB") as im:
                iw, ih = im.size
                scale = min(CONTENT_W / iw, max_h / ih)
                nw, nh = int(iw * scale), int(ih * scale)
                resized = im.resize((nw, nh), Image.Resampling.LANCZOS)
            self.ensure_space(nh + 44)
            x = MARGIN_X + (CONTENT_W - nw) // 2
            self.pages[-1].paste(resized, (x, self.y))
            self.y += nh + 8
            self.html_parts.append(f"<figure><img src='../screenshots_highlighted/{img_path.name}' alt='{html.escape(caption)}'/><figcaption>{html.escape(caption)}</figcaption></figure>")
        else:
            bh = 82
            self.ensure_space(bh + 42)
            self.draw.rectangle([MARGIN_X, self.y, PAGE_W - MARGIN_X, self.y + bh], fill=WARN_BG, outline=WARN_BORDER, width=2)
            t1 = f"[CHỜ ẢNH ĐÃ HIGHLIGHT: {filename}]"
            t2 = f"Yêu cầu khoanh đỏ: {highlight_note}"
            w1 = text_w(self.draw, t1, self.fonts["warn_b"])
            w2 = text_w(self.draw, t2, self.fonts["warn"])
            self.draw.text(((PAGE_W - w1) // 2, self.y + 16), t1, fill=WARN_BORDER, font=self.fonts["warn_b"])
            self.draw.text(((PAGE_W - w2) // 2, self.y + 46), t2, fill=TEXT_DARK, font=self.fonts["warn"])
            self.y += bh + 8
            self.html_parts.append(f"<div class='placeholder'><b>{html.escape(t1)}</b><br/>{html.escape(t2)}</div>")

        cw = text_w(self.draw, caption, self.fonts["caption"])
        self.draw.text(((PAGE_W - cw) // 2, self.y), caption, fill=TEXT_MUTED, font=self.fonts["caption"])
        self.y += 30

    def save(self) -> None:
        for idx, page_im in enumerate(self.pages, start=1):
            if idx > 1:
                self._draw_footer(idx, page_im)
        OUTPUT_PDF.parent.mkdir(parents=True, exist_ok=True)
        self.pages[0].save(
            OUTPUT_PDF,
            "PDF",
            resolution=150.0,
            save_all=True,
            append_images=self.pages[1:],
        )
        html_doc = f"""<!DOCTYPE html>
<html lang="vi">
<head>
<meta charset="utf-8"/>
<title>PROJECT 3: Static Routing, VLSM and IP/MAC Analysis</title>
<style>
  body {{ font-family: "Times New Roman", serif; max-width: 900px; margin: 32px auto; color: #1e293b; line-height: 1.5; }}
  h1, h2, h3 {{ font-family: Arial, sans-serif; color: #1b365d; }}
  h2 {{ border-bottom: 2px solid #2b6cb0; padding-bottom: 4px; margin-top: 28px; }}
  h3 {{ color: #2b6cb0; }}
  .center {{ text-align: center; }}
  table {{ width: 100%; border-collapse: collapse; margin: 12px 0 18px; font-size: 14px; }}
  th {{ background: #1b365d; color: #fff; padding: 8px; border: 1px solid #cbd5e1; }}
  td {{ padding: 6px 8px; border: 1px solid #cbd5e1; }}
  tr:nth-child(even) td {{ background: #f0f4f8; }}
  pre {{ background: #f8fafc; border: 1px solid #cbd5e1; padding: 10px; font-size: 13px; overflow-x: auto; }}
  .placeholder {{ background: #fff8e1; border: 1px solid #d97706; color: #92400e; padding: 12px; text-align: center; margin: 10px 0; }}
  figcaption {{ text-align: center; font-style: italic; color: #64748b; margin-bottom: 14px; }}
  img {{ max-width: 100%; display: block; margin: 0 auto; }}
  .page-break {{ page-break-after: always; border: none; border-top: 1px dashed #cbd5e1; margin: 28px 0; }}
</style>
</head>
<body>
{"".join(self.html_parts)}
</body>
</html>"""
        OUTPUT_HTML.write_text(html_doc, encoding="utf-8")


def find_highlighted_image(filename: str) -> Path | None:
    if not HIGHLIGHT_DIR.exists():
        return None
    direct = HIGHLIGHT_DIR / filename
    if direct.exists():
        return direct
    for path in HIGHLIGHT_DIR.rglob(filename):
        if path.is_file():
            return path
    return None


def parse_markdown_tables(md_text: str) -> list[list[list[str]]]:
    tables: list[list[list[str]]] = []
    current: list[list[str]] = []
    for line in md_text.splitlines():
        stripped = line.strip()
        if stripped.startswith("|") and stripped.endswith("|"):
            cells = [c.strip().replace("`", "") for c in stripped[1:-1].split("|")]
            if all(re.fullmatch(r":?-+:?", c) for c in cells):
                continue
            current.append(cells)
        else:
            if current:
                tables.append(current)
                current = []
    if current:
        tables.append(current)
    return tables


def fill_empty(cell: str, placeholder: str = "[Chờ TV1]") -> str:
    return cell if cell.strip() else placeholder


def build_report() -> None:
    raw_tables_md = (NOTES_DIR / "raw_tables.md").read_text(encoding="utf-8")
    parsed_raw = parse_markdown_tables(raw_tables_md)
    ping_tbl = parsed_raw[0] if len(parsed_raw) > 0 else []
    dhcp_tbl = parsed_raw[1] if len(parsed_raw) > 1 else []
    mac_tbl = parsed_raw[2] if len(parsed_raw) > 2 else []
    scen_b_tbl = parsed_raw[3] if len(parsed_raw) > 3 else []
    scen_c_tbl = parsed_raw[4] if len(parsed_raw) > 4 else []

    r = PdfRenderer()

    # TRANG 1: TRANG BÌA CHUẨN HCMUS (khớp mẫu + logo + ThS. + bảng đóng góp + XX)
    d = r.draw
    d.rectangle([62, 62, PAGE_W - 62, PAGE_H - 62], outline=(0, 0, 0), width=3)
    d.rectangle([72, 72, PAGE_W - 72, PAGE_H - 72], outline=(0, 0, 0), width=1)
    r.y = 128
    r.centered("ĐẠI HỌC QUỐC GIA THÀNH PHỐ HỒ CHÍ MINH", "h2", (0, 0, 0), 8)
    r.centered("TRƯỜNG ĐẠI HỌC KHOA HỌC TỰ NHIÊN", "h2", (0, 0, 0), 8)
    r.centered("KHOA CÔNG NGHỆ THÔNG TIN", "warn_b", (0, 0, 0), 34)

    logo_path = ROOT / "docs" / "logo" / "hcmus-logo.png"
    if logo_path.exists():
        with Image.open(logo_path).convert("RGBA") as lim:
            bg = Image.new("RGB", lim.size, WHITE)
            bg.paste(lim, mask=lim.split()[3])
            crop = bg.crop((128, 158, 896, 792))
            lw = 270
            lh = int(crop.height * lw / crop.width)
            crop = crop.resize((lw, lh), Image.Resampling.LANCZOS)
            r.pages[-1].paste(crop, ((PAGE_W - lw) // 2, r.y))
            r.y += lh + 48

    f_cover_big = ImageFont.truetype("/System/Library/Fonts/Supplemental/Times New Roman Bold.ttf", 52)
    f_cover_sub = ImageFont.truetype("/System/Library/Fonts/Supplemental/Times New Roman.ttf", 30)
    f_cover_p3 = ImageFont.truetype("/System/Library/Fonts/Supplemental/Times New Roman Bold.ttf", 20)
    for text, fnt, gap in [
        ("BÁO CÁO ĐỒ ÁN", f_cover_big, 16),
        ("Mạng Máy Tính", f_cover_sub, 16),
        ("PROJECT 3: STATIC ROUTING, VLSM AND IP/MAC ANALYSIS", f_cover_p3, 12),
        ("—o0o—", f_cover_p3, 46),
    ]:
        tw = text_w(d, text, fnt)
        d.text(((PAGE_W - tw) // 2, r.y), text, fill=(0, 0, 0), font=fnt)
        r.y += fnt.size + gap

    r.centered("Giảng viên hướng dẫn:", "body_b", (0, 0, 0), 10)
    r.centered("ThS. Lê Ngọc Sơn", "body", (0, 0, 0), 6)
    r.centered("ThS. Nguyễn Thanh Quân", "body", (0, 0, 0), 38)

    r.centered("Sinh viên thực hiện & Tỷ lệ đóng góp:", "body_b", (0, 0, 0), 14)
    # Center the 3-column table inside the cover border
    tbl_w = [200, 320, 210]
    tx0 = (PAGE_W - sum(tbl_w)) // 2
    cover_rows = [
        ["Student ID", "Full name", "Contribution (%)"],
        ["25127279", "Ngô Gia Bảo", "34%"],
        ["25127325", "Đàng Minh Hạo", "33%"],
        ["25127527", "Lê Minh Trí", "33%"],
        ["Tổng", "", "100%"],
    ]
    row_h = 36
    for ri, row in enumerate(cover_rows):
        tx = tx0
        fnt = r.fonts["th"] if ri == 0 or ri == 4 else r.fonts["td"]
        bg = LIGHT_BG if ri == 0 else WHITE
        for ci, cell in enumerate(row):
            d.rectangle([tx, r.y, tx + tbl_w[ci], r.y + row_h], fill=bg, outline=(0, 0, 0), width=1)
            if ri == 0 or ci in (0, 2) or ri == 4:
                tw = text_w(d, cell, fnt)
                d.text((tx + (tbl_w[ci] - tw) // 2, r.y + 9), cell, fill=(0, 0, 0), font=fnt)
            else:
                d.text((tx + 12, r.y + 9), cell, fill=(0, 0, 0), font=fnt)
            tx += tbl_w[ci]
        r.y += row_h
    r.y += 12
    r.centered("(Khớp 100% với trang index.html trên máy chủ WEB: http://www.nhom21.lab)", "caption", TEXT_MUTED, 28)
    r.centered("Phép tính XX: 9 + 5 + 7 = 21  (từ chữ số cuối MSSV: 25127279, 25127325, 25127527)", "td", (0, 0, 0), 8)
    r.centered("Block IP nhóm: 192.168.21.0/24  |  Tên miền DNS / Web: www.nhom21.lab (192.168.21.243)", "td", (0, 0, 0), 10)

    city = "THÀNH PHỐ HỒ CHÍ MINH, 12/2026"
    tw = text_w(d, city, r.fonts["body_b"])
    d.text(((PAGE_W - tw) // 2, PAGE_H - 145), city, fill=(0, 0, 0), font=r.fonts["body_b"])
    r.new_page()

    # PHẦN 1
    r.h1("PHẦN 1: THIẾT KẾ ĐỊA CHỈ VLSM & SƠ ĐỒ MẠNG LOGICAL (2.0đ)")
    r.h2("1.1. Yêu cầu 1: Tính bit host (h) và Bảng quy hoạch VLSM (1.0đ)")
    r.body(
        "Từ block mạng 192.168.21.0/24, nhóm sắp xếp 7 subnet theo thứ tự số lượng host yêu cầu giảm dần và áp dụng công thức chọn số bit host h nhỏ nhất thỏa mãn 2^h - 2 >= Hosts needed, với Prefix = /(32 - h) và kích thước khối = 2^h:\n"
        "1. Sales (100 hosts): 2^7 - 2 = 126 >= 100 => h = 7, Prefix /25, Mask 255.255.255.128, kích thước 128.\n"
        "2. Marketing (50 hosts): 2^6 - 2 = 62 >= 50 => h = 6, Prefix /26, Mask 255.255.255.192, kích thước 64.\n"
        "3. IT (25 hosts): 2^5 - 2 = 30 >= 25 => h = 5, Prefix /27, Mask 255.255.255.224, kích thước 32.\n"
        "4. HR (12 hosts): 2^4 - 2 = 14 >= 12 => h = 4, Prefix /28, Mask 255.255.255.240, kích thước 16.\n"
        "5. Server (5 hosts): 2^3 - 2 = 6 >= 5 => h = 3, Prefix /29, Mask 255.255.255.248, kích thước 8.\n"
        "6. Link R1-R2 (2 hosts): 2^2 - 2 = 2 >= 2 => h = 2, Prefix /30, Mask 255.255.255.252, kích thước 4.\n"
        "7. Link R2-R3 (2 hosts): 2^2 - 2 = 2 >= 2 => h = 2, Prefix /30, Mask 255.255.255.252, kích thước 4.\n"
        "Tổng số địa chỉ đã cấp phát: 128 + 64 + 32 + 16 + 8 + 4 + 4 = 256 địa chỉ (vừa khít dải 192.168.21.0 - 192.168.21.255)."
    )
    r.table(
        [
            ["Subnet", "Hosts", "Prefix / Mask", "Network", "Host range (4 octet)", "Broadcast", "Gateway"],
            ["Sales", "100", "/25 (255.255.255.128)", "192.168.21.0", "192.168.21.1 - 192.168.21.126", "192.168.21.127", "192.168.21.1"],
            ["Marketing", "50", "/26 (255.255.255.192)", "192.168.21.128", "192.168.21.129 - 192.168.21.190", "192.168.21.191", "192.168.21.129"],
            ["IT", "25", "/27 (255.255.255.224)", "192.168.21.192", "192.168.21.193 - 192.168.21.222", "192.168.21.223", "192.168.21.193"],
            ["HR", "12", "/28 (255.255.255.240)", "192.168.21.224", "192.168.21.225 - 192.168.21.238", "192.168.21.239", "192.168.21.225"],
            ["Server", "5", "/29 (255.255.255.248)", "192.168.21.240", "192.168.21.241 - 192.168.21.246", "192.168.21.247", "192.168.21.241"],
            ["Link R1-R2", "2", "/30 (255.255.255.252)", "192.168.21.248", "192.168.21.249 - 192.168.21.250", "192.168.21.251", "—"],
            ["Link R2-R3", "2", "/30 (255.255.255.252)", "192.168.21.252", "192.168.21.253 - 192.168.21.254", "192.168.21.255", "—"],
        ],
        [105, 65, 175, 140, 285, 140, 140],
        {1},
    )

    r.h2("1.2. Yêu cầu 2: Sơ đồ mạng Logical & Module NM-1FE-TX (1.0đ)")
    r.body(
        "Mỗi router Cisco 2811 mặc định chỉ có 2 cổng FastEthernet (Fa0/0 và Fa0/1), trong khi mỗi router cần kết nối 3 subnet riêng biệt. "
        "Nhóm tắt nguồn từng router trong tab Physical, gắn thêm 1 module NM-1FE-TX để bổ sung cổng FastEthernet1/0, rồi bật lại nguồn. "
        "Cáp nối giữa các router (R1 Fa0/1 <-> R2 Fa0/0 và R2 Fa0/1 <-> R3 Fa0/1) dùng cáp Crossover; các kết nối Router-Switch và Switch-PC/Server dùng cáp Straight-through."
    )
    r.image_or_placeholder("p1_topology_full.png", "Hình 1.1: Sơ đồ mạng Logical hoàn chỉnh sau khi cập nhật nhãn IP DHCP của 6 PC.", "Khoanh đỏ nhãn 7 subnet, cổng R1-R3, và nhãn IP DHCP mới của 6 PC.")
    r.new_page()

    # PHẦN 2
    r.h1("PHẦN 2: CẤU HÌNH IP, STATIC ROUTING & DỊCH VỤ MẠNG (5.75đ)")
    r.h2("2.1. Bộ lệnh CLI cấu hình Router & Switch đã sử dụng")
    r.body("Switches (SW1 - SW5): Chỉ đặt hostname, giữ cấu hình mặc định (không VLAN, không IP).")
    r.code_block("enable\nconfigure terminal\nhostname SW1   ! Tuong tu cho SW2, SW3, SW4, SW5\nend\ncopy running-config startup-config")
    r.code_block(
        "! === R1 ===\nhostname R1\n"
        "interface FastEthernet0/0\n ip address 192.168.21.1 255.255.255.128\n ip helper-address 192.168.21.242\n no shutdown\n"
        "interface FastEthernet1/0\n ip address 192.168.21.193 255.255.255.224\n ip helper-address 192.168.21.242\n no shutdown\n"
        "interface FastEthernet0/1\n ip address 192.168.21.249 255.255.255.252\n no shutdown\n"
        "ip route 192.168.21.128 255.255.255.192 192.168.21.250\n"
        "ip route 192.168.21.224 255.255.255.240 192.168.21.250\n"
        "ip route 192.168.21.240 255.255.255.248 192.168.21.250\n"
        "ip route 192.168.21.252 255.255.255.252 192.168.21.250"
    )
    r.code_block(
        "! === R2 ===\nhostname R2\n"
        "interface FastEthernet0/0\n ip address 192.168.21.250 255.255.255.252\n no shutdown\n"
        "interface FastEthernet0/1\n ip address 192.168.21.253 255.255.255.252\n no shutdown\n"
        "interface FastEthernet1/0\n ip address 192.168.21.241 255.255.255.248\n no shutdown\n"
        "ip route 192.168.21.0 255.255.255.128 192.168.21.249\n"
        "ip route 192.168.21.192 255.255.255.224 192.168.21.249\n"
        "ip route 192.168.21.128 255.255.255.192 192.168.21.254\n"
        "ip route 192.168.21.224 255.255.255.240 192.168.21.254"
    )
    r.code_block(
        "! === R3 ===\nhostname R3\n"
        "interface FastEthernet0/0\n ip address 192.168.21.129 255.255.255.192\n ip helper-address 192.168.21.242\n no shutdown\n"
        "interface FastEthernet1/0\n ip address 192.168.21.225 255.255.255.240\n ip helper-address 192.168.21.242\n no shutdown\n"
        "interface FastEthernet0/1\n ip address 192.168.21.254 255.255.255.252\n no shutdown\n"
        "ip route 192.168.21.0 255.255.255.128 192.168.21.253\n"
        "ip route 192.168.21.192 255.255.255.224 192.168.21.253\n"
        "ip route 192.168.21.240 255.255.255.248 192.168.21.253\n"
        "ip route 192.168.21.248 255.255.255.252 192.168.21.253"
    )

    r.h2("2.2. Yêu cầu 1: Kiểm chứng giao diện Router (1.0đ)")
    for idx, rn in enumerate(["r1", "r2", "r3"], start=1):
        r.image_or_placeholder(f"p1_{rn}_brief.png", f"Hình 2.{idx}: Kết quả show ip interface brief trên {rn.upper()}.", "Khoanh đỏ FastEthernet1/0, cột IP-Address và trạng thái up / up.", max_h=280)

    r.h2("2.3. Yêu cầu 2: Định tuyến tĩnh & Bảng kiểm tra Ping 15 ô (1.5đ)")
    for idx, rn in enumerate(["r1", "r2", "r3"], start=4):
        r.image_or_placeholder(f"p2_{rn}_route.png", f"Hình 2.{idx}: Bảng định tuyến show ip route trên {rn.upper()} (đủ 7 subnet).", "Khoanh đỏ đủ 7 dòng subnet (3 C + 4 S) và không có 0.0.0.0/0.", max_h=280)
    if ping_tbl:
        f_ping = [[fill_empty(c) if row_i > 0 and ci > 0 else c for ci, c in enumerate(row)] for row_i, row in enumerate(ping_tbl)]
        r.table(f_ping, [160] + [148] * 6, {1, 2, 3, 4, 5, 6})

    r.h2("2.4. Yêu cầu 3: Dịch vụ DHCP Relay, DNS và Web (2.0đ)")
    r.image_or_placeholder("p2_helper_r1.png", "Hình 2.7a: Kiểm tra ip helper-address 192.168.21.242 trên R1.", "Khoanh đỏ 2 dòng ip helper-address 192.168.21.242.", max_h=240)
    r.image_or_placeholder("p2_helper_r3.png", "Hình 2.7b: Kiểm tra ip helper-address 192.168.21.242 trên R3.", "Khoanh đỏ 2 dòng ip helper-address 192.168.21.242.", max_h=240)
    if dhcp_tbl:
        f_dhcp = [[fill_empty(c) if row_i > 0 else c for c in row] for row_i, row in enumerate(dhcp_tbl)]
        r.table(f_dhcp, [130, 120, 200, 200, 200, 200], {0, 1})

    for lan, label in [("sales", "Sales (PC-S1)"), ("it", "IT (PC-IT1)"), ("marketing", "Marketing (PC-M1)"), ("hr", "HR (PC-HR1)")]:
        r.image_or_placeholder(f"p2_dhcp_{lan}.png", f"Kiểm chứng ipconfig /all — {label}.", "Khoanh đỏ IPv4, Mask, Gateway, DNS.", max_h=250)
        r.image_or_placeholder(f"p2_dns_{lan}.png", f"Kiểm chứng nslookup www.nhom21.lab — {label}.", "Khoanh đỏ www.nhom21.lab và 192.168.21.243.", max_h=250)
        r.image_or_placeholder(f"p2_web_{lan}.png", f"Kiểm chứng Web Browser — {label}.", "Khoanh đỏ URL và bảng 3 thành viên (100%).", max_h=250)

    r.h2("2.5. Trả lời 5 Câu hỏi Part 2 (1.25đ)")
    p2_qas = [
        ("Câu 1 (0.25đ)", "Mỗi router kết nối trực tiếp (C) với 3 subnet nên cần đúng 4 static route (S) để hiển thị đủ 7 subnet. Dù link R2-R3 (192.168.21.252/30) không có PC, trên đó vẫn có 2 IP thực tế (.253 và .254). Nếu thiếu route này trên R1, ping từ PC-S1 tới 192.168.21.254 sẽ bị R1 drop và các bản tin ICMP điều khiển/tracert từ R3 không thể định tuyến chuẩn xác.", "p2_q1_ping_fail.png", "Khoanh đỏ lỗi ping 192.168.21.254 khi tạm xóa route .252/30."),
        ("Câu 2 (0.25đ)", "Mạng vẫn hoạt động đúng. Gói tới Marketing (192.168.21.128/26) và HR (192.168.21.224/28) vẫn đi về R3 (next-hop 192.168.21.254) vì theo quy tắc Longest Prefix Match, router ưu tiên route có prefix dài nhất (/26 > /24 và /28 > /24). Chỉ gói thuộc Sales/IT mới khớp /24 đi về R1.", None, ""),
        ("Câu 3 (0.25đ)", "Router từ chối cấu hình và báo lỗi '% 192.168.21.0 overlaps with FastEthernet0/0'. Hai cổng cùng một router không thể cùng subnet vì mỗi cổng thuộc một broadcast domain vật lý riêng; nếu trùng subnet sẽ gây mơ hồ bảng định tuyến.", "p2_q3_overlap.png", "Khoanh đỏ dòng thông báo lỗi overlaps."),
        ("Câu 4 (0.25đ)", "Trước khi qua R1: Src IP = 0.0.0.0, Dst IP = 255.255.255.255, giaddr = 0.0.0.0. Sau khi qua R1 (nhờ ip helper-address 192.168.21.242): Src IP = 192.168.21.1, Dst IP = 192.168.21.242 (unicast), giaddr = 192.168.21.1. DHCP-DNS đọc giaddr (192.168.21.1) để khớp đúng pool Sales.", "p2_q4_discover_after.png", "Khoanh đỏ SRC IP, DST IP, GIADDR."),
        ("Câu 5 (0.25đ)", "Trình tự khi mở http://www.nhom21.lab (cache trống): (1) ARP (L2) tìm MAC Gateway; (2) DNS Query/Response (L7, UDP port 53) phân giải www.nhom21.lab -> 192.168.21.243; (3) TCP 3-Way Handshake (L4, TCP port 80); (4) HTTP GET / 200 OK (L7, TCP port 80); (5) TCP Teardown (FIN/ACK).", None, ""),
    ]
    for title, ans, img_name, note in p2_qas:
        r.body(f"{title}: {ans}")
        if img_name:
            r.image_or_placeholder(img_name, f"Bằng chứng {title}", note, max_h=250)
    r.new_page()

    # PHẦN 3
    r.h1("PHẦN 3: PHÂN TÍCH IP, MAC VÀ TTL QUA TỪNG CHẶNG (2.75đ)")
    r.h2("3.1. Chuẩn bị: Bảng địa chỉ MAC thật của Router & PC")
    if mac_tbl:
        f_mac = [[fill_empty(c) if row_i > 0 else c for c in row] for row_i, row in enumerate(mac_tbl)]
        r.table(f_mac, [270, 270, 510], {1, 2})

    r.h2("3.2. Scenario A: Cùng subnet (PC-S1 ping PC-S2)")
    r.body(
        "• IP trong ARP Request: PC-S1 hỏi MAC của 192.168.21.3 (PC-S2, cùng subnet 192.168.21.0/25).\n"
        "• Destination MAC của khung ICMP: Là MAC của chính PC-S2 (0090.0CC6.5E9D).\n"
        "• Có qua R1 không?: Không — khung Ethernet đi trực tiếp PC-S1 -> SW1 -> PC-S2 ở tầng L2."
    )
    r.image_or_placeholder("p3_scenA_arp.png", "Hình 3.1a: OSI Model / ARP Request trong Scenario A.", "Khoanh đỏ ARP Request L2 & IP.", max_h=260)
    r.image_or_placeholder("p3_scenA_icmp.png", "Hình 3.1b: PDU Details gói ICMP trong Scenario A.", "Khoanh đỏ SRC ADDR, DEST ADDR, SRC IP, DST IP, TTL.", max_h=260)

    r.h2("3.3. Scenario B: Qua 1 Router (PC-S1 ping PC-IT1) (0.35đ)")
    if scen_b_tbl:
        f_b = [[fill_empty(c) if row_i > 0 else c for c in row] for row_i, row in enumerate(scen_b_tbl)]
        r.table(f_b, [200, 195, 195, 185, 185, 90], {1, 2, 3, 4, 5})

    r.h2("3.4. Scenario C: Qua 3 Router (PC-S1 ping PC-M1 — First ICMP Echo Request) (0.40đ)")
    if scen_c_tbl:
        f_c = [[fill_empty(c) if row_i > 0 else c for c in row] for row_i, row in enumerate(scen_c_tbl)]
        r.table(f_c, [220, 190, 190, 180, 180, 90], {1, 2, 3, 4, 5})
    for hop_idx in range(1, 5):
        r.image_or_placeholder(f"p3_scenC_hop{hop_idx}.png", f"Hình 3.{hop_idx+1}: PDU Details Hop {hop_idx} trong Scenario C.", "Khoanh đỏ DEST ADDR, SRC ADDR, SRC IP, DST IP, TTL.", max_h=240)

    r.h2("3.5. Trả lời 7 Câu hỏi Part 3 & Kết luận (2.0đ)")
    p3_qas = [
        ("Câu 1 (0.25đ)", "PC-S1 gửi ARP request cho Default Gateway (192.168.21.1) vì khi AND IP của PC-S1 và PC-M1 với Subnet Mask 255.255.255.128 (/25), kết quả mạng khác nhau (192.168.21.0 != 192.168.21.128).", None, ""),
        ("Câu 2 (0.25đ)", "Trong lần ping đầu tiên (ARP cache trống), xảy ra 4 cặp ARP Request/Reply trên 4 subnet: Sales, Link R1-R2, Link R2-R3, Marketing. Gói đầu tiên thường báo Request timed out do thời gian chờ phân giải ARP qua 4 chặng; từ lần 2 trở đi thành công ngay.", None, ""),
        ("Câu 3 (0.25đ)", "Giá trị TTL ghi nhận trong Reply (Realtime mode): 125. Vì PC-M1 khởi tạo Reply với TTL = 128 và qua 3 router (R3, R2, R1), mỗi router giảm 1 nên còn 125.", "p3_q3_ping_ttl.png", "Khoanh đỏ giá trị TTL=125 trong dòng Reply."),
        ("Câu 4 (0.25đ)", "Lệnh tracert gửi gói thăm dò với TTL tăng dần (1, 2, 3, 4...). Mỗi router giảm TTL đi 1; khi TTL = 0, router hủy gói và trả về ICMP Time Exceeded kèm IP cổng vào, giúp khám phá từng hop.", "p3_q4_tracert.png", "Khoanh đỏ danh sách 4 hop tracert."),
        ("Câu 5 (0.25đ)", "Bảng MAC trên SW1 lưu ánh xạ (MAC <-> Port) của R1 Fa0/0 (Fa0/24), PC-S1 (Fa0/1), PC-S2 (Fa0/2). Bảng ARP trên R2 gồm 7 entry thuộc các subnet nối trực tiếp với R2 (3 cổng R2, DHCP-DNS .242, WEB .243, R1 Fa0/1 .249, R3 Fa0/1 .254), không chứa MAC của PC-S1 vì ARP không đi qua router.", "p3_q5_r2_arp.png", "Khoanh đỏ các entry MAC trong show arp trên R2."),
        ("Câu 6 (0.25đ)", "Trong Bảng 3.3, Destination MAC chặng 1 (R1 Fa0/0) khác Source MAC chặng 2 (R1 Fa1/0). Chứng tỏ mỗi interface router sở hữu một địa chỉ MAC độc lập riêng biệt.", None, ""),
    ]
    for title, ans, img_name, note in p3_qas:
        r.body(f"{title}: {ans}")
        if img_name:
            r.image_or_placeholder(img_name, f"Bằng chứng {title}", note, max_h=240)

    r.body("Câu 7 — Kết luận tổng hợp (0.5đ):")
    r.table(
        [
            ["Trường", "Qua Switch (L2)", "Qua Router (L3)", "Giải thích & Bằng chứng (Bảng 3.3 & 3.4)"],
            ["Source IP", "Giữ nguyên", "Giữ nguyên", "Định danh end-to-end (không NAT). Bảng 3.3 & 3.4: giữ nguyên 192.168.21.4 qua mọi chặng."],
            ["Destination IP", "Giữ nguyên", "Giữ nguyên", "Router dùng để tra bảng định tuyến. Bảng 3.3: 192.168.21.194; Bảng 3.4: 192.168.21.130 qua 4 hop."],
            ["Source MAC", "Giữ nguyên", "THAY ĐỔI", "Router đóng khung mới với Src MAC là MAC cổng ra. Bảng 3.3: 000D.BD7A.342B -> 0006.2A6D.A6E4; Bảng 3.4: đổi qua 4 hop."],
            ["Destination MAC", "Giữ nguyên", "THAY ĐỔI", "Router đặt Dst MAC là MAC hop kế tiếp. Bảng 3.3: 0001.426A.E101 -> 0060.5C75.EC69; Bảng 3.4: đổi qua 4 hop."],
            ["TTL", "Giữ nguyên", "GIẢM ĐI 1", "Chống routing loop. Bảng 3.3: 128 -> 127; Bảng 3.4: 128 -> 127 -> 126 -> 125."],
        ],
        [160, 150, 150, 590],
        {1, 2},
    )

    r.save()
    print(f"Generated {OUTPUT_PDF} ({len(r.pages)} pages) and {OUTPUT_HTML}")


if __name__ == "__main__":
    build_report()
