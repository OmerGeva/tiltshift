"""Mills Building, 234 Bush Street addition. Local metres, Bush Street front along -Y. See source.json."""
from math import cos, pi, sin

from art import brick, glass, metal, warm, window

# Survey outline. The notch is this lot's part of the shared light court.
PLAN = [(-10.4, -2), (10.39, -2), (9.38, 40.31), (-10.03, 40.48),
        (-10.14, 27.93), (1.32, 27.87), (1.26, 12.76), (-10.27, 12.87)]
COURT = [(-10.27, 12.87), (1.26, 12.76), (1.32, 27.87), (-10.14, 27.93)]
PLACE = dict(name="Mills Building, 234 Bush Street Addition", at=[-122.4014881, 37.7912057], angle=9.19,
             group="building", order=90, view=[0, -2, 27, 19.55, 62, 71], detail=50,
             # The survey reference point lies in the court, so the mask fills the notch.
             replace=[[PLAN[0], PLAN[1], PLAN[2], PLAN[3]]])

BUFF, BUFF_SIDE = brick("d2b083"), "c6a67e"
MARBLE, MARBLE_TRIM, MARBLE_SHADE = "d6d8d6", "e2e3df", "bcc0bf"
CLAY, CLAY_LIGHT, CLAY_DARK = "d5b083", "dfc299", "ad885e"
CORNICE, CORNICE_DARK = "b8976f", "97795a"
COURT_WALL, COURT_TRIM = "d8d3c6", "e5e0d3"
ROOF, COPING, LOW_ROOF = "ddd3bb", "e9e1cc", "b5977a"
DARK, SASH, BRONZE = glass("35424b"), "2f3231", "4b4036"
ROOM, SHOP = window("6a6a60"), warm("6d5b42")
STEEL, SKY = metal("a7adac"), glass("8298a0")

ROOFLINE, TOP = 43.7, 44.7
LOW, FLOOR3, FLOOR4, FLOOR9, FLOOR10 = 11.05, 10.95, 15.1, 34.75, 39.65
# Bay centres along the front, in metres from the west corner.
ARCADE, PAIR = [1.95, 5.45, 8.95, 12.4], 17.45
BAYS = ARCADE + [PAIR]
PIERS = [3.7, 7.2, 10.67]
SHAFT = [15.1, 18.95, 22.8, 26.65, 30.45]
LEFT, RIGHT, SPRING, HALF, DEEP = .78, 13.57, 32.25, 1.17, -.42
# Occupied rooms as (storey, bay), shared by both detail levels.
OCCUPIED = {(2, 1), (2, 4), (3, 0), (3, 3), (4, 2), (5, 0), (5, 4), (6, 1), (6, 3), (7, 2), (8, 0), (9, 3), (9, 4)}
LOGGIA_LIT = {1, 4}


def pane(storey, bay):
    return ROOM if (storey, bay) in OCCUPIED else DARK


def sash(m, w, s, z, width, height, paint, out):
    w.panel(s, z, width, height, paint, out)
    if m.detail:
        w.panel(s, z + height * .5, width, .1, SASH, out + .04)
        for k in (-1, 1):
            w.panel(s + k * (width / 2 - .04), z, .08, height, SASH, out + .04)


def shell(m):
    """Walls and roof caps. The arcade opening in the front is left for a recess."""
    walls = m.walls(PLAN)
    front = walls[0]
    end = front.length

    def face(a, b, low, high, paint):
        m.quad(front.pt(a, low), front.pt(b, low), front.pt(b, high), front.pt(a, high), paint)
    face(0, end, -3, FLOOR3, MARBLE)
    face(0, end, FLOOR3, FLOOR4, CLAY)
    face(0, LEFT, FLOOR4, FLOOR9, BUFF)
    face(RIGHT, end, FLOOR4, FLOOR9, BUFF)
    face(0, end, FLOOR9, ROOFLINE, BUFF)
    for i, w in enumerate(walls[1:], 1):
        paint = COURT_WALL if i in (4, 5, 6) else BUFF_SIDE
        low = LOW if i in (4, 5, 6) else -3
        m.quad(w.pt(0, low), w.pt(w.length, low), w.pt(w.length, ROOFLINE), w.pt(0, ROOFLINE), paint)
    m.cap(PLAN, ROOFLINE, ROOF)
    return walls


def shops(m, w):
    """Marble piers, tall shopfronts and blank dark transom panels."""
    openings = [(1.75, 2.1), (5.4, 2.2), (8.9, 2.25), (12.5, 2.4), (17.45, 2.9)]
    for i, (s, width) in enumerate(openings):
        w.panel(s, .05, width, 4.45, BRONZE, .04)
        w.panel(s, .75 if i != 2 else .1, width - .16, 2.6 if i != 2 else 3.25, SHOP if i in (1, 4) else DARK, .08)
        if m.detail:
            w.panel(s, 3.42, width, .12, SASH, .12)
            if i == 2:
                w.panel(s, .1, .1, 2.4, SASH, .12)
                w.panel(s, 2.5, width - .16, .12, SASH, .12)
            elif i == 4:
                for k in (-.48, .48):
                    w.panel(s + k, .75, .08, 2.6, SASH, .12)
    for s, width in ((.35, .62), (3.5, 1.2), (7.12, 1), (10.65, .95), (14.85, 1.95), (19.85, 1.7)):
        w.box(s, -1, width, .3, 5.35, MARBLE, .1)
        w.box(s, 4.3, width + .14, .48, .52, MARBLE_TRIM, .12)
        if m.detail:
            w.box(s, -1, width + .1, .4, 1.5, MARBLE_SHADE, .12)
            w.box(s, 4.18, width + .06, .38, .1, MARBLE_SHADE, .12)


def lower_floors(m, w):
    end = w.length
    for b, s in enumerate(BAYS):
        w.panel(s, 6.05, 2.08, 3.95, MARBLE_TRIM, .06)
        sash(m, w, s, 6.25, 1.62, 3.5, pane(2, b), .11)
        w.box(s, 5.9, 2.2, .36, .2, MARBLE_TRIM, .15)
        sash(m, w, s, 11.3, 1.6, 2.4, pane(3, b), .07)
        if m.detail:
            w.box(s, 9.98, 2.2, .26, .14, MARBLE_TRIM, .1)
            for k in (-.9, .9):  # colonnettes with a waist band
                m.column(*w.xy(s + k, .1), 11.25, .12, 2.3, CLAY_LIGHT, 6, cap=False)
                w.box(s + k, 12.35, .32, .3, .14, CLAY_DARK, .12)
    # Rusticated courses on the piers between the third-storey windows.
    edges = [0] + [q for s in BAYS for q in (s - 1.06, s + 1.06)] + [end]
    for a, b in zip(edges[::2], edges[1::2]):
        if m.detail:
            for k in range(4):
                w.box((a + b) / 2, 11.35 + .61 * k, b - a, .16, .42, CLAY_LIGHT, .06)
        else:
            w.panel((a + b) / 2, 11.35, b - a, 2.25, CLAY_LIGHT, .05)
    w.box(end / 2, 10.55, end, .5, .4, MARBLE_TRIM, .22)
    w.box(end / 2, 13.76, end, .3, .22, CLAY_LIGHT, .12)
    w.box(end / 2, 14.82, end, .5, .28, CLAY_LIGHT, .2)
    if m.detail:
        w.box(end / 2, 10.38, end, .3, .17, MARBLE_SHADE, .14)
        w.box(end / 2, 14.65, end, .28, .17, CLAY_DARK, .12)


def arcade(m, w):
    """Five recessed storeys behind bundled piers, closed by real arches."""
    middle, width = (LEFT + RIGHT) / 2, RIGHT - LEFT
    w.panel(middle, FLOOR4, width, FLOOR9 - FLOOR4, CLAY_DARK, DEEP)
    m.quad(w.pt(LEFT, FLOOR4, 0), w.pt(RIGHT, FLOOR4, 0), w.pt(RIGHT, FLOOR4, DEEP), w.pt(LEFT, FLOOR4, DEEP), CLAY)
    for b, s in enumerate(ARCADE):
        for r, z in enumerate(SHAFT):
            if r < 4:
                sash(m, w, s, z + .15, 1.62, 2.45, pane(4 + r, b), DEEP + .07)
            else:
                w.arch(s, z + .15, 1.7, 2.6, pane(8, b), DEEP + .07, 10 if m.detail else 6)
                if m.detail:
                    w.panel(s, z + 1.5, 1.7, .1, SASH, DEEP + .11)
            if r:
                w.panel(s, z - .02, 2.2, .17, CLAY_LIGHT, DEEP + .1)
                if m.detail:
                    w.panel(s, z - .98, 1.8, .78, BUFF, DEEP + .06)
    # Pier faces fill the gaps between openings, flush with the wall.
    sides = [LEFT] + [q for s in ARCADE for q in (s - HALF, s + HALF)] + [RIGHT]
    for i, (a, b) in enumerate(zip(sides[::2], sides[1::2])):
        if b - a > .01:
            w.panel((a + b) / 2, FLOOR4, b - a, FLOOR9 - FLOOR4, BUFF, 0)
    for s in ARCADE:
        for k in (-1, 1):  # jamb returns
            p, q = (0, DEEP) if k < 0 else (DEEP, 0)
            m.quad(w.pt(s + k * HALF, FLOOR4, p), w.pt(s + k * HALF, FLOOR4, q),
                   w.pt(s + k * HALF, SPRING, q), w.pt(s + k * HALF, SPRING, p), CLAY)
        n = 12 if m.detail else 6
        curve = [(s - HALF * cos(pi * j / n), SPRING + HALF * sin(pi * j / n)) for j in range(n + 1)]
        for (a, za), (b, zb) in zip(curve, curve[1:]):
            m.quad(w.pt(a, za), w.pt(b, zb), w.pt(b, FLOOR9), w.pt(a, FLOOR9), CLAY)
            m.quad(w.pt(a, za, DEEP), w.pt(b, zb, DEEP), w.pt(b, zb), w.pt(a, za), CLAY_LIGHT)
        for inner, outer, out in ((1.0, 1.24, .1), (1.24, 1.44, .05)) if m.detail else ((1.0, 1.36, .06),):
            for j in range(n):
                t, u = pi * j / n, pi * (j + 1) / n

                def at(angle, scale):
                    return w.pt(s - HALF * scale * cos(angle), SPRING + HALF * scale * sin(angle), out)
                m.quad(at(t, inner), at(u, inner), at(u, outer), at(t, outer), CLAY_LIGHT if out != .05 else CLAY_DARK)
    ends = [(LEFT + .02, .5), (RIGHT + .28, .55)]
    for s, size in [(p, 1.0) for p in PIERS] + ends:
        if m.detail:
            offsets = (-.36, 0, .36) if size == 1 else (0,)
            for k in offsets:
                m.column(*w.xy(s + k, .05), FLOOR4 + .5, .17, SPRING - FLOOR4 - 1.1, CLAY_LIGHT, 6, cap=False)
        else:
            w.panel(s, FLOOR4, size * .8, SPRING - FLOOR4, CLAY_LIGHT, .1)
        w.box(s, FLOOR4, size + .1, .42, .5, CLAY_LIGHT, .1)
        w.box(s, SPRING - .62, size + .1, .42, .62, CLAY_LIGHT, .1)
        if m.detail:
            w.box(s, SPRING - .75, size, .34, .13, CLAY_DARK, .1)
    w.box((LEFT + RIGHT) / 2, 34.12, width + .5, .2, .4, CLAY_DARK, .08)
    if m.detail:  # abstract relief blocks, not a copy of the carving
        for i in range(27):
            w.box(LEFT + .24 + .474 * i, 34.17, .26, .16, .28, CLAY_LIGHT, .16)


def single_bay(m, w):
    for r, z in enumerate(SHAFT):
        w.panel(PAIR, z + .1, 2.15, 2.85, CLAY_LIGHT, .05)
        sash(m, w, PAIR, z + .25, 1.6, 2.4, pane(4 + r, 4), .1)
        if r and m.detail:
            w.box(PAIR, z + .02, 2.3, .28, .16, CLAY_LIGHT, .12)


def crown(m, w):
    end = w.length
    w.box(end / 2, FLOOR9 - .16, end, .3, .22, CLAY_LIGHT, .12)
    for b, s in enumerate(BAYS):
        w.panel(s, FLOOR9 + .1, 2.02, 2.95, CLAY_LIGHT, .05)
        sash(m, w, s, FLOOR9 + .28, 1.6, 2.45, pane(9, b), .1)
    for s in [.45] + PIERS + [14.0]:
        w.panel(s, FLOOR9 + .3, 1.2 if 1 < s < 13 else .7, 2.4, CLAY_LIGHT, .05)
        if m.detail:
            for r in range(4):
                for k in ((-.36, 0, .36) if 1 < s < 13 else (-.14, .2)):
                    w.panel(s + k, FLOOR9 + .42 + .56 * r, .2, .36, CLAY_DARK, .08)
    # Corbel table and the ledge below the loggia.
    w.box(end / 2, 39.22, end, .8, .42, CLAY_LIGHT, .28)
    w.box(end / 2, 38.35, end, .2, .3, CLAY, .08)
    if m.detail:
        for i in range(33):
            s = .33 + .628 * i
            w.box(s, 38.6, .24, .44, .62, CLAY_LIGHT, .2)
            if i < 32:
                w.arch(s + .314, 38.65, .36, .5, CLAY_DARK, .05, 4)
    # Attic loggia. Six openings above the arcade and a pair above the end bay.
    openings = [1.65 + 2.2 * i for i in range(6)] + [PAIR - 1, PAIR + 1]
    for i, s in enumerate(openings):
        sash(m, w, s, FLOOR10 + .3, 1.5, 2.3, ROOM if i in LOGGIA_LIT else DARK, .05)
    for s in [.55 + 2.2 * i for i in range(7)] + [PAIR]:
        w.box(s, FLOOR10, .44, .42, 2.3, CLAY_LIGHT, .14)
        w.box(s, FLOOR10 + 2.28, .68, .56, .37, CLAY_LIGHT, .16)
        if m.detail:
            w.box(s, FLOOR10, .62, .5, .32, CLAY, .14)
    # Deep cornice, 1.2 m in front of the wall.
    w.box(end / 2, 42.62, end, .5, .5, CLAY_LIGHT, .15)
    w.box(end / 2, 43.12, end, 1.0, .5, CORNICE_DARK, .3)
    w.box(end / 2, 43.62, end, 1.35, .5, CORNICE, .325)
    w.box(end / 2, 44.12, end, 1.6, .58, CORNICE, .4, top=COPING)
    if m.detail:
        for i in range(46):
            w.box(.26 + .45 * i, 42.92, .22, .5, .2, CLAY_LIGHT, .42)


def plain_windows(m, w, n, low, rows, out, seed, near=0, far=None):
    """Simple court and rear windows. Few rooms are occupied."""
    span = (w.length if far is None else far) - near
    for r in range(rows):
        z = low + 3.86 * r
        for b in range(n):
            s = near + span * (b + .5) / n
            if m.detail:
                w.panel(s, z - .14, 1.62, 2.4, COURT_TRIM, out)
                w.panel(s, z + 1.02, 1.3, .09, SASH, out + .08)
            w.panel(s, z, 1.3, 2.1, ROOM if (r * 7 + b * 5 + seed) % 17 == 0 else DARK, out + .04)


def court(m, walls):
    """Low roof and gabled skylight at the bottom of the light court."""
    m.cap(COURT, LOW, LOW_ROOF)
    # West edge of the low roof, exposed toward the neighbouring court.
    a, b = PLAN[4], PLAN[7]
    m.quad((*a, -3), (*b, -3), (*b, LOW), (*a, LOW), COURT_WALL)
    x0, x1, y0, y1, ridge = -10, -2.1, 15.9, 22.2, 19.05
    m.box((x0 + x1) / 2, (y0 + y1) / 2, LOW, x1 - x0, y1 - y0, .6, COURT_TRIM, top=False, bottom=False)
    e, p = LOW + .6, 12.95
    m.quad((x0, y0, e), (x1, y0, e), (x1, ridge, p), (x0, ridge, p), SKY)
    m.quad((x1, y1, e), (x0, y1, e), (x0, ridge, p), (x1, ridge, p), SKY)
    m.tri((x1, y0, e), (x1, y1, e), (x1, ridge, p), COURT_TRIM)
    m.tri((x0, y1, e), (x0, y0, e), (x0, ridge, p), COURT_TRIM)
    if m.detail:
        for i in range(8):
            x = x0 + .1 + (x1 - x0 - .2) * i / 7
            m.beam((x, y0, e + .03), (x, ridge, p + .03), .05, COURT_TRIM, 3)
            m.beam((x, ridge, p + .03), (x, y1, e + .03), .05, COURT_TRIM, 3)
    plain_windows(m, walls[4], 4, 15.35, 7, .05, 3)
    plain_windows(m, walls[5], 5, 15.35, 7, .05, 6)
    plain_windows(m, walls[6], 4, 15.35, 7, .05, 11)


def roof(m, walls):
    # Pale raised copings around the court, rear, west seam and tower side.
    for i, (height, thick) in {1: (.3, .35), 2: (1.3, .5), 3: (1.05, .9), 4: (1.25, .6),
                               5: (1.15, .8), 6: (1.25, .6), 7: (1.05, .9)}.items():
        w = walls[i]
        inset = .5 if i in (1, 3, 7) else 0
        w.box(w.length / 2, ROOFLINE - .05, w.length - inset * 2, thick, height + .05, COPING, -thick / 2)
    # Equipment rows resolved by the laser survey on the rear wing.
    m.box(1.7, 32.65, ROOFLINE, 13.8, 1.3, .85, COPING, bottom=False)
    m.box(1.15, 29.9, ROOFLINE, .9, 4.0, 2.2, STEEL, bottom=False)
    m.box(6.9, 31.35, ROOFLINE, 2.7, .8, 1.95, STEEL, bottom=False)
    m.box(-9.7, 30.4, ROOFLINE, 1.4, 2.3, 2.15, STEEL, bottom=False)
    m.box(8.2, 29.2, ROOFLINE, .9, 3.2, .5, COPING, bottom=False)
    m.box(-3.95, .55, ROOFLINE, 1, 1.9, 1.25, STEEL, bottom=False)
    if m.detail:
        for x in (-4.4, -1.6, 1.2, 4, 6.8):
            m.box(x, 32.65, ROOFLINE + .85, .14, 1.36, .05, STEEL, bottom=False)
        # Low service lines running parallel to the edges.
        m.beam((8.6, 1.4, ROOFLINE + .16), (7.9, 27.4, ROOFLINE + .16), .09, STEEL, 4)
        m.beam((-8.6, 1.4, ROOFLINE + .16), (8.6, 1.4, ROOFLINE + .16), .09, STEEL, 4)


def build(m):
    walls = shell(m)
    front = walls[0]
    shops(m, front)
    lower_floors(m, front)
    arcade(m, front)
    single_bay(m, front)
    crown(m, front)
    court(m, walls)
    roof(m, walls)
    # Rear wall stands over a narrow lane. Its east third meets 155 Sansome.
    plain_windows(m, walls[2], 4, 4.2, 10, .05, 2, near=6.8)
