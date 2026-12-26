"""Paya Lebar Square, 60 Paya Lebar Road, Singapore.

Local X runs south and Y runs east, so the road front faces negative Y.
A U-shaped office block opens west over a screened retail podium.
"""
from math import hypot
from random import Random
from art import (clear_glass, edges, glass, metal, pavers, rectangle, standing_seam, warm)

# Podium, clockwise from the north-west on a map. The west side steps around
# the planted court between the two wings.
PODIUM = [(-53, -47.3), (-12, -47.3), (-12, -14), (27, -14), (27, -35), (53, -35), (53, 47.4), (-53, 47.4)]
BASE = [(-53, -47.3), (-12, -47.3), (-12, -42), (27, -42), (27, -35), (53, -35), (53, 47.4), (-53, 47.4)]

PLACE = dict(name="Paya Lebar Square", at=[103.892597, 1.318882], angle=-81.7,
             group="attraction", view=[0, -4, 25, 17.9, 57, 52], detail=70,
             replace=[BASE],
             lot=dict(ground=[(-54, -48.3), (-11, -48.3), (-11, -43), (28, -43), (28, -36), (54, -36),
                              (54, 48.4), (-54, 48.4)],
                      surface="plaza"))

TOWER = [(27.5, -13.6), (53, -13.6), (53, 47.4), (28.3, 47.4), (28.3, 46), (26.7, 46), (26.7, 47.4),
         (-41.6, 47.4), (-41.6, 29.2), (-40.2, 29.2), (-40.2, 27.6), (-41.6, 27.6),
         (-41.6, -47.3), (-15.5, -47.3), (-15.5, 28.4), (27.5, 28.4)]
DECK, SCREEN, FOOT, STOREY, FLOORS = 6.1, 5.7, 17., 4.1, 10
EAVE = FOOT + STOREY*FLOORS
TOP = EAVE + 3.4

PANE = glass("7f98a3")
COURT = glass("647e8b")
SHADE = metal("30353a")
SPANDREL = metal("3d454b")
PARAPET = metal("626d73")
MULLION = metal("4a565d")
ROOF = "9ba09f"
FIN = metal("76574c")
FIN_DARK = metal("5d433b")
BACKING = metal("49362f")
STONE = "8d8b86"
DARK = metal("34373a")
SHOP = glass("52646c")
PLANT = standing_seam("70787b")
BLANK = metal("c9ccca")


def grow(ring, d):
    """Move every wall outward by d. All corners are square."""
    out = []
    n = len(ring)
    for i, (x, y) in enumerate(ring):
        (a, b), (c, e) = ring[i-1], ring[(i+1) % n]
        p, q = hypot(x-a, y-b), hypot(c-x, e-y)
        out.append((x+d*((y-b)/p+(e-y)/q), y-d*((x-a)/p+(c-x)/q)))
    return out


def collar(m, ring, d, z, h, tint):
    """A projecting band, closed above and below."""
    out = grow(ring, d)
    m.sides(out, z, out, z+h, tint)
    for (a, b), (c, e) in zip(edges(ring), edges(out)):
        m.quad((*a, z+h), (*c, z+h), (*e, z+h), (*b, z+h), tint)
        m.quad((*b, z), (*e, z), (*c, z), (*a, z), tint)


def rim(m, ring, d, z, top, tint):
    """Parapet inner face and coping around a sunken roof."""
    inner = grow(ring, -d)
    for (a, b), (c, e) in zip(edges(ring), edges(inner)):
        m.quad((*a, top), (*b, top), (*e, top), (*c, top), tint)
        m.quad((*e, z), (*c, z), (*c, top), (*e, top), tint)
    m.cap(inner, z, ROOF)


def offices(m):
    m.sides(TOWER, FOOT, TOWER, EAVE, PANE)
    rng = Random(60)
    faces = [w for w in m.walls(TOWER) if w.length > 5]
    for w in faces:
        bays = round(w.length/3)
        step = w.length/bays
        for f in range(FLOORS):
            z = FOOT+STOREY*f
            run = 0
            for i in range(bays):
                # Tenancies light in short runs, never along a whole floor.
                if run == 0 and rng.random() < .055:
                    run = rng.choice((1, 1, 2, 3))
                if run:
                    run -= 1
                    w.panel((i+.5)*step, z+1.0, step-.35, 2.45, warm(rng.choice(("8d9a9b", "9aa19a", "83949a"))), .05)
        if m.detail:
            for i in range(1, bays*2):
                w.panel(i*step/2, FOOT, .1 if i % 2 else .15, EAVE-FOOT, MULLION, .09)
            for i in range(1, bays):
                w.panel(i*step, EAVE+.5, .12, 2.6, SPANDREL, .1)
    for f in range(FLOORS+1):
        z = FOOT+STOREY*f-.35
        if m.detail:
            collar(m, TOWER, .22, z, 1.1, SPANDREL)
            collar(m, TOWER, .72, z-.08, .16, SHADE)
            collar(m, TOWER, .72, z+1.06, .16, SHADE)
        else:
            collar(m, TOWER, .5, z, 1.1, SHADE)
    m.sides(TOWER, EAVE, TOWER, TOP, PARAPET)
    m.cap(TOWER[::-1], FOOT-.36, DARK)
    rim(m, TOWER, .45, EAVE+.9, TOP, PARAPET)


def rooftop(m):
    z = EAVE+.9
    # Louvred plant enclosures. The one over the south wing has an open top.
    m.box(38, 37, z, 19, 15, 5.7, PLANT, top=ROOF)
    m.box(-2, 38.2, z, 34, 11, 5.0, PLANT, top=ROOF)
    m.box(-29, 38, z, 14, 12, 4.4, PLANT, top=ROOF)
    m.box(40.5, 2, z, 18, 22, 3.1, PLANT, top="6d7475")
    for y in (-9, 13):
        m.box(40.5, y, z+5.4, 18.4, .35, .35, SHADE)
    for x in (31.5, 49.5):
        m.box(x, 2, z+5.4, .35, 22, .35, SHADE)
        for y in (-9, -1.7, 5.7, 13):
            m.box(x, y, z, .3, .3, 5.4, SHADE)
    for i in range(6):
        m.box(-28.5, -39+i*9.5, z, 5.2, 4.2, 1.7, metal("a4aaaa"), top="7c8385", bottom=False)
    m.box(-28.5, 23.5, z, 9, 4, 1.8, "aeb1ad", bottom=False)
    # Window-cleaning cradle, parked at the east parapet.
    m.box(12, 44.5, z, 2.6, 1.8, 2.5, metal("aab0b1"), bottom=False)
    if m.detail:
        for i in range(1, 15):
            m.box(40.5, -9+i*22/15, z+5.45, 18, .14, .22, SHADE)
        for i in range(6):
            m.column(-28.5, -39+i*9.5, z+1.7, 1.3, .25, SHADE, 10)
        m.beam((12, 44.5, z+2.5), (12, 47.6, z+3.4), .16, SHADE)


def screen(m):
    m.sides(PODIUM, SCREEN, PODIUM, FOOT, BACKING)
    m.cap(PODIUM[::-1], SCREEN, "b9b5aa")
    roof = FOOT-.9
    rim(m, PODIUM, .4, roof, FOOT, FIN_DARK)
    rng = Random(14)
    for w in m.walls(PODIUM):
        if not m.detail:
            n = round(w.length/3.4)
            for i in range(n):
                z = rng.choice((SCREEN, SCREEN+2.4, SCREEN+4.2))
                w.panel((i+.5)*w.length/n, z, 1.6, min(7.3, FOOT-z), FIN, .3)
            continue
        n = round(w.length/.86)
        step = w.length/n
        for i in range(n):
            s, cut = (i+.5)*step, SCREEN+rng.uniform(2.3, 8.8)
            for low, high, out in ((SCREEN-.15, cut, rng.choice((.25, .5))),
                                   (cut+.12, FOOT+.15, rng.choice((.32, .55)))):
                # Each blade is a shallow folded profile.
                a, b, c = w.xy(s-.3, .03), w.xy(s+.08, out), w.xy(s+.3, .03)
                m.quad((*a, low), (*b, low), (*b, high), (*a, high), FIN)
                m.quad((*b, low), (*c, low), (*c, high), (*b, high), FIN_DARK)


def arcade(m):
    inner = grow(BASE, -3.2)
    # Covered vehicle entry below the north-east overhang.
    inner += [(-49.8, 38), (-43.5, 38), (-43.5, 10), (-49.8, 10)]
    m.sides(inner, 0, inner, SCREEN, SHOP)
    rng = Random(3)
    for w in m.walls(inner):
        n = max(1, round(w.length/5.2))
        step = w.length/n
        for i in range(n):
            s = (i+.5)*step
            if rng.random() < .55:
                w.panel(s, .5, step*.62, 3.1, warm("b8a88f"), .06)
            if m.detail:
                w.box((i+.02)*step, 0, .3, .3, SCREEN, DARK, .08, False)
                w.panel(s, 4.0, step-.5, .9, DARK, .1)
    for w in m.walls(BASE):
        n = max(1, round(w.length/9.4))
        for i in range(n):
            w.box((i+.5)*w.length/n, 0, 1.15, 1.15, SCREEN, DARK, -1.1, False)
    # Paved forecourt below the overhang.
    m.cap(grow(BASE, .6), .06, pavers("aaa69c"))
    # Low western deck under the court, with its glazed fascia.
    deck = rectangle(7.5, -28, 39, 28)
    m.prism(deck, SCREEN-.7, DECK, DARK, pavers("a59d90"), bottom=True)
    if m.detail:
        front = m.wall((-12, -42), (27, -42))
        front.panel(front.length/2, DECK, front.length-.5, 1.05, clear_glass("a9c2c5"), -.12)
        for i in range(8):
            m.box(-9.5+i*4.9, -39.8, DECK, 3.6, 1.3, .75, STONE, top="637b45")


def court(m):
    """Steel canopy on raking struts, with trees rising through the deck."""
    z, west, east = 22.2, -39, -20
    n = 14 if m.detail else 7
    xs = [-10.5+36*i/n for i in range(n+1)]
    ys = [(west+1.2*(i % 2), east-1.2*(i % 2)) for i in range(n+1)]
    for i in range(n):
        a, b = xs[i], xs[i+1]
        p, q = ys[i], ys[i+1]
        m.quad((a, p[0], z+.5), (b, q[0], z+.5), (b, q[1], z+.5), (a, p[1], z+.5), metal("59625f"))
        m.quad((a, p[1], z), (b, q[1], z), (b, q[0], z), (a, p[0], z), SHADE)
        m.quad((a, p[0], z), (b, q[0], z), (b, q[0], z+.5), (a, p[0], z+.5), SHADE)
        m.quad((b, q[1], z), (a, p[1], z), (a, p[1], z+.5), (b, q[1], z+.5), SHADE)
    for x, y0, y1 in ((xs[0], *ys[0]), (xs[-1], *ys[-1])):
        r = [(x-.05, y0), (x+.05, y0), (x+.05, y1), (x-.05, y1)]
        m.sides(r, z, r, z+.5, SHADE)
    for x in (-5, 7.5, 20):
        for y in (-34.5, -24.5):
            for dx, dy in ((-3.6, -1.8), (3.6, 1.8), (0, 2.4)):
                m.beam((x, y, DECK), (x+dx, y+dy, z+.1), .2, metal("6d7679"), 5 if m.detail else 3)
    for x, y, h in ((-7.5, -30, 9.5), (1.5, -21, 11), (13.5, -29.5, 9), (22.5, -21, 10.5), (13, -17.5, 9)):
        m.tree(x, y, DECK, h)
    m.light(7.5, -31, 9.5, 14, "ffd6a0")


def terraces(m):
    roof = FOOT-.9
    for i in range(9):
        m.tree(-48.6, -42+i*10.3, roof, 5.6+(i*7 % 4)*.45)
    for i in range(5):
        m.tree(31.5+i*4.7, -29.5, roof, 5.4+(i*3 % 4)*.4)
    m.box(-48.6, 0, roof, 3.4, 90, .7, STONE, top="667d49")
    m.box(41, -29.5, roof, 22, 3, .7, STONE, top="667d49")


def entrances(m):
    # Taxi canopy on Eunos Road 8.
    m.box(16, 51.8, 5.0, 32, 8.6, .55, DARK, top="7c8282")
    for x in (2.5, 16, 29.5):
        m.box(x, 54.8, 0, .6, .6, 5.0, DARK, top=False, bottom=False)
    if m.detail:
        for x in (3, 16, 29):
            m.wire((x, 55, 5.5), (x, 47.7, 13.5), .07, metal("b6bcbd"))
    m.light(16, 51.5, 4.6, 11, "ffd9a6")
    m.light(40, -36.2, 4.8, 9, "ffd9a6")
    m.light(-32, -48, 4.8, 9, "ffd9a6")
    # Blank tenant panels. No lettering or marks.
    west = m.wall((27, -35), (53, -35))
    for s in (7, 13, 19):
        west.box(s, 11.2, 4.6, .3, 2.2, BLANK, .72)
    m.wall((53, 47.4), (-53, 47.4)).box(97, 11.4, 9.5, .3, 2.4, BLANK, .72)


def build(m):
    offices(m)
    rooftop(m)
    screen(m)
    arcade(m)
    court(m)
    terraces(m)
    entrances(m)
