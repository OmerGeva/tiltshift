"""The Greenhouse Apartments, 150 Huntington Avenue.

Two matching concrete slabs with chamfered bays stand either side of a low
glass lobby. +X runs northeast along Huntington Avenue, +Y faces the avenue.
Outline from Boston's survey; roof levels and the low glass from USGS lidar.
"""
from math import hypot
from art import clear_glass, glass, metal, pavers, warm, water, window

PLACE = dict(name="The Greenhouse Apartments", at=[-71.08213752, 42.34466088], angle=47.992,
             group="building", view=[0, 0, 15, 17.6, 56, 341], detail=52,
             replace=[[(-70.6, -13.6), (70.8, -13.6), (70.8, 13.6), (-70.6, 13.6)]],
             clear=[[(-70.6, -13.4), (70.8, -13.4), (70.8, 13.4), (-70.6, 13.4)],
                    [(-8, -15.6), (8, -15.6), (8, 14.4), (-8, 14.4)],
                    [(-11.6, 14.4), (4, 14.4), (4, 23), (-11.6, 23)]])

STONE = "cbb9a5"
BAND = "dccbb8"
CAP = "e0d2c0"
SHADE = "ab9986"
PANE = glass("3d4b58")
FRAME = metal("6b6660")
GLAZE = glass("5f8785")
RIB = "cfd6d2"
ROOM = [window("e9c48f"), warm("ffd9a0"), window("d9b98e")]
PALE, DARK = "c9c7c1", "5d6268"
EQUIP = "a3a7a7"

ROOF, PARAPET = 32.9, 33.7
FIRST, STOREY, FLOORS = 4.3, 2.6, 11

# One quarter of a tower, from the middle of its long side to its end notch.
QUARTER = [(5.9, 8.9), (7.2, 10.2), (7.2, 12.2), (8.2, 13.1), (12.1, 13.1), (13.0, 12.1),
           (13.0, 11.1), (15.0, 11.1), (15.0, 12.1), (16.1, 13.1), (19.9, 13.1), (20.9, 12.1),
           (20.9, 10.2), (22.2, 8.9), (28.9, 8.9), (30.1, 7.9), (30.1, 6.1), (31.7, 6.1),
           (32.8, 5.1), (32.8, 1.3), (31.7, 0.0)]


def tower_ring(cx):
    q = QUARTER[::-1]                                   # end notch back to the long side
    ring = q + [(-x, y) for x, y in QUARTER]
    ring += [(-x, -y) for x, y in q[1:]] + [(x, -y) for x, y in QUARTER[:-1]]
    return [(cx+x, y) for x, y in ring]


def inset(ring, d):
    """Mitred offset toward the inside of a counterclockwise ring."""
    out = []
    n = len(ring)
    for i, (x, y) in enumerate(ring):
        (a, b), (c, e) = ring[i-1], ring[(i+1) % n]
        u, v = (x-a, y-b), (c-x, e-y)
        lu, lv = hypot(*u), hypot(*v)
        p, q = (-u[1]/lu, u[0]/lu), (-v[1]/lv, v[0]/lv)
        k = d/(1+p[0]*q[0]+p[1]*q[1])
        out.append((x+(p[0]+q[0])*k, y+(p[1]+q[1])*k))
    return out


def tray(m, ring, z, top, wall, roof, rim=.3, base=None):
    """Walls, a parapet with a real thickness, and the sunken roof."""
    inner = inset(ring, rim)
    m.sides(ring, z if base is None else base, ring, top, wall)
    m.cap(ring, top, CAP, [inner[::-1]])
    m.sides(inner[::-1], z, inner[::-1], top, SHADE)
    m.cap(inner, z, roof)


def rect(a, b, c, d):
    return [(a, c), (b, c), (b, d), (a, d)]


def occupied(*key):
    n = 2166136261
    for k in key:
        n = ((n ^ (k+97))*16777619) & 0xffffffff
    n ^= n >> 15
    n = (n*2246822519) & 0xffffffff
    n ^= n >> 13
    return n


def panes(m, w, s, width, z, h, count, key, share=17):
    w.panel(s, z, width, h, PANE, .05)
    for i in range(count):
        n = occupied(*key, i)
        if n % 100 < share:
            step = width/count
            w.panel(s-width/2+(i+.5)*step, z+.1, step*.8, h-.2, ROOM[n//100 % 3], .09)
    if m.detail:
        for i in range(1, count):
            w.panel(s-width/2+width*i/count, z, .09, h, FRAME, .12)


def tower(m, cx, t, roof):
    ring = tower_ring(cx)
    tray(m, ring, ROOF, PARAPET, STONE, roof, base=-1.8)
    for j, w in enumerate(m.walls(ring)):
        mx, my = (w.a[0]+w.b[0])/2-cx, (w.a[1]+w.b[1])/2
        long_side = w.length > 11
        shoulder = 6 < w.length < 7
        bay = 3.7 < w.length < 4
        if bay:
            # One window column near the re-entrant side, then a blank pier.
            if abs(my) > 10:
                toward = -1 if abs(mx) < 14 else 1      # recess side of each pair
                right = 1 if my < 0 else -1             # wall direction in local x
                side = toward*right*(1 if mx > 0 else -1)
            else:
                side = (1 if my < 0 else -1)*(1 if mx > 0 else -1)
            s = w.length/2+side*.92
        for f in range(FLOORS):
            z = FIRST+f*STOREY
            if long_side or shoulder:
                width = w.length-(.5 if long_side else 1.3)
                panes(m, w, w.length/2, width, z+.82, 1.56, 6 if long_side else 3, (t, j, f))
                if m.detail:
                    w.box(w.length/2, z+.66, width+.2, .22, .14, BAND, .08)
            elif bay:
                panes(m, w, s, 1.42, z+.62, 1.74, 1, (t, j, f))
                if m.detail:
                    w.panel(s, z+.2, 1.42, .34, SHADE, .05)
                    w.panel(s, z+1.05, 1.42, .08, FRAME, .12)
        # Street floor: dark shopfronts between plain piers.
        if long_side or shoulder:
            w.panel(w.length/2, .35, w.length-1, 3.2, PANE, .05)
            if m.detail:
                for k in range(1, 6 if long_side else 3):
                    w.panel(w.length*k/(6 if long_side else 3), .35, .1, 3.2, FRAME, .11)
        elif bay and my > 10:
            w.panel(w.length/2, .4, 2.5, 2.8, PANE, .05)
        if m.detail and w.length > 1.2:
            w.panel(w.length/2, FIRST-.42, w.length, .34, BAND, .045)
    # Roof exhausts and the drains at each end.
    for sx in (-1, 1):
        for x, y in ((29, 3.1), (24.2, -.8), (23.2, .7), (22.8, 5.7), (26.4, -5.2), (18.2, 9.5)):
            m.column(cx+sx*x, y, ROOF, .42, .75, RIB, 8 if m.detail else 4, .3)


def northeast_roof(m):
    # Long plant room, open cooling well and the taller stair and lift block.
    m.prism(rect(26.9, 43.4, -3.95, 4.2), ROOF, 37.05, STONE, cap=PALE)
    tray(m, rect(43.4, 54.2, -4.25, 4.1), 34.9, 36.95, STONE, "7d8081", .32, base=ROOF)
    tray(m, rect(20.55, 26.9, -3.95, 4.4), 40.45, 41.7, STONE, PALE, .3, base=ROOF)
    m.box(48.5, 0, 34.9, 5.3, 4.65, 2.55, EQUIP, bottom=False)
    for x in (47.25, 49.75):
        m.column(x, 0, 37.45, .98, .15, "45494b", 14 if m.detail else 8)
    # Smaller units along the St. Botolph side.
    for x, y, w, d, h in ((23.2, -6.1, 5.2, 2.2, 2.6), (51.5, -6.4, 5.4, 2.4, 2.4),
                          (36.2, -5.2, 9.5, 1.3, 1.5)):
        m.box(x, y, ROOF, w, d, h, EQUIP, bottom=False)
    m.box(32.6, 3, 37.05, 1.5, 1.2, 1.6, EQUIP, bottom=False)
    m.box(37.1, 3, 37.05, 1.7, 1.2, 1.7, EQUIP, bottom=False)
    if m.detail:
        # Roof walkway pads and a rib of ducts, thin and flush with the membrane.
        for x, y, w, d in ((59.4, 0, .9, 13), (61.6, 5.8, 5, .8), (17.2, -1.5, .9, 9), (14, 1.2, 6, .8)):
            m.box(x, y, ROOF, w, d, .06, "d3bd71", bottom=False)
        for x in (49.7, 51.5, 53.3):
            m.column(x, -6.4, 35.3, .55, .12, "4c5052", 10)
        m.box(35, -3, 37.05, 15, .5, .35, EQUIP, bottom=False)


def southwest_roof(m):
    # Pool terrace behind a parapet, with the stair block at its inner end.
    deck = rect(-55.6, -28.1, -5.65, 6.55)
    inner = inset(deck, .3)
    pool = rect(-49.6, -38.4, -1.6, 4.2)
    m.sides(deck, ROOF, deck, 37, STONE)
    m.cap(deck, 37, CAP, [inner[::-1]])
    m.sides(inner[::-1], 36.1, inner[::-1], 37, SHADE)
    m.cap(inner, 36.1, pavers("c9bba6"), [pool[::-1]])
    m.sides(pool[::-1], 35.85, pool[::-1], 36.1, "e6ebe8")
    m.cap(pool, 35.86, water("6fc4dc"))
    m.prism(rect(-28.1, -25.8, -5.65, 5.9), ROOF, 38.7, STONE, cap=DARK)
    m.prism(rect(-25.8, -19.6, -4, 4), ROOF, 41.75, STONE, cap=DARK)
    m.prism(rect(-25.8, -19.6, 4, 5.9), ROOF, 38.7, STONE, cap=DARK)
    if m.detail:
        m.edge(pool, 36.12, .1, "eef0ea", 4)
        for i in range(9):                              # sun loungers
            m.box(-54.1, -3.8+i*1.05, 36.1, 1.8, .55, .32, "f0ece2", bottom=False)
        for i in range(7):
            m.box(-36.6+i*1.1, 5.4, 36.1, .55, 1.6, .32, "f0ece2", bottom=False)
        m.box(-32, -4.7, 36.1, 5.6, 1, .7, "76906d", bottom=False)
        m.box(-19.55, -1, ROOF, .1, 1, 2.1, "5b5147")


def greenhouse(m):
    # The low lobby fills the gap; a glazed gable rises over its middle.
    m.prism(rect(-6.9, 7, -15.4, -7.2), -1.8, 4.05, STONE, cap="d9d9d2")
    m.prism(rect(-6.9, 7, 8.3, 14.1), -1, 4.3, GLAZE, cap=glass("86a9a4"))
    a, b, s, n, ridge = -4.55, 4.75, -7.2, 8.3, .3
    low, high = 4.9, 11.85
    m.quad((a, s, 4.05), (b, s, 4.05), (b, s, low), (a, s, low), GLAZE)
    m.quad((b, n, 4.3), (a, n, 4.3), (a, n, low), (b, n, low), GLAZE)
    m.quad((a, s, low), (b, s, low), (b, ridge, high), (a, ridge, high), GLAZE)
    m.quad((b, n, low), (a, n, low), (a, ridge, high), (b, ridge, high), GLAZE)
    for x, turn in ((a, False), (b, True)):
        # Closed ends keep the glass solid in the notches beside each tower.
        p = [(x, s, 4), (x, n, 4), (x, n, low), (x, ridge, high), (x, s, low)]
        for i in range(1, 4):
            m.tri(*((p[0], p[i], p[i+1]) if turn else (p[0], p[i+1], p[i])), GLAZE)
    count = 8 if m.detail else 4
    for i in range(count+1):
        x = a+(b-a)*i/count
        for y in (s, n):
            m.beam((x, y, low+.04), (x, ridge, high+.04), .07, RIB, 4 if m.detail else 3)
    m.beam((a, ridge, high+.05), (b, ridge, high+.05), .12, RIB, 4)
    if m.detail:
        for k in range(1, 5):
            for y in (s, n):
                f = k/5
                q = (y+(ridge-y)*f, low+(high-low)*f+.04)
                m.beam((a, *q), (b, *q), .05, RIB, 4)
        for i in range(12):                             # slatted garden pergola
            m.box(-6.3+i*1.15, -11.6, 4.1, .16, 7, .16, "eeeae0")
    # Avenue front, with warm rooms behind only a few of the panes.
    w = m.wall((7, 14.1), (-6.9, 14.1))
    for i in range(9):
        s0 = w.length*(i+.5)/9
        if i in (2, 4, 5):
            w.panel(s0, .3, 1.15, 2.6, warm("ffd39a"), .06)
        if m.detail:
            w.box(w.length*i/9, 0, .12, .16, 4.3, RIB, .06)
    w.box(w.length/2, 4.05, w.length+.3, .4, .32, RIB, .1)
    # Glazed canopy over the drop-off lane. Posts stay clear of the lane.
    m.box(-3.8, 19.1, 2.98, 15, 7.4, .12, clear_glass("a9cbc6"))
    for y in (15.6, 22.6):
        m.box(-3.8, y, 2.78, 15.2, .2, .32, RIB)
        for x in (-10.9, -3.8, 3.3):
            m.box(x, y, -.2, .2, .2, 2.98, RIB, bottom=False)
    for x in (-8.8, 1.2):
        m.box(x, 19.1, 3.1, .3, 7.6, .26, RIB)
    if m.detail:
        for i in range(11):
            m.box(-11.2+i*1.48, 19.1, 3.1, .1, 7.2, .1, RIB)
    m.light(-1.2, 15.2, 2.6, 6, "ffcf95")
    m.light(-4, 19.1, 2.7, 7, "ffcf95")


def shopfronts(m):
    # Lean-to conservatories fill the recess in the avenue front of each tower.
    for t, cx in enumerate((-37.3, 37.4)):
        a, b = cx-6.6, cx+6.6
        back, front, hi, lo = 8.95, 13.4, 3.5, 2.95
        m.quad((b, front, -1), (a, front, -1), (a, front, lo), (b, front, lo), GLAZE)
        m.quad((b, front, lo), (a, front, lo), (a, back, hi), (b, back, hi), glass("7fa39f"))
        for x, flip in ((a, 0), (b, 1)):
            q = [(x, front, -1), (x, back, -1), (x, back, hi), (x, front, lo)]
            m.quad(*(q[::-1] if flip else q), GLAZE)
        w = m.wall((b, front), (a, front))
        n = 8
        for i in range(n):
            if (i+3*t) % 8 in (1, 2, 6):
                w.panel(w.length*(i+.5)/n, .35, 1.25, 2.1, warm("ffcf92"), .05)
        w.box(w.length/2, lo-.2, w.length+.1, .22, .22, RIB, .06)
        if m.detail:
            for i in range(n+1):
                x = a+(b-a)*i/n
                m.beam((x, front, lo+.04), (x, back, hi+.04), .055, RIB, 4)
                m.box(x, front+.06, 0, .1, .14, lo, RIB, bottom=False)
        m.light(cx, front+1.2, 2.2, 6, "ffc98d")


def build(m):
    tower(m, -37.3, 0, DARK)
    tower(m, 37.4, 1, PALE)
    southwest_roof(m)
    northeast_roof(m)
    greenhouse(m)
    shopfronts(m)
