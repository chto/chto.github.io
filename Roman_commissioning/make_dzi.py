#!/usr/bin/env python3
"""Cut 'Full mosaic.png' into a Deep Zoom (DZI) tile pyramid for the zoom viewer.

    python3 make_dzi.py [quality] [out_dir]
    defaults: quality 92, out_dir mosaic/mosaic_files

Settings match the viewer in index.html: JPEG tiles, TileSize 510, Overlap 1,
transparent pixels filled with the page background (5, 7, 12).
Needs ~15 GB of RAM for the 44,130 x 39,829 source.
"""
import math, os, sys, time
from concurrent.futures import ThreadPoolExecutor
from PIL import Image

Image.MAX_IMAGE_PIXELS = None
HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "Full mosaic.png")
QUALITY = int(sys.argv[1]) if len(sys.argv) > 1 else 92
OUT = sys.argv[2] if len(sys.argv) > 2 else os.path.join(HERE, "mosaic", "mosaic_files")
TILE, OVERLAP, BG = 510, 1, (5, 7, 12)


def save_level(img, level):
    d = os.path.join(OUT, str(level)); os.makedirs(d, exist_ok=True)
    w, h = img.size
    jobs = []
    for col in range(math.ceil(w / TILE)):
        for row in range(math.ceil(h / TILE)):
            x0 = max(0, col * TILE - OVERLAP); x1 = min(w, (col + 1) * TILE + OVERLAP)
            y0 = max(0, row * TILE - OVERLAP); y1 = min(h, (row + 1) * TILE + OVERLAP)
            jobs.append((x0, y0, x1, y1, os.path.join(d, f"{col}_{row}.jpg")))
    def work(j):
        img.crop(j[:4]).save(j[4], "JPEG", quality=QUALITY, optimize=True)
    with ThreadPoolExecutor(max_workers=os.cpu_count()) as ex:
        list(ex.map(work, jobs))
    return len(jobs)


def main():
    t = time.time()
    src = Image.open(SRC); src.load()
    W, H = src.size
    img = Image.new("RGB", (W, H), BG)
    if src.mode in ("RGBA", "LA"):
        img.paste(src.convert("RGB"), mask=src.getchannel("A"))
    else:
        img.paste(src.convert("RGB"))
    del src
    top = math.ceil(math.log2(max(W, H)))
    print(f"{W}x{H}, levels 0..{top}, quality {QUALITY} -> {OUT}", flush=True)
    for level in range(top, -1, -1):
        n = save_level(img, level)
        print(f"level {level:2d}: {img.size[0]}x{img.size[1]}, {n} tiles  ({time.time() - t:.0f}s)", flush=True)
        if level:
            img = img.resize((math.ceil(img.size[0] / 2), math.ceil(img.size[1] / 2)), Image.LANCZOS)
    print("done", flush=True)


if __name__ == "__main__":
    main()
