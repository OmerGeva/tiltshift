"""The Signal Building, 154 West Second Street.

A brick works on B Street, converted in 2010 with a dark metal storey, a
set-back top floor and a raised garden court. +X runs down West Second
towards the southeast, +Y runs up B Street to West First.
"""
from art import brick, metal, glass, warm, pavers, lit
from lofts import segment

PLACE = dict(name="The Signal Building", group="building", order=90,
             at=[-71.05171741, 42.34221419], angle=-41.34,
             view=[-7, -2, 7, 18.55, 57, 82],
             replace=[[(-25.3, -34), (21.6, -34), (25.6, -8), (25.6, 34), (-25.3, 34)]],
             detail=150)

# Survey elevations in metres, less the ground under the court.
GROUND = 4.95
BASE = -2.3
COURT = 6.2-GROUND
BELT = 13-GROUND
RIM = 16.35-GROUND
LIP = 16.72-GROUND
ROOF = 19.72-GROUND
DECK = 20.07-GROUND
HEAD = 22.72-GROUND

BRICK = brick("ae6450")
ARCH = "8f4636"
STONE = "cdb9a0"
SKIN = metal("574540")
TRIM = metal("3f3431")
FRAME = "a5988a"
MEMBRANE = "4d5259"
COPPER = metal("7a5442")
PANE = glass("4d5e6b")
ROOM = warm("5a6670")
UNIT = "c3c6c3"

SHELL = [(-25, -33.7), (21.1, -33.7), (20.6, -24.1), (20.6, -8.7), (-2.6, -8.7),
         (-2.6, 9), (25.4, 9), (25.2, 33.8), (-25, 33.6)]
UPPER = [(-18.2, -24.2), (20.6, -24.1), (20.6, -8.7), (-2.6, -8.7), (-2.6, 9),
         (25.4, 9), (25.2, 30.5), (-18.5, 30.4)]

# Condensers and vents above the roof. Center, size and height from lidar.
UNITS = [
    (-23.2, 3.6, 1, 1.8, .9), (-23.1, 1.8, .8, 1, .9), (-22.5, -7, 1, 2, .9),
    (-20.4, -8.5, 2.2, 4, 1.1), (-20.1, -22.4, 2.2, 2.2, .9), (-20.5, 22.4, 1.5, 2.2, .7),
    (-20, 4.4, 1.5, 1.2, 1), (-20, 18.2, 1.5, 1.5, 1), (-19.9, -11.6, 1.2, 1.2, 1.1),
    (-15.4, 32.1, .8, 1.2, .8), (-12.2, -28.7, 1, 1, .9), (-12.1, -27.4, 1.2, 1.2, .8),
    (-10.6, -30, 2.2, 1.5, 1), (-9.9, -31.6, 2.2, 1.2, 1), (-8, -31.2, 1, 1, .9),
    (-8.1, -30, .8, 1, .9), (-6.4, -26.6, 1.2, 1.8, 1), (-5.1, -26.7, 1.2, 1.5, 1),
    (1, -27.1, 1, .8, .9), (1.1, -26, .8, 1, .9), (2.8, -25.9, 1, .8, .7),
    (2.9, -27, .8, 1, .7), (3.6, -25.5, .8, 1, .9), (8.7, -25.6, 1.5, 1.2, 1.1),
    (10.6, -26, 1.8, 2, .8), (12.6, -25.9, .8, 1.8, .6), (16.2, 31.7, 1.5, 1, .6),
    (21.4, 32.2, .8, 1, .9),
    (-12.4, -17, .8, 1, .9), (-8.9, 21.9, .8, .8, .9), (-4.7, -15.9, 1, 1.8, 1.4),
    (-4.6, 20.1, 1.2, .8, .7), (-4.2, -18.5, .5, 1, .8), (-3.2, 22.6, 1, .8, .9),
    (-3, 20.1, 1, .8, 1.1), (-3.1, 21.6, .8, 1.2, .9), (-1.6, -15.4, .8, .8, .8),
    (-.9, 25.1, .8, .8, .8), (-.4, 20.2, .8, 1, 1.2), (.1, 21.9, .8, .8, .7),
    (1.2, 19.5, 1, 1.5, 1.4), (2.1, -15, .8, 1, .7), (3, -17.5, .5, 1, .7),
    (3.6, 18.2, .8, 1, .7), (3.9, -15, .8, 1, .7), (5.5, 18.1, 1, .8, .9),
    (5.8, 20.4, 1, .8, .8), (8.4, -16.9, .8, 1.2, .7), (10.4, -15.5, .8, 1, .9),
    (11, -19.2, 1, 2, .7), (11.1, -17, .8, 1, .7), (12.6, -19.1, 1.2, 2.2, .9),
    (12.6, -16.9, .8, .8, .8), (14.6, 22.7, .8, 1, .7), (14.6, 24.5, .8, 1, .7),
    (15.6, 24.5, .8, 1, .7), (16.6, 16.9, .8, .8, .7), (18.6, 16.9, .8, .8, .7),
    (18.6, 20.9, .8, .8, .7), (22.2, 27.1, 1, .8, .9)]


def level(z):
    return z-GROUND


def occupied(face, floor, bay):
    return (bay*bay*5+bay*7+floor*11+face*17+bay*floor*3) % 13 in (0, 4, 9)


def opening(w, s, z, width, h, on, cols=3, arch=False, sill=False):
    """One window. The same rooms are lit in both levels of detail."""
    m = w.model
    if not m.detail:
        w.panel(s, z, width, h, ROOM if on else PANE, .09)
        return
    w.panel(s, z, width, h, FRAME, .05)
    pane = (width-.1*(cols+1))/cols
    for i in range(cols):
        x = s+(i-(cols-1)/2)*(pane+.1)
        w.panel(x, z+.1, pane, h-.2, ROOM if on else PANE, .085)
    w.panel(s, z+h*(.66 if arch else .5), width, .075, FRAME, .115)
    if arch:
        segment(w, s, z+h-.02, width, .3, .02, FRAME, .06, 4)
        segment(w, s, z+h+.02, width+.4, .3, .3, ARCH, .1, 4)
    if sill:
        w.box(s, z-.17, width+.24, .24, .17, STONE, .06)


def band(w, z, h, paint):
    w.panel(w.length/2, z, w.length, h, paint, 0)


def cornice(w, z, depth, h, paint, out=.12):
    w.box(w.length/2, z, w.length+depth*.8, depth, h, paint, out)


def rail(m, path, z):
    """Iron terrace guard. The upper line remains in the overview."""
    m.rail([(x, y, z+1.05) for x, y in path], .035 if m.detail else .05, TRIM, 3)
    if not m.detail:
        return
    for (x, y), (u, v) in zip(path, path[1:]):
        m.wire((x, y, z+.14), (u, v, z+.14), .02, "403a39")
        length = ((u-x)**2+(v-y)**2)**.5
        n = max(1, round(length/.42))
        for i in range(n+1):
            t = i/n
            a, b = x+(u-x)*t, y+(v-y)*t
            m.wire((a, b, z), (a, b, z+1.05), .035 if i % 5 == 0 else .014, "403a39")


def street(w, face, bays, pitch, narrow=0, skip=()):
    """Two brick storeys with arched lights, then the metal storey."""
    band(w, BASE, BELT-BASE, BRICK)
    band(w, BELT, RIM-BELT, SKIN)
    cornice(w, BELT-.14, .36, .28, TRIM)
    cornice(w, RIM-.13, .75, LIP-RIM+.13, TRIM)
    start = narrow
    if narrow:
        for f, (z, h) in enumerate(((level(4.75), 2.35), (level(8.5), 3.05), (level(13.75), 1.95))):
            opening(w, narrow*.56, z, 1.35, h, occupied(face, f, 40), 2, f < 2, f < 2)
    for i in range(bays):
        s = start+(i+.5)*pitch
        for f, (z, h) in enumerate(((level(4.75), 2.35), (level(8.5), 3.05))):
            if f or i not in skip:
                opening(w, s, z, 2.15, h, occupied(face, f, i), 2, True, True)
        opening(w, s, level(13.75), 2.5, 1.95, occupied(face, 2, i), 3)
    for i in range(bays+1):
        w.box(start+i*pitch if i < bays else w.length-.35, BASE, .7, .24, BELT-BASE-.14, BRICK, .1, top=False)


def second(m, w):
    """The restored works front. Distances run from the B Street corner."""
    L = w.length
    band(w, BASE, BELT-BASE, BRICK)
    w.panel(2.1, BELT, 4.2, RIM-BELT, SKIN, 0)
    w.panel((L+4.2)/2, BELT, L-4.2, RIM-BELT, BRICK, 0)
    # Raised brick bay near the corner, capped in stone.
    w.box(7.2, level(15.9), 5.6, .75, 18.4-15.9, BRICK, -.3)
    for s in (4.65, 9.75):
        w.box(s, RIM, .7, 3.6, 18.1-16.35, BRICK, -2.35)
    w.box(7.2, level(18.4), 5.85, .95, .16, STONE, -.3)
    w.box(2.1, RIM-.13, 4.2, .75, LIP-RIM+.13, TRIM, .12)
    w.box((L+10)/2, RIM-.13, L-10, .7, LIP-RIM+.13, COPPER, .12)
    # Blank painted fascia, with no lettering.
    w.box(8.8, level(12.72), 12.6, .14, .82, "2d2e2e", .13)

    opening(w, 2.3, level(13.75), 2.5, 1.95, occupied(4, 2, 0), 3)
    old = [(8.2, 2.1), (14.3, 2.1), (17.9, 2.2), (21.5, 2.2)]
    for i, (s, width) in enumerate(old):
        opening(w, s, level(6.3), width, 1.25, occupied(4, 0, i), 2, True, True)
        opening(w, s, level(9.4), width, 2.6 if i else 1.7, occupied(4, 1, i), 2, True, True)
        opening(w, s, level(13.95), width, 1.55, occupied(4, 2, i+1), 3 if i > 1 else 2, i < 2, True)
    for i, s in enumerate((31.2, 34.6, 38, 41.4, 44.3)):
        width = 2.5 if i < 4 else 2.1
        opening(w, s, level(6.8), width, 1.85, occupied(4, 0, i+5), 3, False, True)
        opening(w, s, level(10), width, 2.15, occupied(4, 1, i+5), 3, False, True)
        opening(w, s, level(13.95), width, 1.8, occupied(4, 2, i+5), 3, False, True)
    for s in (4.35, 10.15, 12.3, 16.1, 19.7, 23.5, 29.3, 32.9, 36.3, 39.7, 43, 45.75):
        w.box(s, BASE, .62, .24, RIM-BASE-.13, BRICK, .1, top=False)

    # Entrance under a copper segmental hood.
    s = 26.4
    w.panel(s, level(13.2), 4.4, 2.75, COPPER, .05)
    opening(w, s, level(14), 3.2, 1.75, True, 3)
    opening(w, s, level(10.2), 4, 1.6, True, 4, True)
    w.panel(s, level(5.7), 4.4, 3.4, "38302e", .06)
    w.panel(s, level(5.85), 3.7, 2.75, ROOM, .1)
    if m.detail:
        for x in (-1.85, -.95, 0, .95, 1.85):
            w.box(s+x, level(5.85), .1, .1, 2.75, TRIM, .14)
        w.box(s, level(8.05), 3.8, .1, .1, TRIM, .14)
    n = 10 if m.detail else 4
    def hood(i, out, drop=0):
        t = i*2/n-1
        return w.pt(s+3.5*t, level(8.95)-drop+.85*(1-t*t), out)
    for i in range(n):
        m.quad(hood(i, 1.9), hood(i+1, 1.9), hood(i+1, .02), hood(i, .02), COPPER)
        m.quad(hood(i, 1.9, .38), hood(i+1, 1.9, .38), hood(i+1, 1.9), hood(i, 1.9), COPPER)
        m.quad(hood(i, .02, .38), hood(i+1, .02, .38), hood(i+1, 1.9, .38), hood(i, 1.9, .38), TRIM)
    for x in (-3.5, 3.5):
        w.box(s+x, level(8.45), .16, 1.9, .5, COPPER, .95)
        w.box(s+x*.94, BASE, .3, .3, level(8.5)-BASE, TRIM, 1.65, top=False)
    m.light(*w.pt(s, level(8.3), 1), 6.5, "ffc985")


def inner(w, face, bays, lower=True, gable=False):
    """Faces towards the court and the park. Unphotographed bays are estimates."""
    band(w, BASE, BELT-BASE, BRICK)
    band(w, BELT, ROOF-BELT, SKIN)
    cornice(w, BELT-.1, .2, .2, TRIM, .06)
    cornice(w, ROOF-.16, .3, .36, TRIM, .02)
    pitch = w.length/bays
    for i in range(bays):
        s = (i+.5)*pitch
        for f, (z, h) in enumerate(((7, 2), (10.2, 2.1), (13.75, 1.95), (17.1, 1.95))):
            if f == 0 and not lower:
                continue
            opening(w, s, level(z), 1.5 if gable else 2.2, h, occupied(face, f, i), 2, False, f < 2)


def setback(w, face, bays, pitch, start):
    band(w, RIM, ROOF-RIM, SKIN)
    cornice(w, ROOF-.16, .4, .36, TRIM, .05)
    for i in range(bays):
        s = start+(i+.5)*pitch
        on = occupied(face, 3, i)
        if i % 4 == 2:
            # A terrace door beside a pair of sashes.
            opening(w, s-1, level(16.55), .95, 2.35, on, 1)
            opening(w, s+.45, level(17.1), 1.75, 1.8, on, 2)
        else:
            opening(w, s, level(17.1), 2.3, 1.8, on, 3)


def build(m):
    walls = m.walls(SHELL)
    second(m, walls[0])
    # The low strip at the end of the works, then the park gable.
    end = walls[1]
    band(end, BASE, RIM-BASE, BRICK)
    cornice(end, RIM-.1, .3, LIP-RIM+.1, TRIM, .02)
    for f, z in enumerate((7, 10.2, 13.8)):
        for i in range(2):
            opening(end, 2.7+i*4.2, level(z), 1.5, 1.9, occupied(8, f, i), 2, False, True)
    inner(walls[2], 9, 4, gable=True)
    inner(walls[3], 5, 6)
    inner(walls[4], 6, 5)
    inner(walls[5], 7, 8)
    # The West First end drops from the upper roof to the terrace.
    side = walls[6]
    a, b = side.a, side.b
    run = 21.5
    side = m.wall(a, (a[0]+(b[0]-a[0])*run/side.length, a[1]+(b[1]-a[1])*run/side.length))
    inner(side, 10, 5, gable=True)
    tail = m.wall(side.b, b)
    band(tail, BASE, BELT-BASE, BRICK)
    band(tail, BELT, RIM-BELT, SKIN)
    cornice(tail, RIM-.1, .3, LIP-RIM+.1, TRIM, .02)

    first = walls[7]
    street(first, 2, 14, first.length/14, skip=(1, 2))
    # Garage entrance on the lowest street. Its position is an estimate.
    s = first.length/7
    first.panel(s, BASE, 5.4, level(7)-BASE, FRAME, .24)
    first.panel(s, BASE, 5, level(6.75)-BASE, "4b4a4a", .27)
    if m.detail:
        for i in range(5):
            first.panel(s, level(4.05)+i*.52, 5, .05, "69696a", .29)
    street(walls[8], 1, 18, (walls[8].length-3.2)/18, narrow=3.2)

    # Terraces, set-back floor and roofs.
    m.cap([(-25, -33.7), (21.1, -33.7), (20.6, -24.1), (-18.2, -24.2), (-18.5, 30.4),
           (25.2, 30.5), (25.2, 33.8), (-25, 33.6)], RIM, MEMBRANE)
    top = m.walls(UPPER)
    setback(top[0], 11, 10, 3.55, 1.6)
    setback(top[6], 12, 11, 3.75, 1.1)
    setback(top[7], 13, 14, 3.75, 1.1)
    m.cap(UPPER, ROOF, MEMBRANE)

    # Pale roof deck around a sunken equipment well.
    deck = [(-17, -13.3), (-3.1, -13.3), (-3.1, 10), (-5.3, 10), (-5.3, 14.8), (-7.7, 14.8), (-7.7, 21.2), (-17, 21.2)]
    well = [(-10.8, -3), (-7.2, -3), (-7.2, 5.2), (-10.8, 5.2)]
    m.sides(deck, ROOF, deck, DECK, "8b8780")
    m.cap(deck, DECK, "c9c5ba", [well[::-1]])
    m.sides(well[::-1], ROOF, well[::-1], DECK, "8b8780")
    rail(m, [(-7.7, 21.1), (-16.9, 21.1), (-16.9, -13.2), (-4.2, -13.2)], DECK)
    rail(m, [(-3.2, -9.8), (-3.2, 9)], DECK)
    for x, y, w, d, h in [(-10.3, 2.6, .9, .8, .6), (-10.3, 4.7, .8, .7, .6),
                          (-9.5, -2.2, 1.6, 1, .6), (-8.3, 3.6, .8, .8, .7)]:
        m.box(x, y, ROOF, w, d, h+.2, UNIT, bottom=False)

    # Stair and lift heads.
    heads = [((-2.3, 15.5, 5.4, 7.4), HEAD), ((-1.05, 10.5, 2.9, 2.6), HEAD),
             ((2.05, -22.65, 8.9, 3), HEAD-.06), ((-3.1, -12, 1.6, 2.3), level(21.95))]
    for (x, y, w, d), z in heads:
        m.box(x, y, ROOF, w, d, z-ROOF, SKIN, top=MEMBRANE, bottom=False)
        if m.detail:
            m.box(x, y, z-.06, w+.24, d+.24, .14, TRIM, bottom=False)
    m.box(-5.03, 16.6, DECK, .06, 1, 2.1, ROOM, bottom=False)

    for x, y, w, d, h in UNITS:
        rim = x < -18.3 or y < -24.2 or y > 30.5
        z = RIM if rim else ROOF
        m.box(x, y, z+(.12 if m.detail else 0), w, d, h-(.12 if m.detail else 0), UNIT, bottom=False,
              top="a5aaa9")
        if m.detail and min(w, d) >= .8 and h < 1.2:
            m.column(x, y, z+h+.01, .29, .025, "555c60", 8)
    # The tall whip and vent mast beside the lower lift head.
    m.beam((-4, -27.1, RIM), (-4, -27.1, level(18.8)), .07, UNIT, 4)
    m.beam((-16.4, 23.6, ROOF), (-16.4, 23.6, level(21.6)), .06, UNIT, 4)

    # Guards on the B Street and West First terraces.
    for a, b in ((-28, -17), (-8, 6), (12, 27)):
        rail(m, [(-24.3, a), (-24.3, b)], RIM)
    rail(m, [(-14, 33), (2, 33)], RIM)

    # Raised garden court over the garage.
    court = [(-2.6, -8.7), (20.6, -8.7), (20.6, -24.1), (21.1, -33.2), (24.2, -33.2), (24.2, 9), (-2.6, 9)]
    for a, b in ((court[3], court[4]), (court[4], court[5])):
        w = m.wall(a, b)
        band(w, BASE, COURT-BASE, "a49c8e")
        w.box(w.length/2, COURT, w.length, .28, .16, STONE, -.14)
    m.cap(court, COURT, pavers("d2c6b2"))
    if m.detail:
        for x, y in ((2, -5), (2, 5), (9, -5.6), (9, 5.6), (16, -5), (16, 5)):
            m.box(x, y, COURT, 2.6, .9, .5, "8d8172", bottom=False)
            m.ellipsoid(x, y, COURT+.72, 1.15, .42, .42, "66834f", 7, 4)
        for x in (4, 12, 19):
            for y in (-7.9, 8.2):
                m.box(x, y, COURT+2.3, .2, .2, .3, lit("ffd39a"))
                m.light(x, y, COURT+2.2, 3.4, "ffc27a")
