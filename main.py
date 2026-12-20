"""World's worst guard dog: a wordless snack-heist picture.

Pure-stdlib raster drawing: a dopey, proud guard dog cheerfully lifts a
tiny raccoon up to the cookie jar on the kitchen counter instead of
guarding the house. Writes /output/entry.png (1024x1024).
"""
import math
import os
import struct
import zlib

W = H = 1024
px = bytearray(W * H * 3)


def put(x, y, color):
    if 0 <= x < W and 0 <= y < H:
        i = (y * W + x) * 3
        px[i:i + 3] = bytes(color)


def rect(x0, y0, x1, y1, color):
    for y in range(max(0, y0), min(H, y1)):
        row = y * W * 3
        for x in range(max(0, x0), min(W, x1)):
            i = row + x * 3
            px[i:i + 3] = bytes(color)


def ellipse(cx, cy, rx, ry, color):
    for y in range(int(cy - ry), int(cy + ry) + 1):
        t = (y - cy) / ry
        if abs(t) > 1:
            continue
        dx = rx * math.sqrt(1 - t * t)
        for x in range(int(cx - dx), int(cx + dx) + 1):
            put(x, y, color)


def circle(cx, cy, r, color):
    ellipse(cx, cy, r, r, color)


def polygon(points, color):
    ys = [p[1] for p in points]
    for y in range(int(min(ys)), int(max(ys)) + 1):
        nodes = []
        for i in range(len(points)):
            x0, y0 = points[i]
            x1, y1 = points[(i + 1) % len(points)]
            if (y0 <= y < y1) or (y1 <= y < y0):
                nodes.append(x0 + (y - y0) * (x1 - x0) / (y1 - y0))
        nodes.sort()
        for i in range(0, len(nodes) - 1, 2):
            for x in range(int(nodes[i]), int(nodes[i + 1]) + 1):
                put(x, y, color)


def thick_line(x0, y0, x1, y1, width, color):
    steps = max(2, int(math.hypot(x1 - x0, y1 - y0)))
    for s in range(steps + 1):
        t = s / steps
        circle(x0 + (x1 - x0) * t, y0 + (y1 - y0) * t, width / 2, color)


def outline_ellipse(cx, cy, rx, ry, width, color):
    for a in range(0, 360):
        t = math.radians(a)
        circle(cx + rx * math.cos(t), cy + ry * math.sin(t), width / 2, color)


def cookie(cx, cy, r):
    circle(cx, cy, r, (196, 132, 66))
    circle(cx, cy, r - 4, (222, 166, 96))
    for dx, dy in ((-0.4, -0.2), (0.3, -0.45), (0.05, 0.25), (-0.25, 0.5), (0.5, 0.3)):
        circle(cx + dx * r, cy + dy * r, max(3, r * 0.16), (92, 54, 28))


def scene():
    # Kitchen wall, floor, window with night sky.
    rect(0, 0, W, 760, (250, 226, 183))
    rect(0, 760, W, H, (176, 118, 74))
    for x in range(0, W, 128):
        rect(x, 760, x + 6, H, (150, 96, 58))
    rect(70, 80, 330, 380, (70, 92, 140))
    rect(70, 80, 330, 380, (70, 92, 140))
    circle(262, 150, 34, (246, 238, 190))
    circle(246, 140, 30, (70, 92, 140))
    for sx, sy in ((120, 140), (170, 220), (110, 300), (290, 280), (210, 110)):
        circle(sx, sy, 6, (255, 248, 210))
    rect(190, 80, 210, 380, (120, 80, 50))
    rect(70, 218, 330, 238, (120, 80, 50))
    rect(58, 68, 342, 84, (120, 80, 50))
    rect(58, 376, 342, 392, (120, 80, 50))
    # Counter on the right with cabinets.
    rect(600, 560, W, 600, (140, 92, 58))
    rect(620, 600, W, 900, (96, 142, 150))
    rect(650, 640, 800, 860, (84, 128, 136))
    rect(830, 640, 980, 860, (84, 128, 136))
    circle(780, 750, 10, (240, 210, 130))
    circle(850, 750, 10, (240, 210, 130))
    # Open cookie jar on the counter, lid tipped beside it.
    rect(806, 396, 956, 562, (196, 226, 232))
    rect(806, 396, 956, 430, (150, 196, 206))
    cookie(852, 470, 34)
    cookie(912, 512, 30)
    cookie(848, 528, 26)
    ellipse(978, 548, 44, 16, (210, 84, 70))
    circle(978, 536, 12, (180, 60, 50))
    # Snack packets and crumbs spilling across the counter.
    polygon([(640, 500), (706, 486), (716, 556), (650, 562)], (232, 96, 80))
    polygon([(716, 512), (772, 500), (780, 558), (724, 560)], (88, 170, 110))
    for cx, cy in ((660, 576), (730, 584), (790, 572), (620, 590)):
        circle(cx, cy, 7, (196, 132, 66))
    # The guard dog: big, golden, standing tall and beaming with pride.
    thick_line(300, 820, 168, 700, 44, (214, 154, 84))   # wagging tail
    thick_line(300, 820, 150, 790, 40, (214, 154, 84))
    for a in (-30, 0, 30):  # wag motion arcs
        for t in range(0, 50, 4):
            ang = math.radians(150 + a + t)
            put(int(190 + 120 * math.cos(ang)), int(760 + 120 * math.sin(ang)), (150, 104, 60))
    ellipse(400, 700, 150, 190, (232, 176, 102))          # body
    ellipse(420, 740, 96, 140, (250, 222, 170))           # belly
    ellipse(330, 906, 78, 34, (214, 154, 84))             # feet
    ellipse(500, 906, 78, 34, (214, 154, 84))
    thick_line(360, 830, 336, 896, 56, (232, 176, 102))   # legs
    thick_line(478, 830, 492, 896, 56, (232, 176, 102))
    # Front legs stretched up, proudly boosting the raccoon.
    thick_line(500, 640, 668, 470, 52, (232, 176, 102))
    thick_line(470, 690, 640, 540, 52, (222, 164, 92))
    ellipse(676, 462, 40, 30, (250, 222, 170))            # paws
    ellipse(646, 536, 40, 30, (250, 222, 170))
    # Head: floppy ears, huge grin, tongue out, eyes up at the heist.
    ellipse(306, 420, 52, 110, (176, 116, 62))
    ellipse(540, 420, 52, 110, (176, 116, 62))
    circle(424, 420, 138, (238, 188, 112))
    ellipse(424, 486, 92, 66, (252, 230, 188))            # muzzle
    ellipse(424, 452, 34, 24, (70, 48, 44))               # nose
    polygon([(372, 512), (476, 512), (462, 586), (386, 586)], (120, 52, 52))  # open grin
    ellipse(424, 572, 34, 44, (240, 120, 140))            # tongue
    circle(362, 392, 26, (255, 255, 255))
    circle(486, 392, 26, (255, 255, 255))
    circle(372, 380, 13, (52, 38, 34))                    # pupils looking up-right
    circle(496, 380, 13, (52, 38, 34))
    circle(376, 375, 4, (255, 255, 255))
    circle(500, 375, 4, (255, 255, 255))
    thick_line(326, 344, 392, 330, 12, (150, 100, 56))    # delighted brows
    thick_line(456, 330, 522, 344, 12, (150, 100, 56))
    circle(320, 478, 26, (244, 168, 140))                 # blush
    circle(528, 478, 26, (244, 168, 140))
    rect(356, 574, 492, 606, (206, 64, 64))               # collar
    circle(424, 622, 18, (246, 206, 92))                  # tag
    # The tiny raccoon, perched on the dog's paws, raiding the jar.
    thick_line(612, 430, 540, 500, 34, (128, 128, 138))   # striped tail
    for t in (0.25, 0.5, 0.75):
        circle(612 + (540 - 612) * t, 430 + (500 - 430) * t, 19, (84, 84, 96))
    ellipse(688, 420, 74, 62, (150, 150, 160))            # body
    ellipse(700, 440, 46, 40, (214, 214, 220))            # belly
    thick_line(736, 396, 826, 420, 30, (150, 150, 160))   # arm into the jar
    thick_line(724, 452, 792, 500, 28, (140, 140, 150))   # other arm
    cookie(800, 508, 30)                                  # stolen cookie
    circle(652, 338, 56, (158, 158, 168))                 # head
    polygon([(612, 306), (600, 262), (642, 288)], (128, 128, 138))  # ears
    polygon([(692, 306), (704, 262), (662, 288)], (128, 128, 138))
    ellipse(652, 352, 48, 30, (70, 70, 82))               # mask
    circle(630, 346, 11, (255, 255, 255))
    circle(674, 346, 11, (255, 255, 255))
    circle(634, 346, 6, (40, 36, 40))
    circle(678, 346, 6, (40, 36, 40))
    ellipse(652, 382, 26, 18, (224, 224, 230))            # muzzle
    ellipse(652, 374, 10, 7, (52, 44, 48))
    thick_line(636, 392, 652, 400, 6, (52, 44, 48))       # smug smile
    thick_line(652, 400, 670, 390, 6, (52, 44, 48))
    # Falling cookies and crumbs mid-heist.
    cookie(560, 300, 26)
    cookie(760, 300, 22)
    cookie(600, 620, 24)
    for cx, cy in ((520, 380), (800, 350), (700, 620), (580, 520)):
        circle(cx, cy, 6, (196, 132, 66))


def write_png(path):
    raw = b"".join(b"\x00" + bytes(px[y * W * 3:(y + 1) * W * 3]) for y in range(H))

    def chunk(tag, data):
        body = tag + data
        return struct.pack(">I", len(data)) + body + struct.pack(">I", zlib.crc32(body))

    png = b"\x89PNG\r\n\x1a\n"
    png += chunk(b"IHDR", struct.pack(">IIBBBBB", W, H, 8, 2, 0, 0, 0))
    png += chunk(b"IDAT", zlib.compress(raw, 9))
    png += chunk(b"IEND", b"")
    with open(path, "wb") as fh:
        fh.write(png)


def main():
    scene()
    os.makedirs("/output", exist_ok=True)
    write_png("/output/entry.png")


if __name__ == "__main__":
    main()
