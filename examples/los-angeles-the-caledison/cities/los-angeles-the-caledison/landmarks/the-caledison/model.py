"""The CalEdison, 601 West 5th Street. A stepped Art Deco block around a square tower.

X runs along Fifth Street toward Grand Avenue, Y runs uphill. Z starts at the Fifth
Street sidewalk. The real site climbs about 13 m to the north, here the walls carry on
down to a level lot.
"""
from math import cos, pi, sin, tau
from art import ashlar, brass, circle, glass, metal, rectangle, warm

PLACE = dict(name="The CalEdison", at=[-118.25388034, 34.05079576], angle=-37,
             group="attraction", view=[0, -5, 30, 18.35, 58, 4], detail=70,
             replace=[[(-26.6, -42.3), (8.6, -42.3), (8.6, -40.4), (17, -40.4), (17, -30.2),
                       (26.2, -30.2), (26.2, 26.4), (21, 29.8), (-8.7, 29.8), (-8.7, 26.4),
                       (-21, 26.4), (-21, 14.5), (-27.3, 14.5)]],
             lot=dict(ground=[(-28, -43.2), (17.8, -43.2), (27.2, -33), (27.2, 27.2), (21.8, 30.7),
                              (-9.6, 30.7), (-9.6, 27.3), (-21.8, 27.3), (-21.8, 15.4), (-28, 15.4)],
                      surface="plaza"))

TERRA = ashlar("dccdb1")      # buff terra cotta above the terraces
PIER = "e6d9c0"
SPANDREL = "bfae91"
LIME = ashlar("d0c6b2")       # limestone podium
TRIM = "e0d7c5"
SHADE = "a99c86"
GRANITE = ashlar("a3a09c")
GRANITE_CAP = "bab7b1"
COPPER = metal("6f9585")
VERDIGRIS = metal("89ab9b")
STEEL = metal("5c625f")
DARK = metal("353a3c")
GLASS = glass("3f4d55")
ROOF = "c0ae90"
DECK = "b5a995"
PLANT = metal("a7aca9")
BRONZE = brass("a9764a")
LAMPS = ("ffd293", "ffdfae", "f7c988")

FLOOR = 3.67                  # seven storeys between the fourth and eleventh floor terraces
BASE = 20.6                   # first full row of tower windows


def slab(m, x0, y0, x1, y1, z, top, paint, cap=None):
    m.box((x0+x1)/2, (y0+y1)/2, z, x1-x0, y1-y0, top-z, paint, top=cap, bottom=False)


def pane(side, bay, floor):
    """The same few occupied rooms at both levels of detail."""
    n = (side*37 + bay*17 + floor*29 + bay*floor*5 + side*floor*3) % 31
    return warm(LAMPS[n % 3]) if n in (2, 7, 11, 19, 26) else GLASS


def windows(m, face, stops, side, rows=7, w=1.25, base=BASE, h=2.15):
    """Upright sashes. Decorated spandrels join them into tall slots."""
    for b, s in enumerate(stops):
        if m.detail:
            face.panel(s, base-.62, w+.24, rows*FLOOR-.55, SPANDREL, .05)
        for f in range(rows):
            z = base+f*FLOOR
            face.panel(s, z, w, h, pane(side, b, f), .1)
            if m.detail:
                face.box(s, z-.3, w+.3, .3, .22, PIER, .1)


def rim(m, x0, y0, x1, y1, z, top, inset, roof=ROOF):
    """Copper slope around a flat roof."""
    cx, cy, w, d = (x0+x1)/2, (y0+y1)/2, x1-x0, y1-y0
    a = rectangle(cx, cy, w, d)
    b = rectangle(cx, cy, w-2*inset, d-2*inset)
    m.prism(a, z, top, COPPER, cap=roof, roof=b)


def parapet(m, x0, y0, x1, y1, z, top, paint, t=.45):
    """Four walls around a sunken roof."""
    slab(m, x0, y0, x1, y0+t, z, top, paint)
    slab(m, x0, y1-t, x1, y1, z, top, paint)
    slab(m, x0, y0+t, x0+t, y1-t, z, top, paint)
    slab(m, x1-t, y0+t, x1, y1-t, z, top, paint)


def centre_bay(m, a, b, side):
    """Three pairs of windows between fluted piers that break the skyline."""
    face = m.wall(a, b)
    n = face.length
    gap = (n-1.5)/3
    stops = [.75+gap*(i+.5)+t for i in range(3) for t in (-1.13, 1.13)]
    windows(m, face, stops, side, rows=8)
    for i in range(4):
        s = .75+gap*i
        face.box(s, 20.4, 1.45, .62, 31.45, PIER, .16)
        if m.detail:
            for t in (-.42, 0, .42):
                face.panel(s+t, 47.9, .15, 3.5, SHADE, .5)
    for i in range(3):
        s = .75+gap*(i+.5)
        face.box(s, 20.4, .55, .4, 30.3, PIER, .12)
        face.box(s, 49.5, gap-1.45, .36, 1.55, SPANDREL, .04)
        if m.detail:
            for t in (-1.2, 1.2):
                face.panel(s+t, 49.68, 1.3, 1.1, TRIM, .25)
                face.panel(s+t, 49.88, .8, .7, SHADE, .28)


def shaft(m):
    # Broad cross-shaped mass, then the stepped corner bays and the two north wings.
    slab(m, -20.6, -8.7, 19.9, 8.7, 19.7, 50.6, TERRA, False)
    slab(m, -9, -20.3, 8.6, -8.7, 19.7, 50.6, TERRA, False)
    rim(m, -20.2, -8.5, 19.5, 8.5, 50.6, 52.4, 1.3)
    rim(m, -8.8, -19.9, 8.4, -8, 50.6, 52.4, 1.3)
    slab(m, -14.2, -14.3, 14, -8, 16, 52.4, TERRA, ROOF)
    centre_bay(m, (-9, -20.3), (8.6, -20.3), 0)
    centre_bay(m, (19.9, -8.7), (19.9, 8.7), 1)
    centre_bay(m, (-20.6, 8.7), (-20.6, -8.7), 2)

    # A pair of slim bays turns each southern corner, one step at a time.
    for j, (x0, y0, x1, y1) in enumerate([(8.6, -19.5, 14.1, -14.3), (14, -14.3, 19.3, -8.7),
                                         (-14.5, -19.5, -9, -14.3), (-20, -14.3, -14.2, -8.7)]):
        slab(m, x0, y0, x1, y1, 16, 46.4, TERRA, False)
        east = j < 2
        i0, i1 = (x0-.3, x1-.55) if east else (x0+.55, x1+.3)
        slab(m, i0, y0+.55, i1, y1+.3, 46.4, 47.2, TERRA, False)
        m.prism([(i0, y0+.55), (i1, y0+.55), (i1, y1+.3), (i0, y1+.3)], 47.2, 48.5, COPPER, cap=ROOF,
                roof=[(i0, y0+1.4), (i1-.85 if east else i1, y0+1.4), (i1-.85 if east else i1, y1+.3),
                      (i0 if east else i0+.85, y1+.3)])
        south = m.wall((x0, y0), (x1, y0))
        outer = m.wall((x1, y0), (x1, y1)) if east else m.wall((x0, y1), (x0, y0))
        for k, face in enumerate((south, outer)):
            windows(m, face, [face.length/2], 5+2*j+k)
            if m.detail:
                face.box(face.length/2, 42.05, face.length+.1, .22, .26, TRIM, .06)
                face.box(face.length/2, 46.15, face.length+.1, .24, .25, TRIM, .05)

    for j, (x0, x1) in enumerate([(-20.3, -6.7), (7.2, 20)]):
        slab(m, x0, 8.7, x1, 25.8, 19.7, 46.4, TERRA, ROOF)
        slab(m, x0+.9, 8, x1-.9, 24.9, 46.4, 50.1, TERRA, False)
        rim(m, x0+.9, 8, x1-.9, 24.9, 50.1, 52.4, 1.2)
        outer = m.wall((x1, 8.7), (x1, 25.8)) if j else m.wall((x0, 25.8), (x0, 8.7))
        court = m.wall((x0, 25.8), (x0, 14.1)) if j else m.wall((x1, 14.1), (x1, 25.8))
        north = m.wall((x1, 25.8), (x0, 25.8))
        for k, (face, count) in enumerate([(outer, 5), (north, 4), (court, 3)]):
            stops = [face.length*(i+.5)/count for i in range(count)]
            windows(m, face, stops, 13+3*j+k)
            for s in stops:
                face.panel(s, 47.35, 1, 1.35, pane(20+j, int(s), 8), -.82)
            if m.detail:
                face.box(face.length/2, 42.05, face.length+.1, .22, .26, TRIM, .06)
                face.box(face.length/2, 46.15, face.length+.1, .24, .25, TRIM, .05)

    # Back of the light court.
    slab(m, -6.7, 8.7, 7.2, 14.1, 12, 54.1, TERRA, False)
    back = m.wall((7.2, 14.1), (-6.7, 14.1))
    windows(m, back, [2, 5.3, 8.6, 11.9], 19, rows=9)


def tower(m):
    # Low cross at the foot of the tower.
    slab(m, -14.1, -8.6, 14.1, 8.5, 52.3, 54.1, TERRA, DECK)
    slab(m, -8.6, -14.1, 8.5, -8.6, 52.3, 54.1, TERRA, DECK)
    slab(m, -8.6, 8.5, 8.5, 14.1, 52.3, 54.1, TERRA, DECK)
    for x0, y0, x1, y1 in [(-8.6, -14.15, 8.5, -13.3), (-8.6, 13.3, 8.5, 14.15),
                           (-14.15, -8.6, -13.3, 8.5), (13.3, -8.6, 14.15, 8.5)]:
        slab(m, x0, y0, x1, y1, 54.1, 55.4, PIER)
    for x in (-8.15, 8.05):
        for y in (-11.35, 11.35):
            slab(m, x-.45, y-1.95, x+.45, y+1.95, 54.1, 55.4, PIER)
    for y in (-8.15, 8.05):
        for x in (-11.35, 11.35):
            slab(m, x-1.95, y-.45, x+1.95, y+.45, 54.1, 55.4, PIER)

    slab(m, -8.5, -8.4, 8.2, 8.3, 54.1, 63.2, TERRA, False)
    for side, face in enumerate(m.walls([(-8.5, -8.4), (8.2, -8.4), (8.2, 8.3), (-8.5, 8.3)])):
        mid = face.length/2
        for t in (-6.6, 6.6):
            face.box(mid+t, 54.1, 3, 1.5, 4.6, TERRA, .2)
            face.box(mid+t, 58.7, 2.3, .9, 1.2, PIER, .05)
        face.box(mid, 54.1, 1.9, 1.3, 5.6, PIER, .2)
        face.box(mid, 59.7, 1.2, .7, 2.4, PIER, .1)
        for i, t in enumerate((-3.2, 3.2)):
            if m.detail:
                face.arch(mid+t, 56, 2.2, 5.3, TRIM, .06, 8)
            face.arch(mid+t, 56.2, 1.7, 4.8, warm("e6b878") if (side+i) % 3 == 0 else DARK, .12,
                      8 if m.detail else 4)
            if m.detail:
                for u in (-.45, 0, .45):
                    face.box(mid+t+u, 56.2, .13, .12, 4.4, SPANDREL, .16)
                for z in (57.3, 58.6, 59.9):
                    face.box(mid+t, z, 1.65, .1, .13, SPANDREL, .17)
        # Blank copper fascia with a shallow rhythm of ribs.
        face.panel(mid, 65, face.length-3.4, 2.1, VERDIGRIS, .62)
        if m.detail:
            for i in range(5):
                face.box(mid+(i-2)*3.35, 63.6, .28, .3, 4.95, VERDIGRIS, .65)
            face.box(mid, 67.1, face.length-.4, .22, .2, VERDIGRIS, .62)
    slab(m, -8.8, -8.7, 8.5, 8.6, 62.8, 63.4, PIER, PIER)
    x0, y0, x1, y1 = -9, -8.9, 8.7, 8.8
    slab(m, x0+.4, y0+.4, x1-.4, y1-.4, 63.4, 64.9, COPPER, ROOF)
    parapet(m, x0, y0, x1, y1, 63.4, 68.7, COPPER, .75)

    # Rooftop plant. Two cooling cells stand just above the copper wall.
    for y in (-.85, 3.1):
        slab(m, -6.9, y-1.7, -3.2, y+1.7, 64.9, 68.8, PLANT)
        m.column(-5.05, y, 68.8, 1.25, .4, STEEL, 12 if m.detail else 6, cap=DARK)
    slab(m, 2.6, -1, 6.7, 3.7, 64.9, 67.2, PLANT)
    slab(m, -7.2, 5.1, -2.4, 7.4, 64.9, 67, TERRA, ROOF)
    slab(m, 2, -6.6, 7.2, -4, 64.9, 66.4, PLANT)
    if m.detail:
        slab(m, -1.6, 5.2, .8, 7.2, 64.9, 65.7, STEEL)
        slab(m, -6.6, -6.4, -3, -4.6, 64.9, 65.6, STEEL)
        for y in (.1, 2.6):
            m.column(4.7, y, 67.2, .85, .25, DARK, 10)
    m.beam((0, 0, 64.9), (0, 0, 70), .17, PLANT, 5)
    m.beam((0, 0, 70), (0, 0, 75.2), .11, PLANT, 4)


def canopy(m, x0, y0, x1, y1, z, top):
    """Open steel shade that replaced the 1980s glasshouses."""
    slab(m, x0, y0, x1, y1, top-.28, top, STEEL, metal("8d928e"))
    m.quad((x0, y1, top-.28), (x1, y1, top-.28), (x1, y0, top-.28), (x0, y0, top-.28), STEEL)
    wide = x1-x0 > y1-y0
    n = max(2, round(max(x1-x0, y1-y0)/3.7))
    for i in range(n+1):
        t = .12+i/n*(max(x1-x0, y1-y0)-.24)
        x, y = (x0+t, y0+.12) if wide else (x1-.12 if x0 > 0 else x0+.12, y0+t)
        if m.detail or i % 2 == 0:
            m.box(x, y, z, .18, .18, top-.28-z, STEEL, top=False, bottom=False)


def grade(y):
    """Height of the Grand Avenue sidewalk beside the building."""
    return 3 + 7.4*min(1, max(0, (y+16)/42))


def podium(m):
    # Third floor corners sit lower than the fourth floor terraces between them.
    slab(m, -27.2, -26.1, -15, -14.5, 0, 16.2, LIME, DECK)
    slab(m, 14.1, -18.4, 26.1, -14.5, 0, 16.2, LIME, DECK)
    slab(m, 14.1, -27.4, 16.2, -18.4, 0, 16.2, LIME, DECK)
    slab(m, 19, 14.4, 26.1, 26.2, 0, 16.2, LIME, DECK)
    for x0, y0, x1, y1 in [(-27.2, -26.1, -15, -25.6), (-27.2, -25.6, -26.7, -14.5),
                           (25.6, -18.4, 26.1, -14.5), (14.1, -27.4, 16.2, -26.9),
                           (25.6, 14.4, 26.1, 26.2), (19, 25.7, 25.6, 26.2)]:
        slab(m, x0, y0, x1, y1, 16.2, 17.3, TRIM)
    # South, east and west ranges: outer wall, ledge, then the attic.
    for ax, ay, bx, by, ix, iy, jx, jy in [(-15, -27.4, 14.1, -19, -15, -26.6, 14.1, -19),
                                            (19, -14.5, 26.1, 14.4, 19, -14.5, 25.3, 14.4),
                                            (-27.2, -14.5, -20, 14.4, -26.4, -14.5, -20, 14.4)]:
        slab(m, ax, ay, bx, by, 0, 17.3, LIME, TRIM)
        slab(m, ix, iy, jx, jy, 17.3, 19.7, LIME, DECK)
    for x0, y0, x1, y1 in [(-15, -26.6, 14.1, -26.15), (-15, -26.15, -14.55, -20.4), (13.65, -26.15, 14.1, -20.4),
                           (24.85, -14.5, 25.3, 14.4), (20, -14.5, 24.85, -14.05), (20, 13.95, 24.85, 14.4),
                           (-26.4, -14.5, -25.95, 14.4), (-25.95, -14.5, -20.7, -14.05), (-25.95, 13.95, -20.7, 14.4)]:
        slab(m, x0, y0, x1, y1, 19.7, 20.4, TRIM)

    canopy(m, -11.2, -24.2, 10.5, -20.9, 19.7, 23.3)
    canopy(m, -23.6, -11.2, -21.2, 12, 19.7, 23.3)
    canopy(m, 20.5, -12, 22.8, 11.5, 19.7, 23.3)
    canopy(m, -26.4, -25.2, -23.5, -14.9, 16.2, 19.3)
    canopy(m, 20.6, 19.5, 24.8, 25.4, 16.2, 17.9)
    if m.detail:
        for i in range(19):
            m.box(-10.7+i*1.15, -24.75, 23.05, .12, 1.1, .2, STEEL)

    faces = [(m.wall((-15, -27.4), (14.1, -27.4)), 5, 0, .8, lambda s: 7.4),
             (m.wall((26.1, -14.5), (26.1, 14.4)), 5, 1, .8, lambda s: grade(s-14.5)+1.3),
             (m.wall((-27.2, 14.4), (-27.2, -14.5)), 5, 2, .8, lambda s: 9.6),
             (m.wall((-27.2, -26.1), (-15, -26.1)), 2, 3, None, lambda s: 7.4),
             (m.wall((26.1, 14.4), (26.1, 26.2)), 2, 4, None, lambda s: 99)]
    for face, count, side, attic, low in faces:
        bay = face.length/count
        for i in range(count):
            s = bay*(i+.5)
            face.panel(s, 12.4, 2.1, 2.7, pane(30+side, i, 1), .09)
            sill = low(s)
            if sill < 9.8:
                tall = 11.1-sill
                face.panel(s, sill, 2.1, tall, pane(35+side, i, 2), .09)
                if m.detail:
                    for t in (-.52, 0, .52):
                        face.panel(s+t, sill, .09, tall, DARK, .13)
                    face.panel(s, sill+tall*.62, 2.1, .1, DARK, .14)
            if attic:
                face.panel(s, 18, 1.15, 1.05, pane(40+side, i, 3), -.76)
            if m.detail:
                face.box(s, 11.75, 2.7, .3, .4, TRIM, .1)
                face.panel(s, 11.2, 2.5, .5, SHADE, .1)
                face.box(s, 15.25, 2.4, .22, .2, TRIM, .08)
        for i in range(count+1):
            s = min(max(bay*i, .75), face.length-.75)
            face.box(s, 0, 1.5, .5, 17, LIME, .12)
            face.box(s, 17, 1.2, .5, .75, TRIM, .02)
        if m.detail:
            face.box(face.length/2, 16.35, face.length, .2, .28, SHADE, .05)
            face.box(face.length/2, 0, face.length, .26, 1.1, GRANITE, .05)

    # Light court roof, its screen wall and the shallow service range behind.
    slab(m, -6.7, 14.1, 7.2, 25.4, 0, 12.4, LIME, DECK)
    slab(m, -20.3, 25, 20, 26.4, 0, 17.8, LIME, TRIM)
    slab(m, -20.3, 14.4, -6.7, 25, 0, 19.7, LIME, False)
    slab(m, 7.2, 14.4, 19, 25, 0, 19.7, LIME, False)
    slab(m, -8.6, 26.4, -2, 29.7, 11.7, 18.1, LIME, ROOF)
    slab(m, -2, 26.4, 20.5, 29.7, 11.7, 15.3, LIME, ROOF)
    # Below the uphill street this is a plain retaining wall.
    slab(m, -8.8, 26.4, 20.7, 29.9, 0, 11.7, GRANITE, GRANITE_CAP)
    back = m.wall((20.7, 29.9), (-8.8, 29.9))
    for i in range(9 if m.detail else 0):
        back.box(.6+i*(back.length-1.2)/8, 0, 1.2, .5, 11.7, GRANITE_CAP, .04)
    if m.detail:
        north = m.wall((20.5, 29.7), (-2, 29.7))
        for i in range(6):
            north.box((i+.5)*3.75, 12.9, 2.5, .2, 1.4, SPANDREL, .05)
        slab(m, 3.6, 19.5, 6.4, 24, 12.4, 13.6, PLANT)
        slab(m, -4, 16.2, -1, 18.2, 12.4, 13.3, STEEL)


def portico(m):
    """Open octagon at the corner, with blank frames in place of the carved panels."""
    cx, cy, apothem = 19.7, -22.3, 5.55
    r = apothem/cos(pi/8)
    outer = circle(cx, cy, r, 8, pi/8)
    for k, (grow, top) in enumerate([(2.5, .65), (1.9, 1.3), (1.3, 1.95), (.7, 2.6)]):
        if m.detail or k in (0, 3):
            m.prism(circle(cx, cy, r+grow, 8, pi/8), 0, top, GRANITE, cap=GRANITE_CAP)
    m.prism(circle(cx, cy, r-2.6, 8, pi/8), 2.6, 12.6, SHADE, cap=False)
    m.prism(outer, 12.2, 16.2, LIME, cap=TRIM, bottom=True)
    # Faces 5, 6 and 7 look over Fifth Street, the crossing and Grand Avenue.
    walls = m.walls(outer)
    for j, face in enumerate(walls):
        mid = face.length/2
        x, y = outer[j]
        a = pi/8+j*tau/8
        if not (y > cy+3 or x < cx-4):
            m.box(cx+(r-.62)*cos(a), cy+(r-.62)*sin(a), 2.6, 1.45, 1.45, 9.6, LIME, a, top=False)
            m.box(cx+(r-.55)*cos(a), cy+(r-.55)*sin(a), 2.6, 1.75, 1.75, 1, GRANITE, a)
        if j not in (5, 6, 7):
            continue
        for t in (-1, 1):
            face.box(mid+t*1.62, 10.3, .5, .9, 1.9, TRIM, -.5)
            if m.detail:
                face.box(mid+t*1.25, 11.2, .4, .8, 1, TRIM, -.5)
        face.box(mid, 12.2, 3.9, .3, .55, SHADE, .02)
        face.box(mid, 13, face.length-.5, .22, .26, TRIM, .06)
        face.panel(mid, 13.55, 3.5, 2.2, SHADE, .06)
        face.panel(mid, 13.72, 3.16, 1.86, TRIM, .1)
        if m.detail:
            for i in range(9):
                face.box(mid+(i-4)*.41, 12.75, .2, .2, .2, TRIM, .12)
        cs, sn = face.xy(mid, -2.65)
        m.box(cs, sn, 2.6, 2.1, .12, 5.6, warm("f3bd78"), face.angle, bottom=False)
        if m.detail:
            for t in (-.35, .35):
                px, py = face.xy(mid+t, -2.55)
                m.box(px, py, 2.6, .12, .1, 5.6, BRONZE, face.angle, bottom=False)
    m.light(*(walls[6].xy(2.3, -1)), 8, 8, "ffcf91")
    m.prism(circle(cx, cy, r-.9, 8, pi/8), 16.2, 17.4, LIME, cap=TRIM)
    m.prism(circle(cx, cy, r-1.7, 8, pi/8), 17.4, 18.3, TRIM, cap=TRIM)
    m.prism(circle(cx, cy, r-2.7, 8, pi/8), 18.3, 19, LIME, cap=TRIM)
    if m.detail:
        for face in m.walls(circle(cx, cy, r-.9, 8, pi/8)):
            for i in range(7):
                face.panel(face.length*(i+.5)/7, 16.45, .24, .8, SHADE, .04)
    for j in (5, 6, 7):
        a = pi/8+j*tau/8 + (0 if j < 7 else 0)
        x, y = cx+(r-.45)*cos(a), cy+(r-.45)*sin(a)
        m.beam((x, y, 16.2), (x, y, 22.6), .15, BRONZE, 6 if m.detail else 4)
        m.column(x, y, 22.6, .22, .3, BRONZE, 6)


def forecourt(m):
    """Granite retail deck along Fifth Street with its stone gate."""
    slab(m, -26.2, -40, -9.5, -26.1, 0, 6.5, GRANITE, DECK)
    slab(m, -9.5, -39.6, 8.5, -27.4, 0, 6.5, GRANITE, DECK)
    slab(m, -9.5, -39.6, 8.5, -30.6, 6.5, 7.6, GRANITE, GRANITE_CAP)
    slab(m, 8.5, -40.3, 17, -31, 0, 3.6, GRANITE, GRANITE_CAP)
    slab(m, 8.5, -31, 14.1, -27.4, 0, 5.6, GRANITE, DECK)
    slab(m, -13, -42.1, 4, -39.6, 0, 3.1, GRANITE, metal("6f8055"))
    front = m.wall((-26.2, -40), (8.5, -40))
    front.panel(8.3, 0, 6.6, 3.1, DARK, .06)
    front.box(8.3, 3.1, 7.2, .5, .5, GRANITE_CAP, .1)
    for i in range(4):
        front.panel(18.9+i*4.1, 3.7, 3.2, 2.2, warm("ffd79c") if i in (1, 2) else GLASS, -.32)
    # Pedimented gate, lettering left out.
    slab(m, -26.4, -42.1, -21, -40, 0, 6.4, LIME, False)
    m.prism([(-26.4, -42.1), (-21, -42.1), (-21, -40), (-26.4, -40)], 6.4, 7.1, TRIM, cap=TRIM,
            roof=[(-24.6, -42.1), (-22.8, -42.1), (-22.8, -40), (-24.6, -40)])
    gate = m.wall((-26.4, -42.1), (-21, -42.1))
    for s in (.65, 4.75):
        gate.box(s, 0, 1.1, .7, 6.1, TRIM, 0)
    gate.panel(2.7, 0, 1.9, 3.2, warm("f0bd7c"), .05)
    gate.panel(2.7, 4.5, 2.2, 1.4, SHADE, .05)
    if m.detail:
        gate.panel(2.7, 4.68, 1.85, 1.04, TRIM, .09)
        for t in (-.92, 0, .92):
            gate.box(2.7+t, 0, .12, .1, 3.2, BRONZE, .08)
        for x in (10.4, 12.3, 14.2, 16.1):
            slab(m, x-.7, -39.6, x+.7, -31.8, 3.6, 3.95, metal("6f8055"))
        for i in range(16):
            m.box(-25+i*2.15, -40.15, 6.5, .07, .07, .95, STEEL, bottom=False)
        front.box(17.2, 7.4, 33.5, .07, .07, STEEL, .15)


def build(m):
    forecourt(m)
    podium(m)
    portico(m)
    shaft(m)
    tower(m)
