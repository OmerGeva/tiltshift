"""A granite office tower turned 45 degrees to its block, under a lit glass crown.

Four corners step back in turn while a glazed channel climbs each broad face.
The local frame follows those faces: +Y is the northern one.
"""
from math import sqrt
from art import ashlar, glass, glow, metal, pavers, rectangle, warm, window

PLACE = dict(name="Figueroa at Wilshire", at=[-118.2592789, 34.0507901], angle=7.5,
             group="tower", detail=64, view=[0, 0, 107, 17.3, 58, -30],
             anchor=[0, 0, 219],
             replace=[[[38.4, -3.6], [38.4, 3.6], [18, 24], [-18, 24], [-23.8, 17.7],
                       [-41.4, .1], [-41.4, -.6], [-3.6, -38.4], [3.6, -38.4]]],
             lot=dict(ground=[[39.6, -4.1], [39.6, 4.1], [18.6, 25], [-18.6, 25],
                              [-41.9, .8], [-41.9, -1.2], [-4.1, -39.6], [4.1, -39.6]], surface="plaza"))

GRANITE = ashlar("dabfab")
PIER = "c4a18d"
CAP = "e2cbb8"
BROWN = ashlar("a58a7b")
SPANDREL = "6d5c57"
TEAL = metal("7d9c96")
PALE = metal("b3cbc3")
PANE = glass("33444a")
CHANNEL = glass("3f5b60")
HALL = glass("2d4146")
CROWN = glow("5b8376")
ROOF = "c3c4bd"
ROOMS = [warm("56665f"), warm("65706a"), window("5d6a66")]

HALF = 23.8                      # centre to a broad face
CHASE = 6.0                      # half the width of the glazed channel
BAY = 2.98
BASE = 23.85                     # top of the entrance halls
# Diagonal distance to each cut corner, and the terrace where that cut ends.
TIERS = [(29.5, 142.3), (27.4, 162.2), (25.3, 182.0), (23.1, 199.1)]
# The channel steps back behind three louvred bands.
CHANNELS = [(130.5, 22.2), (170.5, 21.8), (193.5, 21.4), (199.1, 20.2)]


def octagon(a, d):
    b = d*sqrt(2)-a
    return [(a, -b), (a, b), (b, a), (-b, a), (-a, b), (-a, -b), (-b, -a), (b, -a)]


def turn(p, k):
    x, y = p
    for _ in range(k % 4):
        x, y = -y, x
    return x, y


def plan(d, r):
    """The tower outline, notched to depth r on every broad face."""
    b = d*sqrt(2)-HALF
    side = [(HALF, -b), (HALF, -CHASE), (r, -CHASE), (r, CHASE), (HALF, CHASE), (HALF, b)]
    return [turn(p, k) for k in range(4) for p in side]


def tier(z):
    return next(i for i, t in enumerate(TIERS) if z < t[1]-.1)


def depth(z):
    return next(r for top, r in CHANNELS if z < top-.1)


def storeys():
    """Floor levels: three tall ones beside the halls, then regular offices."""
    out = [(z, 4.55) for z in (10.2, 14.75, 19.3)]
    z = BASE
    for (_, top), n in zip(TIERS, (30, 5, 5, 4)):
        h = (top-z)/n
        out += [(z+i*h, h) for i in range(n)]
        z = top
    return out


def occupied(face, bay, floor):
    """Offices light up in short runs, the same at both levels of detail."""
    def mix(*key):
        n = 7
        for k in key:
            n = (n*131+k*2654435761+(n >> 7)) & 0xffffffff
        return (n ^ n >> 15) % 100
    return mix(face, bay//2, floor, 3) < 11 or mix(face, bay, floor, 11) < 5


def row(m, wall, z, h, starts, width, face, floor, dark, out=.05, merge=True):
    """One storey of glass. Dark panes merge in the distance, lit rooms stay put."""
    if not m.detail and merge:
        a, b = starts[0], starts[-1]+width
        wall.panel((a+b)/2, z, b-a, h, dark, out)
    for i, s in enumerate(starts):
        on = occupied(face, i, floor)
        if m.detail or on:
            tint = ROOMS[(face+i+floor) % 3] if on else dark
            wall.panel(s+width/2, z, width, h, tint, out if m.detail else out+.12)


def body(m):
    levels = sorted({10.2, *(t for _, t in TIERS), *(t for t, _ in CHANNELS)})
    base = plan(29.5, 22.2)
    m.prism(base, 0, 10.2, BROWN, cap=False)
    # Quiet lower openings on the sides without an entrance hall. An estimate.
    for i, w in enumerate(m.walls(base)):
        if w.length < 3 or i in (0, 2, 4, 18, 20, 22):
            continue
        n = max(2, round(w.length/BAY))
        if not m.detail:
            w.panel(w.length/2, 5.9, w.length-1, 2.9, PANE, .06)
            continue
        for j in range(n):
            s = (j+.5)*w.length/n
            w.panel(s, 1.1, w.length/n-.9, 3.3, PANE, .06)
            w.panel(s, 5.9, w.length/n-.9, 2.9, PANE, .06)
        w.panel(w.length/2, 4.9, w.length, .4, CAP, .08)
    for z, top in zip(levels, levels[1:]):
        m.prism(plan(TIERS[tier(z)][0], depth(z)), z, top, GRANITE,
                CAP if m.detail or any(top == t for _, t in TIERS) else False)


def offices(m):
    for f, (z, h) in enumerate(storeys()):
        k, r = tier(z), depth(z)
        d = TIERS[k][0]
        b = d*sqrt(2)-HALF
        sill, height = (1.15, 2.5) if z < BASE-1 else (1.0, 2.12)
        bays = 4-k
        for q in range(4):
            # Punched bays climb on both sides of the channel.
            for j, (s0, s1) in enumerate(((-b, -CHASE), (CHASE, b))):
                w = m.wall(turn((HALF, s0), q), turn((HALF, s1), q))
                step = w.length/bays
                row(m, w, z+sill, height, [i*step+.31 for i in range(bays)], step-.62,
                    q*3+j, f, PANE)
            # Across the cut corners the glass reads as a continuous ribbon.
            w = m.wall(turn((HALF, b), q), turn((b, HALF), q))
            n = max(3, round(w.length/BAY))
            step = (w.length-.3)/n
            row(m, w, z+sill, height, [.15+i*step+.07 for i in range(n)], step-.14,
                q*3+2, f, PANE)
            if z < BASE-1 and q in (0, 3) or z > 193:
                continue
            w = m.wall(turn((r, -CHASE), q), turn((r, CHASE), q))
            row(m, w, z+.75, h-1.35, [i*2+.1 for i in range(6)], 1.8, 12+q, f, CHANNEL, merge=False)


def ribs(m):
    """Projecting piers. Each one ends at the terrace that cuts it off."""
    for q in range(4):
        for i in range(4):
            top = TIERS[3-i][1]+.55
            s = CHASE+i*BAY+(.27 if i == 0 else 0)
            for t in (-s, s):
                x, y = turn((HALF+.13, t), q)
                w, d = (.62, .5) if q % 2 == 0 else (.5, .62)
                if m.detail:
                    m.box(x, y, 10.2, d, w, top-10.2, PIER, top=CAP, bottom=False)
                else:
                    a, b, c, e = [turn((HALF+o, t+u), q) for o, u in ((0, -.31), (.38, -.31), (.38, .31), (0, .31))]
                    for g, h in ((a, b), (b, c), (c, e)):
                        m.quad((*g, 10.2), (*h, 10.2), (*h, top), (*g, top), PIER)
        low = 10.2 if q in (1, 2) else BASE
        for (_, r), z, top in zip(CHANNELS, (low, 130.5, 170.5), (130.5, 170.5, 193.5)):
            w = m.wall(turn((r, -CHASE), q), turn((r, CHASE), q))
            # Brown stone between floors, in a cage of blue-green mullions.
            w.panel(6, z, 12, top-z, SPANDREL if m.detail else CHANNEL, .02)
            for i in range(7):
                if m.detail:
                    w.box(min(max(i*2, .1), 11.9), z, .17, .3, top-z, TEAL, .16)
                else:
                    w.panel(min(max(i*2, .1), 11.9), z, .17, top-z, TEAL, .31)
            for i in range(13) if m.detail else ():
                w.panel(.5+i*11/12, top-4.1, .2, 3.9, PALE, .33)
            w.panel(6, top-.35, 12, .4, PALE, .4)
    # Low parapets finish each terrace.
    if m.detail:
        for (d, top) in TIERS:
            b = d*sqrt(2)-HALF
            for q in range(4):
                w = m.wall(turn((HALF, b), q), turn((b, HALF), q))
                w.box(w.length/2, top, w.length, .35, .55, CAP, -.18)


def crown(m):
    """Three glass steps around the roof deck. These are meant to glow at night."""
    steps = [(20.2, 19.5, 199.1, 207.6), (18.6, 17.3, 207.6, 212.8), (16.7, 15.0, 212.8, 217.8)]
    for q in range(4):
        w = m.wall(turn((20.2, -CHASE), q), turn((20.2, CHASE), q))
        w.panel(6, 193.5, 12, 5.6, CROWN, .03)
        if m.detail:
            for i in range(7):
                w.box(min(max(i*2, .1), 11.9), 193.5, .15, .25, 5.6, PALE, .13)
    for a, d, z, top in steps:
        ring = octagon(a, d)
        m.sides(ring, z, ring, top, CROWN)
        if top < 217:
            m.cap(ring, top, ROOF)
        for w in m.walls(ring):
            n = max(3, round(w.length/2.15))
            for level in (z+.1, (z+top)/2, top-.42) if m.detail else ((z+top)/2, top-.42):
                w.panel(w.length/2, level, w.length, .4, PALE, .06)
            for i in range(n):
                if not m.detail:
                    if i % 2:
                        w.panel(i*w.length/n, z, .2, top-z, PALE, .08)
                else:
                    w.box(i*w.length/n, z, .16, .26, top-z+(.5 if i == 0 else .12), PALE, .1)
    # The top step is a screen with a service trough behind it.
    inner = octagon(16.3, 14.6)
    m.sides(inner[::-1], 212.85, inner[::-1], 217.8, TEAL)
    m.cap(octagon(16.7, 15.0), 217.8, PALE, [inner[::-1]])
    m.cap(inner, 212.9, "858a87")
    deck = octagon(11.7, 11.4)
    m.prism(deck, 212.9, 218.2, "9aa19d", ROOF)
    if m.detail:
        m.edge(deck, 218.24, .13, PALE, 4)
        m.column(0, 0, 218.2, 5.2, .06, "a8aca5", 24)
        m.column(0, 0, 218.26, 4.7, .03, "8b928e", 24)
        for x, y, w, d, h in ((-13.9, 3, 2.4, 5, 2.6), (13.9, -2, 2.2, 6, 2.2), (2, 13.6, 6, 2, 2.4)):
            m.box(x, y, 212.9, w, d, h, "7d8583", bottom=False)
    for x, y in octagon(16.7, 15.0)[::2]:
        m.box(x*.99, y*.99, 217.8, .3, .3, .7, warm("c86a56"), bottom=False)


def halls(m):
    """Stepped glass entrance halls fill the east and south street corners."""
    #        edge, tip, floor, top
    steps = [(29.7, 38.4, 5.2, 10.2), (27.4, 35.4, 10.2, 14.75), (25.1, 32.3, 14.75, 19.3),
             (22.7, 29.2, 19.3, BASE)]
    for q in (0, 3):
        def side(edge, tip):
            b = edge*sqrt(2)-tip
            back = edge*sqrt(2)-22
            return [turn(p, q) for p in ((22, -back), (tip, -b), (tip, b), (22, back))]
        base = side(29.7, 38.4)
        # Stone piers and deep doorways carry the first glass step.
        m.prism(base, 0, 5.2, BROWN, cap=False)
        for i, w in enumerate(m.walls(base)[:3]):
            if i == 1:
                w.box(w.length/2, 0, 7.6, 1.5, 9.3, GRANITE, .25, CAP)
                w.panel(w.length/2, .1, 4.3, 6.3, metal("8c7046"), 1.03)
                for t in (-1.3, 0, 1.3):
                    w.panel(w.length/2+t, .2, 1.05, 3.1, warm("9b8a66"), 1.08)
                if m.detail:
                    w.panel(w.length/2, 3.7, 3.8, 2.3, PANE, 1.08)
                    for t in (-3.1, 3.1):
                        w.box(w.length/2+t, 0, 1.3, .5, 9.7, BROWN, 1.05, CAP)
                m.light(*w.xy(w.length/2, 3), 2.5, 9, "ffc98b")
                continue
            n = 6
            for j in range(n):
                s = (j+.5)*w.length/n
                w.panel(s, .15, w.length/n-1.5, 3.9, PANE, .06)
                if m.detail:
                    w.box((j+(1 if i == 0 else 0))*w.length/n, 0, 1.35, .55, 4.5, GRANITE, .2, CAP)
                    if j % 2 == 0:
                        w.panel(s, 2.8, w.length/n-2, .9, warm("a48e68"), .1)
                        w.box((j+(1 if i == 0 else 0))*w.length/n, 2.4, .3, .3, .8, warm("dba76b"), .6)
            w.panel(w.length/2, 4.5, w.length, .75, CAP, .1)
        for k, (edge, tip, z, top) in enumerate(steps):
            ring = side(edge, tip)
            m.prism(ring, z, top, HALL, metal("70898a"))
            for i, w in enumerate(m.walls(ring)[:3]):
                for level, h in ((z+.02, .3), (top-.5, .52)):
                    if m.detail:
                        w.box(w.length/2, level, w.length+.2, .34, h, TEAL, .1)
                    else:
                        w.panel(w.length/2, level, w.length, h, TEAL, .27)
                n = 3 if i == 1 else max(2, round(w.length/3.3))
                for j in range(n+1):
                    if m.detail:
                        w.box(j*w.length/n, z, .42, .5, top-z+.25, TEAL, .12)
                    elif j % 2 == 0 or j == n:
                        w.panel(min(max(j*w.length/n, .2), w.length-.2), z, .42, top-z, TEAL, .3)
                if m.detail:
                    for level in (1.25, 2.1, 2.95):
                        w.panel(w.length/2, z+level, w.length, .09, TEAL, .05)
                    for j in range(n):
                        if (j*5+k*3+i*7+q) % 4 == 0:
                            w.panel((j+.5)*w.length/n, z+.45, w.length/n-.7, .7, warm("7f8a78"), .08)


def court(m):
    """Low structures toward the back of the site. Heights surveyed, details estimated."""
    # A walled terrace at the west corner, open to a lower roof.
    outer = [(-23.8, -18.2), (-23.8, 17.5), (-41.4, -.1), (-41.4, -.6)]
    m.prism(outer, 0, 6.2, BROWN, ROOF)
    for a, b in (((-23.8, 17.5), (-41.4, -.1)), ((-41.4, -.6), (-23.8, -18.2))):
        w = m.wall(a, b)
        w.box(w.length/2, 6.2, w.length, 3.4, 3.6, GRANITE, -1.72, CAP)
        for j in range(6):
            w.panel((j+.5)*w.length/6, .5, 2.4, 4.4, PANE, .06)
            if m.detail:
                w.panel((j+.5)*w.length/6, 6.7, 2.4, 2.1, PANE, .06)
                w.box(j*w.length/6+.5, 0, .9, .4, 9.6, GRANITE, .15, CAP)
    # A covered arcade runs back along the northeastern edge.
    w = m.wall((16.5, 25.5), (.2, 41.8))
    w.box(w.length/2, 9.1, w.length, 3.4, .85, GRANITE, -1.7, CAP)
    for j in range(7):
        for out in (-.4, -3) if m.detail else (-.4,):
            if m.detail or j % 2 == 0:
                w.box(.5+j*(w.length-1)/6, 0, .75, .7, 9.1, BROWN, out)


def build(m):
    # A thin paved apron. The public pavement and the corner artwork stay out.
    m.prism([tuple(p) for p in PLACE["lot"]["ground"]], .02, .08, pavers("b9aca1"))
    body(m)
    offices(m)
    ribs(m)
    crown(m)
    halls(m)
    court(m)
