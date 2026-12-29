#!/usr/bin/env python3
"""Highlight evidence fields on Packet Tracer screenshots with crisp red boxes.

Usage:
    python3 docs/report_src/highlight_tool.py <raw_image> <output_name> --box x1,y1,x2,y2 [--box ...]
    python3 docs/report_src/highlight_tool.py --batch docs/report_src/highlights.json

Example JSON format for --batch:
{
  "part1/p1_r1_brief.png": [
    {"box": [40, 120, 520, 165], "label": "Fa1/0 up/up"}
  ]
}
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[2]
RAW_DIR = ROOT / "docs" / "screenshots_raw"
OUT_DIR = ROOT / "docs" / "screenshots_highlighted"
RED = (229, 57, 53)


def draw_highlights(src: Path, dst: Path, specs: list[dict]) -> None:
    """Draw red bounding boxes and optional labels onto a copy of src."""
    dst.parent.mkdir(parents=True, exist_ok=True)
    with Image.open(src).convert("RGB") as im:
        draw = ImageDraw.Draw(im)
        font_path = "/System/Library/Fonts/Supplemental/Arial Bold.ttf"
        font = ImageFont.truetype(font_path, 16) if Path(font_path).exists() else ImageFont.load_default()
        for item in specs:
            x1, y1, x2, y2 = item["box"]
            w = int(item.get("width", 2))
            draw.rectangle([x1, y1, x2, y2], outline=RED, width=w)
            label = item.get("label")
            if label:
                bbox = draw.textbbox((x1, max(0, y1 - 24)), label, font=font)
                pad = 3
                draw.rectangle([bbox[0] - pad, bbox[1] - pad, bbox[2] + pad, bbox[3] + pad], fill=RED)
                draw.text((x1, max(0, y1 - 24)), label, fill=(255, 255, 255), font=font)
        im.save(dst)
    print(f"Saved highlighted image: {dst.relative_to(ROOT)}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Highlight Packet Tracer screenshots.")
    parser.add_argument("raw_image", nargs="?", help="Path to raw image (or relative to docs/screenshots_raw)")
    parser.add_argument("output_name", nargs="?", help="Output filename inside docs/screenshots_highlighted/")
    parser.add_argument("--box", action="append", default=[], help="Bounding box x1,y1,x2,y2")
    parser.add_argument("--label", action="append", default=[], help="Optional label for each box")
    parser.add_argument("--batch", help="Path to JSON batch specification")
    args = parser.parse_args()

    if args.batch:
        config = json.loads(Path(args.batch).read_text(encoding="utf-8"))
        for rel_path, specs in config.items():
            src = RAW_DIR / rel_path
            if not src.exists():
                print(f"[SKIP] Missing raw image: {src}")
                continue
            dst = OUT_DIR / Path(rel_path).name
            draw_highlights(src, dst, specs)
        return

    if not args.raw_image or not args.output_name or not args.box:
        parser.error("Provide --batch <json> OR <raw_image> <output_name> --box x1,y1,x2,y2")

    src = Path(args.raw_image)
    if not src.exists():
        src = RAW_DIR / args.raw_image
    if not src.exists():
        raise FileNotFoundError(f"Raw image not found: {args.raw_image}")

    specs = []
    for idx, b in enumerate(args.box):
        coords = [int(v.strip()) for v in b.split(",")]
        if len(coords) != 4:
            raise ValueError(f"Invalid --box '{b}', expected x1,y1,x2,y2")
        label = args.label[idx] if idx < len(args.label) else None
        specs.append({"box": coords, "label": label})

    draw_highlights(src, OUT_DIR / args.output_name, specs)


if __name__ == "__main__":
    main()
