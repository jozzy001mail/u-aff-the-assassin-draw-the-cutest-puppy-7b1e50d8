#!/usr/bin/env python3
"""Draw the Cutest Puppy: draw one cute puppy image with code.

Pure Python standard library only: the PNG is encoded by hand (zlib +
struct) and the puppy is drawn from filled circles, ellipses, polygons and
thick lines on a pixel buffer, so the program needs no Pillow, no fonts on
disk and no network. Running it twice writes byte-identical output.
"""

import os
import struct
import zlib

W, H = 1024, 1024

# ---------------------------------------------------------------- palette
SKY = (220, 239, 250)     # background sky
CLOUD = (255, 255, 255)
GRASS = (178, 222, 160)
FUR = (247, 227, 195)     # cream puppy fur
EAR = (139, 94, 60)       # floppy brown ears
EAR_DARK = (110, 72, 44)
PATCH = (176, 124, 78)    # brown patch over one eye
SNOUT = (255, 246, 232)
NOSE = (43, 33, 24)
TONGUE = (244, 143, 177)
TONGUE_DARK = (232, 93, 117)
COLLAR = (214, 48, 49)
TAG = (255, 196, 66)
EYE = (43, 33, 24)


class Canvas:
    def __init__(self, w, h, bg):
        self.w, self.h = w, h
        self.px = bytearray(bg * (w * h))

    def set(self, x, y, c):
        if 0 <= x < self.w and 0 <= y < self.h:
            i = (y * self.w + x) * 3
            self.px[i:i + 3] = bytes(c)

    def disc(self, cx, cy, r, c):
        for y in range(cy - r, cy + r + 1):
            if abs(y - cy) > r:
                continue
            dx = int((r * r - (y - cy) ** 2) ** 0.5)
            for x in range(cx - dx, cx + dx + 1):
                self.set(x, y, c)

    def ellipse(self, cx, cy, rx, ry, c):
        for y in range(cy - ry, cy + ry + 1):
            t = 1.0 - ((y - cy) / ry) ** 2
            dx = int(rx * (t ** 0.5)) if t > 0 else 0
            for x in range(cx - dx, cx + dx + 1):
                self.set(x, y, c)

    def poly(self, pts, c):
        ys = [p[1] for p in pts]
        for y in range(max(0, min(ys)), min(self.h - 1, max(ys)) + 1):
            xs = []
            n = len(pts)
            for i in range(n):
                x1, y1 = pts[i]
                x2, y2 = pts[(i + 1) % n]
                if (y1 <= y < y2) or (y2 <= y < y1):
                    xs.append(x1 + (y - y1) * (x2 - x1) / (y2 - y1))
            xs.sort()
            for k in range(0, len(xs) - 1, 2):
                for x in range(int(xs[k]), int(xs[k + 1]) + 1):
                    self.set(x, y, c)

    def thick_line(self, x1, y1, x2, y2, w, c):
        steps = max(abs(x2 - x1), abs(y2 - y1), 1) * 2
        for i in range(steps + 1):
            t = i / steps
            self.disc(int(x1 + (x2 - x1) * t), int(y1 + (y2 - y1) * t),
                      max(1, w // 2), c)


def png_bytes(c):
    raw = bytearray()
    for y in range(c.h):
        raw.append(0)
        raw += c.px[y * c.w * 3:(y + 1) * c.w * 3]

    def chunk(tag, data):
        out = struct.pack(">I", len(data)) + tag + data
        return out + struct.pack(">I", zlib.crc32(tag + data) & 0xFFFFFFFF)

    ihdr = struct.pack(">IIBBBBB", c.w, c.h, 8, 2, 0, 0, 0)
    return (b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", ihdr)
            + chunk(b"IDAT", zlib.compress(bytes(raw), 9))
            + chunk(b"IEND", b""))


def draw(c):
    # Sky, clouds, grass.
    for cx, cy, r in ((180, 150, 70), (830, 120, 84), (700, 240, 56)):
        c.disc(cx, cy, r, CLOUD)
        c.disc(cx + 60, cy + 12, int(r * 0.7), CLOUD)
        c.disc(cx - 60, cy + 14, int(r * 0.6), CLOUD)
    c.ellipse(512, 1060, 620, 150, GRASS)
    # Floppy ears (behind the head).
    c.ellipse(238, 520, 92, 210, EAR)
    c.ellipse(786, 520, 92, 210, EAR)
    c.ellipse(250, 560, 58, 150, EAR_DARK)
    c.ellipse(774, 560, 58, 150, EAR_DARK)
    # Head.
    c.disc(512, 540, 292, FUR)
    # Brown patch over the left eye.
    c.ellipse(402, 500, 96, 84, PATCH)
    # Eyes: big, round, glossy.
    for cx in (402, 622):
        c.ellipse(cx, 520, 62, 72, (255, 255, 255))
        c.disc(cx, 528, 33, EYE)
        c.disc(cx - 12, 506, 13, (255, 255, 255))
        c.disc(cx + 14, 542, 6, (255, 255, 255))
    # Snout, nose and happy open mouth with tongue.
    c.ellipse(512, 660, 150, 104, SNOUT)
    c.ellipse(512, 622, 62, 42, NOSE)
    c.disc(490, 610, 8, (255, 255, 255))
    c.ellipse(512, 716, 66, 56, TONGUE)
    c.ellipse(512, 700, 66, 40, (90, 40, 40))
    c.ellipse(512, 724, 52, 44, TONGUE)
    c.thick_line(512, 700, 512, 744, 5, TONGUE_DARK)
    # Blush.
    c.disc(330, 636, 26, (248, 175, 166))
    c.disc(694, 636, 26, (248, 175, 166))
    # Red collar with a gold tag.
    c.ellipse(512, 826, 200, 44, COLLAR)
    c.disc(512, 856, 32, TAG)
    c.disc(512, 856, 9, (120, 84, 50))
    # Two little front paws peeking up from the grass.
    for cx in (430, 594):
        c.disc(cx, 896, 44, FUR)
        c.thick_line(cx - 14, 872, cx - 14, 900, 4, EAR_DARK)
        c.thick_line(cx + 14, 872, cx + 14, 900, 4, EAR_DARK)


def main():
    if os.environ.get("OUTPUT_PATH"):
        path = os.environ["OUTPUT_PATH"]
        os.makedirs(os.path.dirname(path), exist_ok=True)
    else:
        out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.png")
    c = Canvas(W, H, SKY)
    draw(c)
    data = png_bytes(c)
    if len(data) > 1048576:
        raise SystemExit(f"entry.png is {len(data)} bytes; gate allows at most 1048576")
    with open(path, "wb") as f:
        f.write(data)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
