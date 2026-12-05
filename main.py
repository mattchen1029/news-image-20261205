#!/usr/bin/env python3
"""news-image-20261205: Saturday 5 December 2026 front page.

Draws a 1024x1024 newspaper front page with 46 verified stories from
5 December 2026. Python standard library only, no network, no file
reads, fully deterministic. Writes entry.png into $MAKEFUN_OUTPUT_DIR.
"""
import os
import struct
import zlib

W, H = 1024, 1024

# ---------------------------------------------------------------- font 5x7
# Each glyph: 7 rows of 5 characters, '#' = ink.
_G = {}
def _g(ch, rows):
    _G[ch] = rows

_g('A', ["01110","10001","10001","11111","10001","10001","10001"])
_g('B', ["11110","10001","10001","11110","10001","10001","11110"])
_g('C', ["01110","10001","10000","10000","10000","10001","01110"])
_g('D', ["11110","10001","10001","10001","10001","10001","11110"])
_g('E', ["11111","10000","10000","11110","10000","10000","11111"])
_g('F', ["11111","10000","10000","11110","10000","10000","10000"])
_g('G', ["01110","10001","10000","10111","10001","10001","01111"])
_g('H', ["10001","10001","10001","11111","10001","10001","10001"])
_g('I', ["01110","00100","00100","00100","00100","00100","01110"])
_g('J', ["00111","00010","00010","00010","00010","10010","01100"])
_g('K', ["10001","10010","10100","11000","10100","10010","10001"])
_g('L', ["10000","10000","10000","10000","10000","10000","11111"])
_g('M', ["10001","11011","10101","10101","10001","10001","10001"])
_g('N', ["10001","11001","10101","10011","10001","10001","10001"])
_g('O', ["01110","10001","10001","10001","10001","10001","01110"])
_g('P', ["11110","10001","10001","11110","10000","10000","10000"])
_g('Q', ["01110","10001","10001","10001","10101","10010","01101"])
_g('R', ["11110","10001","10001","11110","10100","10010","10001"])
_g('S', ["01111","10000","10000","01110","00001","00001","11110"])
_g('T', ["11111","00100","00100","00100","00100","00100","00100"])
_g('U', ["10001","10001","10001","10001","10001","10001","01110"])
_g('V', ["10001","10001","10001","10001","10001","01010","00100"])
_g('W', ["10001","10001","10001","10101","10101","10101","01010"])
_g('X', ["10001","10001","01010","00100","01010","10001","10001"])
_g('Y', ["10001","10001","01010","00100","00100","00100","00100"])
_g('Z', ["11111","00001","00010","00100","01000","10000","11111"])
_g('a', ["00000","00000","01110","00001","01111","10001","01111"])
_g('b', ["10000","10000","11110","10001","10001","10001","11110"])
_g('c', ["00000","00000","01110","10001","10000","10001","01110"])
_g('d', ["00001","00001","01111","10001","10001","10001","01111"])
_g('e', ["00000","00000","01110","10001","11111","10000","01110"])
_g('f', ["00110","01001","01000","11110","01000","01000","01000"])
_g('g', ["00000","01111","10001","10001","01111","00001","01110"])
_g('h', ["10000","10000","11110","10001","10001","10001","10001"])
_g('i', ["00100","00000","01100","00100","00100","00100","01110"])
_g('j', ["00010","00000","00110","00010","00010","10010","01100"])
_g('k', ["10000","10000","10010","10100","11000","10100","10010"])
_g('l', ["01100","00100","00100","00100","00100","00100","01110"])
_g('m', ["00000","00000","11010","10101","10101","10101","10101"])
_g('n', ["00000","00000","11110","10001","10001","10001","10001"])
_g('o', ["00000","00000","01110","10001","10001","10001","01110"])
_g('p', ["00000","11110","10001","10001","11110","10000","10000"])
_g('q', ["00000","00000","01111","10001","10001","01111","00001"])
_g('r', ["00000","00000","10110","11001","10000","10000","10000"])
_g('s', ["00000","00000","01111","10000","01110","00001","11110"])
_g('t', ["01000","01000","11100","01000","01000","01000","00110"])
_g('u', ["00000","00000","10001","10001","10001","10011","01101"])
_g('v', ["00000","00000","10001","10001","10001","01010","00100"])
_g('w', ["00000","00000","10001","10101","10101","10101","01010"])
_g('x', ["00000","00000","10001","01010","00100","01010","10001"])
_g('y', ["00000","00000","10001","10001","01111","00001","01110"])
_g('z', ["00000","00000","11111","00010","00100","01000","11111"])
_g('0', ["01110","10001","10011","10101","11001","10001","01110"])
_g('1', ["00100","01100","00100","00100","00100","00100","01110"])
_g('2', ["01110","10001","00001","00110","01000","10000","11111"])
_g('3', ["11110","00001","00001","01110","00001","00001","11110"])
_g('4', ["00010","00110","01010","10010","11111","00010","00010"])
_g('5', ["11111","10000","11110","00001","00001","10001","01110"])
_g('6', ["00110","01000","10000","11110","10001","10001","01110"])
_g('7', ["11111","00001","00010","00100","01000","01000","01000"])
_g('8', ["01110","10001","10001","01110","10001","10001","01110"])
_g('9', ["01110","10001","10001","01111","00001","00010","01100"])
_g(' ', ["00000","00000","00000","00000","00000","00000","00000"])
_g('.', ["00000","00000","00000","00000","00000","01100","01100"])
_g(',', ["00000","00000","00000","00000","01100","00100","01000"])
_g(':', ["00000","01100","01100","00000","01100","01100","00000"])
_g(';', ["00000","01100","01100","00000","01100","00100","01000"])
_g('!', ["00100","00100","00100","00100","00100","00000","00100"])
_g('?', ["01110","10001","00001","00110","00100","00000","00100"])
_g('-', ["00000","00000","00000","01110","00000","00000","00000"])
_g("'", ["00100","00100","01000","00000","00000","00000","00000"])
_g('"', ["01010","01010","01010","00000","00000","00000","00000"])
_g('(', ["00010","00100","01000","01000","01000","00100","00010"])
_g(')', ["01000","00100","00010","00010","00010","00100","01000"])
_g('/', ["00001","00010","00010","00100","01000","01000","10000"])
_g('&', ["01100","10010","10100","01000","10101","10010","01101"])
_g('$', ["00100","01111","10100","01110","00101","11110","00100"])
_g('%', ["11001","11010","00010","00100","01000","01011","10011"])
_g('#', ["01010","01010","11111","01010","11111","01010","01010"])
_g('+', ["00000","00100","00100","11111","00100","00100","00000"])
_g('=', ["00000","00000","11111","00000","11111","00000","00000"])
_g('*', ["00000","10101","01110","11111","01110","10101","00000"])
_g('_', ["00000","00000","00000","00000","00000","00000","11111"])
_g('@', ["01110","10001","10111","10101","10110","10000","01110"])
_g('[', ["01110","01000","01000","01000","01000","01000","01110"])
_g(']', ["01110","00010","00010","00010","00010","00010","01110"])
_g('^', ["00100","01010","10001","00000","00000","00000","00000"])
_g('~', ["00000","00000","01001","10110","00000","00000","00000"])
_g('\\', ["10000","01000","01000","00100","00010","00010","00001"])
_g('|', ["00100","00100","00100","00100","00100","00100","00100"])
_g('·', ["00000","00000","00000","01100","01100","00000","00000"])
_g('<', ["00010","00100","01000","10000","01000","00100","00010"])
_g('>', ["01000","00100","00010","00001","00010","00100","01000"])

def text_w(s, sc):
    return len(s) * 6 * sc - sc

def wrap(s, maxw, sc):
    words = s.split(' ')
    lines, cur = [], ''
    for wd in words:
        t = wd if not cur else cur + ' ' + wd
        if text_w(t, sc) <= maxw or not cur:
            cur = t
        else:
            lines.append(cur)
            cur = wd
    if cur:
        lines.append(cur)
    return lines

# ------------------------------------------------------------------ canvas
class Canvas:
    def __init__(self, w, h, bg):
        self.w, self.h = w, h
        self.px = bytearray(bg * (w * h))

    def set(self, x, y, c):
        if 0 <= x < self.w and 0 <= y < self.h:
            i = (y * self.w + x) * 3
            self.px[i:i+3] = c

    def rect(self, x0, y0, x1, y1, c):
        for y in range(max(0, y0), min(self.h, y1)):
            for x in range(max(0, x0), min(self.w, x1)):
                self.set(x, y, c)

    def hline(self, x0, x1, y, c, t=1):
        for yy in range(y, y + t):
            for x in range(x0, x1):
                self.set(x, yy, c)

    def vline(self, x, y0, y1, c, t=1):
        for xx in range(x, x + t):
            for y in range(y0, y1):
                self.set(xx, y, c)

    def line(self, x0, y0, x1, y1, c, t=1):
        dx, dy = abs(x1 - x0), abs(y1 - y0)
        sx = 1 if x0 < x1 else -1
        sy = 1 if y0 < y1 else -1
        err = dx - dy
        x, y = x0, y0
        while True:
            for a in range(t):
                for b in range(t):
                    self.set(x + a, y + b, c)
            if x == x1 and y == y1:
                break
            e2 = 2 * err
            if e2 > -dy:
                err -= dy
                x += sx
            if e2 < dx:
                err += dx
                y += sy

    def circle(self, cx, cy, r, c, fill=True):
        for y in range(cy - r, cy + r + 1):
            for x in range(cx - r, cx + r + 1):
                d = (x - cx) ** 2 + (y - cy) ** 2
                if fill:
                    if d <= r * r:
                        self.set(x, y, c)
                else:
                    if r * r - 2 * r <= d <= r * r:
                        self.set(x, y, c)

    def poly(self, pts, c):
        # scanline fill of a simple polygon
        ys = [p[1] for p in pts]
        for y in range(min(ys), max(ys) + 1):
            xs = []
            n = len(pts)
            for i in range(n):
                x0, y0 = pts[i]
                x1, y1 = pts[(i + 1) % n]
                if (y0 <= y < y1) or (y1 <= y < y0):
                    xs.append(x0 + (y - y0) * (x1 - x0) / (y1 - y0))
            xs.sort()
            for k in range(0, len(xs) - 1, 2):
                for x in range(int(xs[k]), int(xs[k + 1]) + 1):
                    self.set(x, y, c)

    def text(self, x, y, s, sc, c, bold=False):
        cx = x
        for ch in s:
            rows = _G.get(ch)
            if rows is None:
                ch2 = '?' if ch != ' ' else ' '
                rows = _G[ch2]
            for r in range(7):
                row = rows[r]
                for col in range(5):
                    if row[col] == '1':
                        for dy in range(sc):
                            for dx in range(sc):
                                self.set(cx + col * sc + dx, y + r * sc + dy, c)
                                if bold:
                                    self.set(cx + col * sc + dx + 1, y + r * sc + dy, c)
            cx += 6 * sc
        return cx

    def text_c(self, cx, y, s, sc, c, bold=False):
        self.text(cx - text_w(s, sc) // 2, y, s, sc, c, bold)

    def para(self, x, y, s, maxw, sc, c, lh=None, bold=False):
        if lh is None:
            lh = 7 * sc + 3
        lines = wrap(s, maxw, sc)
        for ln in lines:
            self.text(x, y, ln, sc, c, bold)
            y += lh
        return y, len(lines)

# -------------------------------------------------------------------- PNG
def write_png(cv, path):
    raw = bytearray()
    for y in range(cv.h):
        raw.append(0)
        raw += cv.px[y * cv.w * 3:(y + 1) * cv.w * 3]
    comp = zlib.compress(bytes(raw), 9)

    def chunk(typ, data):
        c = struct.pack('>I', len(data)) + typ + data
        return c + struct.pack('>I', zlib.crc32(typ + data) & 0xffffffff)

    ihdr = struct.pack('>IIBBBBB', cv.w, cv.h, 8, 2, 0, 0, 0)
    png = b'\x89PNG\r\n\x1a\n' + chunk(b'IHDR', ihdr)
    png += chunk(b'IDAT', comp)
    png += chunk(b'IEND', b'')
    with open(path, 'wb') as f:
        f.write(png)

# ------------------------------------------------------------------ palette
CREAM = bytes([247, 243, 232])
NAVY = bytes([16, 28, 58])
NAVY2 = bytes([26, 42, 78])
GOLD = bytes([198, 158, 74])
RED = bytes([168, 44, 34])
INK = bytes([24, 24, 22])
GREY = bytes([96, 94, 88])
LGREY = bytes([210, 205, 190])
SKY = bytes([214, 230, 238])
TEAL = bytes([28, 94, 96])
WHITE = bytes([255, 255, 255])
DARKART = bytes([30, 44, 66])
SAND = bytes([232, 214, 178])
BROWN = bytes([122, 84, 52])

# ------------------------------------------------------------------ content
# 46 stories: 3 headlines + 9 secondary + 34 briefs. Every story happened
# or was first reported on Saturday 5 December 2026; sources in SELF-REVIEW.
HEADLINES = [
    ("MIDDLE EAST · CONFLICT", "STRAIT OF HORMUZ",
     "US F-16 crashes into the sea off Hormuz",
     "The pilot was rescued after the jet went down near Iran. "
     "Tehran claims another US jet shot it down; the cause is "
     "still unclear."),
    ("MARKETS · CRYPTO", "BITCOIN · GOLD",
     "Bitcoin crashes below $42,000 as gold soars",
     "Bitcoin fell to $41,541 in a night of panic selling, down "
     "a quarter in a week, while gold climbed to $3,797 as "
     "$3.7bn of leveraged bets were wiped out."),
    ("SOUTH ASIA · SECURITY", "REKO DIQ · PAKISTAN",
     "Gunmen kill five and seize hostages at copper mine",
     "Baloch separatists stormed the Reko Diq mine in Pakistan, "
     "killing five and taking hostages including South Africans "
     "and Australians, officials said."),
]
SECONDARY = [
    ("EUROPE · SECURITY", "MI6 chief accuses Russia of sabotage",
     "Metreweli warned in Doha of sabotage, assassinations and "
     "cyber attacks."),
    ("UNITED STATES · POLITICS", "Trump names Waltz press secretary",
     "The UN envoy takes the White House podium after the "
     "Signalgate row."),
    ("AFRICA · ELECTIONS", "Gambia votes; Barrow seeks third term",
     "1.1m voters cast marbles into drums; results are due "
     "on Sunday."),
    ("SPORT · MOTOR RACING", "Hadjar takes maiden pole in Abu Dhabi",
     "Hadjar lapped Yas Marina in 1:23.956; Antonelli second, "
     "Verstappen fourth."),
    ("SPORT · FOOTBALL", "Chelsea thrash Liverpool 3-0",
     "Caicedo scored first; Emegha and Estevao sealed the rout "
     "of ten-man Liverpool."),
    ("CHINA · DISASTER", "Tunnel fire in China kills 26",
     "A truck caught fire in a highway tunnel; the driver was "
     "arrested."),
    ("UNITED STATES · JUSTICE", "Bolton jailed for six months",
     "The ex-adviser was sentenced for sharing diary entries "
     "from briefings."),
    ("TECHNOLOGY · AI", "Huang said 'I don't recall' 138 times",
     "Transcripts show the Nvidia boss dodged questions 260 "
     "times in 12 hours."),
    ("SPORT · CRICKET", "Pretorius youngest in all formats",
     "His 124 v Bangladesh made him the youngest with hundreds "
     "in all formats."),
]
NUMBERS = [
    ("$41,541", "Bitcoin's overnight low"),
    ("$3,797", "Gold per ounce, up 4% in a week"),
    ("1:23.956", "Hadjar's pole lap at Yas Marina"),
    ("3-0", "Chelsea's win over Liverpool"),
]
TIMELINE = [
    ("08:00", "Gambia's polls open in Banjul"),
    ("08:15", "Iran claims F-16 was shot down"),
    ("12:30", "Chelsea v Liverpool kicks off"),
    ("14:00", "Abu Dhabi qualifying begins"),
]
BRIEFS = [
    ("MERCOSUR", "Lula warns bloc over solo trade deals"),
    ("YEMEN", "Houthi missile toward Riyadh intercepted"),
    ("HORMUZ", "Iran seizes unmanned US vessel"),
    ("UKRAINE", "Russia hits Kyiv and Kaniv dam; 12 dead"),
    ("YEMEN", "Strike hits Sanaa soap factory, one dead"),
    ("IRAN", "Araghchi: US met none of its war goals"),
    ("GAZA", "Families face storms in flooded tents"),
    ("SUDAN", "Volunteer kitchens a lifeline amid war"),
    ("LEBANON", "Hezbollah tensions rise in Beirut"),
    ("PHILIPPINES", "ICC hears Duterte death-squad case"),
    ("USA", "Trump pardons jazz legend Billie Holiday"),
    ("USA", "Trump renames forest after John Wayne"),
    ("USA", "Trump defends Huang after grilling"),
    ("USA", "Fort Hood execution to go ahead"),
    ("USA", "Huge fire engulfs St Louis warehouse"),
    ("AI", "Tallinn warns of extinction risk"),
    ("UK", "Girl who died in Channel was 11"),
    ("UK", "Man Utd fans try to block team bus"),
    ("AUSTRALIA", "McIlroy nine off lead at Open"),
    ("GERMANY", "Olise fires Bayern back to the top"),
    ("FRANCE", "Ten-man PSG win tenth straight game"),
    ("USA", "Spurs reach NBA Cup semi-finals"),
    ("UK", "Storm warnings remain as drought goes on"),
    ("UK", "Record flu admissions in South West"),
    ("UK", "Council flags shadow-fleet tanker"),
    ("UK", "Batman's bike sells for 567,000 pounds"),
    ("UK", "Bare-knuckle boxer dies after fight"),
    ("UK", "Surgeon linked to seven deaths sacked"),
    ("ITALY", "New questions in limoncello deaths"),
    ("UK", "Hugh Jackman invests in Norwich City"),
    ("WALES", "Rees-Zammit adds to injury worry"),
    ("INDIA", "Delhi air so toxic for toddlers"),
    ("SOUTH AFRICA", "Voters unhappy as ANC returns"),
    ("CUBA", "Havana condemns leaflet plane"),
]
N_STORIES = 3 + 9 + len(BRIEFS)
assert N_STORIES == 46, N_STORIES

# ------------------------------------------------------------ dotted map
# 62 x 19 grid of land cells, rough world outline.
MAP_ROWS = [
    "......####................###########.................",
    "....########....###.......###############....######.....",
    "...##########...##......##################...#######....",
    "..###########........####################....######.....",
    "...##########........##################.....#####.......",
    "....########..........###############........###........",
    ".....######...........#############..###................",
    "......####.....###############..##..#####..##...........",
    ".......##......#################....##########..........",
    "...............###############......##########.........",
    "...............#############.........########..........",
    "................###########..........######............",
    "................#########.............####....####......",
    ".................#######..............###.....######....",
    "..................#####......................#####.....",
    "...................###.........................###......",
    "...................##..........................##.......",
    "....................#..................................",
    "........................................................",
]
# story number -> (grid col, grid row) for stories 1-9
MAP_DOTS = {
    1: (40, 6),   # Strait of Hormuz
    2: (8, 6),    # US West Coast / crypto markets
    3: (44, 5),   # Reko Diq, Pakistan
    4: (28, 3),   # London
    5: (16, 5),   # Washington
    6: (26, 8),   # The Gambia
    7: (38, 8),   # Abu Dhabi
    8: (31, 4),   # London (Chelsea)
    9: (47, 6),   # China tunnel
}

# -------------------------------------------------------------------- art
def art_hormuz(cv, x, y, w, h):
    cv.rect(x, y, x + w, y + h, DARKART)
    cv.circle(x + w - 26, y + 20, 11, GOLD)
    cv.rect(x, y + h - 26, x + w, y + h, TEAL)
    cv.rect(x, y + h - 30, x + w, y + h - 26, bytes([64, 130, 138]))
    # jet silhouette
    cx, cy = x + w // 2, y + h // 2 - 6
    cv.poly([(cx - 52, cy + 6), (cx - 8, cy - 2), (cx + 40, cy - 8),
             (cx + 52, cy - 4), (cx + 8, cy + 4), (cx - 20, cy + 12)], GREY)
    cv.poly([(cx - 6, cy - 2), (cx + 6, cy - 14), (cx + 12, cy - 2)], GREY)
    cv.poly([(cx - 30, cy + 6), (cx - 18, cy + 16), (cx - 8, cy + 6)], GREY)
    cv.line(cx + 52, cy - 4, cx + 66, cy - 2, GOLD, 2)
    cv.line(cx + 52, cy - 2, cx + 64, cy + 4, GOLD, 2)
    # waves
    for i in range(4):
        wx = x + 14 + i * 52
        cv.line(wx, y + h - 12, wx + 22, y + h - 12, WHITE, 1)

def art_bitcoin(cv, x, y, w, h):
    cv.rect(x, y, x + w, y + h, bytes([24, 20, 16]))
    cv.circle(x + 52, y + 44, 26, GOLD)
    cv.circle(x + 52, y + 44, 26, GOLD, fill=False)
    cv.text(x + 52 - 9, y + 44 - 12, "B", 4, bytes([24, 20, 16]), bold=True)
    # crashing chart
    pts = [(x + 96, y + 16), (x + 130, y + 26), (x + 158, y + 22),
           (x + 190, y + 44), (x + 222, y + 40), (x + 254, y + 66),
           (x + 282, y + 78)]
    for a, b in zip(pts, pts[1:]):
        cv.line(a[0], a[1], b[0], b[1], RED, 3)
    for p in pts:
        cv.circle(p[0], p[1], 3, WHITE)
    cv.text(x + 118, y + h - 22, "-25% IN A WEEK", 2, WHITE, bold=True)

def art_mine(cv, x, y, w, h):
    cv.rect(x, y, x + w, y + h, SAND)
    cv.circle(x + w - 30, y + 22, 12, GOLD)
    cv.poly([(x, y + h), (x + 60, y + 18), (x + 130, y + h)], BROWN)
    cv.poly([(x + 110, y + h), (x + 190, y + 30), (x + 260, y + h)],
            bytes([150, 108, 66]))
    cv.poly([(x + 230, y + h), (x + 280, y + 44), (x + w, y + h)],
            bytes([96, 66, 40]))
    # mine entrance
    cv.rect(x + 118, y + h - 34, x + 168, y + h, bytes([40, 28, 18]))
    cv.poly([(x + 112, y + h - 34), (x + 143, y + h - 52),
             (x + 174, y + h - 34)], bytes([60, 42, 26]))
    cv.rect(x + 200, y + h - 26, x + 252, y + h - 8, bytes([60, 60, 60]))
    cv.circle(x + 212, y + h - 4, 6, bytes([20, 20, 20]))
    cv.circle(x + 240, y + h - 4, 6, bytes([20, 20, 20]))

def icon_box(cv, x, y, s, kind):
    cv.rect(x, y, x + s, y + s, NAVY2)
    c = GOLD
    if kind == 'mic':  # MI6 building
        cv.rect(x + 12, y + s - 22, x + s - 12, y + s - 8, c)
        cv.rect(x + 18, y + 12, x + s - 18, y + s - 22, c)
        for i in range(3):
            cv.rect(x + 20 + i * 8, y + 18, x + 24 + i * 8, y + s - 26,
                    NAVY2)
    elif kind == 'podium':
        cv.rect(x + 10, y + 14, x + s - 10, y + 20, c)
        cv.rect(x + 14, y + 20, x + 18, y + s - 10, c)
        cv.rect(x + s - 18, y + 20, x + s - 14, y + s - 10, c)
        cv.rect(x + s // 2 - 8, y + 26, x + s // 2 + 8, y + s - 10, c)
    elif kind == 'ballot':
        cv.rect(x + 10, y + 16, x + s - 10, y + s - 10, c)
        cv.rect(x + s // 2 - 12, y + 10, x + s // 2 + 12, y + 16, c)
        cv.circle(x + s // 2, y + 30, 5, NAVY2)
    elif kind == 'flag':  # chequered flag
        for r in range(4):
            for cc in range(4):
                if (r + cc) % 2 == 0:
                    cv.rect(x + 10 + cc * 7, y + 12 + r * 7,
                            x + 17 + cc * 7, y + 19 + r * 7, WHITE)
        cv.line(x + 10, y + 12, x + 10, y + s - 8, c, 2)
    elif kind == 'ball':
        cv.circle(x + s // 2, y + s // 2, 14, WHITE)
        cv.circle(x + s // 2, y + s // 2, 14, NAVY2, fill=False)
        cv.poly([(x + s // 2 - 5, y + s // 2 - 4), (x + s // 2 + 5, y + s // 2 - 4),
                 (x + s // 2, y + s // 2 + 6)], NAVY2)
    elif kind == 'flame':
        cv.poly([(x + s // 2, y + 8), (x + s - 12, y + s - 12),
                 (x + 12, y + s - 12)], bytes([220, 90, 40]))
        cv.poly([(x + s // 2, y + 22), (x + s - 18, y + s - 12),
                 (x + 18, y + s - 12)], GOLD)
    elif kind == 'scales':
        cv.line(x + s // 2, y + 10, x + s // 2, y + s - 12, c, 2)
        cv.line(x + 10, y + 14, x + s - 10, y + 14, c, 2)
        cv.poly([(x + 10, y + 14), (x + 20, y + 14), (x + 15, y + 26)], c)
        cv.poly([(x + s - 20, y + 14), (x + s - 10, y + 14),
                 (x + s - 15, y + 26)], c)
        cv.rect(x + s // 2 - 8, y + s - 12, x + s // 2 + 8, y + s - 8, c)
    elif kind == 'chip':
        cv.rect(x + 12, y + 12, x + s - 12, y + s - 12, c)
        cv.rect(x + 20, y + 20, x + s - 20, y + s - 20, NAVY2)
        for i in range(3):
            cv.line(x + 16 + i * 8, y + 8, x + 16 + i * 8, y + 12, c, 2)
            cv.line(x + 16 + i * 8, y + s - 12, x + 16 + i * 8, y + s - 8,
                    c, 2)
    elif kind == 'bat':
        cv.line(x + 14, y + s - 10, x + s - 16, y + 12, bytes([200, 170, 120]), 5)
        cv.circle(x + s - 14, y + 14, 6, RED)

# ------------------------------------------------------------------ layout
def check_fits():
    for tag, loc, title, body in HEADLINES:
        assert len(wrap(title, 324, 3)) <= 3, title
        assert len(wrap(body, 324, 1)) <= 3, body
    for tag, title, body in SECONDARY:
        assert len(wrap(title, 258, 2)) <= 2, title
        assert len(wrap(body, 258, 1)) <= 2, body
    for tag, title in BRIEFS:
        s = tag + " - " + title
        assert len(wrap(s, 318, 1)) <= 2, s
    assert len(BRIEFS) == 34
    assert N_STORIES == 46

def draw():
    cv = Canvas(W, H, CREAM)
    # ---- masthead
    cv.rect(0, 0, W, 112, NAVY)
    cv.text(16, 14, "THE DAY IN WORLD NEWS", 2, GOLD, bold=True)
    cv.text(1024 - 16 - text_w("46 STORIES · 6 CONTINENTS · ONE PAGE", 2),
            14, "46 STORIES · 6 CONTINENTS · ONE PAGE", 2, GOLD, bold=True)
    cv.text(16, 38, "Saturday 5 December 2026", 5, WHITE, bold=True)
    cv.text(16, 88, "Every story on this page happened, or was first "
            "reported, on this day.", 2, bytes([200, 205, 220]))
    cv.rect(0, 112, W, 115, GOLD)

    # ---- headlines
    arts = [art_hormuz, art_bitcoin, art_mine]
    colx = [16, 350, 684]
    for i, (tag, loc, title, body) in enumerate(HEADLINES):
        x = colx[i]
        arts[i](cv, x, 124, 324, 80)
        cv.text(x, 208, loc, 1, GREY, bold=True)
        cv.circle(x + 10, 228, 10, RED)
        cv.text(x + 4, 221, str(i + 1), 2, WHITE, bold=True)
        cv.text(x + 26, 222, tag, 1, RED, bold=True)
        y, _ = cv.para(x, 240, title, 324, 3, INK, lh=22, bold=True)
        cv.para(x, y + 4, body, 324, 1, INK, lh=10)
    cv.hline(16, 1008, 346, NAVY, 2)

    # ---- secondary: 3 cols x 3 rows
    icons = ['mic', 'podium', 'ballot', 'flag', 'ball', 'flame',
             'scales', 'chip', 'bat']
    for i, (tag, title, body) in enumerate(SECONDARY):
        r, c = divmod(i, 3)
        x = colx[c]
        y = 356 + r * 70
        icon_box(cv, x, y, 52, icons[i])
        cv.circle(x + 69, y + 7, 7, RED)
        cv.text(x + 65, y + 1, str(i + 4), 1, WHITE, bold=True)
        cv.text(x + 80, y + 2, tag, 1, RED, bold=True)
        y2, _ = cv.para(x + 62, y + 16, title, 258, 2, INK, lh=15, bold=True)
        cv.para(x + 62, y2 + 1, body, 258, 1, INK, lh=10)
    cv.hline(16, 1008, 570, NAVY, 2)

    # ---- by the numbers
    cv.text(16, 578, "BY THE", 2, RED, bold=True)
    cv.text(16, 596, "NUMBERS", 2, RED, bold=True)
    numx = [150, 380, 610, 840]
    for (num, cap), x in zip(NUMBERS, numx):
        cv.text(x, 578, num, 4, NAVY, bold=True)
        cv.text(x, 610, cap, 1, GREY)
    cv.hline(16, 1008, 622, NAVY, 2)

    # ---- map (left) + briefs (right)
    cv.text(16, 632, "WHERE THE NEWS HAPPENED", 2, NAVY, bold=True)
    mx, my = 16, 652
    cw, ch = 5, 8
    for r, row in enumerate(MAP_ROWS):
        for cc, ch2 in enumerate(row):
            if ch2 == '#':
                cv.rect(mx + cc * cw, my + r * ch,
                        mx + cc * cw + 3, my + r * ch + 5,
                        bytes([90, 110, 100]))
    for n, (gc, gr) in MAP_DOTS.items():
        dx = mx + gc * cw + 1
        dy = my + gr * ch + 2
        cv.circle(dx, dy, 7, RED)
        cv.text(dx - 3, dy - 5, str(n), 1, WHITE, bold=True)
    cv.text(16, 810, "Numbered dots mark stories 1-9.", 1, GREY)
    cv.hline(16, 330, 828, LGREY, 1)
    cv.text(16, 838, "THE DAY IN UTC", 2, NAVY, bold=True)
    ty = 862
    for t, txt in TIMELINE:
        cv.text(16, ty, t, 2, RED, bold=True)
        cv.text(84, ty + 2, txt, 1, INK)
        ty += 22
    cv.text(16, 956, "All figures as reported by the", 1, GREY)
    cv.text(16, 968, "sources named on this page.", 1, GREY)

    # ---- briefs
    cv.text(346, 632, "ALSO ON SATURDAY 5 DECEMBER - 34 MORE STORIES",
            2, RED, bold=True)
    cv.hline(346, 1008, 652, RED, 2)
    for i, (tag, title) in enumerate(BRIEFS):
        col = i // 17
        row = i % 17
        x = 346 + col * 338
        y = 662 + row * 19
        s = "%d. %s - %s" % (13 + i, tag, title)
        lines = wrap(s, 318, 1)
        for k, ln in enumerate(lines):
            cv.text(x, y + k * 9, ln, 1, INK)
    # ---- footer
    cv.hline(16, 1008, 992, NAVY, 2)
    cv.text(16, 998,
            "All stories happened or were first reported on Saturday "
            "5 December 2026. Disputed claims are attributed.", 1, GREY)
    cv.text(16, 1010,
            "Sources: Reuters, AP, Al Jazeera, BBC, CNN, Sky Sports, "
            "The Hindu, Ukrinform. Original drawings.", 1, GREY)
    return cv

def main():
    check_fits()
    cv = draw()
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    write_png(cv, os.path.join(out, "entry.png"))

if __name__ == "__main__":
    main()
