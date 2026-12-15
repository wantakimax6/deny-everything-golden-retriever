#!/usr/bin/env python3
"""Deny Everything — editorial cartoon drawn deterministically with Pillow.

A golden retriever sits proudly, chin high, on the white fluff volcano of a
sofa cushion that has plainly exploded, and denies all knowledge of it.
Rendered at 3x and downscaled to a crisp 1024x1024 PNG.
"""
import math
import os
import random

from PIL import Image, ImageDraw, ImageFont

SS = 3
W = H = 1024
INK = (43, 32, 28)
WALL = (246, 226, 190)
WALL_D = (238, 210, 164)
FLOOR = (178, 116, 78)
FLOOR_D = (150, 94, 60)
RUG = (196, 74, 62)
RUG_D = (164, 54, 48)
SOFA = (22, 105, 122)
SOFA_D = (14, 76, 92)
SOFA_L = (38, 133, 150)
CUSHION = (240, 178, 84)      # the doomed cushion: warm mustard
CUSHION_D = (205, 140, 52)
FLUFF = (255, 253, 248)
FLUFF_S = (228, 224, 214)
GOLD = (232, 164, 72)
GOLD_D = (196, 124, 44)
GOLD_L = (248, 196, 110)
CREAM = (255, 238, 205)
PINK = (240, 130, 130)


def font(size, bold=True):
    names = [
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold
        else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
        "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf" if bold
        else "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf",
    ]
    for p in names:
        if os.path.exists(p):
            return ImageFont.truetype(p, size * SS)
    return ImageFont.load_default(size=size * SS)


class C:
    """Canvas wrapper: all coordinates in final-image pixels."""
    def __init__(self):
        self.img = Image.new("RGB", (W * SS, H * SS), WALL)
        self.d = ImageDraw.Draw(self.img, "RGBA")

    def box(self, b):
        return [v * SS for v in b]

    def pts(self, p):
        return [(x * SS, y * SS) for x, y in p]

    def ell(self, b, fill, outline=None, w=5):
        self.d.ellipse(self.box(b), fill=fill,
                       outline=outline, width=int(w * SS) if outline else 1)

    def rrect(self, b, r, fill, outline=None, w=5):
        self.d.rounded_rectangle(self.box(b), radius=r * SS, fill=fill,
                                 outline=outline, width=int(w * SS) if outline else 1)

    def poly(self, p, fill, outline=None, w=5, joint="curve"):
        self.d.polygon(self.pts(p), fill=fill)
        if outline:
            self.d.line(self.pts(p) + [self.pts(p)[0]], fill=outline,
                        width=int(w * SS), joint=joint)

    def line(self, p, fill=INK, w=5):
        self.d.line(self.pts(p), fill=fill, width=int(w * SS), joint="curve")

    def arc(self, b, a0, a1, fill=INK, w=6):
        self.d.arc(self.box(b), a0, a1, fill=fill, width=int(w * SS))

    def text(self, xy, s, fnt, fill=INK, anchor="mm", spacing=6):
        self.d.multiline_text((xy[0] * SS, xy[1] * SS), s, font=fnt, fill=fill,
                              anchor=anchor, align="center", spacing=spacing * SS)


def blob(c, cx, cy, r, fill=FLUFF, outline=INK, w=4, seed=1, squash=0.78):
    """One cloud-like puff of cushion stuffing."""
    rnd = random.Random(seed)
    pts = []
    n = 26
    for i in range(n):
        a = 2 * math.pi * i / n
        rr = r * (0.82 + 0.30 * abs(math.sin(a * 3 + seed)) + rnd.uniform(-0.05, 0.05))
        pts.append((cx + rr * math.cos(a), cy + rr * squash * math.sin(a)))
    c.poly(pts, fill, outline, w)


def bez(p0, p1, p2, n=24):
    out = []
    for i in range(n + 1):
        t = i / n
        out.append(((1 - t) ** 2 * p0[0] + 2 * (1 - t) * t * p1[0] + t * t * p2[0],
                    (1 - t) ** 2 * p0[1] + 2 * (1 - t) * t * p1[1] + t * t * p2[1]))
    return out


def room(c):
    c.d.rectangle(c.box([0, 0, W, 760]), fill=WALL)
    # wallpaper dots, subtle
    for x in range(40, W, 86):
        for y in range(36, 740, 86):
            c.ell([x, y, x + 9, y + 9], WALL_D)
    # floor boards
    c.d.rectangle(c.box([0, 760, W, H]), fill=FLOOR)
    for y in (812, 874, 940):
        c.line([(0, y), (W, y)], FLOOR_D, 4)
    for x, y in [(150, 760), (470, 812), (820, 760), (300, 874), (700, 874), (120, 940), (560, 940)]:
        c.line([(x, y), (x - 26, y + 52)], FLOOR_D, 4)
    c.line([(0, 760), (W, 760)], INK, 6)
    # rug
    c.ell([70, 800, 954, 1010], RUG, INK, 6)
    c.ell([130, 828, 894, 988], RUG_D)
    c.ell([190, 852, 834, 968], RUG)
    # crooked picture frame (collateral damage), left
    frame = [(58, 96), (268, 66), (292, 268), (82, 300)]
    c.poly(frame, (250, 248, 240), INK, 7)
    inner = [(84, 118), (248, 94), (266, 246), (104, 272)]
    c.poly(inner, (150, 205, 220), INK, 4)
    c.poly([(104, 272), (170, 168), (214, 226), (238, 190), (266, 246)], (90, 150, 110), INK, 4)
    c.ell([206, 116, 240, 150], (250, 205, 70), INK, 4)
    # a crack across the glass
    c.line([(120, 130), (176, 176), (160, 214), (214, 252)], (255, 255, 255), 3)
    # skirting board
    c.d.rectangle(c.box([0, 724, W, 760]), fill=(232, 214, 182))
    c.line([(0, 724), (W, 724)], INK, 4)


def sofa(c):
    # back
    c.rrect([92, 392, 932, 700], 58, SOFA, INK, 7)
    # back cushions (two intact, flanking the crime scene)
    c.rrect([150, 424, 386, 640], 40, SOFA_L, INK, 6)
    c.rrect([638, 424, 874, 640], 40, SOFA_L, INK, 6)
    for bx in (196, 268, 340, 684, 756, 828):
        c.ell([bx, 522, bx + 14, 536], SOFA_D)
    # seat base
    c.rrect([92, 640, 932, 812], 36, SOFA_D, INK, 7)
    c.rrect([150, 648, 392, 756], 30, SOFA, INK, 6)
    c.rrect([632, 648, 874, 756], 30, SOFA, INK, 6)
    # arms
    c.rrect([64, 520, 196, 800], 52, SOFA, INK, 7)
    c.rrect([828, 520, 960, 800], 52, SOFA, INK, 7)
    c.ell([84, 536, 176, 612], SOFA_L, INK, 5)
    c.ell([848, 536, 940, 612], SOFA_L, INK, 5)
    # legs
    for x in (140, 848):
        c.poly([(x, 806), (x + 36, 806), (x + 28, 856), (x + 8, 856)], (90, 58, 38), INK, 5)


def exploded_cushion(c):
    """The mustard centre cushion, burst wide open behind/under the dog."""
    # torn shell: jagged ring of fabric around the fluff mound
    cx, cy = 512, 640
    shell = []
    rnd = random.Random(7)
    for i in range(30):
        a = 2 * math.pi * i / 30
        rr = 214 if i % 2 == 0 else 184 + rnd.uniform(-14, 14)
        shell.append((cx + rr * 1.18 * math.cos(a), cy + rr * 0.72 * math.sin(a)))
    c.poly(shell, CUSHION, INK, 6)
    # fabric flaps peeling outward
    for (x, y, dx, dy) in [(330, 560, -70, -40), (694, 560, 74, -36),
                           (356, 716, -64, 44), (672, 718, 68, 42)]:
        c.poly([(x, y), (x + dx, y + dy), (x + dx * 0.4, y + dy + 34)], CUSHION_D, INK, 5)
    for a_deg in range(25, 160, 13):  # burst seam stitching along the bottom edge
        a = math.radians(a_deg)
        x, y = cx + 238 * math.cos(a), cy + 132 * math.sin(a)
        c.line([(x - 9, y), (x + 9, y)], CUSHION_D, 5)
    c.ell([cx - 13, cy + 118, cx + 13, cy + 144], CUSHION_D, INK, 4)  # cushion button
    # a sprung coil spring, boinging out on the right
    spring = []
    for i in range(61):
        t = i / 60
        spring.append((690 + 86 * t, 640 - 66 * t + 17 * math.sin(t * math.pi * 7)))
    c.line(spring, (120, 124, 132), 7)
    c.ell([768, 556, 792, 580], (120, 124, 132), INK, 4)
    # the fluff volcano the dog reigns from
    blob(c, 400, 668, 104, seed=11)
    blob(c, 624, 668, 104, seed=12)
    blob(c, 512, 618, 138, seed=13)
    blob(c, 430, 586, 88, seed=14)
    blob(c, 596, 586, 88, seed=15)
    # shading curls inside the mound
    for (x, y, r) in [(430, 650, 34), (590, 652, 34), (512, 700, 40), (380, 612, 26), (646, 610, 26)]:
        c.arc([x - r, y - r * 0.7, x + r, y + r * 0.7], 15, 165, FLUFF_S, 6)


def dog(c):
    cx = 512
    # tail, wagging out to the right with fluff stuck to it
    tail = bez((596, 640), (736, 660), (786, 528)) + bez((786, 528), (770, 706), (606, 706))[::-1]
    c.poly(tail, GOLD_L, INK, 6)
    c.line(bez((636, 664), (714, 644), (750, 580)), GOLD_D, 5)
    blob(c, 782, 524, 32, seed=21, w=4)
    # haunches spread proudly over the fluff
    c.ell([368, 556, 510, 716], GOLD, INK, 6)
    c.ell([514, 556, 656, 716], GOLD, INK, 6)
    # hind paws poking out front, toes up
    for px in (348, 580):
        c.ell([px, 682, px + 96, 736], GOLD_L, INK, 6)
        for t in (0.28, 0.52, 0.76):
            c.line([(px + 96 * t, 692), (px + 96 * t, 714)], INK, 4)
        c.ell([px + 30, 706, px + 66, 730], PINK, INK, 3)
    # torso: chest out, very pleased with himself
    torso = (bez((428, 676), (414, 500), (452, 420)) + bez((452, 420), (512, 386), (572, 420))
             + bez((572, 420), (610, 500), (596, 676)) + bez((596, 676), (512, 706), (428, 676)))
    c.poly(torso, GOLD, INK, 6)
    # cream chest bib
    bib = (bez((466, 668), (458, 520), (484, 440)) + bez((484, 440), (512, 424), (540, 440))
           + bez((540, 440), (566, 520), (558, 668)) + bez((558, 668), (512, 690), (466, 668)))
    c.poly(bib, CREAM)
    for i in range(4):  # chest fur zigzags
        y = 500 + i * 42
        c.line([(486, y), (512, y + 20), (538, y)], GOLD_D, 4)
    # front legs planted straight and proud on the fluff
    for lx in (452, 532):
        c.rrect([lx, 560, lx + 42, 700], 20, GOLD, INK, 6)
        c.ell([lx - 8, 686, lx + 52, 724], GOLD_L, INK, 6)
        for t in (0.36, 0.64):
            c.line([(lx - 8 + 60 * t, 694), (lx - 8 + 60 * t, 714)], INK, 4)
    # ears first (behind head): long, darker, wavy
    for sgn in (-1, 1):
        ear = []
        for i in range(25):
            t = i / 24
            x = cx + sgn * (96 + 44 * math.sin(t * math.pi))
            y = 252 + 196 * t
            ear.append((x, y))
        for i in range(24, -1, -1):
            t = i / 24
            x = cx + sgn * (58 + 30 * math.sin(t * math.pi) + 8 * math.sin(t * 22))
            y = 262 + 188 * t
            ear.append((x, y))
        c.poly(ear, GOLD_D, INK, 6)
    # head, chin high
    c.ell([cx - 116, 196, cx + 116, 436], GOLD, INK, 7)
    # forehead tuft + a blob of fluff worn like a crown, unnoticed
    c.poly([(cx - 34, 210), (cx - 12, 172), (cx + 4, 206), (cx + 26, 176), (cx + 38, 212)],
           GOLD, INK, 5)
    blob(c, cx - 78, 208, 36, seed=31, w=4)
    # muzzle
    c.ell([cx - 74, 330, cx + 74, 440], CREAM, INK, 6)
    # nose, slightly upturned
    c.ell([cx - 34, 322, cx + 34, 372], (36, 28, 30), INK, 5)
    c.ell([cx - 20, 330, cx + 2, 346], (120, 110, 112))
    # smug closed eyes: serene arcs, one brow raised higher
    c.arc([cx - 92, 268, cx - 30, 318], 15, 165, INK, 8)
    c.arc([cx + 30, 268, cx + 92, 318], 15, 165, INK, 8)
    c.line(bez((cx - 96, 262), (cx - 62, 244), (cx - 28, 258)), INK, 7)
    c.line(bez((cx + 28, 250), (cx + 62, 228), (cx + 96, 246)), INK, 7)
    # the smirk: mouth curling up on one side, a wisp of fluff in the corner
    c.line(bez((cx, 372), (cx, 398), (cx - 8, 408)), INK, 6)
    c.line(bez((cx - 8, 408), (cx - 40, 420), (cx - 58, 402)), INK, 6)
    c.line(bez((cx - 8, 408), (cx + 34, 424), (cx + 62, 396)), INK, 7)
    blob(c, cx + 66, 398, 20, seed=33, w=3)
    # cheek blush of pure innocence
    c.ell([cx - 104, 340, cx - 66, 368], (244, 170, 130))
    c.ell([cx + 66, 340, cx + 104, 368], (244, 170, 130))
    # collar with a tag that says NOT ME
    c.arc([cx - 92, 392, cx + 92, 492], 18, 162, (196, 74, 62), 20)
    c.ell([cx - 30, 452, cx + 30, 512], (250, 205, 70), INK, 5)
    c.text((cx, 482), "NOT\nME", font(19), INK, spacing=1)


def fluff_everywhere(c):
    rnd = random.Random(99)
    # airborne puffs still settling
    for (x, y, r, s) in [(238, 330, 34, 41), (806, 300, 40, 42), (168, 470, 28, 43),
                         (866, 452, 30, 44), (330, 196, 26, 45), (716, 168, 24, 46),
                         (120, 640, 30, 47), (904, 628, 32, 48)]:
        blob(c, x, y, r, seed=s, w=4)
    # drifts on the floor and rug
    for (x, y, r, s) in [(180, 884, 72, 51), (844, 884, 76, 52), (512, 916, 88, 53),
                         (318, 936, 58, 54), (706, 940, 58, 55), (96, 792, 44, 56),
                         (928, 792, 44, 57)]:
        blob(c, x, y, r, seed=s, w=5, squash=0.55)
    # paw prints in fluff dust leading straight to the accused
    for i, (x, y) in enumerate([(250, 962), (330, 922), (404, 950), (470, 902)]):
        c.ell([x, y, x + 34, y + 26], FLUFF_S)
        for dx in (-4, 10, 24):
            c.ell([x + dx, y - 14, x + dx + 12, y - 2], FLUFF_S)
    # stray single feathers of stuffing
    for _ in range(26):
        x, y = rnd.uniform(60, 964), rnd.uniform(140, 900)
        if 380 < x < 644 and 180 < y < 760:
            continue
        c.arc([x - 14, y - 8, x + 14, y + 8], 200, 340, FLUFF, 5)


def speech(c):
    # bubble top-right; the denial itself
    c.poly([(700, 238), (640, 318), (748, 252)], FLUFF, INK, 6)
    c.rrect([540, 44, 986, 248], 46, FLUFF, INK, 7)
    c.poly([(700, 238), (648, 310), (748, 240)], FLUFF)
    c.line([(700, 240), (650, 308)], INK, 6)
    c.line([(748, 242), (650, 308)], INK, 6)
    c.text((763, 104), "I have NO idea", font(47))
    c.text((763, 158), "what you're", font(47))
    c.text((763, 212), "talking about.", font(47))


def main():
    c = C()
    room(c)
    sofa(c)
    exploded_cushion(c)
    dog(c)
    fluff_everywhere(c)
    speech(c)
    img = c.img.resize((W, H), Image.LANCZOS)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.png")
    img.save(path, optimize=True)
    print(f"wrote {path} {img.size[0]}x{img.size[1]} {os.path.getsize(path)} bytes")


if __name__ == "__main__":
    main()
