"""Insignia North, 583 Battery Street, Seattle. Only the north tower.

The origin is the middle of the shaft. Battery Street is on the negative Y
side and Fifth Avenue on the positive X side. Walls, balconies, storeys and
roof tiers follow the 2021 federal lidar. The shared podium stays with the map.
"""
from math import pi

from art import glass, leaf, metal, rectangle, warm

PLACE = dict(
    name="Insignia North",
    at=[-122.34361368, 47.61703049],
    angle=228.8,
    group="attraction",
    view=[0, 0, 66, 17.55, 62, 170],
    detail=75,
    replace=[[[-22.8, -13.6], [-16.5, -13.6], [-16.5, -11.5], [-9.5, -11.5], [-9.5, -14.6],
              [22, -14.6], [22, -3.4], [23.3, -3.4], [23.3, 7], [22, 7], [22, 11.75],
              [-21.4, 11.75], [-21.4, 7], [-20.3, 7], [-20.3, -3.4], [-22.8, -3.4]]],
    lot=dict(ground=[-24.5, -17.4, 24.5, 15.6], surface="plaza"),
)

PANE = "667f89"
GLASS = glass(PANE)
DEEP = glass("40525b")
DEEP_LAMP = warm("40525b")        # the full-height bands and shaded recesses
LAMP = warm(PANE)                 # the same pane by day, lit at night
SAGE = "b7c7c2"                   # floor bands and solid panels
PALE = "ccd6d2"
SLAB = "e0e4e0"
SOFFIT = "9aa5a3"
GUARD = glass("a8bfc1")
BRICK = "ad9678"
DECK = "b9bab3"
GRAVEL = "a89f90"
STEEL = metal("bcc4c5")
DARK = "4a5254"

STOREY = 2.947
PODIUM = 26.21                    # first tower floor above the podium roof
FLOORS = [PODIUM + STOREY * i for i in range(32)]      # to 117.6
LOWER = [PODIUM - STOREY * i for i in range(1, 8)]      # mostly hidden by the podium
ROOF = 121.25
BLOCK, BLOCK_RAIL = 125.9, 127.05
PENT, PENT_RAIL = 131.8, 133.35

# Shaft walls, counterclockwise. True marks the dark, continuous end bands.
RING = [(-22.8, -11.5), (-5.8, -11.5), (-5.8, -13.2), (3, -13.2), (3, -11.5), (21.4, -11.5),
        (21.4, -3.4), (23.3, -3.4), (23.3, 7), (22, 7), (22, 11.75), (-21.4, 11.75),
        (-21.4, 7), (-20.3, 7), (-20.3, -3.4), (-22.8, -3.4)]
# x0, x1, y0, y1, outer sides that carry a guard, number of storeys
BALCONIES = [
    (16.3, 21.9, -14.0, -11.5, "sew", 33), (3.0, 6.5, -13.8, -11.5, "se", 33),
    (-8.6, -5.8, -13.8, -11.5, "sw", 33), (-22.9, -17.2, -14.1, -11.5, "sew", 33),
    (8.0, 11.5, 11.75, 14.0, "new", 32), (-12.0, -8.0, 11.75, 14.0, "new", 32),
    (17.2, 22.0, 11.75, 14.8, "new", 33), (-23.4, -21.4, 7.0, 12.4, "nsw", 33),
]


def spread(*key):
    """A steady pseudo-random value from 0 to 1."""
    n = 17
    for k in key:
        n = (n * 7919 + k * 104729 + 1299709) % 1000003
    return (n * 48271 % 1000003) / 1000003


def shaft(m):
    for k, (a, b) in enumerate(zip(RING, RING[1:] + RING[:1])):
        w = m.wall(a, b)
        band = k == 7                         # the Fifth Avenue spine
        side = w.length < 3
        w.panel(w.length / 2, 0, w.length, ROOF, SAGE if side else DEEP if band else GLASS, 0)
        if side:
            continue
        for z in LOWER + FLOORS + [ROOF - .55]:
            h = .32 if band else .86
            w.panel(w.length / 2, z - .3, w.length, h, SAGE, .05)
        n = max(2, round(w.length / 2.9))
        step = w.length / n
        # Solid panels run the full height beside the balcony stacks.
        solid = {0: (4,), 5: (4,), 10: (3, 11), 13: (0, n - 1), 15: (1,)}.get(k, ())
        for j in range(n):
            s = (j + .5) * step
            if j in solid:
                w.panel(s, PODIUM, step * .72, ROOF - PODIUM, PALE, .07)
                continue
            for i, z in enumerate(FLOORS):
                if spread(k, j, i) < .115:
                    w.panel(s + step * .12, z + .58, step * .62, 2.04, DEEP_LAMP if band else LAMP, .06)
        if m.detail:
            for j in range(2 * n + 1):
                s = min(max(j * step / 2, .06), w.length - .06)
                w.panel(s, PODIUM, .13 if j % 2 else .2, ROOF - PODIUM, PALE, .1)


def balcony(m, x0, x1, y0, y1, sides, count):
    x, y, w, d = (x0 + x1) / 2, (y0 + y1) / 2, x1 - x0, y1 - y0
    edge = {"s": ((x0, y0), (x1, y0)), "e": ((x1, y0), (x1, y1)),
            "n": ((x1, y1), (x0, y1)), "w": ((x0, y1), (x0, y0))}
    for i, z in enumerate((FLOORS + [ROOF - .42])[:count]):
        if i == 0 and y < 0:                  # the podium roof is this floor's terrace
            continue
        ring = rectangle(x, y, w, d)
        for s in sides:
            a, b = edge[s]
            m.quad((*a, z - .26), (*b, z - .26), (*b, z + .06), (*a, z + .06), SLAB)
        m.quad(*[(*p, z + .06) for p in ring], SLAB)
        if not m.detail:
            continue
        m.quad(*[(*p, z - .26) for p in ring[::-1]], SOFFIT)
        if i == 32:                           # the last slab is only a roof
            continue
        for s in sides:
            r = m.wall(*edge[s])
            r.panel(r.length / 2, z + .12, r.length, .98, GUARD, -.04)
            r.panel(r.length / 2, z + 1.08, r.length, .07, STEEL, .02)


def base(m):
    """Battery Street frontage, below the podium roof."""
    def front(x0, x1, y, tint, bays, lobby):
        w = m.wall((x0, y), (x1, y))
        w.panel(w.length / 2, 0, w.length, PODIUM + .9, tint, 0)
        for a, b in (((x1, y), (x1, -11.5)), ((x0, -11.5), (x0, y))):
            m.quad((*a, 0), (*b, 0), (*b, PODIUM + .9), (*a, PODIUM + .9), tint)
        m.quad((x0, y, PODIUM + .9), (x1, y, PODIUM + .9), (x1, -11.5, PODIUM + .9), (x0, -11.5, PODIUM + .9), DECK)
        step = w.length / bays
        for j in range(bays):
            s = (j + .5) * step
            w.panel(s, .35, step * .84, 4.1, LAMP if j in lobby else DEEP, .05)
            for i in range(6):
                on = spread(31, j, i, bays) < .16
                w.panel(s, 6.15 + 3.35 * i, step * .74, 2.35, LAMP if on else GLASS, .05)
                if m.detail:
                    w.panel(s + step * .12, 6.15 + 3.35 * i, .09, 2.35, PALE, .08)
        if m.detail:
            for i in range(7):
                w.box(w.length / 2, 5.25 + 3.35 * i, w.length, .3, .22, SLAB, .05)
    front(-9.5, 22, -14.6, PALE, 9, (1, 2, 6))
    front(-22.8, -16.5, -13.6, BRICK, 2, (1,))
    # Entrance recess, with its lobby glass.
    w = m.wall((-16.5, -11.5), (-9.5, -11.5))
    w.panel(3.5, 0, 7, PODIUM + .5, SAGE, .24)
    for s in (1.25, 3.5, 5.75):
        for i in range(6):
            w.panel(s, 6.15 + 3.35 * i, 1.95, 2.35, LAMP if (s, i) in ((3.5, 1), (5.75, 4)) else GLASS, .28)
    w.panel(3.5, .2, 6.4, 4.2, LAMP, .28)
    for s in (.35, 2.4, 4.6, 6.65):
        w.panel(s, .2, .12, 4.2, DARK, .31)
    # Glass canopies along the sidewalk.
    for a, b in ((-9.4, 5.6), (7, 21.6)):
        m.box((a + b) / 2, -15.85, 4.1, b - a, 2.4, .14, glass("9fb6b8"))
        if m.detail:
            m.box((a + b) / 2, -17.0, 4.02, b - a, .14, .3, STEEL)
            for i in range(5):
                x = a + .3 + (b - a - .6) * i / 4
                m.beam((x, -14.6, 5.6), (x, -16.9, 4.3), .04, STEEL, 4)
    m.light(-13, -13, 3.4, 6, "ffcf96")


def guard(m, ring, z, h=1.1):
    """A light parapet with a real inner face."""
    for a, b in zip(ring, ring[1:] + ring[:1]):
        w = m.wall(a, b)
        w.panel(w.length / 2, z, w.length, h, SAGE, 0)
        m.quad(w.pt(w.length, z, -.2), w.pt(0, z, -.2), w.pt(0, z + h, -.2), w.pt(w.length, z + h, -.2), PALE)
        m.quad(w.pt(0, z + h), w.pt(w.length, z + h), w.pt(w.length, z + h, -.2), w.pt(0, z + h, -.2), PALE)


def crown(m):
    m.cap(RING, ROOF, DECK)
    if m.detail:
        # Terrace guards on the two long sides.
        for a, b in (((3, -11.3), (21.3, -11.3)), ((21.9, 11.65), (-21.3, 11.65)), ((-5.8, -13.1), (3, -13.1))):
            w = m.wall(a, b)
            w.panel(w.length / 2, ROOF, w.length, 1.1, GUARD, 0)
            m.quad(w.pt(w.length, ROOF, -.03), w.pt(0, ROOF, -.03),
                   w.pt(0, ROOF + 1.1, -.03), w.pt(w.length, ROOF + 1.1, -.03), GUARD)
            m.beam(w.pt(0, ROOF + 1.12), w.pt(w.length, ROOF + 1.12), .05, STEEL, 4)
    # Penthouse block at the north corner.
    block = [(-22.8, -11.5), (-3.5, -11.5), (-3.5, -3.4), (-22.8, -3.4)]
    m.prism(block, ROOF, BLOCK, SAGE, cap=GRAVEL)
    guard(m, block, BLOCK, BLOCK_RAIL - BLOCK)
    for (a, b), n, lights in ((block[:2], 7, (2, 3)), ((block[3], block[0]), 3, (1,)), (block[1:3], 3, (2,))):
        w = m.wall(a, b)
        for j in range(n):
            step = w.length / n
            w.panel((j + .5) * step, ROOF + .55, step * .86, 3.1, LAMP if j in lights else GLASS, .05)
    # The spine rises above the roof as a tall plant room.
    spine = [(-15.2, -3.4), (23.3, -3.4), (23.3, 7), (-15.2, 7)]
    m.prism(spine, ROOF, PENT, SAGE, cap=DECK)
    guard(m, spine, PENT, PENT_RAIL - PENT)
    end = m.wall(spine[1], spine[2])
    end.panel(5.2, ROOF, 10.2, 8.4, DEEP, .05)
    for i in range(3):
        end.panel(5.2, ROOF + .1 + 2.95 * i, 10.2, .32, SAGE, .08)
    end.panel(2.7, ROOF + .55, 2.6, 2.3, DEEP_LAMP, .07)
    for w, spans in ((m.wall(*spine[:2]), ((19, 5, 0), (25, 5, 1), (31, 5, 0), (36, 4, 0))),
                     (m.wall(*spine[2:]), ((3, 5, 0), (9.5, 6, 1), (17, 6, 0), (31, 6, 0)))):
        for s, width, on in spans:
            w.panel(s, ROOF + .5, width, 2.9, LAMP if on else GLASS, .05)
            w.panel(s, ROOF + 4.2, width, 2.9, GLASS, .05)
        if m.detail:
            for i in range(14):
                w.panel(1.4 + i * 2.75, ROOF, .1, PENT_RAIL - ROOF, PALE, .09)
            for z in (ROOF + 3.8, ROOF + 7.6):
                w.panel(w.length / 2, z, w.length, .12, PALE, .1)
    if m.detail:
        for s in range(9):
            end.panel(min(max(s * 1.3, .1), 10.3), ROOF, .12, 8.4, PALE, .1)
    # Cooling fan in its frame, over the Fifth Avenue end.
    n = 20 if m.detail else 10
    m.box(16.8, 1.8, PENT, 6.4, 7.0, .5, metal("8e9896"))
    m.column(16.8, 1.8, PENT + .5, 2.0, .9, STEEL, n, cap=DARK)
    if m.detail:
        for i in range(6):
            m.box(16.8, 1.8, PENT + 1.4, 3.7, .2, .06, STEEL, angle=pi * i / 6, bottom=False)
        for x, y in ((13.8, -1.5), (19.8, -1.5), (19.8, 5.1), (13.8, 5.1)):
            m.column(x, y, PENT + .5, .1, 1.1, STEEL, 5)
        m.edge([(13.8, -1.5), (19.8, -1.5), (19.8, 5.1), (13.8, 5.1)], PENT + 1.6, .08, STEEL, 4)
    # Lift overrun and the pair of large bent ducts beside it.
    m.box(3.2, 2.6, PENT, 3.0, 6.6, 2.95, PALE)
    for y in (-.4, 3.3):
        path = [(-6.2, y, PENT + .8), (-3.4, y, PENT + 1.7), (-.6, y + .9, PENT + 1.9), (1.7, y + .9, PENT + 1.9)]
        m.rail(path, 1.0, STEEL, 8 if m.detail else 5)
        m.column(-6.2, y, PENT, 1.05, 1.5, STEEL, 10 if m.detail else 6)
    m.box(-12.6, 1.6, PENT, 3.2, 3.0, 2.9, metal("a3adab"))
    if m.detail:
        for x, y, a, b, h in ((9.2, 4.6, 2.2, 1.4, .9), (9.6, -1.2, 1.8, 1.8, 1.1), (-9.2, 4.9, 1.6, 1.2, .8)):
            m.box(x, y, PENT, a, b, h, metal("a3adab"))
    # Window-washing davits, the highest points on the roof.
    for x, y, turn in ((21.9, -1.6, 1), (21.9, 5.2, 1), (-13.6, 5.6, -1)):
        m.beam((x, y, PENT), (x, y, PENT + 4.1), .11, STEEL, 4)
        m.beam((x - turn * .8, y, PENT + 3.7), (x + turn * 2.2, y, PENT + 4.3), .1, STEEL, 4)
    # Roof terrace planter and small plant on the Battery Street side.
    m.box(9.8, -7.3, ROOF, 5.4, 5.0, .9, "8d8a80", top="6f6a4b")
    m.dome(9.0, -7.0, ROOF + .85, 1.3, 1.5, leaf("6d6a45"), 9 if m.detail else 6, 3 if m.detail else 2)
    if m.detail:
        m.dome(11.1, -8.2, ROOF + .85, .9, 1.0, leaf("5f7a49"), 8, 3)
        for x, y in ((16.5, -8.6), (18.4, -6.4), (2.4, -9.2), (.2, -6.2)):
            m.box(x, y, ROOF, 1.7, 1.1, .9, metal("a3adab"))


def build(m):
    shaft(m)
    for item in BALCONIES:
        balcony(m, *item)
    base(m)
    crown(m)
