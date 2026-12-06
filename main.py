# main.py — WORLD NEWS, SUNDAY 6 DECEMBER 2026 (news-image-20261206 v4).
# Pure Python 3.13 stdlib only. No network, no files read, no timestamps.
# Renders a 1024x1024 front page: masthead + 4-metric strip + 4 hero scenes
# + annotated world map + 16 regional dispatch cards. Deterministic bytes.
import math
import os
import struct
import zlib

W, H = 1024, 1024
OUT = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")

PAPER = (247, 243, 234)
INK = (16, 24, 36)
NAVY = (14, 42, 71)
NAVY2 = (24, 62, 102)
GOLD = (201, 162, 39)
RED = (176, 58, 46)
WHITE = (255, 255, 255)
GREY = (90, 96, 104)
LGREY = (220, 224, 228)
SEA = (191, 217, 232)
LAND = (168, 198, 134)
LAND2 = (201, 214, 163)
TEAL = (17, 122, 101)
ORANGE = (202, 111, 30)
PURPLE = (108, 52, 131)
BLUE = (31, 97, 141)
YELLOW = (212, 172, 13)
GREEN = (30, 132, 73)

buf = bytearray(W * H * 3)


def px(x, y, c):
    if 0 <= x < W and 0 <= y < H:
        i = (y * W + x) * 3
        buf[i], buf[i + 1], buf[i + 2] = c


def rect(x, y, w, h, c):
    x0, y0 = max(0, x), max(0, y)
    x1, y1 = min(W, x + w), min(H, y + h)
    for yy in range(y0, y1):
        i = (yy * W + x0) * 3
        for xx in range(x0, x1):
            buf[i], buf[i + 1], buf[i + 2] = c
            i += 3


def hline(x, y, w, c):
    rect(x, y, w, 1, c)


def vline(x, y, h, c):
    rect(x, y, 1, h, c)


def border(x, y, w, h, c, t=1):
    rect(x, y, w, t, c)
    rect(x, y + h - t, w, t, c)
    rect(x, y, t, h, c)
    rect(x + w - t, y, t, h, c)


def line(x0, y0, x1, y1, c):
    dx, dy = abs(x1 - x0), abs(y1 - y0)
    sx = 1 if x0 < x1 else -1
    sy = 1 if y0 < y1 else -1
    err = dx - dy
    while True:
        px(x0, y0, c)
        if x0 == x1 and y0 == y1:
            return
        e2 = 2 * err
        if e2 > -dy:
            err -= dy
            x0 += sx
        if e2 < dx:
            err += dx
            y0 += sy


def disc(cx, cy, r, c):
    for yy in range(cy - r, cy + r + 1):
        dx = int((r * r - (yy - cy) ** 2) ** 0.5) if abs(yy - cy) <= r else -1
        if dx >= 0:
            rect(cx - dx, yy, 2 * dx + 1, 1, c)


def tri(x0, y0, x1, y1, x2, y2, c):
    poly([(x0, y0), (x1, y1), (x2, y2)], c)


def poly(pts, c):
    ys = sorted(set(p[1] for p in pts))
    if not ys:
        return
    for y in range(max(0, min(ys)), min(H, max(ys) + 1)):
        xs = []
        n = len(pts)
        for i in range(n):
            x0, y0 = pts[i]
            x1, y1 = pts[(i + 1) % n]
            if (y0 <= y < y1) or (y1 <= y < y0):
                t = (y - y0) / (y1 - y0)
                xs.append(int(x0 + t * (x1 - x0)))
        xs.sort()
        for i in range(0, len(xs) - 1, 2):
            rect(xs[i], y, xs[i + 1] - xs[i] + 1, 1, c)


def png_bytes(w, h, data):
    def chunk(t, d):
        b = struct.pack(">I", len(d)) + t + d
        return b + struct.pack(">I", zlib.crc32(t + d) & 0xFFFFFFFF)

    raw = b"".join(b"\x00" + bytes(data[y * w * 3:(y + 1) * w * 3]) for y in range(h))
    ihdr = struct.pack(">IIBBBBB", w, h, 8, 2, 0, 0, 0)
    return (b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", ihdr)
            + chunk(b"IDAT", zlib.compress(raw, 9)) + chunk(b"IEND", b""))

# 5x7 bitmap font. Glyph = 7 rows of 5 bits ("1" = ink). Uppercase + digits.
FONT = {
"A": ("01110", "10001", "10001", "11111", "10001", "10001", "10001"),
"B": ("11110", "10001", "10001", "11110", "10001", "10001", "11110"),
"C": ("01110", "10001", "10000", "10000", "10000", "10001", "01110"),
"D": ("11110", "10001", "10001", "10001", "10001", "10001", "11110"),
"E": ("11111", "10000", "10000", "11110", "10000", "10000", "11111"),
"F": ("11111", "10000", "10000", "11110", "10000", "10000", "10000"),
"G": ("01110", "10001", "10000", "10111", "10001", "10001", "01111"),
"H": ("10001", "10001", "10001", "11111", "10001", "10001", "10001"),
"I": ("01110", "00100", "00100", "00100", "00100", "00100", "01110"),
"J": ("00111", "00010", "00010", "00010", "00010", "10010", "01100"),
"K": ("10001", "10010", "10100", "11000", "10100", "10010", "10001"),
"L": ("10000", "10000", "10000", "10000", "10000", "10000", "11111"),
"M": ("10001", "11011", "10101", "10101", "10001", "10001", "10001"),
}
FONT.update({
"N": ("10001", "11001", "10101", "10011", "10001", "10001", "10001"),
"O": ("01110", "10001", "10001", "10001", "10001", "10001", "01110"),
"P": ("11110", "10001", "10001", "11110", "10000", "10000", "10000"),
"Q": ("01110", "10001", "10001", "10001", "10101", "10010", "01101"),
"R": ("11110", "10001", "10001", "11110", "10100", "10010", "10001"),
"S": ("01111", "10000", "10000", "01110", "00001", "00001", "11110"),
"T": ("11111", "00100", "00100", "00100", "00100", "00100", "00100"),
"U": ("10001", "10001", "10001", "10001", "10001", "10001", "01110"),
"V": ("10001", "10001", "10001", "10001", "10001", "01010", "00100"),
"W": ("10001", "10001", "10001", "10101", "10101", "11011", "10001"),
"X": ("10001", "10001", "01010", "00100", "01010", "10001", "10001"),
"Y": ("10001", "10001", "01010", "00100", "00100", "00100", "00100"),
"Z": ("11111", "00001", "00010", "00100", "01000", "10000", "11111"),
})
FONT.update({
"0": ("01110", "10001", "10011", "10101", "11001", "10001", "01110"),
"1": ("00100", "01100", "00100", "00100", "00100", "00100", "01110"),
"2": ("01110", "10001", "00001", "00110", "01000", "10000", "11111"),
"3": ("11110", "00001", "00001", "01110", "00001", "00001", "11110"),
"4": ("00010", "00110", "01010", "10010", "11111", "00010", "00010"),
"5": ("11111", "10000", "11110", "00001", "00001", "10001", "01110"),
"6": ("00110", "01000", "10000", "11110", "10001", "10001", "01110"),
"7": ("11111", "00001", "00010", "00100", "01000", "01000", "01000"),
"8": ("01110", "10001", "10001", "01110", "10001", "10001", "01110"),
"9": ("01110", "10001", "10001", "01111", "00001", "00010", "01100"),
" ": ("00000", "00000", "00000", "00000", "00000", "00000", "00000"),
".": ("00000", "00000", "00000", "00000", "00000", "01100", "01100"),
",": ("00000", "00000", "00000", "00000", "01100", "00100", "01000"),
":": ("00000", "01100", "01100", "00000", "01100", "01100", "00000"),
";": ("00000", "01100", "01100", "00000", "01100", "00100", "01000"),
"!": ("00100", "00100", "00100", "00100", "00100", "00000", "00100"),
"?": ("01110", "10001", "00001", "00110", "00100", "00000", "00100"),
"'": ("00100", "00100", "01000", "00000", "00000", "00000", "00000"),
'"': ("01010", "01010", "00000", "00000", "00000", "00000", "00000"),
"-": ("00000", "00000", "00000", "01110", "00000", "00000", "00000"),
"/": ("00001", "00010", "00010", "00100", "01000", "01000", "10000"),
"(": ("00010", "00100", "01000", "01000", "01000", "00100", "00010"),
")": ("01000", "00100", "00010", "00010", "00010", "00100", "01000"),
"%": ("11001", "11010", "00010", "00100", "01000", "01011", "10011"),
"&": ("01100", "10010", "10100", "01000", "10101", "10010", "01101"),
"+": ("00000", "00100", "00100", "11111", "00100", "00100", "00000"),
"=": ("00000", "00000", "11111", "00000", "11111", "00000", "00000"),
"*": ("00000", "10101", "01110", "11111", "01110", "10101", "00000"),
"#": ("01010", "01010", "11111", "01010", "11111", "01010", "01010"),
"$": ("00100", "01111", "10100", "01110", "00101", "11110", "00100"),
"@": ("01110", "10001", "10111", "10101", "10110", "10000", "01110"),
"_": ("00000", "00000", "00000", "00000", "00000", "00000", "11111"),
"•": ("00000", "00000", "01100", "01100", "00000", "00000", "00000"),
})

def glyph(ch, x, y, s, c, bold=False):
    g = FONT.get(ch.upper(), FONT["?"])
    for r in range(7):
        row = g[r]
        for col in range(5):
            if row[col] == "1":
                rect(x + col * s, y + r * s, s, s, c)
                if bold:
                    rect(x + col * s + s - 1, y + r * s, 1, s, c)


def text(s, x, y, sc, c, bold=False):
    s = s.upper()
    cx = x
    for ch in s:
        glyph(ch, cx, y, sc, c, bold)
        cx += 6 * sc
    return cx


def text_w(s, sc):
    return max(0, len(s) * 6 * sc - sc)


def ctext(s, cx, y, sc, c, bold=False):
    return text(s, cx - text_w(s, sc) // 2, y, sc, c, bold)


def wrap(s, n):
    words, lines, cur = s.upper().split(), [], ""
    for w in words:
        t = (cur + " " + w).strip() if cur else w
        if len(t) <= n:
            cur = t
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines

def burst(cx, cy, r, c1, c2):
    for k in range(8):
        a = k * 0.785398
        rl = r if k % 2 == 0 else int(r * 0.55)
        dx, dy = math.cos(a), math.sin(a)
        tri(cx, cy, int(cx + dx * rl), int(cy + dy * rl),
            int(cx + dx * rl * 0.45 - dy * rl * 0.18),
            int(cy + dy * rl * 0.45 + dx * rl * 0.18), c1)
    disc(cx, cy, int(r * 0.42), c2)
    disc(cx, cy, int(r * 0.22), WHITE)


def scene_gaza(x, y, w, h):
    rect(x, y, w, h, (13, 27, 48))
    for sx, sy in [(14, 12), (52, 30), (96, 10), (150, 26), (196, 12), (226, 34),
                   (30, 52), (120, 44), (180, 54), (210, 66), (70, 66), (160, 8)]:
        disc(x + sx, y + sy, 2, (220, 220, 200))
    base = y + h - 58
    for bx, bw, bh in [(0, 34, 34), (36, 26, 52), (64, 40, 28), (106, 30, 62),
                       (138, 36, 40), (176, 28, 56), (206, 40, 30)]:
        rect(x + bx, base - bh, bw, bh + 58, (8, 16, 30))
        for wy in range(base - bh + 8, base - 4, 12):
            for wx in range(x + bx + 5, x + bx + bw - 4, 10):
                rect(wx, wy, 4, 6, (212, 172, 60))
    burst(x + 150, y + 78, 46, (230, 120, 30), (250, 200, 60))
    disc(x + 96, y + 52, 14, (120, 124, 130))
    disc(x + 118, y + 40, 10, (140, 144, 150))
    disc(x + 196, y + 46, 12, (120, 124, 130))
    rect(x, y + h - 22, w, 22, RED)
    ctext("GAZA CITY", x + w // 2, y + h - 17, 2, WHITE, True)


def scene_texas(x, y, w, h):
    for i in range(7):
        rect(x, y + i * 16, w, 16, RED if i % 2 == 0 else WHITE)
    rect(x, y, 98, 64, NAVY2)
    for r in range(4):
        for c in range(5):
            disc(x + 10 + c * 18, y + 10 + r * 14, 3, WHITE)
    rect(x, y + 112, w, h - 112, (232, 228, 218))
    tri(x + 28, y + 112, x + w - 28, y + 112, x + w // 2, y + 78, (200, 196, 186))
    disc(x + w // 2, y + 96, 7, NAVY)
    for cx in [x + 34, x + 86, x + 138, x + 190]:
        rect(cx, y + 116, 18, h - 116, WHITE)
        rect(cx, y + 116, 18, 5, LGREY)
    rect(x, y + h - 22, w, 22, NAVY)
    ctext("TEXAS, USA", x + w // 2, y + h - 17, 2, WHITE, True)

def scene_gambia(x, y, w, h):
    rect(x, y, w, h, (233, 240, 236))
    rect(x, y + 26, w, 30, (30, 132, 73))
    rect(x, y + 56, w, 12, WHITE)
    rect(x, y + 68, w, 30, (212, 172, 13))
    rect(x, y + 98, w, 12, WHITE)
    rect(x, y + 110, w, 30, (176, 58, 46))
    rect(x + 78, y + 118, 90, 74, WHITE)
    border(x + 78, y + 118, 90, 74, INK, 2)
    rect(x + 98, y + 112, 50, 10, WHITE)
    border(x + 98, y + 112, 50, 10, INK, 2)
    rect(x + 108, y + 96, 30, 18, PAPER)
    border(x + 108, y + 96, 30, 18, INK, 1)
    for dx, dy, c in [(-58, 8, (30, 132, 73)), (58, 8, (176, 58, 46)),
                      (-40, 26, (212, 172, 13)), (44, 26, (30, 132, 73))]:
        disc(x + w // 2 + dx, y + 168 + dy, 9, c)
    rect(x, y + h - 22, w, 22, GREEN)
    ctext("BANJUL, GAMBIA", x + w // 2, y + h - 17, 2, WHITE, True)


def scene_hormuz(x, y, w, h):
    rect(x, y, w, h, (232, 170, 110))
    disc(x + 196, y + 34, 26, (240, 200, 120))
    rect(x, y + 118, w, h - 118, (38, 84, 124))
    for wy in range(y + 128, y + h - 26, 16):
        for wx in range(x + 6, x + w - 6, 26):
            rect(wx, wy, 14, 3, (120, 170, 200))
    rect(x + 22, y + 138, 150, 34, (20, 28, 38))
    tri(x + 172, y + 138, x + 196, y + 138, x + 172, y + 172, (20, 28, 38))
    rect(x + 40, y + 108, 66, 30, WHITE)
    rect(x + 112, y + 96, 26, 42, (200, 60, 40))
    rect(x + 116, y + 88, 18, 10, (40, 40, 44))
    for fx, fh in [(52, 34), (76, 48), (104, 38), (128, 30)]:
        tri(x + fx, y + 110, x + fx + 12, y + 110 - fh, x + fx + 24, y + 110,
            (240, 130, 30))
        tri(x + fx + 6, y + 110, x + fx + 12, y + 110 - fh + 14, x + fx + 18,
            y + 110, (250, 210, 70))
    disc(x + 60, y + 62, 12, (110, 110, 116))
    disc(x + 86, y + 50, 15, (130, 130, 136))
    disc(x + 118, y + 60, 11, (110, 110, 116))
    rect(x, y + h - 22, w, 22, BLUE)
    ctext("STRAIT OF HORMUZ", x + w // 2, y + h - 17, 2, WHITE, True)

# Stylised world map: hand-tuned pixel silhouettes in the 1008x116 band.
# (A true equirectangular map would squash continents 3x at this height.)
NA = [(28, 512), (70, 504), (130, 506), (185, 508), (235, 512), (272, 522),
      (288, 538), (272, 552), (255, 556), (248, 568), (232, 580), (214, 584),
      (200, 574), (188, 560), (175, 552), (150, 556), (120, 562), (95, 552),
      (70, 540),
      (45, 528), (28, 512)]
SA = [(255, 560), (292, 554), (320, 566), (332, 586), (318, 608), (296, 622),
      (280, 612), (264, 594), (252, 576), (255, 560)]
EU = [(478, 522), (500, 510), (530, 506), (560, 510), (585, 518), (592, 530),
      (575, 542), (545, 546), (515, 542), (492, 534), (478, 522)]
UK = [(462, 514), (476, 510), (480, 522), (468, 526), (462, 514)]
AF = [(478, 552), (520, 546), (565, 550), (598, 560), (606, 574), (596, 594),
      (578, 608), (545, 620), (518, 608), (498, 592), (484, 572), (474, 560),
      (478, 552)]
MAD = [(618, 596), (628, 600), (624, 612), (614, 608), (618, 596)]
AS = [(592, 512), (650, 504), (730, 502), (820, 504), (910, 506), (980, 512),
      (1008, 522), (1000, 540), (960, 552), (920, 560), (880, 568),
      (860, 582), (845, 596), (830, 588), (815, 572), (800, 560),
      (770, 552), (730, 548), (690, 544), (650, 540), (620, 534),
      (600, 524), (592, 512)]
OC = [(838, 592), (880, 586), (925, 590), (952, 598), (948, 610), (915, 616),
      (870, 614), (842, 606), (838, 592)]
NZ = [(968, 596), (982, 592), (988, 600), (980, 610), (968, 606), (968, 596)]
GL = [(300, 506), (335, 508), (345, 518), (330, 528), (305, 522), (300, 506)]
ISLS = [[(878, 598), (888, 596), (890, 604), (880, 606)],
        [(905, 602), (915, 600), (917, 608), (907, 610)],
        [(935, 596), (943, 594), (945, 600), (937, 602)]]
PINS = [(612, 532, "1"), (150, 550, "2"), (492, 574, "3"),
        (695, 540, "4"), (565, 522, "5"), (880, 542, "6"),
        (915, 608, "7"), (268, 590, "8")]


def draw_map():
    rect(8, 486, 1008, 154, SEA)
    text("THE WORLD ON 6 DECEMBER 2026", 20, 490, 2, NAVY, True)
    poly(NA, LAND)
    poly(SA, LAND2)
    poly(EU, LAND)
    poly(UK, LAND)
    poly(AF, LAND2)
    poly(MAD, LAND2)
    poly(AS, LAND)
    poly(OC, LAND2)
    poly(NZ, LAND2)
    poly(GL, LAND)
    for isl in ISLS:
        poly(isl, LAND2)
    for x, y, n in PINS:
        disc(x, y, 12, WHITE)
        disc(x, y, 10, RED)
        ctext(n, x, y - 7, 2, WHITE, True)
    rect(8, 622, 1008, 18, PAPER)
    ctext("1 GAZA   2 TEXAS   3 BANJUL   4 HORMUZ   5 KYIV   6 FUJIAN   7 SYDNEY   8 QUITO",
          512, 625, 2, INK, True)

# Stories. All verified as happened / first reported Sun 6 Dec 2026.
# Heroes: (place, line1, line2, sub, scene_fn, accent)
HEROES = [
    ("GAZA", "ISRAEL KILLS", "HAMAS CHIEF", "NAFIZ SOBAIH DEAD", "gaza", RED),
    ("TEXAS", "US MILITARY", "EXECUTION", "FIRST SINCE 1961", "texas", NAVY2),
    ("GAMBIA", "BARROW LEADS", "GAMBIA COUNT", "49.9%, 64% COUNTED", "gambia", GREEN),
    ("HORMUZ", "FIVE TANKERS", "ABLAZE", "IRAN: 5 SHIPS BURN", "hormuz", BLUE),
]
SCENES = {"gaza": scene_gaza, "texas": scene_texas,
          "gambia": scene_gambia, "hormuz": scene_hormuz}

# Dispatch: (region, line1, line2, sub, bar colour)
CARDS = [
    ("EUROPE", "RUSSIA HITS", "UKRAINE: 5 DEAD", "40 HURT, DAM STRUCK", BLUE),
    ("MIDDLE EAST", "EISENKOT RACES", "SUNDAY DEADLINE", "GOVT DEADLINE TODAY", RED),
    ("ASIA", "26 DIE IN FUJIAN", "TUNNEL FIRE", "FIRE TRAPS VEHICLES", TEAL),
    ("OCEANIA", "SHARK KILLS", "SURFER, 22", "PHILLIP DAVIES, NSW", PURPLE),
    ("OCEANIA", "UNDER-16 BAN", "HITS 1.5M", "ACCOUNTS AFFECTED", PURPLE),
    ("LATIN AMERICA", "ECUADOR FLOODS", "KILL 1, 3 LOST", "EL NINO RAINS LASH", ORANGE),
    ("EUROPE", "3 MIGRANTS DIE", "IN CHANNEL", "DEAD IN TWO DAYS", BLUE),
    ("AFRICA", "PRESIDENT VISITS", "BARGNY FAMILIES", "SENEGAL TRAGEDY", YELLOW),
    ("EUROPE", "FRANCE HALVES", "RUSSIAN VISAS", "VISAS CUT BY HALF", BLUE),
    ("MIDDLE EAST", "HOUTHIS THREATEN", "RIYADH TOWER", "TOWER + ARAMCO HQ", RED),
    ("MIDDLE EAST", "HEZBOLLAH PROTESTS", "80 HURT", "CAMPAIGN IN LEBANON", RED),
    ("MIDDLE EAST", "RAINS FLOOD", "12 TENT CAMPS", "4,000 DISPLACED", RED),
    ("TECH", "AI FINDS FLAWS", "IN ENCRYPTION", "TWO AI LABS WARN", NAVY2),
    ("ASIA", "BARRICK HALTS", "PAKISTAN MINE", "8 DEAD, WORK HALTED", TEAL),
    ("EUROPE", "LE PEN MEETS", "MELONI IN ROME", "FRENCH VOTE 2027", BLUE),
    ("MARKETS", "BITCOIN SLIDES", "BELOW $42,000", "LOWEST IN 3 YEARS", INK),
]
STRIP = [("5", "TANKERS ABLAZE"), ("26", "KILLED, FUJIAN FIRE"),
         ("1.5M", "ACCOUNTS IN AU BAN"), ("64%", "GAMBIA COUNTED")]

def build():
    rect(0, 0, W, H, PAPER)
    rect(0, 0, W, 108, NAVY)
    ctext("WORLD NEWS", 512, 12, 8, WHITE, True)
    ctext("SUNDAY, 6 DECEMBER 2026", 512, 72, 4, (212, 172, 13), True)
    rect(0, 104, W, 4, GOLD)
    for i, (num, lab) in enumerate(STRIP):
        x = 8 + i * 252
        rect(x, 112, 246, 60, WHITE)
        border(x, 112, 246, 60, LGREY, 1)
        ctext(num, x + 123, 118, 4, NAVY, True)
        ctext(lab, x + 123, 150, 2, INK, True)
    for i, (place, l1, l2, sub, scene, acc) in enumerate(HEROES):
        x = 8 + i * 252
        rect(x, 176, 246, 304, WHITE)
        border(x, 176, 246, 304, LGREY, 1)
        SCENES[scene](x + 1, 177, 244, 219)
        rect(x, 396, 246, 4, acc)
        ctext(l1, x + 123, 406, 3, INK, True)
        ctext(l2, x + 123, 430, 3, INK, True)
        ctext(sub, x + 123, 456, 2, acc, True)
    draw_map()
    for idx, (region, l1, l2, sub, col) in enumerate(CARDS):
        r, c = divmod(idx, 4)
        x = 8 + c * 252
        y = 648 + r * 91
        rect(x, y, 246, 86, WHITE)
        border(x, y, 246, 86, LGREY, 1)
        rect(x, y, 6, 86, col)
        reg = "LATAM" if region == "LATIN AMERICA" else region
        text(reg + " • 6 DEC", x + 14, y + 8, 2, col, True)
        text(l1, x + 14, y + 28, 2, INK, True)
        text(l2, x + 14, y + 46, 2, INK, True)
        text(sub, x + 14, y + 66, 2, GREY)
    ctext("EVERY STORY HAPPENED OR WAS FIRST REPORTED ON SUNDAY, 6 DECEMBER 2026",
          512, 1012, 1, GREY)


def main():
    build()
    os.makedirs(OUT, exist_ok=True)
    path = os.path.join(OUT, "entry.png")
    with open(path, "wb") as f:
        f.write(png_bytes(W, H, buf))
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
