"""Mount Sinai Hospital, 600 University Avenue, Toronto.

Local axes: University Avenue lies on -Y (east), Murray Street on +Y, +X runs
north along University. Plan lines and the 81.7 m top are City of Toronto
massing. Heights between the ground and the top are read from photos by eye.
"""
from art import glass, leaf, metal, standing_seam, warm, washed

FOOT = [(-45, -37.5), (45, -37.5), (45, 37.8), (32.6, 37.8), (30.9, 39.5),
        (19.3, 39.5), (17.5, 37.8), (-45, 37.8)]

PLACE = dict(name="Mount Sinai Hospital", at=[-79.39033424, 43.6574512], angle=107.177,
             group="attraction", view=[0, 0, 36, 18.0, 58, -52], detail=110,
             replace=[FOOT],
             lot=dict(ground=[(-46, -38.5), (-46, -44.4), (46, -44.4), (46, 38.8), (33, 38.8),
                              (31.3, 40.5), (18.9, 40.5), (17.1, 38.8), (-46, 38.8)],
                      surface="plaza"))

CONCRETE = "b7a78e"
PIER = "c6b69c"
SHADE = "776c5d"
ROOF = "b1aa9e"
WEST_ROOF = "86837d"
DARK = glass("242a30")
LOUVRE = metal("34383b")
BLUE = glass("4b6d8c")
TEAL = glass("5f9aa1")
SILVER = glass("8b9da6")
FRAME = metal("2f3a45")
WHITE = "dfe0dc"
DUCT = "adb2b3"
FROST = glass("c9d0cc")
LAMP = warm("7f8d93")
SOFT = warm("647e93")
SCREEN = warm("c0c8c5")

SLAB, WING, LINK = 77.7, 76.2, 75.4
COURT_S, COURT_N = 54.4, 46.7
FLOOR0, STEP = 34.4, 3.85

SOUTH_NORTH = [-44.1, -35.75, -27.75, -19.85, -11.95, -3.95, 3.95, 11.95, 19.85, 27.75, 35.75, 44.1]


def strip(w, z, h, tint, out, s0=0, s1=None, under=None):
    """A long band standing proud of the wall, with its ledge and soffit."""
    s1 = w.length if s1 is None else s1
    a, b, c, d = (w.pt(s0, z, out), w.pt(s1, z, out), w.pt(s1, z+h, out), w.pt(s0, z+h, out))
    e, f, g, i = (w.pt(s0, z), w.pt(s1, z), w.pt(s1, z+h), w.pt(s0, z+h))
    m = w.model
    m.quad(a, b, c, d, tint)
    m.quad(d, c, g, i, tint)
    if m.detail:
        m.quad(e, f, b, a, under or tint)


def pier(w, s, z, top, width=.9, out=.9):
    """Front and two cheeks. The back is always buried in the wall."""
    m = w.model
    l, r = s-width/2, s+width/2
    m.quad(w.pt(l, z, out), w.pt(r, z, out), w.pt(r, top, out), w.pt(l, top, out), PIER)
    m.quad(w.pt(l, z), w.pt(l, z, out), w.pt(l, top, out), w.pt(l, top), PIER)
    m.quad(w.pt(r, z, out), w.pt(r, z), w.pt(r, top), w.pt(r, top, out), PIER)
    m.quad(w.pt(l, top, out), w.pt(r, top, out), w.pt(r, top), w.pt(l, top), PIER)


def occupied(face, floor, bay):
    return (face*37+floor*23+bay*41+floor*bay*7+face*bay*5) % 19 < 3


def lamps(w, face, floor, stops, z, h, out, share=2):
    """Room lights use quarter-bay panes. The same rooms stay lit from afar."""
    for i, (a, b) in enumerate(zip(stops, stops[1:])):
        if occupied(face, floor, i):
            unit = (b-a-.9)/4
            j = (floor*3+i*5+face) % (5-share)
            w.panel(a+.45+unit*(j+share/2), z+.12, unit*share-.16, h-.24,
                    LAMP if (floor+i) % 3 else SOFT, out)


def ward(w, face, floor, z, stops):
    """One hospital floor: blue sill band, shaded clerestory, concrete beam."""
    m = w.model
    strip(w, z, 1.52, BLUE, .62, under=SHADE)
    strip(w, z+2.62, 1.23, CONCRETE, .42, under=SHADE)
    lamps(w, face, floor, stops, z, 1.52, .69)
    if m.detail:
        for a, b in zip(stops, stops[1:]):
            w.panel((a+b)/2, z+1.52, .5, 1.1, CONCRETE, .3)
            for k in (1, 2, 3):
                w.panel(a+(b-a)*k/4, z, .11, 1.52, FRAME, .665)


def tower(m, a, b, stops, face, floors, top, base=0, parapet=3.7):
    """The original 1970s elevation, from a given floor up to the roof."""
    w = m.wall(a, b)
    for f in floors:
        ward(w, face, f, FLOOR0+f*STEP, stops)
    if parapet:
        strip(w, 69.05, .95, CONCRETE, .55, under=SHADE)
        strip(w, top-parapet, parapet, CONCRETE, .72, under=SHADE)
        if m.detail:
            for s, t in zip(stops, stops[1:]):
                w.panel((s+t)/2+.7, 70.05, (t-s)*.55, 2.2, LOUVRE, .06)
    for s in stops:
        pier(w, s, base, top)
    return w


def podium(m, w, stops, face, ground=True):
    """Storefronts, a strip window, double-height screens, plant floor."""
    strip(w, 4.7, 1.4, CONCRETE, .5, under=SHADE)
    strip(w, 8.35, 1.55, CONCRETE, .5, under=SHADE)
    strip(w, 17.7, 2.1, CONCRETE, .5, under=SHADE)
    strip(w, 19.8, 1.8, TEAL, .62, under=SHADE)
    strip(w, 22.7, 4.4, CONCRETE, .5, under=SHADE)
    strip(w, 32.2, 2.2, CONCRETE, .5, under=SHADE)
    lamps(w, face, 31, stops, 19.8, 1.8, .69)
    for i, (a, b) in enumerate(zip(stops, stops[1:])):
        c, width = (a+b)/2, b-a-.9
        w.panel(c, 9.9, width, 7.8, FROST, .3)
        # Frosted screens glow softly in parts, never as a whole wall.
        for k in range(4):
            if (i*7+k*5+face*3) % 11 < 3:
                w.panel(c+(k-1.5)*width/4, 10.1 if k % 2 else 13.9, width/4-.16, 3.6, SCREEN, .37)
        if ground and (i*5+face) % 4 != 1:
            w.panel(c+(-1)**i*width/6, .5, width*.55, 3.7, LAMP if i % 2 else SOFT, .1)
        if m.detail:
            w.panel(c, 27.35, width*.8, 3.2, LOUVRE, .06)
            w.panel(c, 21.6, .5, 1.1, CONCRETE, .3)
            for z in (28.1, 28.9, 29.7):
                w.panel(c, z, width*.8, .13, SHADE, .12)
            for k in range(1, 4):
                w.panel(c+(k-2)*width/4, 9.9, .13, 7.8, WHITE, .43)
                w.panel(c+(k-2)*width/4, 19.8, .11, 1.8, FRAME, .665)
                w.panel(c+(k-2)*width/4, .5, .13, 3.9, FRAME, .16)
            for z in (12.4, 15.1):
                w.panel(c, z, width, .1, WHITE, .4)


def murray(m, a, b, stops, face, z0):
    """Older west wing floors below, the six added floors in lighter glass."""
    w = m.wall(a, b)
    for f in range(-6 if z0 < 12 else -3, 5):
        z = FLOOR0+f*STEP
        if z < z0:
            continue
        ward(w, face, f+8, z, stops)
    z = FLOOR0+5*STEP
    for f in range(6):
        strip(w, z, 2.35, SILVER, .55, under=SHADE)
        strip(w, z+2.35, 1.13, WHITE, .4, under=SHADE)
        lamps(w, face, f+17, stops, z, 2.35, .62, 1)
        if m.detail:
            for s, t in zip(stops, stops[1:]):
                for k in range(1, 5):
                    w.panel(s+(t-s)*k/5, z, .1, 2.35, FRAME, .6)
        z += 3.48
    strip(w, z, WING-z, CONCRETE, .72, under=SHADE)
    for s in stops:
        pier(w, s, z0 if z0 < 12 else 9.3, FLOOR0+5*STEP)
        pier(w, s, FLOOR0+5*STEP, WING, .55, .85)
    return w


def body(m):
    # Shared shaft, light courts, two taller ranges and the bridge between them.
    m.prism([(-44.1, -36.6), (44.1, -36.6), (44.1, 27), (-44.1, 27)], 0, 9.3, DARK, cap=False)
    slab = [(-44.1, -36.6), (44.1, -36.6), (44.1, -9.1), (-44.1, -9.1)]
    west = [(-44.1, 17.9), (44.1, 17.9), (44.1, 36.9), (-44.1, 36.9)]
    m.prism(slab, 9.3, SLAB-1, DARK, cap=ROOF)
    m.prism(west, 9.3, WING-1, DARK, cap=WEST_ROOF, bottom=True)
    m.prism([(-12.8, -9.1), (12.8, -9.1), (12.8, 17.9), (-12.8, 17.9)], COURT_N-1, LINK, CONCRETE, cap=WEST_ROOF)
    for x0, x1, top in ((-44.1, -12.8, COURT_S), (12.8, 44.1, COURT_N)):
        m.prism([(x0, -9.1), (x1, -9.1), (x1, 17.9), (x0, 17.9)], 9.3, top-1, DARK, cap=ROOF)
    # Real parapets with an inside face, so the roofs read as shallow trays.
    for x0, y0, x1, y1, roof, top, tint in (
            (-44.8, -37.3, 44.8, -8.4, SLAB-1, SLAB, PIER), (-44.8, 17.2, 44.8, 37.6, WING-1, WING, PIER)):
        outer = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
        inner = [(x0+.9, y0+.9), (x1-.9, y0+.9), (x1-.9, y1-.9), (x0+.9, y1-.9)]
        m.cap(outer, top, tint, [inner[::-1]])
        m.sides(inner[::-1], roof, inner[::-1], top, tint)


def elevations(m):
    pitch = lambda points, a, sign: [sign*(p-a) for p in points]
    east = pitch(SOUTH_NORTH, -44.1, 1)
    w = tower(m, (-44.1, -36.6), (44.1, -36.6), east, 0, range(9), SLAB)
    podium(m, w, east, 0)

    # End elevations: three slab bays, a lower court, then the west wing.
    for face, x, sign, court in ((1, 44.1, 1, COURT_N), (2, -44.1, -1, COURT_S)):
        line = lambda y0, y1: ((x, y0), (x, y1)) if sign > 0 else ((x, y1), (x, y0))
        ends = lambda points: sorted([p-points[0] for p in points] if sign > 0 else [points[-1]-p for p in points])
        s = ends([-36.6, -26.9, -17.9, -9.1])
        podium(m, tower(m, *line(-36.6, -9.1), s, face, range(9), SLAB), s, face)
        s = ends([-9.1, -.4, 8.8, 17.9])
        count = round((court-1-FLOOR0)/STEP)
        w = tower(m, *line(-9.1, 17.9), s, face+4, range(count), court, parapet=0)
        podium(m, w, s, face+4)
        strip(w, FLOOR0+count*STEP, court-FLOOR0-count*STEP, CONCRETE, .72, under=SHADE)
        s = ends([17.9, 27.2, 36.9])
        murray(m, *line(17.9, 36.9), s, face+6, 9.3)

    # Court walls. The bays repeat those on the avenue.
    for face, x0, x1, court in ((9, -44.1, -12.8, COURT_S), (10, 12.8, 44.1, COURT_N)):
        first = round((court-1-FLOOR0)/STEP)
        stops = [.4, 8.35, 16.35, 24.25, 30.9] if x0 < 0 else [.4, 7.05, 14.95, 22.95, 30.9]
        back = [31.3-s for s in reversed(stops)]
        tower(m, (x1, -9.1), (x0, -9.1), back, face, range(first, 9), SLAB, court-1)
        w = m.wall((x0, 17.9), (x1, 17.9))
        for f in range(first, 10):
            ward(w, face+2, f, FLOOR0+f*STEP, stops)
        strip(w, FLOOR0+10*STEP, WING-FLOOR0-10*STEP, CONCRETE, .72)
        for s in stops:
            pier(w, s, court-1, WING, .6, .6)

    # The bridge between the ranges closes the inner end of each court.
    for face, a, b, court in ((14, (-12.8, 17.9), (-12.8, -9.1), COURT_S), (15, (12.8, -9.1), (12.8, 17.9), COURT_N)):
        w, stops = m.wall(a, b), [.3, 9, 18, 26.7]
        first = round((court-1-FLOOR0)/STEP)
        for f in range(first, 10):
            ward(w, face, f, FLOOR0+f*STEP, stops)
        for s in stops:
            pier(w, s, court-1, LINK, .6, .6)
    # Solid service bays at the foot of the west wing.
    for w in (m.wall((44.1, 17.9), (44.1, 27)), m.wall((-44.1, 27), (-44.1, 17.9))):
        w.panel(4.55, 0, 9.1, 9.3, CONCRETE, .04)
        w.panel(4.55, .1, 5.2, 3.8, LOUVRE, .1)
        w.panel(4.55, 5.6, 6.4, 1.8, BLUE, .1)

    west = pitch(SOUTH_NORTH[::-1], 44.1, -1)
    murray(m, (44.1, 36.9), (-44.1, 36.9), west, 3, 9.3)


def ground_floor(m):
    """Murray Street entrance under the overhang, between two solid ends."""
    for ring in ([(-44.1, 27), (-27.6, 27), (-27.6, 31.8), (-32.1, 36.6), (-44.1, 36.6)],
                 [(12.2, 27), (44.1, 27), (44.1, 36.6), (15.9, 36.6), (12.2, 32)]):
        m.prism(ring, 0, 9.3, CONCRETE, cap=False)
    for x in SOUTH_NORTH[2:8]:
        m.box(x, 37.2, 0, .95, 1.1, 9.4, PIER, top=False, bottom=False)
    entry = m.wall((12, 27), (-27.4, 27))
    strip(entry, 4.4, .8, WHITE, .5)
    for i in range(8):
        s = 2.7+i*4.9
        if i % 3 != 2:
            entry.panel(s, .25, 4.1, 3.9, LAMP if i in (3, 4) else SOFT, .1)
        if m.detail:
            entry.panel(s+2.45, .1, .2, 9, FRAME, .16)
            entry.panel(s, 5.5, 4.3, 3.4, BLUE, .1)
    for x in (-19.85, -3.95, 7.9):
        m.light(x, 32, 5, 11, "ffd9a0")
    # North-west bay, chamfered and carried up the Murray Street front.
    bay = [(32.6, 37.4), (30.9, 39.5), (19.3, 39.5), (17.5, 37.4)]
    m.prism(bay, 0, WING, CONCRETE, cap=PIER)
    face = m.wall(bay[1], bay[2])
    for f in range(18):
        z = 7.45+f*STEP
        face.panel(5.8, z, 10.2, 1.75, BLUE, .07)
        if occupied(13, f, 1):
            face.panel(2.6+(f % 3)*3.2, z+.1, 2.4, 1.55, LAMP, .13)
        if m.detail:
            for s in (2.6, 5.8, 9):
                face.panel(s, z, .11, 1.75, FRAME, .16)


def canopy(m):
    """White University Avenue entrance canopy. Its sign face stays blank."""
    m.box(0, -40.45, 4.3, 40.6, 5.95, .35, WHITE, top=False)
    m.box(0, -40.45, 4.65, 40.6, 5.95, 1.9, washed("dcdcd6"), top="cfcfc9", bottom=False)
    if m.detail:
        front = m.wall((-20.3, -43.43), (20.3, -43.43))
        for s in range(1, 10):
            front.panel(s*4.06, 4.65, .08, 1.9, DUCT, .03)
        for s in range(10):
            m.box(-18.3+s*4.06, -41.2, 4.24, .5, .5, .07, warm("fff0cc"))
    for x in (-13.5, 0, 13.5):
        m.light(x, -41.4, 1, 5, "ffe2b4")
    # Planters on the forecourt, with room for the doors in the middle.
    green = leaf("66794a")
    for x, length in ((-32.8, 22), (32.8, 22)):
        m.box(x, -41, 0, length, 4.2, .85, CONCRETE, top="675f4c", bottom=False)
        for i in range(7 if m.detail else 3):
            t = (i+.5)/(7 if m.detail else 3)-.5
            m.ellipsoid(x+t*(length-2), -41+(i % 2)*.7, 1.15, 1.5, 1.25, .75, green, 7 if m.detail else 5, 4 if m.detail else 3)
    for x, tint in ((-30.2, "c8473d"), (-26.6, "b94a40")):
        m.column(x, -42.2, .85, .075, 11.2, WHITE, 6 if m.detail else 3)
        for a, b in (((x+.1, -42.2), (x+1.9, -42.55)),):
            for p, q in ((a, b), (b, a)):
                m.quad((*p, 10.4), (*q, 10.4), (*q, 11.7), (*p, 11.7), washed(tint))


def duct(m, path, r, tint=DUCT):
    m.rail(path, r, tint, 8 if m.detail else 4)


def roofscape(m):
    top = SLAB-1
    # The tall penthouse sets the surveyed maximum. A lean-to runs beside it.
    house = [(6.6, -33.5), (23.6, -33.5), (23.6, -27.8), (27.6, -27.8), (27.6, -21.9), (6.6, -21.9)]
    m.prism(house, top, 81.7, "c9c8c2", cap="d6d5cf")
    m.sides([(27.6, -21.9), (6.6, -21.9), (6.6, -18.6), (27.6, -18.6)][::-1], top,
            [(27.6, -21.9), (6.6, -21.9), (6.6, -21.8), (27.6, -21.8)][::-1], 80.4, standing_seam("7d8180"))
    m.box(-.45, -11.4, LINK, 9.5, 9.4, 5, "c9c8c2", top="d6d5cf", bottom=False)
    m.box(-22.5, -25.5, top+.5, 14.5, 7.5, 3, WHITE, bottom=False)
    duct(m, [(-15.3, -26, top+2), (-8, -26, top+2), (-8, -31.5, top+2), (-3, -31.5, top+2)], .75)
    duct(m, [(-15.3, -23.5, top+1.7), (-4, -23.5, top+1.7), (-1, -21, top+1.7)], .6)
    # Link and west wing plant.
    m.box(-7.5, 24, WING-.7, 14.5, 6, 3, WHITE, bottom=False)
    duct(m, [(-10, 15, LINK+1.8), (-10, 0, LINK+1.8), (-7, -5, LINK+1.8)], .85)
    duct(m, [(7, 13, LINK+1.8), (7, 1, LINK+1.8), (-3, 1, LINK+1.8), (-3, 13, LINK+1.8), (-10, 13, LINK+1.8)], .8)
    # Raised north-west block over the west wing.
    block = [(17.5, 18.9), (41.3, 18.8), (41.3, 35.5), (32.6, 35.5), (32.6, 37.3), (17.5, 37.3)]
    m.prism(block, WING-1, 78.6, CONCRETE, cap="77756f")
    for x, y, r in ((36, 31, 1), (33, 33, 1), (32, 24, .7), (24, 26, .5)):
        m.column(x, y, 78.6, r, 1.1, WHITE, 12 if m.detail else 6)
    # Large air handlers and swept ducts at the bottom of the light courts.
    for x, y, z, w, d in ((-29, 8.5, COURT_S-1, 14, 11), (23.5, 9.5, COURT_N-1, 10.5, 7)):
        m.box(x, y, z, w, d, 3.8, DUCT if x > 0 else WHITE, bottom=False)
    z = COURT_N+1.4
    duct(m, [(18, 14, z), (15.6, 11, z), (15.6, 2, z), (18, -1, z), (27, -1, z), (30, 2, z), (39, 1, z), (41, -3, z)], .85)
    z = COURT_S+1.4
    duct(m, [(-22, 11, z), (-16.5, 11, z), (-15.2, 7, z), (-15.2, -3, z), (-20, -5, z)], .95)
    # Steel sun screen beyond the Murray Street parapet.
    for y in (33.2, 36.8):
        m.beam((-42.5, y, WING+1.1), (15.5, y, WING+1.1), .17, WHITE, 4)
    for i in range(30 if m.detail else 8):
        x = -42.3+i*(57.6/(29 if m.detail else 7))
        m.beam((x, 33.2, WING+1.1), (x, 37, WING+1.1), .13, WHITE, 4)
        if m.detail and i % 4 == 0:
            m.beam((x, 33.2, WING-1), (x, 33.2, WING+1.1), .12, WHITE, 4)
    if m.detail:
        for i in range(6):
            m.box(-6.5+i*1.9, -13.8, LINK+5, 1.2, 1.2, .5, LOUVRE, bottom=False)
        for x in (4, 1, -2):
            m.column(x, -19.2, top, .35, 2.4, DUCT, 8)
        duct(m, [(40, -12.5, top+.35), (30, -12.5, top+.35), (24, -15.5, top+.35), (-40, -15.5, top+.35)], .2, SHADE)
        for x, y in ((-36, 21), (-31, 22), (-25, 30), (-20, 21), (4, 31), (10, 22)):
            m.box(x, y, WING-1, 1.8, 1.5, 1.4, DUCT, bottom=False)


def build(m):
    body(m)
    elevations(m)
    ground_floor(m)
    canopy(m)
    roofscape(m)
