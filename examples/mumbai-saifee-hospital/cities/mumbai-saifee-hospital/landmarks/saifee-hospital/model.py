"""Saifee Hospital, Mumbai. The 2005 building beside Charni Road station.

+X runs south-east along Maharshi Karve Road and -Y faces the road, the
railway and the bay. The plan follows five adjoining machine-inferred
outlines. Heights come from the published 53.3 m and 11 storeys. The domes
are taken to rise above that figure. All facade spacing is estimated.
"""
from math import cos, pi, sin

from art import brass, glass, glow, metal, warm, washed

FRONT, REAR = -9.5, 8.9
WEST, STEP, EAST = -56.1, -46.4, 54.5        # the north-west end steps back
NOTCH, SHALLOW = -7.0, 5.8

PLACE = dict(
    name="Saifee Hospital",
    at=[72.81838, 18.95252],
    angle=-38.34,
    group="attraction",
    view=[0, -2, 27, 18.75, 60, 68],
    detail=95,
    replace=[[[WEST, NOTCH], [STEP, NOTCH], [STEP, FRONT], [EAST, FRONT], [EAST, REAR],
              [-8.5, REAR], [-8.5, SHALLOW], [-25.5, SHALLOW], [-25.5, REAR], [-38.5, REAR],
              [-38.5, SHALLOW], [WEST, SHALLOW]]],
    lot=dict(ground=[[-57.3, -10.6], [55.7, -10.6], [55.7, 10.1], [-57.3, 10.1]], surface="plaza"),
)

CREAM = "f5e0b6"
PALE = "faf4e8"
ROSE = "f0c8ac"
TRIM = "fbf6ea"
BRIGHT = washed("f4e6c6")            # window surrounds, uplit after dark
GILDED = glow("f0d5b0")              # cream domes and balustrades, floodlit after dark
HALO = glow("f2dcb4")                # the uplit surrounds of the tall windows
ROOF = "b9b1a3"
PANE = glass("38444f")
ROOM = warm("4a4f52")
CURTAIN = glass("2c3947")
STUD = warm("8a4b33")
GOLD = brass("e2ab35")
STEEL = metal("9aa0a2")

BANDS = (11.4, 22.4, 29.8)
LOW, SIDE, CENTRE = 41.6, 46.6, 52.1         # cornices. A 1.2 m parapet sits on each
RAIL = 1.2

# (kind, from, to, cornice, back wall)
BAY = 8.3
PARTS = [("wing", WEST, STEP, LOW, SHALLOW), ("end", STEP, -38.5, LOW, SHALLOW),
         ("tower", -38.5, -27.3, SIDE, REAR)]
for _i in range(3):
    PARTS.append(("bay", -27.3 + BAY * _i, -27.3 + BAY * (_i + 1), LOW + 1.3 * _i, SHALLOW if _i < 2 else REAR))
PARTS.append(("tower", -2.4, 9.8, CENTRE, REAR))
for _i in range(3):
    PARTS.append(("bay", 9.8 + BAY * _i, 9.8 + BAY * (_i + 1), LOW + 1.3 * (2 - _i), REAR))
PARTS += [("tower", 34.7, 45.9, SIDE, REAR), ("end", 45.9, EAST, LOW, REAR)]
ENTRY = -14.85

# sill, height and head of each regular row. The three top storeys share one tall window.
ROWS = [(1.0, 2.6, 1), (4.7, 2.5, 1), (8.35, 2.4, 1),
        (12.35, 2.1, 0), (15.85, 2.5, 1), (19.4, 2.4, 1),
        (23.25, 2.1, 0), (26.75, 2.4, 1)]


def occupied(*key):
    """The same rooms are lit at both detail levels."""
    n = 2166136261
    for k in key:
        n = ((n ^ int(k * 10 + 7000)) * 16777619) & 0xffffffff
    return (n >> 9) % 100 < 17


def fan(m, w, points, out, tint):
    p = [w.pt(s, z, out) for s, z in points]
    for a, b in zip(p[1:], p[2:]):
        m.tri(p[0], a, b, tint)


def pointed(s, z, width, h, fine):
    r = width / 2
    head = width * .8
    side = [(r, h - head), (r * .72, h - head * .38), (0, h)] if fine else [(r, h - head), (0, h)]
    return ([(s - r, z), (s + r, z)] + [(s + x, z + y) for x, y in side]
            + [(s - x, z + y) for x, y in side[-2::-1]])


def small(m, w, s, row, width, arched, key):
    z, h, _ = ROWS[row]
    tint = ROOM if occupied(*key, row) else PANE
    if not m.detail:
        w.panel(s, z, width, h * (.92 if arched else 1), tint, .09)
        return
    if arched:
        fan(m, w, pointed(s, z - .12, width + .36, h + .36, True), .05, BRIGHT)
        fan(m, w, pointed(s, z, width, h, True), .10, tint)
    else:
        w.panel(s, z - .12, width + .32, h + .26, BRIGHT, .05)
        w.panel(s, z, width, h, tint, .10)
    w.panel(s, z, .09, h * (.9 if arched else 1), TRIM, .13)
    w.panel(s, z - .05, width + .12, .52, BRIGHT, .17)


def tall(m, w, s, width, top, key):
    """Round-headed window through the eighth, ninth and tenth floors."""
    z = BANDS[2] + .75
    h = top - z
    n = 8 if m.detail else 3
    w.arch(s, z - .15, width + .5, h + .4, HALO, .05, n)
    w.arch(s, z, width, h, PANE, .10, n)
    for i in range(3):
        if occupied(*key, 20 + i):
            w.panel(s, z + .15 + i * 3.1, width - .1, 2.5, ROOM, .13)
    if m.detail:
        for i in range(1, 3):
            w.panel(s - width / 2 + width * i / 3, z, .07, h - width * .28, TRIM, .16)
        for i in range(1, 7):
            w.panel(s, z + i * 1.36, width, .16 if i in (2, 4) else .07, TRIM, .165)


def studs(m, w, s, top, start=0):
    """Small quatrefoil panels on the piers, drawn as lozenges."""
    heights = (6.6, 10.0, 14.2, 20.6, 24.4, 28.2, 32.4, 35.8, 39.2, 43.0)
    for z in heights if m.detail else heights[::2]:
        if not start < z < top - 1:
            continue
        r = .42 if m.detail else .58
        if m.detail:
            q = r + .16
            m.quad(w.pt(s, z - q, .06), w.pt(s + q, z, .06), w.pt(s, z + q, .06), w.pt(s - q, z, .06), TRIM)
        m.quad(w.pt(s, z - r, .1), w.pt(s + r, z, .1), w.pt(s, z + r, .1), w.pt(s - r, z, .1), STUD)


def windows(m, w, mid, count, pitch, width, side, skip=()):
    for row, (_, _, arched) in enumerate(ROWS):
        if row in skip:
            continue
        for i in range(count):
            s = mid + (i - (count - 1) / 2) * pitch
            small(m, w, s, row, width, arched, (side, mid, i))


def band(w, s, z, width, h=.75, depth=.75, tint=TRIM):
    if w.model.detail:
        w.box(s, z, width, depth, h, tint, .12)
        return
    # Seen from afar a band needs only its face and its top.
    out = .12 + depth / 2
    w.panel(s, z, width, h, tint, out)
    w.model.quad(w.pt(s - width / 2, z + h, out), w.pt(s + width / 2, z + h, out),
                 w.pt(s + width / 2, z + h, 0), w.pt(s - width / 2, z + h, 0), tint)


def parapet(m, w, s, z, width, balusters=False):
    band(w, s, z - .45, width + .1, .55, .95)
    if not m.detail:
        # One solid rail keeps the outline, seen from both sides.
        tint = GILDED
        w.panel(s, z + .1, width, RAIL - .1 if not balusters else RAIL, tint, .08)
        h = RAIL if not balusters else RAIL + .1
        a, b = s - width / 2, s + width / 2
        m.quad(w.pt(b, z, -.27), w.pt(a, z, -.27), w.pt(a, z + h, -.27), w.pt(b, z + h, -.27), tint)
        m.quad(w.pt(a, z + h, .08), w.pt(b, z + h, .08), w.pt(b, z + h, -.27), w.pt(a, z + h, -.27), tint)
    elif balusters:
        w.box(s, z + .1, width, .3, .22, GILDED, -.05)
        w.box(s, z + .95, width + .1, .4, .25, GILDED, -.05)
        n = max(2, round(width / .62))
        for i in range(n):
            w.panel(s - width / 2 + width * (i + .5) / n, z + .3, .26, .68, GILDED, .02)
        for side in (-1, 1):
            w.box(s + side * (width / 2 - .25), z, .55, .55, RAIL + .15, TRIM, -.05)
    else:
        w.box(s, z + .1, width, .35, RAIL - .1, GILDED, -.1)


def dome(m, x, y, z, r, height):
    """Drum, scalloped skirt, bulbous dome and a gilt finial."""
    n = 24 if m.detail else 10
    m.column(x, y, z, r * .95, r * .42, GILDED, n, cap=False)
    m.column(x, y, z + r * .42, r * 1.08, r * .12, TRIM, n)
    base = z + r * .54
    body = [(.94, 0), (1.0, .22), (.97, .45), (.84, .7), (.6, .93), (.3, 1.07), (.1, 1.14)]
    if not m.detail:
        body = [body[i] for i in (0, 2, 4, 6)]
    m.lathe(x, y, [(r * a, base + r * b) for a, b in body], GILDED, n)
    if m.detail:
        for i in range(n):
            a, b, c = (2 * pi * (i + k) / n for k in (0, 1, .5))
            m.tri((x + r * 1.03 * cos(b), y + r * 1.03 * sin(b), base + r * .36),
                  (x + r * 1.03 * cos(a), y + r * 1.03 * sin(a), base + r * .36),
                  (x + r * 1.05 * cos(c), y + r * 1.05 * sin(c), base + r * .12), TRIM)
    top = base + r * 1.12
    tip = z + height
    k = tip - top
    if not m.detail:
        m.lathe(x, y, [(r * .2, top), (r * .1, top + k * .5), (.03, tip)], GOLD, 5)
        return
    m.lathe(x, y, [(r * .2, top), (r * .13, top + k * .16), (r * .16, top + k * .26), (r * .06, top + k * .36),
                   (r * .1, top + k * .5), (r * .035, top + k * .62), (.03, tip)], GOLD, 8)


def turret(m, x, y, z, k=1.0):
    """The little domed kiosks that stand on the parapets."""
    m.box(x, y, z, 1.3 * k, 1.3 * k, 1.75 * k, TRIM, bottom=False)
    if m.detail:
        m.quad((x - .32 * k, y - .68 * k, z + .3 * k), (x + .32 * k, y - .68 * k, z + .3 * k),
               (x + .32 * k, y - .68 * k, z + 1.45 * k), (x - .32 * k, y - .68 * k, z + 1.45 * k), STUD)
    if m.detail:
        m.box(x, y, z + 1.75 * k, 1.6 * k, 1.6 * k, .18, TRIM)
    m.dome(x, y, z + 1.75 * k + .18, .68 * k, .95 * k, GILDED, 10 if m.detail else 5, 4 if m.detail else 2)
    if m.detail:
        m.beam((x, y, z + 2.8 * k), (x, y, z + 3.4 * k), .06, GOLD, 4, .02)


def tower(m, a, b, top, below, major):
    w = m.wall((a, FRONT), (b, FRONT))
    width, mid = b - a, (b - a) / 2
    pane = 5.0 if major else 4.5
    head = top - 2.6
    n = 14 if m.detail else 8
    w.arch(mid, .3, pane + 1.3, head + .25, TRIM, .16, n)
    w.arch(mid, .3, pane, head - .4, CURTAIN, .22, n)
    # Landings glimpsed through the dark curtain wall, a few of them lit.
    for i in range(int((head - 5) / 3.72)):
        z = 1.0 + i * 3.72
        if occupied(a, i, 3):
            side = 1 if i % 2 else -1
            w.panel(mid + side * pane * .22, z, pane * .4, 2.4, ROOM, .26)
        if m.detail:
            w.panel(mid, z + 2.95, pane, .08, "56636e", .28)
    if m.detail:
        for x in (-.25, 0, .25):
            w.panel(mid + x * pane, .3, .07, head - 1.9, "56636e", .27)
    pier = (width - pane - 1.3) / 2
    for s in (pier / 2, width - pier / 2):
        for z in BANDS:
            band(w, s, z - .4, pier)
        band(w, s, below - .45, pier, .6, .85)
        studs(m, w, s, below)
        w.panel(s, 0, pier, 1.1, "dcb295", .08)
        if m.detail:
            z = 1.9
            while z < below - 1:
                w.panel(s, z, pier, .06, "d9ab8c", .035)
                z += 1.24
            c = top - 2.2
            m.quad(w.pt(s, c - .5, .08), w.pt(s + .5, c, .08), w.pt(s, c + .5, .08), w.pt(s - .5, c, .08), TRIM)
            m.quad(w.pt(s, c - .3, .12), w.pt(s + .3, c, .12), w.pt(s, c + .3, .12), w.pt(s - .3, c, .12), "8a5b45")


def crown(m, a, b, top, major):
    """Balustrade around the tower roof, its dome and the plant beside it."""
    for p, q in (((a, FRONT), (b, FRONT)), ((b, FRONT), (b, REAR)), ((b, REAR), (a, REAR)), ((a, REAR), (a, FRONT))):
        w = m.wall(p, q)
        parapet(m, w, w.length / 2, top, w.length, True)
    x, y = (a + b) / 2, -1.6
    if major:
        m.box(x, y, top, 9.4, 9.4, .5, PALE)
        dome(m, x, y, top + .5, 4.0, 10.6)
        for side in (-1, 1):
            m.beam((x + side * 5.1, -8.2, top + .3), (x + side * 5.1, -8.2, top + 5.6), .07, STEEL, 5, .04)
        m.box(x + 2.6, 6.2, top, 3.6, 2.4, 2.3, "d9d2c4")
        m.box(x - 3, 6.3, top, 2.6, 2.0, 1.7, STEEL)
    else:
        m.box(x, y, top, 7.4, 7.4, .4, PALE)
        dome(m, x, y, top + .4, 2.95, 7.9)
        m.box(x, 6.2, top, 5.0, 2.6, 2.1, "ddd5c6")


def bay(m, a, b, top, side):
    """Pale piers carry the bands. Four small windows sit below two tall ones."""
    w = m.wall((a, FRONT), (b, FRONT))
    width, mid = b - a, (b - a) / 2
    entry = abs((a + b) / 2 - ENTRY) < 1
    windows(m, w, mid, 4, 1.62, 1.02, a, (0, 1) if entry else ())
    for x in (-1.45, 1.45):
        tall(m, w, mid + x, 2.0, top - 1.35, (a, x))
    for z in BANDS:
        band(w, mid, z - .4, width)
    parapet(m, w, mid, top, width)
    if entry:
        entrance(m, w, mid)


def pier(m, x, top, base=0):
    w = m.wall((x - .8, FRONT), (x + .8, FRONT))
    w.box(.8, base, 1.6, .5, top - base - .3, PALE, .0)
    f = m.wall((x - .8, FRONT - .25), (x + .8, FRONT - .25))
    studs(m, f, .8, top, base)
    for z in BANDS:
        if z > base:
            band(f, .8, z - .4, 1.75)
    band(f, .8, top - .45, 1.75, .6, .85)


def entrance(m, w, mid):
    """Stone portal, blank sign panel and a dark glazed porch."""
    w.panel(mid, 0, 7.5, 7.75, "8d5f4c", .08)
    w.box(mid, 7.55, 8.1, .9, .5, TRIM, .2)
    for s in (-3.5, 3.5):
        w.box(mid + s, 0, .75, .7, 7.55, "a9745c", .2)
    w.panel(mid, 5.75, 5.6, 1.15, "4a332c", .14)
    w.box(mid, 0, 5.8, 1.0, 5.1, CURTAIN, .5, "4a4f55")
    w.panel(mid, .25, 3.4, 2.7, ROOM, 1.03)
    if m.detail:
        for i in range(5):
            w.panel(mid - 2.9 + i * 1.45, 0, .08, 5.1, STEEL, 1.05)
        w.panel(mid, 3.1, 5.8, .1, STEEL, 1.055)
    m.light(*w.xy(mid, 1.2), 3.2, 7, "ffd49a")


def ends(m):
    # South-east end wall. Two pairs of windows between broad corner piers.
    w = m.wall((EAST, FRONT), (EAST, REAR))
    length = w.length
    for mid in (length / 2 - 2.65, length / 2 + 2.65):
        windows(m, w, mid, 2, 1.62, 1.02, 90)
        for x in (-.83, .83):
            tall(m, w, mid + x, 1.2, LOW - 1.6, (90 + mid, x))
    for s in (1.0, 3.7, length / 2, length - 3.7, length - 1.0):
        studs(m, w, s, LOW)
    for s in (1.15, length - 1.15):
        w.box(s, 0, 2.3, .5, LOW - .3, PALE, .0)
    f = m.wall((EAST + .25, FRONT), (EAST + .25, REAR))
    for s in (1.15, length - 1.15):
        studs(m, f, s, LOW)
    for z in BANDS:
        band(w, length / 2, z - .4, length, depth=1.0)
    parapet(m, w, length / 2, LOW, length)
    for y in (FRONT + .8, -3.2, 3.0, REAR - .8):
        turret(m, EAST - .8, y, LOW + RAIL, .8)
    # The stepped north-west end has one group of four.
    w = m.wall((WEST, SHALLOW), (WEST, NOTCH))
    length = w.length
    windows(m, w, length / 2, 4, 1.62, 1.02, 91)
    for i in range(4):
        tall(m, w, length / 2 + (i - 1.5) * 1.62, 1.2, LOW - 1.6, (91, i))
    for s in (1.4, length - 1.4):
        studs(m, w, s, LOW)
    for z in BANDS:
        band(w, length / 2, z - .4, length)
    parapet(m, w, length / 2, LOW, length)
    for y in (NOTCH + .8, SHALLOW - .8):
        turret(m, WEST + .8, y, LOW + RAIL, .8)
    # Return wall of the step.
    w = m.wall((STEP, NOTCH), (STEP, FRONT))
    for z in BANDS:
        band(w, 1.25, z - .4, 2.5)
    studs(m, w, 1.25, LOW)
    parapet(m, w, 1.25, LOW, 2.5)
    # Front walls beside the outer towers.
    for a, b, y, mid, key in ((WEST, STEP, NOTCH, 5.4, 92), (STEP, -38.5, FRONT, 4.6, 93), (45.9, EAST, FRONT, 3.5, 94)):
        w = m.wall((a, y), (b, y))
        windows(m, w, mid, 4, 1.4, .92, key, (0,) if key == 92 else ())
        for i in range(4):
            tall(m, w, mid + (i - 1.5) * 1.4, .98, LOW - 1.6, (key, i))
        for z in BANDS:
            band(w, w.length / 2, z - .4, w.length)
        parapet(m, w, w.length / 2, LOW, w.length)
        studs(m, w, 1.0 if key != 94 else w.length - 1.1, LOW)
    turret(m, STEP + .9, FRONT + .9, LOW + RAIL, .8)
    awning(m)


def awning(m):
    """Striped canopy at the foot of the north-west step."""
    a, b = WEST + .2, STEP - .1
    n = 12 if m.detail else 6
    for i in range(n):
        x, y = a + (b - a) * i / n, a + (b - a) * (i + 1) / n
        tint = "b5533f" if i % 2 else "eee3d2"
        m.quad((x, NOTCH - 2.6, 2.9), (y, NOTCH - 2.6, 2.9), (y, NOTCH - .1, 3.9), (x, NOTCH - .1, 3.9), tint)
        m.quad((x, NOTCH - 2.6, 2.5), (y, NOTCH - 2.6, 2.5), (y, NOTCH - 2.6, 2.9), (x, NOTCH - 2.6, 2.9), tint)
    m.quad((a, NOTCH - .1, 3.88), (b, NOTCH - .1, 3.88), (b, NOTCH - 2.6, 2.88), (a, NOTCH - 2.6, 2.88), "cbbfae")
    for x in (a + .15, (a + b) / 2, b - .15):
        m.beam((x, NOTCH - 2.5, 0), (x, NOTCH - 2.5, 2.9), .06, STEEL, 4)


def back(m):
    """The unseen rear wall is kept plain, with a regular ward window grid."""
    for kind, a, b, top, y in PARTS:
        w = m.wall((b, y), (a, y))
        count = max(2, round(w.length / 3.0))
        for floor in range(11):
            z = 1.1 + floor * 3.73
            lit = [occupied(a, floor, i, 5) for i in range(count)]
            for i in range(count):
                s = w.length * (i + .5) / count
                if m.detail or lit[i]:
                    w.panel(s, z, 1.4, 1.9, ROOM if lit[i] else PANE, .08 if m.detail else .11)
            if not m.detail:
                # Dark panes merge in pairs. The lit rooms stay separate.
                for i in range(0, count, 2):
                    k = min(2, count - i)
                    w.panel(w.length * (i + k / 2) / count, z, 1.4 * k + .5 * (k - 1), 1.9, "5d676e", .07)
        for z in BANDS:
            band(w, w.length / 2, z - .4, w.length, .6, .5)
        if kind != "tower":
            parapet(m, w, w.length / 2, top, w.length)


def build(m):
    for i, (kind, a, b, top, rear) in enumerate(PARTS):
        front = NOTCH if kind == "wing" else FRONT
        tint = {"tower": ROSE, "bay": CREAM}.get(kind, PALE)
        m.box((a + b) / 2, (front + rear) / 2, 0, b - a, rear - front, top, tint, top=ROOF, bottom=False)
        if kind == "tower":
            major = top == CENTRE
            tower(m, a, b, top, LOW + (2.6 if major else 0), major)
            crown(m, a, b, top, major)
        elif kind == "bay":
            bay(m, a, b, top, i)
    for start, step in ((-27.3, 1), (9.8, -1)):
        for i in (1, 2):
            x = start + BAY * i
            top = LOW + 1.3 * (i if step > 0 else 3 - i)
            pier(m, x, top, 8 if abs(x - ENTRY) < 5 else 0)
            turret(m, x, FRONT + .75, top + RAIL * .5, 1.25 if top > LOW + 2 else .95)
    ends(m)
    back(m)
    # Low plant and lift housings behind the parapets.
    for x, y, w, d, h in ((-51.5, 0, 6, 5, 2.6), (-42.3, .4, 4.4, 5, 2.0), (-19, 1.2, 9, 4, 2.4),
                          (18, 2.0, 7, 5, 2.2), (28, 2.6, 6, 5, 2.6), (49.8, 1.0, 4.4, 6, 2.6)):
        z = next(p[3] for p in PARTS if p[1] <= x < p[2])
        m.box(x, y, z, w, d, h, "d5ccbc", top="c5bcae", bottom=False)
        if m.detail:
            for i in range(3):
                m.box(x - w / 2 + (i + .5) * w / 3, y, z + h, .95, 1.4, .7, STEEL, bottom=False)
    for x in (-51, -42.5, -23, -6.5, 14, 30.5, 50):
        y = NOTCH if x < STEP else FRONT
        m.light(x, y - .8, 3.0, 5.5, "ffc673")
