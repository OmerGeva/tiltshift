"""Hyatt Regency Austin · 208 Barton Springs Road.

Two guest wings and a taller river slab enclose a sloping atrium roof.
Local axes point east and north. Heights are above grade beside the lobby.
"""
from math import radians
from art import (
    brick, curtain, edges, glass, metal, silvered, standing_seam, window,
)

PLACE = dict(name="Hyatt Regency Austin", at=[-97.7468236, 30.2602452], angle=0,
             group="building", view=[4, 52, 22, 17.95, 60, 222], detail=60,
             anchor=[-12, 72, 57], replace=[[0, 0, 4, 4]],
             clear=[[(38.9, 25.5), (41.8, 18), (56.6, 22.9), (54.6, 31.5)]])

CREAM = "f4ead4"
SHADE = "e1d6bf"
ROOF = "d9d7cf"
BRONZE = glass("3a2f2b")
DARK = "3c3a38"
COPING = metal("6b6258")
FRAME = metal("6a5a50")
ROOMS = [window(c) for c in ("ffd08a", "ffc071", "ffdca8")]

ROOF_Z, RIVER_Z, HEAD_Z = 45.5, 51.3, 55.2
PITCH, PANE = 2.64, 1.6          # Floor spacing and height of one glass band.
TOP_SILL = 42.8

TOWER = [(-21.83, 96.36), (-24.7, 87.5), (-24.4, 84.4), (-30.74, 82.15), (-15.42, 39.76),
         (-11.3, 41.25), (-10.6, 39.4), (-5.6, 41.2), (-4.46, 37.87), (32.4, 51.15),
         (30.7, 59), (33.6, 66.4), (34.92, 69.83)]
RIVER = [(-21.83, 96.36), (-24.7, 87.5), (-24.4, 84.4), (-18, 64.2), (-14.2, 65.1),
         (-11.7, 77.2), (30.7, 59), (33.6, 66.4), (34.92, 69.83)]
WEST_HEAD = [(-21.7, 70.9), (-11.7, 65.5), (-6.3, 76.4), (-18.76, 82)]
EAST_HEAD = [(32.4, 51.15), (41.56, 54.45), (37.51, 65.14), (33.6, 66.4), (30.7, 59)]


def parapet(m, ring, z, top, tint=CREAM, sides=None, thick=.34):
    """A rim inside the building line. Its outer face continues the wall."""
    for i, (a, b) in enumerate(edges(ring)):
        if sides is None or i in sides:
            w = m.wall(a, b)
            w.box(w.length/2, z, w.length, thick, top-z, tint, -thick/2)
            if m.detail:
                w.box(w.length/2, top, w.length+.08, thick+.1, .1, COPING, -thick/2)


def block(m, ring, top, roof=ROOF, rim=.6, sides=None, base=-4.2, tint=CREAM):
    m.prism(ring, base, top, tint, roof)
    if rim:
        parapet(m, ring, top, top+rim, tint, sides)


def guest_floors(m, w, start, end, first, last, seed):
    """Glass bands between projecting spandrels, with a few occupied rooms."""
    width, mid = end-start, (start+end)/2
    rooms = max(1, round(width/3.95))
    step = width/rooms
    for i in range(first, last+1):
        z = TOP_SILL-PITCH*i
        w.panel(mid, z, width, PANE, BRONZE, .04)
        w.box(mid, z-PITCH+PANE, width, .3, PITCH-PANE, CREAM, .15)
        for j in range(rooms):
            k = (j*37+i*53+seed*29+(j*i*11)) % 41
            if k < 6:
                part = .31 if k % 2 else .64
                w.panel(start+step*(j+part), z+.12, step*.31, PANE-.24, ROOMS[k % 3], .075)
    if m.detail:
        n = rooms*3
        low = TOP_SILL-PITCH*last
        for j in range(n+1):
            w.panel(start+.05+(width-.1)*j/n, low, .09, TOP_SILL+PANE-low, FRAME, .105)


def openings(w, z, h, count, tint, margin=.7, gap=.55, out=.05):
    step = (w.length-2*margin)/count
    for j in range(count):
        w.panel(margin+step*(j+.5), z, step-gap, h, tint(j) if callable(tint) else tint, out)


def seams(m, w, z, top, bay=4.4, floors=PITCH*2):
    """Fine panel joints in the large blank piers."""
    if not m.detail:
        return
    for i in range(1, int((top-z)/floors)+1):
        w.panel(w.length/2, z+i*floors, w.length, .055, SHADE, .025)
    n = round(w.length/bay)
    for j in range(1, n):
        w.panel(w.length*j/n, z, .055, top-z, SHADE, .03)


def tower(m):
    m.prism(TOWER, -4.2, ROOF_Z, CREAM, ROOF)
    parapet(m, TOWER, ROOF_Z, 46.7, sides=(2, 3, 4, 5, 6, 7, 8))
    m.prism(RIVER, ROOF_Z, RIVER_Z, CREAM, ROOF)
    parapet(m, RIVER, RIVER_Z, RIVER_Z+.35, sides=(0, 2, 8), thick=.3)

    # The skylit court rises from the inner corner of the two low wings.
    a, b, c, d = ((-14.2, 65.1, 49.25), (-7, 47.5, 46.9), (30.7, 59, 51.25), (-11.7, 77.2, 51.25))
    for p, q in ((a, b), (b, c)):
        m.quad((p[0], p[1], ROOF_Z), (q[0], q[1], ROOF_Z), q, p, CREAM)
    slope = standing_seam("ccd1cf")
    m.tri(a, b, d, slope)
    m.tri(b, c, d, slope)

    for ring, z in ((WEST_HEAD, ROOF_Z), (EAST_HEAD, -4.2)):
        m.prism(ring, z, HEAD_Z, CREAM, ROOF)
        parapet(m, ring, HEAD_Z, 56.2)
    m.box(-14.4, 74.2, HEAD_Z, 5, 4, .7, metal("bcbdb9"), radians(-26), bottom=False)
    m.box(36.6, 59, HEAD_Z, 3.4, 4.4, .6, metal("bcbdb9"), radians(22), bottom=False)

    w = m.wall(TOWER[3], TOWER[4])
    guest_floors(m, w, .3, w.length-4.7, 0, 12, 1)
    w.panel(13.5, 6.15, 26, 2.05, glass("596059"), .06)
    if m.detail:
        for j in range(14):
            w.panel(.55+j*26/13, 6.15, .13, 2.05, FRAME, .1)
    w = m.wall(TOWER[8], TOWER[9])
    guest_floors(m, w, .5, w.length-.05, 0, 11, 2)
    for k in (0, 2, 5):
        s = m.wall(TOWER[k], TOWER[(k+1) % len(TOWER)])
        seams(m, s, 12, 45)
    for k in (1, 2):
        s = m.wall(EAST_HEAD[k-1], EAST_HEAD[k])
        seams(m, s, 14.4, 55)
    # A narrow vertical recess divides the west wing from the river slab.
    w = m.wall(TOWER[1], TOWER[2])
    w.panel(w.length/2, 6.2, w.length-.25, 44.6, glass("30353a"), .05)

    river(m, m.wall(TOWER[-1], TOWER[0]))


def river(m, w):
    n = w.length
    guest_floors(m, w, .3, n-.3, 1, 12, 3)
    # Open balconies occupy the shadowed level above the last guest band.
    m_z = 42.62
    w.box(n/2, 41.76, n+.35, 1.05, .86, CREAM, .52)
    w.panel(n/2, m_z, n-.5, 1.85, glass("302a28"), .04)
    w.box(n/2, 44.47, n+.05, .72, .75, CREAM, .36)
    for j in range(17):
        w.box(.35+(n-.7)*j/16, m_z, .32, .66, 1.85, CREAM, .36)
    if m.detail:
        w.panel(n/2, m_z+.55, n, .07, metal("8c8177"), 1.0)
    # A sloping conservatory lights the high ballroom and lounge.
    a, b, z = n*.3, n-.35, 46.95
    e, face, brow, top = 1.05, 1.0, 48.6, 50.35
    m.quad(w.pt(a, z, e), w.pt(b, z, e), w.pt(b, brow, e), w.pt(a, brow, e), glass("4b4a45"))
    m.quad(w.pt(a, brow, e), w.pt(b, brow, e), w.pt(b, top, .02), w.pt(a, top, .02),
           silvered("8a9ea3"))
    m.quad(w.pt(a, z, 0), w.pt(b, z, 0), w.pt(b, z, e), w.pt(a, z, e), CREAM)
    for s, flip in ((a, False), (b, True)):
        p = [w.pt(s, z, 0), w.pt(s, z, e), w.pt(s, brow, e), w.pt(s, top, .02)]
        m.quad(*(p[::-1] if flip else p), CREAM)
    bays = 22
    step = (b-a)/bays
    for j in range(bays):
        if j in (2, 3, 7, 12, 13, 18):
            w.panel(a+step*(j+.5), z+.15, step*.8, 1.35, ROOMS[j % 3], e+.04)
        if m.detail:
            w.panel(a+step*j+.06, z, .12, brow-z, FRAME, e+.06)
            m.beam(w.pt(a+step*j+.06, brow, e+.03), w.pt(a+step*j+.06, top, .06), .055, FRAME, 4)


def podiums(m):
    # River restaurant and meeting rooms. Grade falls toward the lake here.
    ring = [(-21.25, 100.74), (-25.47, 87.87), (-20, 85), (30, 62), (33.67, 66.47),
            (37.97, 74.91), (26.06, 78.82), (21.61, 76.36), (-5.62, 90.42), (-11.14, 93.27),
            (-11.91, 97.68)]
    block(m, ring, 11.3, rim=.9, sides=(0, 4, 5, 6, 7, 8, 9, 10))
    for k in (0, 4, 5, 6, 9, 10):
        w = m.wall(ring[k], ring[(k+1) % len(ring)])
        w.panel(w.length/2, 5.9, w.length-.15, 1.8, BRONZE, .05)
        if w.length > 7:
            openings(w, -1.7, 3.6, max(1, round(w.length/4)), glass("4c4b47"))
    w = m.wall(ring[7], ring[8])
    n = 9
    step = w.length/n
    for j in range(n):
        tint = ROOMS[j % 3] if j in (1, 4, 5) else glass("46463f")
        w.panel(step*(j+.5), -1.6, step-.22, 7.9, glass("46463f"), .05)
        if j in (1, 4, 5):
            w.panel(step*(j+.5), .1, step*.62, 2.7, tint, .09)
        if m.detail:
            w.panel(step*(j+.5), 3, step-.2, .16, FRAME, .12)
            w.panel(step*(j+.5), -1.6, .1, 7.9, FRAME, .12)
    s, o = w.length, 2.1
    m.quad(w.pt(0, 6.5, o), w.pt(s, 6.5, o), w.pt(s, 8.4, .05), w.pt(0, 8.4, .05),
           standing_seam("55524f"))
    m.quad(w.pt(0, 6.45, 0), w.pt(s, 6.45, 0), w.pt(s, 6.45, o), w.pt(0, 6.45, o), "82786b")

    # West entrance and the lower rooms along the arrival drive.
    ring = [(-36.12, 81.47), (-29.07, 62.46), (-39.24, 58.65), (-34.71, 46.7),
            (-24.84, 49.62), (-17, 49), (-26, 75), (-24.6, 84.2), (-24.6, 85.03)]
    block(m, ring, 5.3, rim=.55, sides=(0, 1, 2, 3, 8))
    clay = brick("9b7058")
    for k, count in ((0, 5), (1, 3), (2, 3), (3, 3)):
        w = m.wall(ring[k], ring[k+1])
        w.panel(w.length/2, -.8, w.length, 4.4, clay, .04)
        openings(w, .1, 2.9, count, glass("625b50"), .55, 1.1, .09)
    w = m.wall(ring[2], ring[3])
    m.light(*w.xy(w.length/2, 2), 3.2, 7, "ffc684")

    # Glazed lobby edge, kitchens and the ballroom above the south wing.
    ring = [(-24.84, 49.62), (-11.02, 11.56), (-3.53, 7.83), (25.65, 18.65), (31.96, 20.99),
            (38.38, 26.1), (52.01, 31.27), (56.05, 32.8), (55.11, 41.81), (49.4, 58.62),
            (41.3, 55.5), (36, 58), (0, 45), (-15, 48)]
    block(m, ring, 9.7, rim=.5, sides=range(10))
    w = m.wall(ring[0], ring[1])
    lobby(m, w)
    w = m.wall(ring[2], ring[3])
    openings(w, .5, 3, 7, glass("56554f"), 1, 1.2)
    w = m.wall(ring[7], ring[8])
    openings(w, -.4, 3.5, 2, DARK, .8, .8)
    w = m.wall(ring[8], ring[9])
    openings(w, -.4, 3.5, 4, DARK, 1, 1)
    ring = [(-13.3, 34.95), (-5.25, 12.4), (29.9, 25), (29, 27.4), (36.65, 30),
            (29.6, 52.5), (-3, 41), (-9, 42), (-14.3, 37.8)]
    m.prism(ring, 9.7, 13.6, CREAM, ROOF)
    parapet(m, ring, 13.6, 14.05, sides=(0, 1, 2, 3, 4))
    m.box(25, 28.5, 13.6, 7.5, 1.6, .55, metal("a7aaa7"), radians(19.8), bottom=False)

    # Loading dock and two cooling fans next to the kitchen.
    m.prism([(31.96, 21), (34.88, 16.03), (41.4, 17.94), (38.38, 26.1)], -.4, 5.3, SHADE, ROOF)
    yard = [(38.9, 25.5), (41.8, 18), (56.6, 22.9), (54.6, 31.5)]
    m.prism(yard, -.4, 5, metal("a9aaa3"), "8d918f")
    for x, y in ((45, 23.8), (50.7, 25.8)):
        m.column(x, y, 5, 1.85, .55, metal("cbcdc9"), 14 if m.detail else 8, cap="4b5153")


def lobby(m, w):
    """Aluminium and blue glass under the broad arrival canopy."""
    n = w.length
    w.panel(n/2, .2, n-.4, 8.2, glass("4d5b61"), .05)
    w.box(n/2, 9.15, n, 1.7, .55, CREAM, .85)
    bays = 11
    step = (n-.4)/bays
    for j in range(bays):
        if j in (1, 4, 5, 8):
            w.panel(.2+step*(j+.5), .5, step*.7, 2.5, ROOMS[j % 3], .09)
        if m.detail:
            for q in (0, .5):
                w.panel(.2+step*(j+q)+.05, .2, .11, 8.2, metal("c0c8c9"), .13)
    if m.detail:
        for z in (3.25, 5.1, 6.8):
            w.panel(n/2, z, n-.4, .16, metal("c0c8c9"), .15)


def south_wing(m):
    ring = [(-28.7, 10.73), (-34.15, -5.87), (-40.66, -25.71), (-43.9, -38.6), (-53.1, -66.2),
            (-46.28, -74), (-47.01, -76.22), (-23.52, -83.94), (-21.36, -77.36), (-14.5, -79.4),
            (-14.5, -76), (5, -16), (3.35, -13.64), (-9.23, -9.51), (-3.53, 7.83),
            (-11.02, 11.56), (-12.99, 5.57)]
    block(m, ring, 9.7, rim=.45, sides=(0, 1, 2, 3, 4, 5, 6, 7, 12, 13, 16))
    raised = [(-34.7, -9), (-39.5, -23.6), (-2.6, -35.4), (2.6, -19.4)]
    m.prism(raised, 9.7, 10.7, CREAM, ROOF)
    turn = radians(-17.8)
    for x, y in ((-8.8, -18.8), (-11.9, -25), (-14.4, -36), (-18, -46), (-23, -59), (-27.5, -72)):
        z = 10.7 if y > -30 else 9.7
        m.box(x, y, z, 5.6, 3, 2.25, metal("b9bdba"), turn, bottom=False)
        if m.detail:
            for s in (-1.35, 1.35):
                m.column(x+s*.952, y-s*.306, z+2.25, .95, .16, "6f7776", 10)
    for k, count in ((0, 4), (1, 5), (2, 3), (7, 5)):
        w = m.wall(ring[k], ring[k+1])
        openings(w, .3, 3.1, count, glass("5a5b56"), 1, 1.3)
        w.panel(w.length/2, 7.6, w.length, .22, SHADE, .06)
    # Lower service rooms on the west side.
    ring = [(-47.85, -37.27), (-57.19, -65.72), (-53.6, -68.4), (-51, -66), (-42, -39.1)]
    block(m, ring, 4.4, rim=0)
    w = m.wall(ring[0], ring[1])
    openings(w, .2, 2.8, 7, glass("5a5b56"), .8, 1.2)


def garage(m):
    """Split parking decks. Lidar places the south crossover above the west ramp."""
    c, s = .9516, -.3073

    def p(u, v):
        return (-16.99+u*c-v*s, -79+u*s+v*c)

    def crest(v):
        return 26.3-1.4*(v-3.2)/81.5


    ring = [(0, 3.2), (38.7, 3.2), (38.7, 80.9), (32.2, 80.9), (32.2, 84.7), (0, 84.7)]
    for (a, b), (e, f) in edges(ring):
        A, B = p(a, b), p(e, f)
        zA, zB = crest(b), crest(f)
        m.quad((*A, -1), (*B, -1), (*B, zB), (*A, zA), CREAM)
        w = m.wall(A, B)
        if w.length < 5:
            continue
        inner = [w.xy(w.length-.25, -.25), w.xy(.25, -.25)]
        m.quad((*A, zA), (*B, zB), (*inner[0], zB), (*inner[1], zA), CREAM)
        m.quad((*inner[0], 21.5), (*inner[1], 21.5), (*inner[1], zA), (*inner[0], zB), SHADE)
        west = a == 0 and e == 0
        bays = max(1, round(w.length/9.2))
        for i in range(3 if west else 0, 7):
            z = 1.4+i*3.18
            if m.detail:
                openings(w, z, 1.35, bays, DARK, .8, .75)
            else:
                w.panel(w.length/2, z, w.length-1.8, 1.35, DARK, .05)
    # Decks meet along a low barrier. End steps close the split levels.
    for (a, b, u, v, z0, z1) in ((.1, 14.5, 19.3, 84.6, 22.3, 23.8), (19.3, 14.5, 38.6, 80.8, 25, 23.7),
                                 (.1, 3.3, 38.6, 14.5, 25.2, 25.1)):
        m.quad((*p(a, b), z0), (*p(u, b), z0), (*p(u, v), z1), (*p(a, v), z1), "b9b3a6")
    m.quad((*p(19.3, 80.8), 23.7), (*p(32.1, 80.8), 23.7), (*p(32.1, 84.6), 23.7),
           (*p(19.3, 84.6), 23.7), "b9b3a6")
    m.quad((*p(19.3, 14.5), 22.3), (*p(.1, 14.5), 22.3), (*p(.1, 14.5), 25.15),
           (*p(19.3, 14.5), 25.15), SHADE)
    w = m.wall(p(19.3, 14.5), p(19.3, 78))
    w.box(w.length/2, 22.2, w.length, .3, 3.1, "d8d2c4")
    turn = radians(-17.9)
    for u, v, wide, deep, z, top in ((2.4, 61.8, 4.6, 6, 22.5, 28.4), (3.2, 1.2, 6.5, 5, -1, 28.2),
                                     (3.3, 81.8, 6.7, 6, 22, 26.6)):
        x, y = p(u, v)
        m.box(x, y, z, wide, deep, top-z, CREAM, turn, top=ROOF, bottom=False)
    if m.detail:
        for u, side in ((3.2, 0), (15.8, 0), (22.8, 1), (35.2, 1)):
            for j in range(20):
                v = 17+j*2.75
                if v > 57 and u < 4:
                    continue
                t = (v-14.5)/69
                z = (22.3+1.5*t if not side else 25-1.35*t)+.05
                A, B = p(u-2.2, v), p(u+2.2, v)
                C, D = p(u+2.2, v+.13), p(u-2.2, v+.13)
                m.quad((*A, z), (*B, z), (*C, z), (*D, z), "e7e3d8")
    # Small service annex between the garage and garden.
    block(m, [(29.2, 7.7), (25.9, -5), (37.4, -9), (40.6, 4.03)], 5.4, rim=.35, sides=(0, 2, 3))


def build(m):
    tower(m)
    podiums(m)
    south_wing(m)
    garage(m)
