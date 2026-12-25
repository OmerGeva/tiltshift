"""Four Seasons Centre for the Performing Arts, Toronto, opened in 2006.

University Avenue is on -X, Queen Street on +Y, York Street on +X and Richmond
Street on -Y. Plan lines follow the City's 3D Massing record 2926. The stage
tower height is from that record. Lower roof heights are estimates.
"""
from art import (brick, clear_glass, floodlit, glass, lit, metal,
                 standing_seam, warm)

OUTLINE = [[-52.3, -31.3], [-45.4, -31.3], [-45.4, -33.1], [-40.6, -33.1],
           [-40.6, -34.1], [51.7, -34.1], [51.7, 30.7], [4, 30.8], [4, 32.9],
           [-38.7, 32.9], [-38.7, 29.4], [-40.5, 29.4], [-40.5, 13.8],
           [-52.3, 13.8]]

PLACE = dict(
    name="Four Seasons Centre",
    at=[-79.38549082, 43.65066723],
    angle=16.7,
    group="attraction",
    view=[-6, 0, 11, 18.1, 58, 118],
    detail=70,
    replace=[OUTLINE],
    lot=dict(ground=[-53.4, -35.2, 52.8, 34], surface="plaza"),
)

BRICK = brick("75736f")
COPING = metal("3a3d43")
ROOF = "c6c3bb"
GRAVEL = "aaa59b"
DRUM = standing_seam("a9b3b8")
RIB = metal("8b969c")
STEEL = metal("a7aeb0")
DARK = metal("2d3136")
CLEAR = clear_glass("a9cfd3")
PANE = glass("46585f")
ROOM = warm("46585f")
BEECH = floodlit("bd8c55")
LAMPLIT = warm("bd8c55")             # the same beech by day, lit at night
SLAB = "ddd6c8"
FLOOR = "b98d5c"
PAVING = "a5a39e"
SIGN = "d9dad8"

LOW, SIGNWALL, ROOFLINE, CREST = 14.0, 15.2, 19.0, 21.5
STRIP, HALL, HOUSE, TOWER = 20.0, 25.2, 30.2, 39.4

# Simplified from the surveyed curve of the auditorium roof.
CURVE = [(5.6, 6), (0.6, 6.6), (-5.2, 7.8), (-11.5, 8.5), (-18, 8.75), (-24.7, 8.7),
         (-27.7, 8.2), (-30.1, 7), (-31.9, 5), (-33, 2.2), (-33.7, -1.2), (-34, -5.4),
         (-34, -9.6), (-33.7, -13.5), (-32.9, -17), (-31.6, -19.7), (-30.1, -21.2),
         (-27.7, -22.4), (-24.7, -22.9), (-18, -22.9), (-11.5, -22.6), (-5.2, -21.8),
         (0.6, -20.8), (5.6, -20.2)]


def rect(w, s, e, n):
    return [(w, s), (e, s), (e, n), (w, n)]


def inset(ring, d):
    """Inner ring of a right-angled counterclockwise outline."""
    out = []
    for i, (x, y) in enumerate(ring):
        nx = ny = 0
        for (a, b), (c, e) in ((ring[i-1], ring[i]), (ring[i], ring[(i+1) % len(ring)])):
            if abs(c-a) > abs(e-b):
                ny = d if c > a else -d
            else:
                nx = -d if e > b else d
        out.append((x+nx, y+ny))
    return out


def block(m, ring, z, top, roof=ROOF, deck=.5):
    """Brick volume with a coping around a slightly sunken roof."""
    m.prism(ring, z, top, BRICK, cap=False)
    inner = inset(ring, .4)
    m.cap(ring, top, COPING, [inner])
    m.sides(inner[::-1], top-deck, inner[::-1], top, BRICK)
    m.cap(inner, top-deck, roof)


def stage_and_hall(m):
    block(m, [(-40.6, -34.1), (-33, -34.1), (-33, -27.7), (5.6, -27.7), (5.6, 14), (-40.6, 14)],
          0, HALL)
    block(m, rect(5.6, -27.7, 24.6, 14), 0, TOWER)
    block(m, rect(-33, -34.1, 24.6, -27.7), 0, STRIP)
    m.prism(CURVE, HALL-.5, HOUSE, DRUM, cap=False)
    m.cap(CURVE, HOUSE-.05, ROOF)
    rim = CURVE
    m.rail([(x, y, HOUSE) for x, y in rim], .22, STEEL, 4)
    if m.detail:
        for (a, b), (c, d) in zip(rim, rim[1:]):
            n = max(1, round(((c-a)**2+(d-b)**2)**.5/1.6))
            for i in range(n):
                x, y = a+(c-a)*i/n, b+(d-b)*i/n
                m.beam((x, y, HALL-.4), (x, y, HOUSE), .09, RIB, 3)
        m.box(-14, 3.2, HOUSE-.05, 1.2, 1.2, .5, "a45a4a", bottom=False)
        m.box(8, 11.5, TOWER-.5, 1.5, 1.5, .5, "a45a4a", bottom=False)
        for x, y, h in ((-37, 11.7, .9), (-10, -25.6, .8), (2.2, 11.2, 1.1)):
            m.box(x, y, HALL-.5, 1.1, 1.1, h, STEEL, bottom=False)
    # Sloped skylight between the house and the foyer.
    west = [(-38.9, y) for y in (6, 2.2, -1.2, -5.4, -9.6, -13.5, -17, -21)]
    east = [(-32.7, 5), (-33.2, 2.2), (-33.85, -1.2), (-34.1, -5.4), (-34.1, -9.6), (-33.85, -13.5),
            (-33.05, -17), (-31.4, -21)]
    for i in range(7):
        (a, b), (c, d) = west[i], west[i+1]
        (e, f), (g, h) = east[i+1], east[i]
        m.quad((a, b, HALL+.05), (c, d, HALL+.05), (e, f, HALL+1.2), (g, h, HALL+1.2), glass("435754"))
    for p, q in zip(west, east):
        m.beam((*p, HALL+.1), (*q, HALL+1.25), .1, STEEL, 4)
    m.quad((-32.7, 5, HALL-.5), (-38.9, 6, HALL-.5), (-38.9, 6, HALL+.05), (-32.7, 5, HALL+1.2), STEEL)
    m.quad((-38.9, -21, HALL-.5), (-31.4, -21, HALL-.5), (-31.4, -21, HALL+1.2), (-38.9, -21, HALL+.05), STEEL)
    m.quad((-38.9, 6, HALL-.5), (-38.9, -21, HALL-.5), (-38.9, -21, HALL+.05), (-38.9, 6, HALL+.05), STEEL)
    # Survey part against the north wall: a louvred air unit.
    m.box(-29.8, 15.2, LOW-.5, 4.8, 2.4, 3.6, STEEL, bottom=False)
    if m.detail:
        for i in range(6):
            m.box(-29.8, 16.45, LOW+.1+i*.48, 4.5, .1, .16, RIB)


def city_room(m):
    """The glazed foyer on University Avenue."""
    x0, x1, s, n = -52.3, -40.6, -31.3, 13.8
    inner = x1-.12
    # Beech screen on the hall wall, broken by floors, stairs and columns.
    m.quad((inner, n-.2, .1), (inner, -33, .1), (inner, -33, 18.2), (inner, n-.2, 18.2), BEECH)
    if m.detail:
        for i in range(17):
            m.box(inner-.08, -9.6, .9+i*1.02, .1, 46.6, .13, "8d6236", bottom=False)
    lamplit(m, m.wall((inner, n-.2), (inner, -33)), (.5, 4.8, 9.8, 14.6), 10, 3.1)
    for z in (4.4, 9.4, 14.2):
        m.box(-45.2, -9.5, z-.4, 9, 45.4, .4, SLAB, top=FLOOR)
    m.cap(rect(x0+.5, s+.4, inner, n-.1), .12, FLOOR)
    # Pools of light on the open floors, brighter near the glass.
    for f, z in enumerate((.12, 4.4, 9.4, 14.2)):
        for i in range(10):
            if (i*3+f*5) % 7 in (0, 2, 3, 5):
                y = n-(i+.5)*4.51
                m.cap(rect(-49.3, y-1.6, -46.2, y+1.6), z+.05, LAMPLIT)
    # Low brick base and terrace edge.
    m.box(x0+.2, (s+n)/2, 0, .45, n-s, .9, BRICK, bottom=False)
    m.box((x0-45.4)/2, s+.2, 0, -45.4-x0, .4, .9, BRICK, bottom=False)
    # Open stairs climb to the south behind the glass.
    steps = 12 if m.detail else 5
    for y, z, run, rise, x, w, tint in ((3, 0, 15, 4.4, -50.4, 1.4, STEEL),
                                        (1, 9.4, 17, 4.8, -48, 5.5, "6c5a4b")):
        for i in range(steps):
            m.box(x, y-run*(i+.5)/steps, z+rise*i/steps, w, run/steps, rise/steps+.25, tint)
    if m.detail:
        m.beam((-51.1, 3, 1.2), (-51.1, -12, 5.6), .05, STEEL, 4)
        m.beam((-50.8, 1, 10.6), (-50.8, -16, 15.4), .05, STEEL, 4)
    for i in range(6):
        m.column(-50.6, s+.6+i*(n-s-1.2)/5, 0, .3, 18.2, "c9c6bd", 8 if m.detail else 5, cap=False)
    # Roof slab carries on north as the entrance canopy.
    roof = [(-51.9, s), (-45.4, s), (-45.4, -33.1), (x1, -33.1), (x1, 16.9), (-51.3, 16.9), (-51.9, 13.8)]
    m.prism(roof, 18.2, ROOFLINE, STEEL, cap=ROOF)
    m.cap(roof[::-1], 18.2, STEEL)
    for x in (-49.6, -46.2, -42.8):
        for y in (14.9, 16.2):
            m.box(x, y, 18.1, .5, .28, .08, lit("ffe6b8"))
    # Hung glass. The west sheet rises past the roof.
    m.quad((x0, n, .9), (x0, s, .9), (x0, s, CREST), (x0, n, CREST), CLEAR)
    m.quad((x1, n, 4.3), (x0, n, 4.3), (x0, n, 18.2), (x1, n, 18.2), CLEAR)
    m.quad((x0, s, .9), (-45.4, s, .9), (-45.4, s, 18.2), (x0, s, 18.2), CLEAR)
    m.box(-43, -33, 0, 4.8, .25, 18.2, BRICK, top=False)
    m.box(-45.3, -32.2, 0, .25, 1.8, 18.2, BRICK, top=False)
    for z in [4.6+2.8*i for i in range(6)] + [CREST-.08]:
        m.box(x0-.1, (s+n)/2, z, .4 if m.detail else .3, n-s, .13, DARK)
        if z < 18:
            m.box((x0+x1)/2, n+.08, z, x1-x0, .25, .13, DARK)
            m.box((x0-45.4)/2, s-.08, z, -45.4-x0, .25, .13, DARK)
    for i in range(11):
        y = s+i*(n-s)/10
        m.box(x0-.06, y, .9, .13, .1, CREST-.9, DARK, top=False, bottom=False)
        if m.detail and i < 10:
            m.box(x0-.06, y+(n-s)/20, .9, .12, .08, 3.7, DARK, top=False, bottom=False)
    for x in (-48.4, -44.5):
        m.box(x, n+.06, 4.3, .12, .12, 13.9, DARK, top=False, bottom=False)
    # Doors under a glass and steel canopy.
    m.box(-45.8, 15.6, 4.05, 10.6, 3.6, .18, STEEL)
    m.quad((x1, n, .1), (x0, n, .1), (x0, n, 4.05), (x1, n, 4.05), PANE)
    for i in range(6):
        x = -51.2+i*2
        m.box(x, n+.1, .1, .14, .14, 3.95, DARK, bottom=False)
        if i % 2:
            m.quad((x+1.8, n+.07, .3), (x+.2, n+.07, .3), (x+.2, n+.07, 2.8), (x+1.8, n+.07, 2.8), ROOM)
    if m.detail:
        for x in (-50.6, -47.4, -44.2, -41.2):
            m.beam((x, 13.9, 5.6), (x, 17.2, 4.25), .06, STEEL, 4)
    m.light(-46, 15.6, 3.2, 9, "ffc98a")


def lamplit(m, wall, floors, bays, h):
    """Separate pools of light on the beech, leaving dark bays between them."""
    step = wall.length/bays
    for f, z in enumerate(floors):
        for i in range(bays):
            if (i*3+f*5) % 7 in (0, 2, 3, 5):
                wall.panel((i+.5)*step, z, step*.72, h, LAMPLIT, .03)


def queen_street(m):
    """Glass bar, blank sign wall and the brick wing towards York Street."""
    w, e, n = -38.5, 4, 32.9
    m.prism(rect(-38.7, 14, e, 28.6), 0, LOW-.6, BRICK, cap=False)
    m.quad((e-.4, 28.7, .1), (-37, 28.7, .1), (-37, 28.7, LOW-.6), (e-.4, 28.7, LOW-.6), BEECH)
    m.cap(rect(w+.2, 28.7, e-.4, n-.2), .12, FLOOR)
    lamplit(m, m.wall((e-.4, 28.7), (-37, 28.7)), (4.9, 9.5), 11, 3)
    for z in (4.6, 9.2):
        m.box((w+e)/2, 30.4, z-.35, e-w-.6, 3.4, .35, SLAB, top=FLOOR)
    m.box((w+e)/2, 23.4, LOW-.6, e-w, 18.8, .6, STEEL, top=ROOF)
    m.box(e-.2, 30.9, 0, .4, 4, LOW-.6, BRICK, top=False)
    m.quad((e, n, .4), (w, n, .4), (w, n, LOW+.9), (e, n, LOW+.9), CLEAR)
    m.quad((w, n, .4), (w, 29.5, .4), (w, 29.5, LOW-.6), (w, n, LOW-.6), CLEAR)
    m.box((w+e)/2, n, 0, e-w, .3, .4, BRICK, bottom=False)
    for z in (3.6, 6.4, 9.0, 11.6, LOW+.8):
        m.box((w+e)/2, n+.08, z, e-w, .3, .12, DARK)
        if z < LOW:
            m.box(w-.08, 31.2, z, .25, 3.4, .12, DARK)
    for i in range(12):
        x = w+i*(e-w)/11
        m.box(x, n+.06, .4, .12, .12, LOW+.4, DARK, top=False, bottom=False)
        if i % 2 == 0 and m.detail:
            m.column(min(x+.8, e-.7), 31.7, 0, .2, LOW-.6, "c9c6bd", 6, cap=False)
    # Shopfront backs at street level, some closed for the night.
    for i in range(11):
        if i not in (2, 6, 9):
            m.box(w+(i+.5)*(e-w)/11, 29.4, .1, 3, .3, 2.9, "5b564f", bottom=False)

    block(m, rect(-40.5, 16.9, -37.4, 29.4), 0, SIGNWALL)
    face = m.wall((-40.5, 29.4), (-40.5, 16.9))
    face.box(6.4, 5.6, 5.6, .24, 5.2, DARK, .1)
    face.panel(6.4, 5.8, 5.2, 4.8, SIGN, .25)
    face.panel(6.6, .5, 9.2, 3.1, DARK, .05)
    for i in range(4):
        face.panel(3.2+i*2.27, .7, 2.05, 2.6, ROOM if i in (1, 2) else PANE, .1)
    # Dark link behind the doors.
    m.box(-39.6, 15.4, 0, 1.8, 2.9, LOW-.6, PANE, top=ROOF, bottom=False)
    # Terrace wall at the corner.
    m.box(-46.4, 25.2, 0, .5, 11.5, .9, BRICK, top=COPING, bottom=False)
    m.box(-43.6, 30.8, 0, 6.1, .5, .9, BRICK, top=COPING, bottom=False)

    block(m, [(4, 14), (39.7, 14), (39.7, 10.1), (51.7, 10.1), (51.7, 30.7), (4, 30.7)], 0, LOW)
    block(m, rect(5.6, 14.05, 24.6, 28.9), LOW-.5, SIGNWALL)
    q = m.wall((51.7, 30.7), (4, 30.7))
    for i, x in enumerate((14.4, 18.5, 22.6, 26.7)):        # surveyed recesses
        q.panel(51.7-x, .9, 2.6, 2.5, ROOM if i == 1 else PANE, .06)
    q.panel(51.7-34.6, .1, 3.1, 3, DARK, .06)
    ribbon(m, q, 5.8, 3, 44, 14, {2, 3, 9})
    ribbon(m, q, 9.7, 3, 44, 14, {5, 11})


def ribbon(m, wall, z, a, b, n, occupied):
    """A long window strip, mostly dark, with a few rooms in use."""
    wall.panel((a+b)/2, z, b-a, 1.5, PANE, .06)
    step = (b-a)/n
    for i in range(n):
        if i in occupied:
            wall.panel(a+(i+.5)*step, z+.08, step-.25, 1.34, ROOM, .1)
    if m.detail:
        for i in range(n+1):
            wall.box(a+i*step, z, .09, .1, 1.5, DARK, .1)
        wall.box((a+b)/2, z-.15, b-a+.2, .2, .15, COPING, .08)


def east_and_south(m):
    block(m, rect(24.6, -22.4, 39.7, 14), 0, 16.5, GRAVEL)
    block(m, rect(39.7, -1.7, 51.7, 10.1), 0, SIGNWALL)
    # Cooling plant sits low behind the Richmond Street wall.
    block(m, rect(24.6, -34.1, 40.7, -22.4), 0, LOW, GRAVEL, 2.4)
    for x in (31.6, 35.8):
        m.box(x, -28.2, LOW-2.4, 3.4, 5, 2.6, STEEL, bottom=False)
        for y in (-29.5, -26.9):
            m.column(x, y, LOW+.2, 1.05, .35, DARK, 12 if m.detail else 6)
    if m.detail:
        for y in (-32, -24.4):
            m.beam((28.6, y, LOW+.6), (39.4, y, LOW+.6), .12, STEEL, 4)
            for x in (28.6, 34, 39.4):
                m.beam((x, y, LOW-2.4), (x, y, LOW+.6), .12, STEEL, 4)
        m.beam((26.4, -31, LOW-1.6), (26.4, -23.6, LOW-1.6), .28, STEEL, 6)
        m.beam((26.4, -28, LOW-1.6), (30, -28, LOW-1.6), .28, STEEL, 6)
    # Loading yard off Richmond Street, open to the sky.
    m.box(46.2, -17.9, 0, 11, 32.4, .1, "b9b4a8", bottom=False)
    m.box(51.5, -17.9, 0, .4, 32.4, 5, BRICK, top=COPING, bottom=False)
    m.box(49.2, -33.9, 0, 5, .4, 5, BRICK, top=COPING, bottom=False)
    dock = m.wall((39.7, -22.4), (39.7, -1.7))
    for s in (5, 10.2, 15.4):
        dock.panel(s, .3, 3.6, 4.2, "7d8285", .06)
    if m.detail:
        for i in range(12):
            m.box(41+i*.5, -33.9, .1, .08, .08, 3.2, DARK, bottom=False)
        m.box(43.7, -33.9, 3.2, 6, .1, .12, DARK)
    # Dressing room slots. Offsets follow recesses in the survey; the floors are estimated.
    south = m.wall((-40.6, -34.1), (40.7, -34.1))
    floors = ((5.2, (13.4, 17.6, 23.6, 28.1, 34.9, 56.2, 64)),
              (8.6, (9.2, 13.4, 14.9, 17.6, 19, 23.6, 28.1, 34.9, 41.2, 49.6, 56.2, 59.8, 61.6, 64)),
              (12, (13.4, 17.6, 23.6, 28.1, 34.9, 49.6)),
              (15.8, (9.2, 17.6, 19, 23.6, 28.1, 34.9, 41.2)))
    for f, (z, slots) in enumerate(floors):
        for i, x in enumerate(slots):
            s = x+.45-26+40.6
            south.panel(s, z, .9, 1.9 if z != 12 else 1.7, ROOM if (i*5+f*3) % 7 in (1, 4) else PANE, .05)
            if m.detail:
                south.box(s, z-.12, 1.05, .16, .12, COPING, .08)
    for a, b in ((-7, 4.2), (41.3, 50.9)):                  # surveyed recesses
        s = (a+b)/2-26+40.6
        south.panel(s, .1, b-a, 3.4, DARK, .05)
        south.panel(s, .3, 2.4, 2.6, ROOM, .1)
        south.box(s, 3.5, b-a, .6, .2, STEEL, .25)
    york = m.wall((51.7, 10.1), (51.7, 30.7))
    ribbon(m, york, 5.8, 1.5, 19, 6, {4})
    ribbon(m, york, 9.7, 1.5, 19, 6, {1, 2})
    ribbon(m, m.wall((51.7, -1.7), (51.7, 10.1)), 9.7, 1, 10.8, 3, set())


def build(m):
    m.cap(rect(-53.4, -35.2, 52.8, 34), .05, PAVING)
    stage_and_hall(m)
    city_room(m)
    queen_street(m)
    east_and_south(m)
