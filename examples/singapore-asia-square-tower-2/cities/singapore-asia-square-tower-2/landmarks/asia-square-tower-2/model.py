"""Asia Square Tower 2, 12 Marina View. Eight stepped glass shafts around a core.

Local +X runs northeast toward Tower 1, +Y runs northwest.
"""
from random import Random
from art import curtain, glass, leaf, metal, pavers, rectangle, silvered, warm, water

HALF = 29.5
SHAFT = 18.6
STEP = 20.2          # shaft width plus a 1.6 m shadow gap
BASE = 20.35         # five storeys of the curtain wall grid
FLOOR = 4.07

PLACE = dict(name="Asia Square Tower 2", at=[103.85083333, 1.27808333], angle=57,
             group="attraction", view=[0, 0, 104, 17.2, 58, -72], detail=110,
             replace=[[-HALF, -HALF, HALF, HALF]],
             lot=dict(ground=[-31, -31, 31, 31], surface="plaza"))

SILVER, FROST, TAUPE = metal("e4e9ea"), metal("a3b7c3"), metal("7d797a")
NAVY, STEEL, INK = curtain("29475f"), curtain("31526b"), curtain("22384b")
CROWN = glass("40657f")
SHADOW = glass("141d27")
ROOF = metal("66717a")
PLANT = metal("8e999f")
ICE = silvered("c3d3d6")
DECK = pavers("b9ae9b")

# Grid column, grid row: roof height, glass, bar tint. Upper hotel shafts form an
# L-shaped backdrop. The three shafts nearest the bay stop at the pool deck.
SHAFTS = {(-1, -1): (202, NAVY, SILVER), (0, -1): (148, STEEL, SILVER),
          (1, -1): (150.2, INK, TAUPE), (1, 0): (156, NAVY, SILVER),
          (1, 1): (194, STEEL, FROST), (0, 1): (216, NAVY, FROST),
          (-1, 1): (221.5, STEEL, SILVER), (-1, 0): (212, INK, FROST)}
LOW = 160
TERRACE = 146.8


def faces(i, j):
    """Each visible side as a wall, with the height where it clears its neighbor."""
    ring = rectangle(i*STEP, j*STEP, SHAFT, SHAFT)
    for k, (di, dj) in enumerate(((0, -1), (1, 0), (0, 1), (-1, 0))):
        near = (i+di, j+dj)
        z = BASE if max(map(abs, near)) > 1 else SHAFTS.get(near, (TERRACE,))[0]
        yield k, (ring[k], ring[(k+1) % 4]), z


def bars(m, wall, z, top, tint, seed):
    """Staggered spandrel panels, thinning out toward the blank crown."""
    rng = Random(seed)
    unit = SHAFT/12
    n = int((top-BASE)/FLOOR)
    for f in range(n):
        y = BASE+f*FLOOR-.52
        if y < z+.4 or y+1.35 > top:
            continue
        if rng.random() > (.92 if f < n*.6 else .68):
            continue
        size = rng.choice((3, 4, 5, 6, 7))
        start = rng.choice((0, 12-size, rng.randrange(0, 13-size)))
        wall.panel((start+size/2)*unit, y, size*unit, 1.26, tint, .09)
        # A short second panel on the open side of some floors.
        if f < n*.75 and rng.random() < .38:
            side = 0 if start >= 5 else 9 if start+size <= 7 else None
            if side is not None:
                wall.panel((side+1.5)*unit, y, 3*unit, 1.26, tint, .09)


def roof(m, i, j, top):
    x, y = i*STEP, j*STEP
    ring = rectangle(x, y, SHAFT, SHAFT)
    inner = rectangle(x, y, SHAFT-.7, SHAFT-.7)
    floor = top-1.6
    for k in range(4):
        a, b, c, d = ring[k], ring[(k+1) % 4], inner[(k+1) % 4], inner[k]
        m.quad((*a, top), (*b, top), (*c, top), (*d, top), PLANT)
        m.quad((*c, floor), (*d, floor), (*d, top), (*c, top), ROOF)
    m.cap(inner, floor, DECK if top < 152 else ROOF)
    return floor


def build(m):
    # Lobby, set back under a pale glass skirt that recalls the shared podium.
    m.box(0, 0, 0, 55, 55, 8, SHADOW, top=False, bottom=False)
    m.box(0, 0, 8, 59.8, 59.8, BASE-8, ICE, top=ROOF)
    for side in m.walls(rectangle(0, 0, 58.6, 58.6)):
        for s in (2, 20, 38.6, 56.6):
            m.box(*side.xy(s, -.6), 0, 1.1, 1.1, 8, PLANT, top=False, bottom=False)
    # A few glowing lobby bays on otherwise dark ground floor glass.
    for k, side in enumerate(m.walls(rectangle(0, 0, 55, 55))):
        for s in ((9, 27.5), (27.5,), (45.5,), (9, 45.5))[k]:
            side.panel(s, .3, 5.6, 5.4, warm("8c7a62"), .08)
            m.light(*side.xy(s, 1.6), 3, 7, "ffd9a0")
    if m.detail:
        for side in m.walls(rectangle(0, 0, 59.8, 59.8)):
            for k in range(1, 20):
                side.panel(k*59.8/20, 8.1, .16, BASE-8.2, PLANT, .06)

    # Recessed core shows as dark slots between shafts.
    m.box(0, 0, BASE, 56, 56, TERRACE-BASE-2, SHADOW, top=False, bottom=False)
    m.quad(*[(*p, TERRACE) for p in rectangle(0, 0, 22, 22)], DECK)
    for a, b in (((-1, -1), (-1, 0)), ((-1, 0), (-1, 1)), ((-1, 1), (0, 1)), ((0, 1), (1, 1))):
        z = min(SHAFTS[a][0], SHAFTS[b][0])-2.5
        x, y = (a[0]+b[0])*STEP/2, (a[1]+b[1])*STEP/2
        w, d = (2.2, 15.6) if a[1] == b[1] else (15.6, 2.2)
        m.box(x, y, TERRACE-3, w, d, z-TERRACE+3, SHADOW, bottom=False)

    for n, ((i, j), (top, paint, tint)) in enumerate(SHAFTS.items()):
        blank = 11 if top > LOW else 4.2
        for k, edge, z in faces(i, j):
            if z >= top:
                continue
            wall = m.wall(*edge)
            split = max(z, top-blank)
            if split > z:
                wall.panel(SHAFT/2, z, SHAFT, split-z, paint, 0)
            wall.panel(SHAFT/2, split, SHAFT, top-split, CROWN, 0)
            bars(m, wall, z, top-blank, tint, 1000+n*17+k*131)
        floor = roof(m, i, j, top)
        if top > LOW:
            m.box(i*STEP, j*STEP, floor, 9.6, 8.2, 1.2, PLANT, bottom=False)
            if m.detail:
                for s in (-6.6, 6.6):
                    m.box(i*STEP+s, j*STEP, floor, 2.2, 13, .5, SHADOW, bottom=False)

    # Hotel pool on the bay corner, with planting behind it.
    m.box(STEP+6.1, -STEP, 148.6, 4.6, 16.4, .5, water("3fa9bd"), bottom=False)
    for x, y in ((-6, -25), (-2, -17), (3, -23), (6, -15), (15, -25), (16, -16)):
        z = 148.6 if x > 10 else 146.4
        m.dome(x, y, z, 1.9, 3.1, leaf("50794a"), 6, 2)
    m.box(STEP, 0, 154.4, 12, 13, 1.1, PLANT, bottom=False)
    # Slim roof whips on the two outer hotel shafts.
    for x, y, z in ((-STEP-6, -STEP-6, 200.4), (STEP+6, STEP+6, 192.4)):
        m.beam((x, y, z), (x+.7, y, z+5.6), .16, PLANT, 4)
