#!/usr/bin/env python3
"""
Batch cutout, dark-mode hair defringing, WebP export, rig measurement,
and circular IP favicon generator for stretchable-face-hero.

Usage:
  uv run --with pillow --with numpy python3 scripts/cutout_and_export.py \
    --input-dir ./raw_faces \
    --output-dir ./public/faces \
    --favicon-dir ./public \
    --disc-color "#2f4bf0" \
    --synthesize-left
"""

import argparse
import os
from collections import deque
from pathlib import Path
import numpy as np
from PIL import Image, ImageFilter, ImageDraw

EXPECTED_KEYS = [
    "base",
    "l_left",
    "l_right",
    "x_cross",
    "x_tongue",
    "x_shock",
    "x_laugh",
    "x_skeptic",
    "x_whistle",
    "x_smug",
    "x_dizzy",
    "g_grimace",
    "g_ouch",
    "g_squish",
]

IMAGE_EXTS = (".png", ".jpg", ".jpeg", ".webp")


def parse_hex_color(hex_str: str) -> tuple[int, int, int]:
    s = hex_str.strip().lstrip("#")
    if len(s) == 3:
        s = "".join(c * 2 for c in s)
    if len(s) != 6:
        raise ValueError(f"Invalid hex color: {hex_str}")
    return (int(s[0:2], 16), int(s[2:4], 16), int(s[4:6], 16))


def find_input_image(input_dir: Path, key: str) -> Path | None:
    for ext in IMAGE_EXTS:
        p = input_dir / f"{key}{ext}"
        if p.exists():
            return p
    return None


def remove_white_bg_and_defringe(img_rgb: Image.Image, white_thresh: float = 28.0) -> Image.Image:
    """
    Flood-fill pure/near-white background from the outer frame edges so interior
    white pixels (eye whites, teeth) are strictly preserved, then apply white
    color decontamination and subtle outer-rim tightening for dark backgrounds.
    """
    img_rgb = img_rgb.convert("RGB").resize((1024, 1024), Image.Resampling.LANCZOS)
    arr = np.asarray(img_rgb, dtype=np.float32)
    h, w, _ = arr.shape

    dist = np.sqrt(np.mean((255.0 - arr) ** 2, axis=2))
    bg_candidate = dist < white_thresh
    visited = np.zeros((h, w), dtype=bool)
    q: deque[tuple[int, int]] = deque()

    # Seed from top row and left/right borders
    for x in range(w):
        if bg_candidate[0, x] and not visited[0, x]:
            visited[0, x] = True
            q.append((0, x))
    for y in range(h):
        for x in (0, w - 1):
            if bg_candidate[y, x] and not visited[y, x]:
                visited[y, x] = True
                q.append((y, x))

    while q:
        y, x = q.popleft()
        for ny, nx in ((y - 1, x), (y + 1, x), (y, x - 1), (y, x + 1)):
            if 0 <= ny < h and 0 <= nx < w and not visited[ny, nx] and bg_candidate[ny, nx]:
                visited[ny, nx] = True
                q.append((ny, nx))

    bg_mask = Image.fromarray((visited * 255).astype(np.uint8), mode="L")
    bg_dilated = np.asarray(bg_mask.filter(ImageFilter.MaxFilter(5)), dtype=np.uint8) > 0
    edge_band = bg_dilated & (~visited)

    alpha = np.where(visited, 0.0, 1.0).astype(np.float32)
    soft = np.clip((dist - 18.0) / (70.0 - 18.0), 0.0, 1.0)
    alpha = np.where(edge_band, soft, alpha)

    alpha_img = Image.fromarray((alpha * 255).astype(np.uint8), mode="L").filter(
        ImageFilter.GaussianBlur(radius=0.6)
    )
    alpha = np.asarray(alpha_img, dtype=np.float32) / 255.0

    # Keep core interior strictly opaque
    bg_outer = np.asarray(bg_mask.filter(ImageFilter.MaxFilter(7)), dtype=np.uint8) > 0
    alpha = np.where(~bg_outer, 1.0, alpha)
    alpha = np.where(visited & (dist < 10.0), 0.0, alpha)

    # White color decontamination on semi-transparent boundary pixels
    rgb = arr.copy()
    semi = (alpha > 0.02) & (alpha < 0.98)
    a3 = alpha[:, :, None]
    decontam = np.clip((rgb - (1.0 - a3) * 255.0) / np.maximum(a3, 0.05), 0.0, 255.0)
    rgb = np.where(semi[:, :, None], decontam, rgb)

    # Subtle 1px outer-rim tightening + bright fringe suppression for dark themes
    a_u8 = Image.fromarray((np.clip(alpha, 0.0, 1.0) * 255).astype(np.uint8), mode="L")
    a_eroded = np.asarray(a_u8.filter(ImageFilter.MinFilter(3)), dtype=np.float32) / 255.0
    a_new = np.clip((alpha * 0.45 + a_eroded * 0.55 - 0.06) / 0.94, 0.0, 1.0)

    lum = rgb.mean(axis=2)
    fringe = (a_new > 0.0) & (a_new < 0.92) & (lum > 140.0)
    rgb = np.where(fringe[:, :, None], rgb * 0.35, rgb)
    rgb = np.where((a_new <= 0.01)[:, :, None], 0.0, rgb)

    rgba = np.dstack([np.clip(rgb, 0, 255), a_new * 255.0]).astype(np.uint8)
    return Image.fromarray(rgba, mode="RGBA")


def synthesize_l_left(base_img: Image.Image, l_right_img: Image.Image) -> Image.Image:
    """
    Create a pixel-aligned l_left by compositing horizontally flipped eye regions
    of l_right onto base with Gaussian feathering (preserves hair & outfit asymmetry).
    """
    base_rgb = base_img.convert("RGB").resize((1024, 1024), Image.Resampling.LANCZOS)
    right_rgb = l_right_img.convert("RGB").resize((1024, 1024), Image.Resampling.LANCZOS)
    flipped = right_rgb.transpose(Image.Transpose.FLIP_LEFT_RIGHT)

    m_arr = np.zeros((1024, 1024), dtype=np.uint8)
    m_arr[380:462, 342:462] = 255
    m_arr[380:462, 540:662] = 255
    mask = Image.fromarray(m_arr, mode="L").filter(ImageFilter.GaussianBlur(radius=8))
    return Image.composite(flipped, base_rgb, mask)


def generate_favicons(base_cutout: Image.Image, favicon_dir: Path, disc_hex: str) -> None:
    favicon_dir.mkdir(parents=True, exist_ok=True)
    rgb = parse_hex_color(disc_hex)
    size = 256

    canvas = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    mask = Image.new("L", (size, size), 0)
    draw = ImageDraw.Draw(mask)
    draw.ellipse((4, 4, size - 5, size - 5), fill=255)

    disc = Image.new("RGBA", (size, size), (*rgb, 255))
    w, h = base_cutout.size
    crop = base_cutout.crop((int(w * 0.14), int(h * 0.06), int(w * 0.86), int(h * 0.78))).resize(
        (size, size), Image.Resampling.LANCZOS
    )
    disc.alpha_composite(crop)
    canvas.paste(disc, (0, 0), mask)

    canvas.resize((180, 180), Image.Resampling.LANCZOS).save(favicon_dir / "apple-touch-icon.png")
    canvas.resize((128, 128), Image.Resampling.LANCZOS).save(favicon_dir / "favicon-ip.png")
    canvas.resize((64, 64), Image.Resampling.LANCZOS).save(favicon_dir / "favicon-64.png")
    canvas.save(favicon_dir / "favicon.ico", format="ICO", sizes=[(16, 16), (32, 32), (48, 48), (64, 64)])
    print(f"Generated favicons in {favicon_dir} (disc={disc_hex})")


def main() -> None:
    parser = argparse.ArgumentParser(description="Cut out and export 1024x1024 WebP faces for stretchable-face-hero.")
    parser.add_argument("--input-dir", required=True, type=Path, help="Directory containing raw base.jpg/png & expression images")
    parser.add_argument("--output-dir", required=True, type=Path, help="Output directory (e.g., public/faces)")
    parser.add_argument("--favicon-dir", type=Path, default=None, help="Optional directory to output circular favicons (e.g., public)")
    parser.add_argument("--disc-color", default="#2f4bf0", help="Hex color for favicon circular disc background")
    parser.add_argument("--synthesize-left", action="store_true", help="Synthesize l_left from mirrored l_right eye regions if l_left is missing")
    parser.add_argument("--white-thresh", type=float, default=28.0, help="Euclidean RGB distance threshold for white background flood-fill")
    args = parser.parse_args()

    base_path = find_input_image(args.input_dir, "base")
    if not base_path:
        raise FileNotFoundError(f"Required master image 'base.(png|jpg|jpeg|webp)' not found in {args.input_dir}")

    args.output_dir.mkdir(parents=True, exist_ok=True)
    raw_images: dict[str, Image.Image] = {}

    for key in EXPECTED_KEYS:
        p = find_input_image(args.input_dir, key)
        if p:
            raw_images[key] = Image.open(p)

    if "l_left" not in raw_images and args.synthesize_left and "l_right" in raw_images:
        print("Synthesizing l_left from base + mirrored l_right eyes...")
        raw_images["l_left"] = synthesize_l_left(raw_images["base"], raw_images["l_right"])

    base_cutout: Image.Image | None = None
    for key, img in raw_images.items():
        cut = remove_white_bg_and_defringe(img, white_thresh=args.white_thresh)
        out_path = args.output_dir / f"{key}.webp"
        cut.save(out_path, format="WEBP", quality=92, method=6)
        size_kb = out_path.stat().st_size // 1024
        print(f"Saved {key}.webp ({size_kb} KB)")

        if key == "base":
            base_cutout = cut
            a = np.asarray(cut)[:, :, 3]
            ys, xs = np.where(a > 128)
            print(f"BASE bbox: u=[{xs.min()/1024:.3f}, {xs.max()/1024:.3f}], v=[{ys.min()/1024:.3f}, {ys.max()/1024:.3f}]")
            bottom_xs = np.where(a[1020, :] > 128)[0]
            if len(bottom_xs):
                print(f"BASE bottom shoulders: u=[{bottom_xs.min()/1024:.3f}, {bottom_xs.max()/1024:.3f}]")

    missing = [k for k in EXPECTED_KEYS if k not in raw_images]
    if missing:
        print("Skipped missing optional expressions (remove from releaseFaces if unused):", ", ".join(missing))

    if args.favicon_dir and base_cutout is not None:
        generate_favicons(base_cutout, args.favicon_dir, args.disc_color)


if __name__ == "__main__":
    main()
