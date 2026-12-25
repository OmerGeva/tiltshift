"""Haffkine Institute main building, Parel. The porch front is on the negative Y side."""
from math import cos, sin, pi
from zlib import crc32
from art import glass, metal, pavers, standing_seam, warm

# Porch and main wall straddle the straight front of the surveyed envelope.
FRONT, PORCH = -13.5, -17.5
PLAN = [(-20, FRONT), (19.9, FRONT), (19.9, 27.6), (4.7, 27.6), (4.7, 3.6),
        (-5.4, 3.6), (-5.4, 1.4), (-20, 1.4)]
PX0, PX1 = -.4, 13.6
TX0, TX1 = -9, -4.4
SITE = [(-21, -14.6), (-10, -14.6), (-10, -15.3), (-1.8, -15.3), (-1.8, -20.5),
        (15, -20.5), (15, -14.6), (21, -14.6), (21, 27.8), (4.5, 27.8),
        (4.5, 3.8), (-5.6, 3.8), (-5.6, 1.6), (-21, 1.6)]

PLACE = dict(
    name="Haffkine Institute",
    at=[72.84422237, 19.00209767],
    angle=-124.17,
    view=[2, 0, 5, 19.35, 60, 100],
    replace=[PLAN, [(PX0, PORCH), (PX1, PORCH), (PX1, FRONT), (PX0, FRONT)]],
    lot=dict(ground=SITE, surface="plaza"),
)

WALL = "eeebe2"
TRIM = "faf7ee"
SHADE = "d5d1c6"
FRAME = "c6c5bf"
PANE = glass("34434d")
LIT = warm("8b9696")
RED = "a8574a"
AWNING = "837e78"
BLUE = standing_seam("3c78a6")
SHEET = standing_seam("aebfca")
DECK = "a9a69d"
DOOR = "a99f8f"
GRILLE = metal("46494a")

ROOF, PARAPET, TOP = 11.2, 11.75, 12.35


def occupied(key):
    return crc32(key.encode()) % 100 < 24


def awning(w, s, z, width, depth=.65, tint=RED, drop=.34):
    a, b = s-width/2, s+width/2
    p = [w.pt(a, z-drop, depth), w.pt(b, z-drop, depth), w.pt(b, z, .04), w.pt(a, z, .04)]
    w.model.quad(*p, tint)
    if w.model.detail:
        w.model.quad(*p[::-1], tint)


def square_window(m, w, s, z, width, h, key, cover=True):
    w.panel(s, z-.12, width+.24, h+.24, FRAME, .03)
    w.panel(s, z, width, h, LIT if occupied(key) else PANE, .06)
    if m.detail:
        for k in range(1, 3):
            w.panel(s-width/2+width*k/3, z, .07, h, TRIM, .09)
        w.panel(s, z+h*.62, width, .07, TRIM, .095)
        w.box(s, z-.2, width+.4, .24, .1, TRIM, .1)
    if cover:
        awning(w, s, z+h+.42, width+.5)


def arch_window(m, w, s, z, width, h, key):
    n = 10 if m.detail else 6
    w.arch(s, z-.12, width+.3, h+.27, FRAME, .03, n)
    w.arch(s, z, width, h, LIT if occupied(key) else PANE, .06, n)
    if m.detail:
        spring = z+h-width/2
        for k in range(1, 4):
            dx = width*(k/4-.5)
            top = spring+(width*width/4-dx*dx)**.5
            w.panel(s+dx, z, .07, top-z, TRIM, .09)
        for q in (z+(spring-z)*.5, spring):
            w.panel(s, q, width, .08, TRIM, .095)


def cornices(m, w, levels, margin=0):
    for z, h, depth in levels:
        w.box(w.length/2, z, w.length+margin, depth, h, TRIM, depth/2-.02)


def battlement(m, a, b, base=ROOF, rise=PARAPET, top=TOP, thick=.35):
    """Solid upstand with evenly spaced merlons, the same count at both levels."""
    w = m.wall(a, b)
    w.box(w.length/2, base, w.length, thick, rise-base, WALL, -thick/2)
    n = max(2, round(w.length/1.75))
    step = (w.length-1.05)/(n-1)
    for i in range(n):
        x, y = w.xy(.525+i*step, -thick/2)
        m.box(x, y, rise, 1.05, thick, top-rise, TRIM if m.detail else WALL,
              w.angle, bottom=False)


def arcade(m, w, centres, width, spring, top, thick=.75):
    """A real arched wall: jambs, spandrels and curved undersides."""
    n = 10 if m.detail else 6
    r = width/2
    cuts = [0]+[q for s in centres for q in (s-r, s+r)]+[w.length]
    for out, flip in ((0, False), (-thick, True)):
        def face(a, b, c, d):
            p = [w.pt(*q, out) for q in (a, b, c, d)]
            m.quad(*(p[::-1] if flip else p), WALL)
        for a, b in zip(cuts[::2], cuts[1::2]):
            face((a, 0), (b, 0), (b, top), (a, top))
        for s in centres:
            for i in range(n):
                a, b = pi-pi*i/n, pi-pi*(i+1)/n
                p, q = (s+r*cos(a), spring+r*sin(a)), (s+r*cos(b), spring+r*sin(b))
                face(p, q, (q[0], top), (p[0], top))
    for s in centres:
        path = [(s-r, 0)]+[(s+r*cos(pi-pi*i/n), spring+r*sin(pi-pi*i/n))
                          for i in range(n+1)]+[(s+r, 0)]
        for (a, za), (b, zb) in zip(path, path[1:]):
            m.quad(w.pt(a, za, 0), w.pt(a, za, -thick), w.pt(b, zb, -thick),
                   w.pt(b, zb, 0), SHADE)
    if m.detail:
        for a, b in zip(cuts[::2], cuts[1::2]):
            w.box((a+b)/2, 0, b-a+.12, .16, .75, TRIM, .06)
            w.box((a+b)/2, spring-.16, b-a+.1, .16, .2, TRIM, .06)


def shell(m):
    m.prism(PLAN, 0, ROOF, WALL, cap=DECK)
    for i, (a, b) in enumerate(zip(PLAN, PLAN[1:]+PLAN[:1])):
        battlement(m, a, b)
        w = m.wall(a, b)
        levels = [(10.72, .22, .3)]
        if m.detail:
            levels += [(0, .5, .16)]
        # The band sits between floors on both two- and three-storey walls.
        band = lambda office: [(7.3 if office else 5.7, .24, .3)] if m.detail else []
        if i:
            cornices(m, w, levels+band(i >= 4))
        else:
            for a, b in ((0, TX0+20), (TX1+20, PX0+20), (PX1+20, w.length)):
                for z, h, d in levels+band(b < 30):
                    w.box((a+b)/2, z, b-a, d, h, TRIM, d/2-.02)


def front(m):
    w = m.wall(*PLAN[:2])
    # Three-storey office wing with small red window hoods.
    for i, s in enumerate((1.8, 5.45, 9.1)):
        for f, z in enumerate((1.05, 4.75, 8.15)):
            square_window(m, w, s, z, 1.55, 1.6, f"north{i}{f}")
    if m.detail:
        for s in (3.6, 7.3, 18.8):
            w.box(s, 0, .12, .12, 10.7, SHADE, .06)
    # Link between tower and porch.
    for f, z in enumerate((4.65, 8.05)):
        square_window(m, w, 17.5, z, 2.45, 1.9, f"link{f}")
    # Two tall bays beyond the porch.
    for i, s in enumerate((35.4, 38.2)):
        arch_window(m, w, s, 6.55, 2.1, 3.55, f"south{i}")
        lower_bay(m, w, s, f"southlow{i}")
    awning(w, 36.8, 10.65, 5.8, 1.05, AWNING, .4)


def lower_bay(m, w, s, key):
    square_window(m, w, s, .95, 1.35, 1.95, key, False)
    awning(w, s, 3.42, 1.95, .75)
    n = 8 if m.detail else 4
    w.arch(s, 3.72, 1.85, .925, FRAME, .03, n)
    w.arch(s, 3.8, 1.6, .8, PANE, .06, n)


def flanks(m):
    # The long hall range continues the tall arched rhythm.
    w = m.wall(*PLAN[1:3])
    n = 10
    for i in range(n):
        s = (i+.5)*w.length/n
        arch_window(m, w, s, 6.55, 2.1, 3.55, f"hall{i}")
        lower_bay(m, w, s, f"halllow{i}")
        if m.detail and i:
            w.box(i*w.length/n, .5, .34, .18, 10.2, TRIM, .08)
    end = m.wall(*PLAN[2:4])
    for i in range(3):
        s = 2.9+i*4.7
        arch_window(m, end, s, 6.55, 2.1, 3.55, f"end{i}")
        lower_bay(m, end, s, f"endlow{i}")
    court = m.wall(*PLAN[3:5])
    for i in range(6):
        arch_window(m, court, 2+i*4, 6.55, 2.1, 3.55, f"court{i}")
        square_window(m, court, 2+i*4, 1.3, 1.55, 2.1, f"courtlow{i}")
    for name, k, bays in (("back", 4, 2), ("rear", 6, 4), ("gable", 7, 4)):
        w = m.wall(PLAN[k], PLAN[(k+1) % 8])
        for i in range(bays):
            for f, z in enumerate((1.05, 4.75, 8.15)):
                square_window(m, w, (i+.5)*w.length/bays, z, 1.55, 1.6, f"{name}{i}{f}")


def tower(m):
    y0, y1, top = FRONT-.8, FRONT+3.9, 15
    x = (TX0+TX1)/2
    m.box(x, (y0+y1)/2, 0, TX1-TX0, y1-y0, top, WALL, top=DECK, bottom=False)
    ring = [(TX0, y0), (TX1, y0), (TX1, y1), (TX0, y1)]
    for a, b in zip(ring, ring[1:]+ring[:1]):
        battlement(m, a, b, top, top+.45, top+1, .3)
    w = m.wall(*ring[:2])
    for z, d in ((4.0, .24), (8.05, .24), (11.55, .3), (14.75, .3)):
        w.box(2.3, z, 4.6+d, d, .2, TRIM, d/2-.02)
    # Blank timber door, one broad lunette, one small arch and three top lights.
    w.panel(2.3, .05, 1.95, 2.55, FRAME, .03)
    w.panel(2.3, .05, 1.65, 2.4, DOOR, .06)
    awning(w, 2.3, 3.15, 2.9, .8)
    arch_window(m, w, 2.3, 4.75, 2.35, 2.35, "tower1")
    awning(w, 2.3, 7.65, 2.9, .75)
    arch_window(m, w, 2.3, 8.95, 1.15, 1.45, "tower2")
    awning(w, 2.3, 10.95, 2.9, .75)
    for i in range(3):
        arch_window(m, w, 1.35+i*.95, 12.5, .52, 1.4, "tower3")
    awning(w, 2.3, 14.45, 3, .7, AWNING)
    for a, b in ((ring[1], ring[2]), (ring[3], ring[0])):
        side = m.wall(a, b)
        for i in range(3):
            arch_window(m, side, 1.4+i*.95, 12.5, .52, 1.4, "tower4")
    m.beam((x-.6, FRONT+1.5, 15), (x-.6, FRONT+1.5, 18.2), .045, GRILLE, 4)


def porch(m):
    y0, y1 = PORCH, FRONT
    cx, cy, width, depth = (PX0+PX1)/2, (y0+y1)/2, PX1-PX0, y1-y0
    m.box(cx, cy, .02, width, depth, .1, pavers("aaa294"), bottom=False)
    centres = [1.93+i*3.38 for i in range(4)]
    face = m.wall((PX0, y0), (PX1, y0))
    arcade(m, face, centres, 2.45, 3.5, 5.7)
    right = m.wall((PX1, y0), (PX1, y1))
    left = m.wall((PX0, y1), (PX0, y0))
    for w in (right, left):
        arcade(m, w, [2], 2.3, 3.5, 5.7)
    m.box(cx, cy, 5.7, width, depth, ROOF+.35-5.7, WALL, top=DECK)
    for w in (face, right, left):
        cornices(m, w, [(5.7, .28, .36), (11, .22, .34)], .2)
    ring = [(PX0, y1), (PX0, y0), (PX1, y0), (PX1, y1)]
    for a, b in zip(ring, ring[1:]):
        battlement(m, a, b, ROOF+.35, PARAPET+.35, TOP+.35)
    # Flat raised piers separate the four upper windows.
    for s in (.35, 3.62, 7, 10.38, 13.65):
        face.box(s, .75, .42, .2, 10.2, TRIM, .09)
    for i, s in enumerate(centres):
        arch_window(m, face, s, 6.55, 2.45, 3.75, f"porch{i}")
        # Gated arches behind the open carriageway.
        back = m.wall((PX0, y1), (PX1, y1))
        n = 8 if m.detail else 5
        back.arch(s, .12, 1.95, 3.8, FRAME, .03, n)
        back.arch(s, .12, 1.65, 3.6, glass("30383b"), .06, n)
        if m.detail:
            for k in range(-2, 3):
                back.panel(s+k*.3, .12, .045, 3.2, GRILLE, .09)
    awning(face, 7, 10.95, 13.9, 1.05, AWNING, .4)
    for w in (right, left):
        w.arch(2, 6.65, 2.3, 3.55, SHADE, .03)
        w.arch(2, 6.8, 2, 3.25, WALL, .055)
    for x in (3.1, 10):
        m.light(x, cy, 4.7, 4.2, "ffc987")


def monopitch(m, x0, x1, y0, y1, low, high, tint):
    a, b, c, d = (x0, y0, low), (x1, y0, low), (x1, y1, high), (x0, y1, high)
    m.quad(a, b, c, d, tint)
    m.quad(d, c, b, a, tint)
    for x in (x0+.3, (x0+x1)/2, x1-.3):
        for y, z in ((y0+.3, low), (y1-.3, high)):
            m.beam((x, y, ROOF), (x, y, z), .06, GRILLE, 4)


def roof(m):
    # Blue weather sheets stand above the office wing.
    monopitch(m, -19, -9.4, -12.4, -5.2, 13.05, 14.25, BLUE)
    monopitch(m, -19, -6.2, -4.8, .6, 13.7, 12.8, BLUE)
    # Low sheet roof and central skylight over the hall range.
    x0, x1, y0, y1, x = 5.7, 18.9, -11.8, 26.5, 12.3
    e, r = 11.45, 12.75
    m.quad((x0, y0, e), (x, y0, r), (x, y1, r), (x0, y1, e), SHEET)
    m.quad((x, y0, r), (x1, y0, e), (x1, y1, e), (x, y1, r), SHEET)
    for y in (y0, y1):
        p = [(x0, y, e), (x1, y, e), (x, y, r)]
        m.tri(*(p if y == y0 else p[::-1]), WALL)
    m.box(x, 9, 12.2, 2.8, 24, .85, WALL, bottom=False)
    a, b, z0, z1 = 10.8, 13.8, 13.05, 13.6
    for side in (0, 1):
        for i in range(8):
            p, q = -2.85+i*2.97, -2.85+i*2.97+2.85
            pts = ([(a, p, z0), (x, p, z1), (x, q, z1), (a, q, z0)] if not side else
                   [(x, p, z1), (b, p, z0), (b, q, z0), (x, q, z1)])
            m.quad(*pts, glass("82979d"))
    for y in (-3, 21):
        p = [(a, y, z0), (b, y, z0), (x, y, z1)]
        m.tri(*(p if y < 0 else p[::-1]), TRIM)
    for px, py in ((-2.5, -8), (1.8, -4)):
        m.column(px, py, ROOF, .75, 1.35, "30363a", 10 if m.detail else 6)


def build(m):
    m.cap(SITE, .03, pavers("a49b8c"))
    shell(m)
    front(m)
    flanks(m)
    tower(m)
    porch(m)
    roof(m)
