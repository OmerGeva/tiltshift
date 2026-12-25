"""Main building, Institute of Chemical Technology, Matunga.

The street front is on the negative Y side and X runs south along it.
X = 0 is the axis of the portico and of the long rear range.
"""
from math import hypot
from art import ashlar, glass, leaf, metal, pavers, warm

PLACE = dict(
    name="Institute of Chemical Technology",
    at=[72.857652, 19.0239],
    angle=-84.8,
    group="attraction",
    view=[0, 24, 4, 17.85, 57, 62],
    detail=60,
    # The street range, rear range and both long wings are one E-shaped building.
    replace=[
        [[-50.4, 8.3], [-44, 8.3], [-44, 4.3], [-37.4, 4.3], [-37.4, -2.1], [-5.2, -2.1], [-5.2, -7.1],
         [5.2, -7.1], [5.2, -2.1], [37.4, -2.1], [37.4, 4.3], [44, 4.3], [44, 8.3], [50.4, 8.3],
         [50.4, 12.1], [-50.4, 12.1]],
        [[-8.5, 12.1], [7.9, 12.1], [7.9, 65.1], [18, 65.1], [18, 60.6], [26, 60.6], [25.8, 82.9],
         [1.5, 82.9], [1.5, 81.4], [-20.4, 81.4], [-20.4, 88], [-29.3, 88], [-29.1, 61.2],
         [-20.1, 61.2], [-20.1, 64.7], [-8.5, 64.7]],
        [[36.5, 12.1], [58.35, 12.1], [57.28, 94.5], [36.5, 94.25]],
        [[-61.05, 12.1], [-40.8, 12.1], [-40, 92.2], [-60.25, 92.4]],
    ],
    lot=dict(ground=[
        [-62.6, -18], [59.8, -18], [58.7, 95.8], [35.1, 95.8], [35.1, 84.3], [8.6, 84.3], [8.6, 82.96],
        [-18.9, 82.96], [-18.9, 89.4], [-38.7, 89.4], [-38.7, 93.7], [-61.8, 93.7]]),
)

STONE = ashlar("d8c08f")      # yellowish Malad stone
SHOULDER = ashlar("cdb585")
WEATHER = ashlar("a99a7e")    # monsoon staining under the copings
COPING = "c6b793"
CHAJJA = "e6d8b4"
CREAM = "f0e5cb"
PLINTH = ashlar("a08f72")
ROOF = "aaa698"
RED = "a63a2e"
FRAME = "7f9a98"
PANE = glass("3f5358")
ROOM = warm("8f8a78")
DARK = glass("28302f")
KERB = "b5573d"

STOREY = 4.2
SILL = 1.15
HEAD = 1.85
LOW, MID, HIGH = 10.2, 14.2, 18.2


def inset(ring, d):
    """Mitred offset of a counterclockwise outline."""
    out = []
    for i, (x, y) in enumerate(ring):
        (px, py), (nx, ny) = ring[i - 1], ring[(i + 1) % len(ring)]
        a, b = hypot(x - px, y - py), hypot(nx - x, ny - y)
        ux, uy, vx, vy = (x - px) / a, (y - py) / a, (nx - x) / b, (ny - y) / b
        k = d / (1 + ux * vx + uy * vy)
        out.append((x - (uy + vy) * k, y + (ux + vx) * k))
    return out


def mass(m, ring, top, tint=STONE, z=0, parapet=.85):
    """Stone walls, an open parapet and a flat roof behind it."""
    m.prism(ring, z, top, tint, cap=False)
    inner = inset(ring, .38)
    for i in range(len(ring)):
        j = (i + 1) % len(ring)
        a, b, c, d = ring[i], ring[j], inner[j], inner[i]
        m.quad((*a, top), (*b, top), (*c, top), (*d, top), COPING)
        m.quad((*c, top - parapet), (*d, top - parapet), (*d, top), (*c, top), WEATHER)
    m.cap(inner, top - parapet, ROOF)


def bays(m, a, b, floors, seed, first=0, start=0, end=None, groups=None, shade=True):
    """Windows in threes between broad piers, each floor under a long thin canopy."""
    w = m.wall(a, b)
    end = w.length if end is None else end
    run = end - start
    n = groups or max(1, round(run / 4.9))
    step = run / n
    count = 3 if step > 3.9 else 2 if step > 2.4 else 1
    pitch = min(1.36, (step - .5) / count)
    width = pitch - .28
    for f in range(first, floors):
        z = f * STOREY + SILL
        for g in range(n):
            s = start + (g + .5) * step
            if not m.detail:
                w.panel(s, z, pitch * count - .28, HEAD, PANE, .05)
            for i in range(count):
                t = s + (i - (count - 1) / 2) * pitch
                on = (seed * 7 + f * 13 + g * 17 + i * 5 + g * i * 3) % 19 < 3
                if m.detail:
                    w.panel(t, z - .06, width + .14, HEAD + .12, FRAME, .035)
                    w.panel(t, z, width, HEAD, ROOM if on else PANE, .06)
                    w.panel(t, z + HEAD * .7, width, .07, FRAME, .085)
                    w.panel(t, z, .06, HEAD * .7, FRAME, .085)
                elif on:
                    w.panel(t, z, width, HEAD, ROOM, .1)
            if m.detail:
                w.box(s, z - .2, pitch * count + .1, .3, .13, CHAJJA, .1)
        if shade:
            c, l, r, top = (start + end) / 2, start + .08, end - .08, z + HEAD + .34
            if m.detail:
                w.box(c, top - .14, run - .16, .95, .14, CHAJJA, .44)
            else:
                m.quad(w.pt(l, top - .14, .915), w.pt(r, top - .14, .915), w.pt(r, top, .915),
                       w.pt(l, top, .915), CHAJJA)
                m.quad(w.pt(l, top, .915), w.pt(r, top, .915), w.pt(r, top), w.pt(l, top), CHAJJA)


def stain(m, a, b, top, h=.75):
    if m.detail:
        w = m.wall(a, b)
        w.panel(w.length / 2, top - h, w.length - .04, h, WEATHER, .025)


def front_range(m):
    # Two-storey wings either side, following the mapped steps at the south
    # end. The north side is mirrored beyond x = -16.7, where the outline stops.
    north = [(-50.3, 8.3), (-44, 8.3), (-44, 4.3), (-37.35, 4.3), (-37.35, -1.2), (-11.4, -1.2),
             (-11.4, 12.1), (-50.3, 12.1)]
    south = [(11.4, -1.2), (37.35, -1.2), (37.35, 4.3), (44, 4.3), (44, 8.3), (50.3, 8.3),
             (50.3, 12.1), (11.4, 12.1)]
    mass(m, north, LOW)
    mass(m, south, LOW)
    for i in range(4):
        bays(m, north[i], north[i + 1], 2, 1 + i, groups=1)
    bays(m, north[4], north[5], 2, 17)
    bays(m, north[6], north[7], 2, 3, start=3, end=28.6)
    bays(m, south[0], south[1], 2, 4)
    bays(m, south[1], south[2], 2, 5, groups=1)
    bays(m, south[2], south[3], 2, 6, groups=1)
    bays(m, south[3], south[4], 2, 7, groups=1)
    bays(m, south[4], south[5], 2, 8, groups=1)
    bays(m, south[6], south[7], 2, 9, start=14.6, end=36)
    for a, b in ((north[0], north[1]), (north[2], north[3]), (north[4], north[5]), (south[0], south[1]), (south[2], south[3]), (south[4], south[5])):
        stain(m, a, b, LOW)

    # The centre climbs in steps: three storeys, then twin four-storey shoulders.
    for k in (-1, 1):
        def ring(x0, x1, y0):
            l, r = sorted((k * x0, k * x1))
            return [(l, y0), (r, y0), (r, 12.1), (l, 12.1)]
        step, tower = ring(6.8, 11.4, -1.5), ring(2.9, 6.8, -1.95)
        mass(m, step, MID)
        mass(m, tower, HIGH, SHOULDER)
        bays(m, step[0], step[1], 3, 10 + k, groups=1)
        bays(m, step[2], step[3], 3, 13 + k, first=2, groups=1)
        stain(m, step[0], step[1], MID)
        outer = (step[1], step[2]) if k > 0 else (step[3], step[0])
        bays(m, *outer, 3, 16 + k, first=2, groups=2)
        bays(m, tower[0], tower[1], 4, 20 + k, start=.55, end=3.35, groups=1)
        bays(m, tower[2], tower[3], 4, 23 + k, first=2, groups=1)
        stain(m, tower[0], tower[1], HIGH, 1.05)
        flank = (tower[1], tower[2]) if k > 0 else (tower[3], tower[0])
        bays(m, *flank, 4, 26 + k, first=3, groups=2)
        inner = (tower[3], tower[0]) if k > 0 else (tower[1], tower[2])
        m.wall(*inner).panel(7, 12.3, 13.6, HIGH - 12.5, CREAM, .03)

    # Lower roof in the open slot between the shoulders, behind the portico.
    m.prism([(-2.9, -1.5), (2.9, -1.5), (2.9, 12.1), (-2.9, 12.1)], 0, 12, STONE, cap=ROOF)


def portico(m):
    y0, y1 = -7, -1.6
    m.box(0, (y0 + y1) / 2 - .15, 0, 10.7, y1 - y0 + 1, .3, PLINTH)
    if m.detail:
        for i in (1, 2):
            m.box(0, y0 - .65 - i * .35, 0, 10.7, .36, .3 - i * .1, PLINTH)
    top = 9.55
    for x in (-4.45, -1.6, 1.6, 4.45):
        m.box(x, y0 + .6, .3, 1.1, 1.1, top - .3, CREAM, top=False)
    for x in (-4.45, 4.45):
        m.box(x, -2.45, .3, 1.1, 1.7, top - .3, CREAM, top=False)
    m.box(0, (y0 + y1) / 2, top, 10, y1 - y0, 2.75, CREAM)
    m.box(0, (y0 + y1) / 2 - .05, top + 2.75, 10.4, y1 - y0 + .4, .3, COPING)
    m.box(0, y0 - .04, top + .72, 8.6, .1, 1.25, "e2d4b3")     # blank name panel

    # Red inner wall with a dark central opening rising through both floors.
    back = m.wall((-3.9, -2.1), (3.9, -2.1))
    m.box(0, -1.6, 0, 7.8, 1, top, RED, top=False, bottom=False)
    s = back.length / 2
    back.panel(s, .3, 2.5, 3.1, DARK, .06)
    back.panel(s, 4.3, 2.5, 4.1, PANE, .06)
    back.panel(s, 4.3, .9, 1.7, ROOM, .1)
    if m.detail:
        for t in (-1.35, 1.35):
            back.box(s + t, .3, .18, .22, 8.2, CREAM, .1)
        back.box(s, 3.55, 2.9, .3, .6, CREAM, .1)
        for z in (5.4, 6.5, 7.6):
            back.panel(s, z, 2.5, .08, FRAME, .13)
        for t in (-2.7, 2.7):
            for z in (1.2, 3.6, 6):
                back.panel(s + t, z, 1.5, 1.9, "8d2f26", .05)
    m.light(0, -4.4, 4.8, 6.5, "ffcf8c")
    m.light(0, -8.5, .4, 5, "ffcf8c")
    m.beam((0, -4.2, top + 3.05), (0, -4.2, 16.1), .07, metal("d6d6cf"), 5)


def rear_ranges(m):
    ring = [(-8.5, 12.1), (7.9, 12.1), (7.9, 65.1), (18, 65.1), (18, 60.6), (26, 60.6), (25.8, 82.9),
            (1.5, 82.9), (1.5, 81.4), (-20.4, 81.4), (-20.4, 88), (-29.3, 88), (-29.1, 61.2),
            (-20.1, 61.2), (-20.1, 64.7), (-8.5, 64.7)]
    mass(m, ring, 9.7)
    for i, (a, b) in enumerate(zip(ring, ring[1:] + ring[:1])):
        if i and hypot(b[0] - a[0], b[1] - a[1]) > 5:
            bays(m, a, b, 2, 31 + i, start=1 if i in (1, 15) else 0)
    for k, wing in enumerate(([(36.5, 12.1), (58.35, 12.1), (57.28, 94.5), (36.5, 94.25)],
                              [(-61.05, 12.1), (-40.8, 12.1), (-40, 92.2), (-60.25, 92.4)])):
        mass(m, wing, 9.7)
        for i in range(4):
            a, b = wing[i], wing[(i + 1) % 4]
            if i:
                bays(m, a, b, 2, 51 + 5 * k + i)
        # The street end shows only outside the front range.
        bays(m, wing[0], wing[1], 2, 50 + 5 * k, start=0 if k else 14, end=10.5 if k else 21.6)
    # Plain roof services. Their positions are estimates.
    m.box(-.3, 22, 8.85, 4.2, 5.2, 2.6, STONE, top=ROOF, bottom=False)
    for y in (69.5, 73.5):
        m.column(-4, y, 8.85, 1.25, 1.9, "4b5152", 12 if m.detail else 8)
    m.box(19.5, 72, 8.85, 3.6, 4.6, 2.3, STONE, top=ROOF, bottom=False)
    if m.detail:
        for x, y in ((3.6, 34), (3.6, 37), (-4.8, 46), (3.6, 52), (10.5, 76), (-24.5, 75), (41, 30), (41, 58), (52, 84),
                     (-45, 40), (-56, 66), (-56, 69)):
            m.box(x, y, 8.85, 1.6, 1.1, 1, metal("b8bcb8"))


def forecourt(m):
    paving = pavers("b9ab95")
    m.box(0, -10.4, 0, 66, 4, .05, paving, bottom=False)
    for x0, x1 in ((-33, -6.4), (6.4, 33)):
        x, w = (x0 + x1) / 2, x1 - x0
        m.box(x, -3.9, 0, w, 2.3, .14, KERB, top=leaf("5b7a45"), bottom=False)
        m.box(x, -14.6, 0, w, 2.7, .14, KERB, top=leaf("648350"), bottom=False)
        if m.detail:
            n = round(w / 2.6)
            for i in range(n):
                t = x0 + (i + .5) * w / n
                m.dome(t, -3.9, .14, .8, 1 + .35 * (i % 3), leaf(("4f7340", "6b8a4a", "5d7d3d")[i % 3]), 7, 3)
                m.dome(t, -14.6, .14, .7, .8 + .3 * (i % 2), leaf(("6b8a4a", "507241")[i % 2]), 7, 3)
    for x, y, h in ((-12.4, -14.6, 13), (-8.2, -14.4, 12), (9.2, -14.6, 13.4), (15.6, -14.5, 12.4),
                    (22.4, -14.6, 13.6), (29.8, -14.5, 12.2),
                    (-19.4, -14.6, 13.3), (-28.6, -14.5, 12.7)):
        m.tree(x, y, .1, h, "royal palm")


def build(m):
    front_range(m)
    portico(m)
    rear_ranges(m)
    forecourt(m)
