"""The Murano, a curved condominium tower at 21st and Market, Philadelphia.

Local -Y faces Market Street and +X faces 21st Street. The shaft is a rounded
"sail" on the west joined to a lower square block on the east.
"""
from zlib import crc32

from art import circle, glass, metal, warm

CREAM = "f1efe7"
SHADE = "d3d4ce"
LOUVRE = "c6cac6"
ROOF = "b4b5b0"
DECK = "8f9392"
MACHINE = metal("9ba3a5")
DARK = metal("535b61")
RAIL = metal("5f6a71")
BLUES = [glass(c) for c in ("5e8fac", "6799b3", "5686a4")]
SHADED = glass("33444f")
SHOP = glass("425966")
CONCRETE = "cfcec6"
OPENING = "4c5458"
SCREEN = metal("8d989c")
MULLION = "8298a3"

# Half breadth of the sail at each station, from the laser returns.
SAIL = [(11.9, 14.0), (7, 14.35), (3, 14.5), (-1, 14.4), (-5, 14.1), (-8, 13.65),
        (-11, 13.0), (-13.5, 12.2), (-15.5, 11.0), (-17, 9.8), (-18, 8.9),
        (-19.2, 7.8), (-20.3, 6.0), (-20.85, 4.0), (-21.1, 3.0), (-21.3, 0)]
COARSE = {-1, -8, -13.5, -17, -19.2, -20.85}
EAST, BLOCK_S, BLOCK_N = 21.2, -12.6, 12.4
SETBACK, ROOFLINE, CROWN = 25.7, 134.5, 141.0
LOW = [5.3, 9.75, 13.0, 16.25, 20.5]
HEAVY = [25.7, 37.8, 49.7, 61.5, 73.3, 85.0, 96.8, 108.5, 120.6, ROOFLINE]
SLABS = LOW + [a+(b-a)*k/4 for a, b in zip(HEAVY, HEAVY[1:]) for k in range(4)] + [ROOFLINE]
BANDS = HEAVY + [5.3, 20.5]


def breadth(u):
    for (a, p), (b, q) in zip(SAIL, SAIL[1:]):
        if b <= u <= a:
            return p+(q-p)*(a-u)/(a-b)
    raise ValueError(u)


def nose(v):
    """West edge of the sail at a given breadth."""
    for (a, p), (b, q) in zip(SAIL[-4:], SAIL[-3:]):
        if q <= abs(v) <= p:
            return a+(b-a)*(p-abs(v))/(p-q)
    raise ValueError(v)


def run(m, side, start, end):
    """Curve from one station to another, walking west."""
    between = [u for u, _ in SAIL if end < u < start and (m.detail or u in COARSE)]
    return [(u, side*breadth(u)) for u in [start]+between+[end]]


def recess(a, b, depth, inward):
    ix, iy = inward
    return [a, (a[0]+ix*depth, a[1]+iy*depth), (b[0]+ix*depth, b[1]+iy*depth), b]


def plan(m):
    """Counterclockwise sections as (kind, points). Neighbours share end points."""
    at = lambda u, s: (u, s*breadth(u))
    tip_n, tip_s = (nose(2.5), 2.5), (nose(3.4), -3.4)
    slot_n, slot_s = (nose(1.7), 1.7), (nose(2.7), -2.7)
    north = run(m, 1, 8.7, -20.7)+[tip_n]
    south = run(m, -1, 8.7, -20.7)
    west = [p for p in south if p[0] < .2]
    return [
        ("block", [(EAST, BLOCK_S), (EAST, BLOCK_N)]),
        ("block", [(EAST, BLOCK_N), (11.9, BLOCK_N)]),
        ("pier", [(11.9, BLOCK_N), at(11.9, 1), at(11.3, 1)]),
        ("frame", recess(at(11.3, 1), at(9.4, 1), 1.7, (0, -1))),
        ("pier", [at(9.4, 1), at(8.7, 1)]),
        ("glass", north),
        ("pier", [tip_n, slot_n]),
        ("nose", recess(slot_n, slot_s, 1.9, (1, 0))),
        ("pier", [slot_s, tip_s]),
        ("glass", [tip_s]+west[::-1]+[at(.2, -1)]),
        ("recess", recess(at(.2, -1), at(4.2, -1), 1.7, (0, 1))),
        ("glass", [at(4.2, -1)]+([at(7, -1)] if m.detail else [])+[at(8.7, -1)]),
        ("pier", [at(8.7, -1), at(9.4, -1)]),
        ("frame", recess(at(9.4, -1), at(11.3, -1), 1.7, (0, 1))),
        ("pier", [at(11.3, -1), at(11.9, -1), (11.9, BLOCK_S)]),
        ("block", [(11.9, BLOCK_S), (EAST, BLOCK_S)]),
    ]


def outline(parts):
    ring = []
    for _, path in parts:
        ring += path[:-1]
    return ring


def ledge(w, z, h, out, tint):
    """A slab edge. Its top and underside are drawn close up."""
    n = w.length
    w.panel(n/2, z, n, h, tint, out)
    m = w.model
    if m.detail:
        m.quad(w.pt(0, z+h, out), w.pt(n, z+h, out), w.pt(n, z+h, 0), w.pt(0, z+h, 0), tint)
        m.quad(w.pt(0, z, 0), w.pt(n, z, 0), w.pt(n, z, out), w.pt(0, z, out), SHADE)


def storeys(low, high):
    levels = [z for z in SLABS if low <= z <= high]
    return list(zip(levels, levels[1:]))


def rooms(m, path, low, high, seed):
    """The same occupied rooms at both scales, always flat on one pane line."""
    walls = [m.wall(a, b) for a, b in zip(path, path[1:])]
    total = sum(w.length for w in walls)
    count = max(1, round(total/2.7))
    for z, top in storeys(low, high):
        floor = SLABS.index(z)
        for i in range(count):
            key = crc32(f"{seed}/{floor}/{i}".encode()) >> 8
            if key % 97 > 11:
                continue
            s = total*(i+.5)/count
            for w in walls:
                if s <= w.length or w is walls[-1]:
                    break
                s -= w.length
            width = min(1.22 if key % 2 else 2.4, w.length-.2)
            s = min(max(s, width/2+.1), w.length-width/2-.1)
            tone = ("a98f70", "9a8a76", "b49a78")[key % 3]
            w.panel(s, z+.85, width, top-z-1.15, warm(tone), .07)


def curtain_wall(m, path, low, high, seed, heavy=True):
    for j, (a, b) in enumerate(zip(path, path[1:])):
        w = m.wall(a, b)
        n = w.length
        if m.detail:
            for z, top in storeys(low, high):
                pick = (SLABS.index(z)*5+j*3+seed) % 7
                w.panel(n/2, z, n, top-z, BLUES[0 if pick < 4 else 1 if pick < 6 else 2], 0)
            k = max(1, round(n/1.35))
            for i in range(k):
                w.panel(n*i/k+.04, low, .08, high-low, MULLION, .045)
        else:
            w.panel(n/2, low, n, high-low, BLUES[0], 0)
        for z in SLABS:
            if not low < z <= high:
                continue
            if z in BANDS and heavy:
                ledge(w, z-.45, .85, .16, CREAM)
            else:
                w.panel(n/2, z-.17, n, .34, CREAM, .1)
    rooms(m, path, low, high, seed)


def balconies(m, path, low, high):
    a, b, c, d = path
    m.quad((*a, low), (*b, low), (*b, high), (*a, high), SHADED)
    m.quad((*b, low), (*c, low), (*c, high), (*b, high), SHADED)
    m.quad((*c, low), (*d, low), (*d, high), (*c, high), SHADED)
    w = m.wall(a, d)
    n = w.length
    for z in SLABS:
        if not low <= z <= high:
            continue
        h = .85 if z in BANDS else .3
        w.panel(n/2, z-h/2, n, h, CREAM if z in BANDS else SHADE, .08)
        if z == high:
            continue
        if m.detail:
            m.quad(*[(*p, z+h/2) for p in (a, d, c, b)], DECK)
            m.quad(*[(*p, z-h/2) for p in (a, b, c, d)], SHADE)
        w.panel(n/2, z+h/2+.1, n, .85, RAIL, .03)


def crown(m, parts):
    """Louvred screens rise past the roof and stay open at the west slot."""
    for kind, path in parts:
        if kind in ("block", "nose"):
            continue
        if kind in ("frame", "recess"):
            path = [path[0], path[-1]]
        for a, b in zip(path, path[1:]):
            w = m.wall(a, b)
            n = w.length
            out, back = .1, -.45
            spans = [(ROOFLINE-.45, CROWN)]
            if kind == "frame":
                spans = [(ROOFLINE-.45, 135.6), (140.0, CROWN)]
            for low, high in spans:
                w.panel(n/2, low, n, high-low, CREAM, out)
                m.quad(w.pt(n, low, back), w.pt(0, low, back), w.pt(0, high, back), w.pt(n, high, back), SHADE)
                m.quad(w.pt(0, high, out), w.pt(n, high, out), w.pt(n, high, back), w.pt(0, high, back), CREAM)
                if kind == "frame":
                    m.quad(w.pt(0, low, back), w.pt(n, low, back), w.pt(n, low, out), w.pt(0, low, out), SHADE)
            if kind in ("pier", "frame"):
                for s, flip in ((0, False), (n, True)):
                    q = [w.pt(s, ROOFLINE, back), w.pt(s, ROOFLINE, out), w.pt(s, CROWN, out), w.pt(s, CROWN, back)]
                    if kind == "pier":
                        m.quad(*(q[::-1] if flip else q), CREAM)
            elif m.detail:
                for i in range(5):
                    w.panel(n/2, 135.85+i*.86, n, .56, LOUVRE, out+.035)
            else:
                w.panel(n/2, 135.85, n, 4.0, "d2d5d0", out+.035)


def roof(m):
    m.box(1.4, .15, ROOFLINE, 11.8, 13.7, 6.15, SHADE, top=ROOF, bottom=False)
    m.box(-10.3, -.5, ROOFLINE, 7.4, 11.2, 3.1, MACHINE, top="7f8789", bottom=False)
    m.box(1.8, -9.5, ROOFLINE, 8.6, 3.6, 2.4, MACHINE, bottom=False)
    m.box(1.2, 8.6, ROOFLINE, 8.6, 1.7, 2.3, MACHINE, bottom=False)
    # Window-cleaning davit, the highest return on the tower.
    m.box(6.1, -12.6, ROOFLINE, .32, .32, 8.8, DARK, bottom=False)
    m.box(6.1, -12.2, 143.15, .28, 3.0, .28, DARK)
    for x, y in ((-20.6, 3.6), (-20.4, -4.4), (-4, -13.9), (11.4, -13.7)):
        m.box(x, y, CROWN, .3, .3, .55, "8d4038", bottom=False)
    if not m.detail:
        return
    for i in range(4):
        for j in range(6):
            m.cap(circle(-13.1+i*1.87, -5.2+j*1.88, .66, 8), ROOFLINE+3.14, "3f474b")
    m.box(-10.3, -.5, ROOFLINE+3.14, .5, 11.2, .12, SHADE, bottom=False)
    for side in (-1, 1):
        for u in (-17, -13.5, -9, -4, 1, 6):
            m.box(u, side*(breadth(u)-1.25), ROOFLINE, .35, 1.6, 5.4, CREAM, bottom=False)
    m.box(-1.6, -4.4, 140.65, 1.5, 1.5, .5, CREAM, bottom=False)
    m.box(15.3, -6.6, ROOFLINE, 10.2, 5.2, .28, "c5c6c1", bottom=False)
    m.box(15.0, 6.6, ROOFLINE, 3.4, 4.6, .28, "c5c6c1", bottom=False)


def ground_floor(m, ring):
    """Estimated shopfront. The laser finds a shallow canopy near four metres."""
    for j, w in enumerate(m.walls(ring)):
        n = w.length
        if n < .3:
            continue
        w.panel(n/2, 0, n, 5.3, SHOP, 0)
        w.panel(n/2, 0, n, .45, SHADE, .05)
        street = w.sn < -.3 or w.cs > .3 or w.sn > .8
        if street:
            ledge(w, 3.95, .28, .75, CREAM)
            if n > 1.2:
                w.panel(n/2, .75, min(1.7, n-.5), 2.6, warm("b39a78") if j % 3 == 0 else SHOP, .09)
        k = max(1, round(n/4.5))
        for i in range(k):
            w.panel(n*i/k+.3, 0, .6, 5.3, CREAM, .12)
        ledge(w, 4.85, .85, .16, CREAM)
    if m.detail:
        for x in (-12, -4, 4, 12):
            m.light(x, -15.4, 3.6, 4.5, "ffd09a")
        for y in (-7, 5):
            m.light(22.4, y, 3.6, 4.5, "ffd09a")


def garage(m):
    """The attached garage and its roof garden. Outline, deck and stair are measured.

    Its open bays and the screen along 21st Street are simplified estimates.
    """
    west, east, north, top = -15.6, 22.4, 69.0, 20.5
    curve = [(u, breadth(u)-.4) for u, _ in SAIL[::-1] if -15.5 <= u <= 11.9]
    ring = [(east, 12.6), (east, north), (west, north), (west, 11.0)]
    m.cap(ring+curve+[(11.9, 12.2), (21.1, 12.2)], top, "a3a5a3")
    for j, (a, b) in enumerate(zip(ring, ring[1:])):
        w = m.wall(a, b)
        n = w.length
        w.panel(n/2, 0, n, top+.95, CONCRETE, 0)
        m.quad(w.pt(n, top, -.3), w.pt(0, top, -.3), w.pt(0, top+.95, -.3), w.pt(n, top+.95, -.3), CONCRETE)
        m.quad(w.pt(0, top+.95), w.pt(n, top+.95), w.pt(n, top+.95, -.3), w.pt(0, top+.95, -.3), CREAM)
        for f in range(6):
            z = 1.0+f*3.35
            w.panel(n/2, z, n-1.6, 2.05, SCREEN if j == 0 and f else OPENING, .06)
        k = round(n/8.2)
        for i in range(1, k):
            w.panel(n*i/k, 0, .7, top, CONCRETE, .12)
        if m.detail and j == 0:
            for f in range(1, 6):
                for i in range(3):
                    w.panel(n/2, 1.35+f*3.35+i*.55, n-1.6, .12, SHADE, .09)
    # A lane meets the west wall here. The door itself is an estimate.
    m.wall((west, north), (west, 11.0)).panel(north-33.9, 0, 6.8, 4.1, "343c41", .15)
    # Roof garden between the tower and the deck.
    m.box(3.4, 23.6, top, 37.4, .4, 1.0, CONCRETE, bottom=False)
    m.box(-13.0, 25.6, top, 4.6, 3.2, 2.2, CONCRETE, top=ROOF, bottom=False)
    paving = [(west+.4, 23.3), (west+.4, 11.4)]+curve+[(11.9, 12.7), (east-.4, 12.7), (east-.4, 23.3)]
    m.cap(paving, top+.06, "c3c2ba")
    for x, y, wide, deep in ((-6.0, 22.0, 10, 1.9), (12.0, 21.6, 9, 2.5), (20.9, 16.8, 1.8, 5.0), (-14.2, 17.0, 1.6, 6.0)):
        m.box(x, y, top, wide, deep, .7, "7d8b63", bottom=False)
    if m.detail:
        m.box(3.4, 46.4, top, 1.5, 44.0, .05, "b8bab7", bottom=False)
        for i in range(1, 9):
            m.box(3.4, 24+i*5, top, 36.6, .14, .04, "bcbebb", bottom=False)


def build(m):
    parts = plan(m)
    lower = [(11.9, -14.0), (14.5, -13.8), (18, -13.35), (EAST, -12.85)]
    podium = [(k, p) for k, p in parts[:-2]]
    podium += [("pier", [parts[-2][1][0], (11.9, -14.0)]), ("glass", lower),
               ("pier", [(EAST, -12.85), (EAST, BLOCK_S)])]
    flat = [p for k, path in podium
            for p in ((path[0],) if k in ("frame", "recess", "nose") else path[:-1])]
    ground_floor(m, flat)
    for low, high, group in ((5.3, SETBACK, podium), (SETBACK, ROOFLINE, parts)):
        for i, (kind, path) in enumerate(group):
            if kind in ("frame", "recess", "nose"):
                balconies(m, path, low, high)
            elif kind == "pier":
                for a, b in zip(path, path[1:]):
                    w = m.wall(a, b)
                    w.panel(w.length/2, low, w.length, high-low, CREAM, .1)
            else:
                curtain_wall(m, path, low, high, i, kind == "glass" or i == 0)
    # Heavy slab returns and the white corner frame of the east block.
    for x, y in ((EAST, BLOCK_S), (EAST, BLOCK_N)):
        m.box(x-.2, y-.2 if y > 0 else y+.2, SETBACK if y < 0 else 5.3, .75, .75,
              ROOFLINE+.55-(SETBACK if y < 0 else 5.3), CREAM, bottom=False)
    for z in HEAVY[1:-1]:
        m.box(18.9, BLOCK_S-.05, z-.45, 4.4, .4, .85, CREAM)
    m.cap(lower+[(EAST, BLOCK_S), (11.9, BLOCK_S)], SETBACK+.02, DECK)
    m.cap(outline(parts), ROOFLINE, ROOF)
    for a, b in (((EAST, BLOCK_S), (EAST, BLOCK_N)), ((EAST, BLOCK_N), (11.9, BLOCK_N)),
                 ((11.9, BLOCK_S), (EAST, BLOCK_S))):
        w = m.wall(a, b)
        w.box(w.length/2, ROOFLINE, w.length, .35, .45, CREAM, -.17)
    crown(m, parts)
    roof(m)
    garage(m)


_FOOT = [(21.3, -12.9), (21.3, 12.5), (22.5, 12.5), (22.5, 69.1), (-15.7, 69.1), (-15.7, 11.1),
         (-19.2, 7.9), (-21.3, 3), (-21.3, -3), (-19.2, -7.9), (-15.5, -11.1), (-11, -13.1),
         (-5, -14.2), (3, -14.6), (12, -14.1)]
_LOT = [(22.2, -14.0), (22.2, 11.6), (23.4, 11.6), (23.4, 69.7), (-16.0, 69.7), (-16.0, 11.6),
        (-20.1, 8.5), (-22.3, 3.3), (-22.3, -3.3), (-20.1, -8.7), (-16.1, -12.1), (-11.3, -14.2),
        (-5.1, -15.3), (3, -15.7), (12.1, -15.2)]

PLACE = dict(name="The Murano", at=[-75.17538879, 39.95411778], angle=-9.15,
             group="attraction", view=[0, 4, 64, 17.7, 58, 28], detail=70,
             replace=[_FOOT], lot=dict(ground=_LOT, surface="plaza"))
