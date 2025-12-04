#!/usr/bin/env python3
"""
catpucchin.py
Map image luminance to a cappuccino-style palette.

Usage:
    python catpucchin.py INPUT_IMAGE [OUTPUT_IMAGE] [--strength 1.0] [--brightness 1.0]
"""

import argparse
import os
import sys

import numpy as np
from PIL import Image

# Default catpucchin palette (from lightest to darkest)
DEFAULT_PALETTE = [
    (245, 224, 220),  # rosewater
    (249, 226, 175),  # yellow
    (250, 179, 135),  # peach
    (203, 166, 247),  # mauve
    (137, 180, 250),  # blue
    (108, 112, 134),  # overlay0
    (69, 71, 90),  # surface1
    (49, 50, 68),  # surface0
    (30, 30, 46),  # base (darkest)
]


def hex_to_rgb(h):
    h = h.lstrip("#")
    return tuple(int(h[i : i + 2], 16) for i in (0, 2, 4))


def build_palette_array(palette):
    return np.array(palette, dtype=np.float32) / 255.0


def luminance_from_rgb(img):
    R = img[..., 0]
    G = img[..., 1]
    B = img[..., 2]
    return 0.299 * R + 0.587 * G + 0.114 * B


def map_luminance_to_palette(lum, palette_array):
    K = palette_array.shape[0]

    # invert so bright -> lightest colors
    pos = 1.0 - lum

    scaled = pos * (K - 1)
    idx0 = np.floor(scaled).astype(np.int32)
    idx1 = np.minimum(idx0 + 1, K - 1)
    t = (scaled - idx0)[..., None]

    c0 = palette_array[idx0]
    c1 = palette_array[idx1]
    return c0 * (1 - t) + c1 * t


def catpucchinize_image(img_pil, palette=DEFAULT_PALETTE, strength=1.0, brightness=1.0):
    if not (0 <= strength <= 1):
        raise ValueError("strength must be 0..1")

    img = img_pil.convert("RGBA")
    arr = np.asarray(img).astype(np.float32) / 255.0
    alpha = arr[..., 3:4]
    rgb = arr[..., :3]

    lum = luminance_from_rgb(rgb)

    # Apply brightness scaling
    lum = np.clip(lum * brightness, 0, 1)

    palette_arr = build_palette_array(palette)
    target_rgb = map_luminance_to_palette(lum, palette_arr)

    out_rgb = (1 - strength) * rgb + strength * target_rgb

    out = np.clip(np.concatenate([out_rgb, alpha], axis=-1) * 255, 0, 255).astype(
        np.uint8
    )
    return Image.fromarray(out, mode="RGBA")


def parse_args():
    p = argparse.ArgumentParser(
        description="Apply a catpucchin (cappuccino) color scheme to an image."
    )
    p.add_argument("--input", help="Input image path", default=None)
    p.add_argument(
        "output", nargs="?", help="Output image path (defaults to INPUT_catpucchin.png)"
    )
    p.add_argument(
        "--strength", type=float, default=1.0, help="Blending amount (default 1.0)"
    )
    p.add_argument(
        "--brightness",
        type=float,
        default=1.0,
        help="Brightness multiplier before palette mapping",
    )
    p.add_argument(
        "--preview", action="store_true", help="Show the output image after processing"
    )
    p.add_argument(
        "--palette", nargs="*", help="Optional hex palette (lightest→darkest)"
    )
    return p.parse_args()


def main(input):
    args = parse_args()
    args.input = input

    try:
        im = Image.open(args.input)
    except Exception as e:
        print(f"Failed to open input image: {e}", file=sys.stderr)
        sys.exit(2)

    # Auto output filename
    if args.output is None:
        base, _ = os.path.splitext(args.input)
        args.output = f"{base}_catpucchin.png"

    if args.palette:
        try:
            palette = [hex_to_rgb(h) for h in args.palette]
            if len(palette) < 2:
                raise ValueError("Need at least 2 colors")
        except Exception as e:
            print(f"Palette parse error: {e}", file=sys.stderr)
            sys.exit(3)
    else:
        palette = DEFAULT_PALETTE

    result = catpucchinize_image(
        im, palette=palette, strength=args.strength, brightness=args.brightness
    )

    try:
        result.save(args.output)
    except Exception as e:
        print(f"Failed to save output: {e}", file=sys.stderr)
        sys.exit(4)

    print(f"Saved catpucchin image to {args.output}")

    if args.preview:
        result.show()


if __name__ == "__main__":
    import os

    for file in os.listdir("./assets/emotions/"):
        main(os.path.join("./assets/emotions/", file))
