"""Draws lofi.gif: a kid with locs, a laptop, a record and a rainy night. Needs pillow."""
import math, random
from pathlib import Path
from PIL import Image, ImageDraw

HERE = Path(__file__).parent
W, H, SCALE, N, BEAT, MS = 288, 160, 3, 40, 10, 80      # 4 beats at 75 bpm
OUT = "#241a33"
SKIN, SKIN_D, SKIN_L = "#8a5236", "#673a30", "#b4744a"
LOC, LOC_D, LOC_L, LOC_O = "#1c1a24", "#100e16", "#4b495a", "#08070c"
HOOD, HOOD_D, HOOD_L = "#e2a744", "#b3743a", "#f7d07c"
PANT, PANT_D = "#4b5a8c", "#374070"
BAG, BAG_D, BAG_L = "#a8505c", "#763a55", "#cf7a70"
rnd = random.Random(9); TAU = math.tau
BAYER = [[0,8,2,10],[12,4,14,6],[3,11,1,9],[15,7,13,5]]
WIN = (214, 48, 34)                                      # round window

def rgb(h): return tuple(int(h[i:i+2], 16) for i in (1, 3, 5))
def ramp(colors, v, x, y):
    v = max(0, min(len(colors) - 1.001, v)); i = int(v)
    return colors[i + (v - i > (BAYER[y % 4][x % 4] + .5) / 16)]

def backdrop():
    im = Image.new("RGB", (W, H)); px = im.load(); d = ImageDraw.Draw(im)
    wall = [rgb(c) for c in ("#2d2444", "#3d2d52", "#573a5c", "#7a4c62", "#a3665f")]
    floor = [rgb(c) for c in ("#38263f", "#4d3047", "#6b4150", "#8c5a55")]
    for y in range(H):
        for x in range(W):
            g = math.hypot((x - 34) * .8, y - 52) / 34
            px[x, y] = ramp(wall, 4.2 - g * 1.05, x, y) if y < 122 else ramp(floor, 3.4 - math.hypot(x - 60, (y - 126) * 2) / 60, x, y)
    # sloped attic beams and floorboards
    for x0, x1 in ((0, 62), (288, 250)):
        d.line((x0, 34, x1, 0), OUT, 9); d.line((x0, 34, x1, 0), "#6d4350", 6); d.line((x0, 32, x1, -2), "#8f5b58", 1)
    d.rectangle((0, 119, W, 122), "#6d4350"); d.line((0, 118, W, 118), OUT); d.line((0, 119, W, 119), "#96605a"); d.line((0, 123, W, 123), OUT)
    for y in (131, 141, 152): d.line((0, y, W, y), "#3a2640")
    for i in range(14): x = i * 23 + (i % 3) * 5; y = (124, 132, 142)[i % 3]; d.line((x, y, x, y + 7), "#3a2640")
    # window: hills of rooftops under a rain-blue sky
    cx, cy, r = WIN
    pane = Image.new("RGB", (W, H)); p = ImageDraw.Draw(pane); pp = pane.load()
    sky = [rgb(c) for c in ("#1d2b53", "#29417a", "#3f649c", "#6f8fb8")]
    for y in range(cy - r, cy + r + 1):
        for x in range(cx - r, cx + r + 1): pp[x, y] = ramp(sky, (y - cy + r) / r * 1.5, x, y)
    # Washington, DC: the Monument and the Capitol, floodlit over a street of rowhouses
    p.ellipse((174, 66, 256, 100), "#2c4168")
    p.polygon([(193, 76), (194, 28), (197, 23), (200, 28), (201, 76)], "#d8dcea"); p.polygon([(198, 76), (198, 25), (200, 28), (201, 76)], "#98a4c8")
    p.line((194, 28, 200, 28), "#98a4c8"); p.line((194, 41, 200, 41), "#b9c1da")
    lit, shade, gap = "#f2e6cc", "#b3a9b8", "#6f6a8c"
    p.rectangle((218, 67, 246, 76), lit); p.rectangle((240, 67, 246, 76), shade); p.line((218, 67, 246, 67), "#fff6e0")
    for x in range(220, 246, 3): p.line((x, 69, x, 75), gap)
    p.rectangle((224, 61, 238, 67), lit); p.rectangle((235, 61, 238, 67), shade)
    for x in range(226, 238, 2): p.line((x, 62, x, 66), gap)
    p.pieslice((224, 52, 238, 69), 180, 360, lit); p.pieslice((231, 52, 238, 69), 270, 360, shade); p.rectangle((224, 61, 238, 61), "#fff6e0")
    p.rectangle((230, 50, 232, 53), lit)
    for k, (x, w, t, c) in enumerate([(178,10,73,"#5a3148"),(188,9,75,"#33405f"),(197,10,73,"#6a4048"),(207,9,75,"#46325a"),(216,10,74,"#5a3148"),(226,9,76,"#33405f"),(235,10,74,"#6a4048"),(245,9,75,"#46325a")]):
        p.rectangle((x, t, x + w - 1, 90), c); p.line((x, t, x + w - 1, t), "#a3808c")
        if k % 2 == 0: p.polygon([(x, t), (x + 2, t - 4), (x + 4, t)], c)
        for xx in (x + 2, x + 6): p.rectangle((xx, t + 3, xx + 1, t + 5), "#ffcf70" if (k + xx) % 3 else "#262244")
    mask = Image.new("1", (W, H)); ImageDraw.Draw(mask).ellipse((cx - r, cy - r, cx + r, cy + r), 1)
    im.paste(pane, (0, 0), mask)
    return im, mask
BACK, PANE = backdrop()
RAIN = [(rnd.randint(176, 252), rnd.randint(0, 79), rnd.choice((4, 6))) for _ in range(42)]

def furniture(im, f):
    d = ImageDraw.Draw(im); cx, cy, r = WIN
    rain = im.copy(); q = ImageDraw.Draw(rain)
    for x, y, v in RAIN:                                  # v*N is a multiple of 80: loops cleanly
        yy = (y + v * f) % 80 + 6; q.line((x, yy, x - 1, yy + v), "#a9c4e6" if v == 6 else "#5f82b5")
    im.paste(rain, (0, 0), PANE); d = ImageDraw.Draw(im)
    if f % 20 < 10: d.point([(196, 30), (199, 30)], "#ff5a5a")   # the Monument's red aircraft lights
    for w, c in ((r + 5, OUT), (r + 4, "#7a4c56"), (r + 3, "#a56d62")): d.ellipse((cx-w, cy-w, cx+w, cy+w), outline=c, width=2 if c != OUT else 1)
    d.ellipse((cx-r, cy-r, cx+r, cy+r), outline=OUT); d.line((cx, cy-r, cx, cy+r), "#7a4c56", 3); d.line((cx-r, cy, cx+r, cy), "#7a4c56", 3)
    # arcade cabinet running a made-up game about a hopping blob
    d.polygon([(8,36),(48,36),(50,66),(56,80),(52,86),(52,127),(6,127),(6,86)], "#3f3f86", OUT); d.rectangle((6, 88, 9, 126), "#e0607e"); d.rectangle((49, 88, 52, 126), "#e0607e")
    d.rectangle((10, 38, 46, 47), "#ffd98a", OUT)
    for k, c in enumerate(("#e0607e", "#3f7fc0", "#e0607e", "#3f7fc0", "#e0607e")): d.polygon([(14+k*6,45),(17+k*6,40),(20+k*6,45)], c)
    d.rectangle((11, 50, 46, 75), "#16162c", OUT); d.rectangle((13, 52, 44, 73), "#2b4f9c"); d.rectangle((13, 52, 44, 56), "#3f6fc0")
    for k in range(5):
        x = 13 + (k * 8 - f * 2) % 40                      # 80 px of scroll per loop, so it repeats cleanly
        if x <= 42: d.rectangle((x, 60 + k % 2 * 3, min(44, x + 2), 62 + k % 2 * 3), "#ffd166")
    d.rectangle((13, 70, 44, 73), "#58b368"); d.line((13, 70, 44, 70), "#a6e07a")
    hop = round(9 * abs(math.sin(TAU * f / 20))); d.rectangle((20, 64 - hop, 26, 69 - hop), "#ff9ac0"); d.point([(23, 66 - hop), (25, 66 - hop)], OUT)
    d.polygon([(9,78),(50,78),(55,82),(51,86),(7,86)], "#26264f", OUT); d.line((17, 82, 17, 77), "#c4c6d0"); d.rectangle((16, 75, 18, 77), "#e0607e")
    for k, c in enumerate(("#ffd166", "#5df2d6", "#ff8fb1")): d.rectangle((30 + k * 6, 81, 32 + k * 6, 82), c)
    d.rectangle((20, 96, 38, 114), "#26264f", OUT); d.rectangle((24, 101, 26, 107), "#ffd166"); d.rectangle((32, 101, 34, 107), "#ffd166")
    # poster for another game that does not exist: a rocket and a ringed planet
    d.rectangle((62, 20, 87, 51), "#1f2450", OUT); d.rectangle((63, 21, 86, 50), outline="#e8dcc4")
    d.ellipse((72, 25, 82, 35), "#e0785a"); d.line((69, 33, 85, 27), "#ffd98a"); d.polygon([(70,45),(70,39),(73,35),(76,39),(76,45)], "#e8dcc4"); d.point((73, 40), "#3f7fc0"); d.rectangle((71, 46, 75, 47), "#ffab2e")
    for q in ((66,25),(67,38),(83,41),(80,46)): d.point(q, "#fff3cc")
    # neon game pad, pulsing with the beat
    c = "#7df9ff" if f % BEAT < 6 else "#4fb8dd"
    d.rounded_rectangle((60, 57, 84, 70), 5, "#33264f", c); d.line((64, 63, 70, 63), c); d.line((67, 60, 67, 66), c); d.rectangle((76, 64, 77, 65), "#ff8fb1"); d.rectangle((79, 61, 80, 62), "#ffd166")
    # shelf of cartridges and a trophy
    d.rectangle((148, 40, 174, 42), "#a56d62", OUT)
    for k, c in enumerate(("#8a8fa8", "#e0607e", "#58b368", "#ffcf70")): d.rectangle((149+k*4, 29, 152+k*4, 39), c, OUT); d.point((150+k*4, 32), "#fff3e0")
    d.polygon([(167,29),(173,29),(172,34),(168,34)], "#ffd166", OUT); d.line((170, 34, 170, 38), "#ffd166"); d.line((168, 39, 172, 39), "#ffd166")
    # crate, records, turntable
    d.rectangle((206, 104, 268, 137), "#9a6350", OUT); d.line((207, 105, 267, 105), "#c98a68"); d.rectangle((210, 110, 264, 134), "#3a2640", OUT)
    x = 212
    for i in range(9):
        c = ["#e0785a", "#f0c46a", "#5fa8a0", "#c987b8", "#e8dcc4", "#6f7fc4"][(i * 5 + i // 4) % 6]; t = 113 + (i * 7) % 3
        d.rectangle((x, t, x + 2, 133), c); x += 3
    # console and pad share the crate with the vinyl
    d.line((239, 110, 239, 134), "#9a6350", 2); d.rectangle((242, 124, 262, 132), "#c4c6d0", OUT); d.rectangle((244, 126, 252, 127), "#4b495a"); d.point((259, 129), "#7dff9a")
    d.rounded_rectangle((244, 114, 260, 121), 3, "#6f6a9c", OUT); d.line((247, 117, 249, 117), "#fff3e0"); d.point([(248, 116), (248, 118)], "#fff3e0"); d.point((255, 118), "#ff8fb1"); d.point((257, 116), "#ffd166")
    d.rectangle((208, 95, 266, 103), "#c98a68", OUT); d.line((209, 96, 265, 96), "#eeb98a"); d.rectangle((256, 99, 261, 100), "#fff3cc")
    d.ellipse((212, 86, 250, 97), OUT); d.ellipse((216, 88, 246, 95), outline="#5a4a6c"); d.ellipse((225, 89, 237, 94), "#e0785a")
    a = TAU * f / (N / 2)
    d.line((231 + 7 * math.cos(a), 91.5 + 2 * math.sin(a), 231 + 16 * math.cos(a), 91.5 + 4 * math.sin(a)), "#a493bd"); d.point((231 + round(4 * math.cos(a)), 91 + round(1.4 * math.sin(a))), "#fff3cc")
    d.line([(258, 95), (258, 86), (243, 90)], OUT, 3); d.line([(258, 95), (258, 86), (243, 90)], "#e8dcc4", 1)
    # rug
    d.ellipse((38, 131, 262, 170), "#4a5f7c", OUT); d.ellipse((46, 134, 254, 168), outline="#d9b88a"); d.ellipse((56, 137, 244, 166), outline="#6f8fa8")

def dog(d, f):
    """A big black pyredoodle: all curls, sound asleep."""
    br = round((1 + math.sin(TAU * f / N)) / 2)
    CR, CR_D, CR_L, INK = "#292733", "#4e4b60", "#7d7994", "#0b0910"
    def fluff(balls):
        for x, y, q in balls: d.ellipse((x-q-1, y-q-1, x+q+1, y+q+1), INK)
        for x, y, q in balls: d.ellipse((x-q, y-q, x+q, y+q), CR)
        for k, (x, y, q) in enumerate(balls):               # curls
            for ax, ay in ((-q//2, -q//3), (q//3, q//4), (0, -q//2-1)): d.arc((x+ax-2, y+ay-2, x+ax+2, y+ay+2), 160, 20, CR_D); d.point((x+ax-1, y+ay-3), CR_L)
    fluff([(262, 147, 5), (268, 143, 5), (272, 138, 4)])     # plume of a tail
    fluff([(212, 137-br, 9), (223, 132-br, 10), (236, 131-br, 11), (248, 136-br, 10), (255, 144, 9), (244, 147, 9), (230, 147, 10), (216, 147, 9)])
    fluff([(207, 151, 5), (199, 153, 4)])                    # front paw
    fluff([(195, 134, 7), (203, 133, 7), (199, 140, 9)])     # head with a mop on top
    fluff([(189, 145, 5), (195, 146, 5)])                    # muzzle
    d.rounded_rectangle((182, 141, 187, 145), 1, INK); d.point((183, 142), "#d9d5e6")
    d.line((188, 149, 195, 149), "#7d7994"); d.arc((190, 136, 196, 141), 20, 160, "#b5b0c8")
    fluff([(208, 138, 5), (210, 144, 5), (209, 149, 4)])     # floppy ear
    for k in range(2):
        p = (f / N + k / 2) % 1; x, y = 184 - round(8 * p), 128 - round(20 * p); z = 2 + round(2 * p)
        if p < .85: d.line([(x, y), (x + z, y), (x, y + z), (x + z, y + z)], "#e8dcc4")

def loc(d, root, tip, bend, w=2):
    n = 16; pts = []
    mx, my = (root[0] + tip[0]) / 2 + bend, (root[1] + tip[1]) / 2
    for i in range(n + 1):
        t = i / n; pts.append(((1-t)**2*root[0] + 2*t*(1-t)*mx + t*t*tip[0], (1-t)**2*root[1] + 2*t*(1-t)*my + t*t*tip[1]))
    for x, y in pts: d.ellipse((round(x)-w-1, round(y)-w-1, round(x)+w+1, round(y)+w+1), LOC_O)
    for x, y in pts: d.ellipse((round(x)-w, round(y)-w, round(x)+w, round(y)+w), LOC)
    last = None
    for x, y in pts:                                      # twisted texture
        x, y = round(x), round(y)
        if last is None or math.hypot(x - last[0], y - last[1]) >= 3.6: d.line((x - w + 1, y, x, y - 1), LOC_L); d.point((x + w - 1, y + 1), LOC_D); last = x, y

CX = 120
def head(im, f, down, lean):
    d = ImageDraw.Draw(im); hy = round(3 * down)
    def P(x, y): return CX + x + lean * (96 - y) / 60, y + hy     # the whole head tilts from the neck
    lag = 2.6 * math.sin(TAU * (f - 3) / (2 * BEAT)); hop = 1.5 * math.cos(TAU * (f - 3) / BEAT)
    # neck, face, ears
    d.polygon([P(-7, 78), P(7, 78), (CX + 9, 96), (CX - 9, 96)], SKIN_D, OUT)
    d.polygon([P(-18,46), P(-13,38), P(13,38), P(18,46), P(19,62), P(16,73), P(8,81), P(0,83), P(-8,81), P(-16,73), P(-19,62)], SKIN, OUT)
    d.polygon([P(12,42), P(15,42), P(18,47), P(18,62), P(15,72), P(8,80), P(3,81), P(11,70)], SKIN_D)
    x, y = P(-11, 69); d.ellipse((x-3, y-1, x+3, y+2), "#a85c48"); x, y = P(10, 69); d.ellipse((x-3, y-1, x+3, y+2), "#8a4a40")
    # sleepy eyes on the screen, one slow blink per loop
    shut = 24 <= f <= 27
    for s in (-1, 1):
        x, y = map(round, P(s * 8, 63))
        if shut: d.arc((x-4, y-3, x+4, y+2), 20, 160, OUT, 1)
        else:
            d.rectangle((x-3, y, x+3, y+2), "#fff3e0"); d.rectangle((x-1, y+1, x+1, y+3), OUT); d.point((x, y+2), "#8fd8e8"); d.line((x-4, y-1, x+4, y-1), OUT, 2); d.point((x + s*5, y), OUT)
        d.line((x-4, y-6 + (s < 0), x+4, y-6 + (s > 0)), LOC_D, 2)
    x, y = map(round, P(0, 71)); d.line((x-2, y, x+2, y), SKIN_D); d.point((x-1, y-2), SKIN_L); d.point((x-1, y-3), SKIN_L)
    x, y = map(round, P(0, 76)); d.line((x-3, y, x+3, y), OUT); d.point([(x-4, y-1), (x+4, y-1)], OUT); d.line((x-1, y+2, x+1, y+2), "#a85c48")
    # hair pulled straight back from a crisp lineup: locs run up and over to the tie behind
    d.polygon([P(-19,56), P(-20,45), P(-18,35), P(-13,29), P(-6,26), P(6,26), P(13,29), P(18,35), P(20,45), P(19,56)], LOC, LOC_O)
    xs = (-17, -13, -9, -5, -2, 2, 5, 9, 13, 17)
    for x in xs:
        for q in range(15):
            t = q / 14; u, v = P(x * (1 - .5 * t * t), 47 - 20 * t + abs(x) * .22 * t)
            d.point((round(u), round(v)), LOC_L if q % 3 else LOC)
    for x, x2 in zip(xs, xs[1:]):                         # clean parts, scalp showing near the front
        m = (x + x2) / 2
        for q in range(11):
            t = q / 14; u, v = P(m * (1 - .5 * t * t), 47 - 20 * t + abs(m) * .22 * t)
            d.point((round(u), round(v)), SKIN_D if q < 6 else LOC_O)
    # the lineup itself: straight across, squared at the temples, sharp down the sides
    d.polygon([P(-15,45), P(15,45), P(15,50), P(17,52), P(17,56), P(-17,56), P(-17,52), P(-15,50)], SKIN)
    d.polygon([P(12,45), P(15,45), P(15,50), P(17,52), P(17,56), P(12,56)], SKIN_D)
    d.line((P(-13, 46), P(9, 46)), SKIN_L)
    # square gold glasses, with a glint that crosses the lenses once per loop
    GOLD, GOLD_D, GOLD_L = "#f2bd3d", "#b8802a", "#fff0b0"
    for q in (-1, 1):
        x, y = map(round, P(q * 8, 64))
        d.rectangle((x-6, y-5, x+6, y+5), outline=GOLD); d.line((x-5, y+5, x+5, y+5), GOLD_D); d.line((x-5, y-5, x-1, y-5), GOLD_L)
        d.line((x+q*7, y-2, x+q*9, y-2), GOLD_D)
        if 14 <= f - (q > 0) * 2 <= 17: g = f - (q > 0) * 2 - 14; d.line((x-4+g*2, y+3, x-1+g*2, y-3), "#fff8e0")
    x, y = map(round, P(0, 63)); d.line((x-1, y, x+1, y), GOLD)
    # headphones
    x0, y0 = P(-24, 21); x1, y1 = P(24, 82)
    d.arc((x0-1, y0-1, x1+1, y1+1), 184, 356, OUT, 6); d.arc((x0, y0, x1, y1), 184, 356, "#9a9ca8", 4); d.arc((x0+1, y0, x1-1, y1), 215, 290, "#d9dbe3", 1)
    for s in (-1, 1):
        x, y = map(round, P(s * 23, 62)); d.rounded_rectangle((x-6, y-10, x+6, y+10), 4, "#62646f", OUT); d.rounded_rectangle((x-4, y-8, x+3, y+7), 3, "#9a9ca8"); d.line((x-3, y-5, x-3, y+3), "#d9dbe3"); d.rectangle((x-1, y-2, x+1, y+2), "#c4c6d0")

def back_hair(d, f, down, lean):
    """The rest of the length, hanging behind the neck and shoulders."""
    sway = 1.6 * math.sin(TAU * (f - 3) / (2 * BEAT)); y0 = 50 + 3 * down
    for x, tx, ty in ((-9,-13,108),(9,13,108),(-5,-9,108),(5,9,108),(0,0,108)):
        loc(d, (CX + x + lean * .7, y0), (CX + tx + sway, ty), x * .3)

def frame(f):
    im = BACK.copy(); furniture(im, f); d = ImageDraw.Draw(im)
    b = (f % BEAT) / BEAT; down = (1 + math.cos(TAU * b)) / 2; lean = 3 * math.sin(TAU * f / (2 * BEAT))
    ty = round(down)
    # beanbag
    d.ellipse((54, 78, 186, 154), BAG_D, OUT); d.ellipse((56, 79, 178, 148), BAG); d.ellipse((66, 83, 118, 116), BAG_L); d.ellipse((72, 88, 134, 126), BAG)
    d.arc((60, 100, 110, 160), 250, 330, BAG_D); d.arc((140, 92, 184, 150), 200, 280, BAG_D)
    back_hair(d, f, down, lean)
    # hoodie
    d.polygon([(CX-14,91+ty),(CX+14,91+ty),(CX+29,97+ty),(CX+35,112),(CX+30,136),(CX-30,136),(CX-35,112),(CX-29,97+ty)], HOOD, OUT)
    d.polygon([(CX+15,93+ty),(CX+28,98+ty),(CX+34,112),(CX+29,135),(CX+18,135)], HOOD_D); d.line((CX-28,99+ty,CX-15,93+ty), HOOD_L)
    d.ellipse((CX-20, 86+ty, CX+20, 101+ty), HOOD_D, OUT); d.ellipse((CX-15, 85+ty, CX+15, 96+ty), "#8a5636")
    head(im, f, down, lean); d = ImageDraw.Draw(im)
    for s in (-1, 1): d.line((CX+s*6, 100+ty, CX+s*6, 108+ty+round(down)), "#fff3cc")
    # crossed legs and striped socks
    d.polygon([(CX+8,128),(CX+34,122),(CX+52,133),(CX+50,143),(CX+10,149)], PANT_D, OUT); d.polygon([(CX-8,128),(CX-34,122),(CX-52,133),(CX-50,143),(CX-10,149)], PANT, OUT)
    d.polygon([(CX+48,137),(CX+44,146),(CX-14,152),(CX-16,144)], PANT_D, OUT); d.polygon([(CX-48,137),(CX-44,146),(CX+14,152),(CX+16,144)], PANT, OUT)
    d.line((CX-44,130,CX-32,125), "#7486b8")
    for s in (-1, 1):
        x = CX + s * 21; tap = 1 if s > 0 and b < .3 else 0
        d.rounded_rectangle((x-9, 143+tap, x+9, 153+tap), 4, "#f3e6cc", OUT); d.line((x-s*4, 144+tap, x-s*4, 152+tap), "#e0785a", 2)
    d.polygon([(CX-16,130),(CX+16,130),(CX+16,147),(CX-16,147)], PANT); d.line((CX-16,147,CX+16,147), OUT)
    # laptop: warm lid, a tiny code mark, and light spilling up
    d.polygon([(CX-27,132),(CX+27,132),(CX+30,137),(CX-30,137)], "#8f86a8", OUT)
    for s in (-1, 1):
        t = [0, 1, 0, 2, 1][(f + (2 if s > 0 else 0)) % 5]
        d.polygon([(CX+s*35,108+ty),(CX+s*41,124),(CX+s*32,134),(CX+s*25,130),(CX+s*28,119)], HOOD if s < 0 else HOOD_D, OUT)
        d.rounded_rectangle((CX+s*26-5, 126+t, CX+s*26+5, 134+t), 3, SKIN, OUT); d.line((CX+s*26-2, 127+t, CX+s*26+2, 127+t), SKIN_L)
    d.rounded_rectangle((CX-23, 107, CX+23, 134), 2, "#c9c0d8", OUT); d.line((CX-21, 108, CX+21, 108), "#e9f7ff"); d.rectangle((CX-22, 130, CX+22, 133), "#a096b8")
    d.line([(CX-6,116),(CX-10,120),(CX-6,124)], "#5a4a7c", 2); d.line([(CX+6,116),(CX+10,120),(CX+6,124)], "#5a4a7c", 2); d.line((CX+2,115,CX-2,125), "#e0785a", 2)
    dog(d, f)
    # mug and steam
    d.rectangle((62, 138, 73, 149), "#e8dcc4", OUT); d.arc((57, 140, 65, 147), 90, 270, OUT, 2); d.line((63, 143, 72, 143), "#e0785a", 2)
    for k in range(9):
        if (k + f // 4) % 5: d.point((67 + round(2 * math.sin(k * .7 - TAU * f / (N / 2))), 135 - k * 2), "#e9dcef")
    # notes float up from the record
    for k, c in enumerate(["#f7d07c", "#8fc9c0", "#f0a0a0"]):
        p = (f / N + k / 3) % 1
        if p < .8:
            x, y = 236 + round(6 * math.sin(p * 9 + k)) + k * 6, 82 - round(34 * p)
            for o, col in ((1, OUT), (0, c)): d.rectangle((x+o, y+6+o, x+2+o, y+7+o), col); d.line((x+3+o, y+o, x+3+o, y+6+o), col); d.line((x+4+o, y+1+o, x+5+o, y+2+o), col)
    # dust in the arcade glow
    for k in range(7):
        p = (f / N + k * .37) % 1
        d.point((18 + (k * 23) % 50 + round(3 * math.sin(TAU * p + k)), 110 - round(44 * p)), "#ffe3a6")
    return im

frames = [frame(f) for f in range(N)]
sheet = Image.new("RGB", (W * 5, H * 8))
for i, f in enumerate(frames): sheet.paste(f, (i % 5 * W, i // 5 * H))
pal = sheet.quantize(255, Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE)
big = [f.quantize(palette=pal, dither=Image.Dither.NONE).resize((W * SCALE, H * SCALE), Image.NEAREST) for f in frames]
big[0].save(HERE / "lofi.gif", save_all=True, append_images=big[1:], duration=MS, loop=0)
big[5].save(HERE / "still.png", optimize=True)
print((HERE / "lofi.gif").stat().st_size // 1024, "KB")
