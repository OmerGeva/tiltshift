"""Landmark 81, a bundle of square glass tubes on a six by six grid of 9 m bays."""
from art import (ashlar, curtain, glass, glow, lit, metal, pavers, rectangle,
                 warm, washed, water)

BAY = 9
HALF = 27
BASE = 30          # Dark recessed storeys between the shops and the tubes.
SPIRE = 461.2
TIP = 469.5

PLACE = dict(name="Landmark 81", at=[106.72194444444445, 10.795], angle=30,
             group="tower", view=[0, -6, 234, 16.55, 62, -66], detail=60, frame=440,
             replace=[[(-27, -27), (27, -27), (27, 27), (-27, 27)],
                      [(-27, -55), (23, -55), (23, -27), (-27, -27)]],
             lot=dict(ground=[-29, -57, 29, 29], surface="plaza"))

GLASS = curtain("47647f")
DEEP = curtain("3a536c")
SHOP = glass("33424f")
BELT = metal("2a333d")
FRAME = metal("8297a8")
ROOF = metal("6d7880")
STONE = ashlar("cdbfa8")
STEEL = metal("aeb9c0")
GOLD = lit("d6a04f")
WHITE = lit("dfe8ee")
LANTERN = glow("e8f3ff")

# Roof of each tube, looking down with +Y at the top. Heights judged by eye
# from photographs and tied to the published 395 m roof.
TUBES = [[55, 100, 178, 195, 125, 50],
         [95, 300, 378, 386, 292, 85],
         [180, 386, 395, 395, 378, 180],
         [195, 378, 395, 395, 386, 195],
         [100, 300, 386, 378, 232, 180],
         [100, 80, 182, 195, 178, 58]]
BELTS = (78, 200, 288, 372)


def height(i, j):
    return TUBES[5-j][i] if 0 <= i < 6 and 0 <= j < 6 else 0


def faces():
    """Every exposed bay face as (wall start, wall end, bottom, top, seed)."""
    for i in range(6):
        for j in range(6):
            top = height(i, j)
            x, y = (i-3)*BAY, (j-3)*BAY
            c = [(x, y), (x+BAY, y), (x+BAY, y+BAY), (x, y+BAY)]
            for k, (di, dj) in enumerate(((0, -1), (1, 0), (0, 1), (-1, 0))):
                low = max(BASE, height(i+di, j+dj))
                if low < top:
                    yield c[k], c[(k+1) % 4], low, top, (i*7+j*11+k*5)


def tubes(m):
    for a, b, low, top, seed in faces():
        w = m.wall(a, b)
        m.quad(w.pt(0, low), w.pt(BAY, low), w.pt(BAY, top), w.pt(0, top),
               GLASS if seed % 3 else DEEP)
        for z in BELTS:
            if low <= z-3 and z+3 <= top:
                w.panel(BAY/2, z, BAY, 3, BELT, .12)
        # Each tube is outlined by its corner posts and a parapet.
        w.panel(BAY/2, top-1.3, BAY, 1.3, FRAME, .16)
        if m.detail:
            for s in (.2, BAY-.2):
                w.panel(s, low, .4, top-low, FRAME, .14)
        # Facade lighting. Vertical lines below, points of light above.
        change = min(top, 288)
        if change-low > 8:
            for s in ((2.4, 4.5, 6.6) if m.detail else (4.5,)):
                if (seed+int(s)) % 4 == 0 and low > BASE:
                    continue
                mid = min(change, 142+seed % 3*9)
                width = .3 if m.detail else .5
                if low < mid:
                    w.panel(s, low+1, width, mid-low-2.4, GOLD, .2)
                if mid < change:
                    w.panel(s, max(low, mid)+1, width, change-max(low, mid)-2.4, WHITE, .2)
        if top > 292 and m.detail:
            z = max(low, 290)+3
            while z < top-3:
                for s in (2.25, 6.75):
                    w.panel(s, z, .55, .55, WHITE, .22)
                z += 7.8


def roofs(m):
    done = set()
    for i in range(6):
        for j in range(6):
            if (i, j) in done:
                continue
            n = 1
            while i+n < 6 and height(i+n, j) == height(i, j):
                n += 1
            done.update((i+k, j) for k in range(n))
            z, x, y = height(i, j), (i-3)*BAY, (j-3)*BAY
            m.quad((x, y, z), (x+n*BAY, y, z), (x+n*BAY, y+BAY, z), (x, y+BAY, z), ROOF)
            if m.detail and n == 1 and z > 100:
                m.box(x+4.5, y+4.5, z, 5, 5, 1.6, BELT, bottom=False)


def spire(m):
    # A square steel lantern, 6.4 m wide, with a raked top and a mast.
    r, z0 = 3.2, 384
    crown = [SPIRE-8, SPIRE-8, SPIRE, SPIRE]
    c = rectangle(0, 0, 2*r, 2*r)
    m.box(0, 0, z0, 11, 11, 13.5, GLASS, top=ROOF, bottom=False)
    core = rectangle(0, 0, 2*r-1.5, 2*r-1.5)
    tops = [(*p, h-1.5) for p, h in zip(core, crown)]
    for k in range(4):
        n = (k+1) % 4
        m.quad((*core[k], 397), (*core[n], 397), tops[n], tops[k], LANTERN)
    m.quad(*tops, LANTERN)
    for (x, y), top in zip(c, crown):
        m.beam((x, y, 397), (x, y, top), .33, STEEL, 4)
    for k in range(4):
        m.beam((*c[k], crown[k]), (*c[(k+1) % 4], crown[(k+1) % 4]), .3, STEEL, 4)
    levels = [397+5.6*k for k in range(11)]
    for f, z in enumerate(levels):
        if not m.detail and f % 2:
            continue
        for k in range(4):
            a, b = c[k], c[(k+1) % 4]
            m.beam((*a, z), (*b, z), .24, STEEL, 4 if m.detail else 3)
            if m.detail and f < 10:
                m.wire((*a, z), (*b, z+5.6), .12, STEEL)
                m.wire((*b, z), (*a, z+5.6), .12, STEEL)
    m.column(0, 1.5, 455, .4, TIP-455, STEEL, 6, .16)
    m.light(0, 1.5, TIP, 3, "ff5a48", True)


def podium(m):
    # Dark recessed storeys carry the tubes.
    m.box(0, 0, 0, 50, 50, BASE, SHOP, top=False, bottom=False)
    m.box(0, 0, BASE-1.2, 54, 54, 1.2, BELT, top=False)
    # Shops step down in three roof terraces on the south-east side.
    steps = [(-2, -32, 50, 14, 26), (-3, -43, 46, 10, 19), (-4, -51, 38, 8, 12)]
    for x, y, w, d, h in steps:
        m.box(x, y, 0, w, d, h, STONE, top=pavers("a99f91"), bottom=False)
    for n, (x, y, w, d, h) in enumerate(steps):
        front = m.wall((x-w/2, y-d/2), (x+w/2, y-d/2))
        side = m.wall((x+w/2, y-d/2), (x+w/2, y+d/2))
        below = (19, 12, 0)[n]
        for wall in (front, side):
            count = max(2, round(wall.length/4.5))
            z = below if wall is front else 0
            wall.row(count, z+1.2, h-z-2.4, wall.length/count-1.1, SHOP, out=.1)
            wall.row(count, z+1.4, min(3.6, h-z-3),  wall.length/count-1.6,
                     lambda i: warm("b9ab94") if (i*5+n) % 3 == 0 else SHOP, out=.16)
        if m.detail:
            wall = front
            for i in range(round(w/9)):
                m.tree(x-w/2+4+i*9, y+1.5, h, 3.4)
    m.box(11, -34, 26, 15, 6, .3, water("4fa6b8"), bottom=False)
    # Entrance columns and lit lobbies under the overhang.
    for wall in m.walls(rectangle(0, 0, 50, 50)):
        if m.detail:
            wall.row(6, 0, BASE-1.2, 1.1, STONE, out=1.3)
        wall.row(6, 1, 6, 5, lambda i: warm("c4ab84") if i in (1, 3, 4) else SHOP, out=.1)
        for z in (12, 21):
            wall.panel(25, z, 50, .7, BELT, .12)
    for x, y in ((28, 10), (28, -12), (8, 28), (-14, 28), (-3, -56)):
        m.light(x, y, 4, 13, "ffc98a")


def build(m):
    m.box(0, -14, 0, 58, 86, .08, pavers("b8b0a4"), bottom=False)
    podium(m)
    tubes(m)
    roofs(m)
    spire(m)
