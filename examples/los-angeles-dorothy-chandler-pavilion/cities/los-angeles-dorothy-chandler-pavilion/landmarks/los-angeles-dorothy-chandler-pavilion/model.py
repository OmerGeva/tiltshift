"""Dorothy Chandler Pavilion, the curved concert hall on the Music Center plaza.

Local +X faces the plaza, -Y faces Grand Avenue. Zero is the entry terrace.
The plan is a lens cut square at both ends, so one offset arc family serves
the eave, colonnade and glass.
"""
from math import asin, atan2, cos, pi, sin, sqrt
from art import ashlar, glass, glow, metal, warm, washed

EAVE = 54.48, 29.98, 12.85   # half length, half end width, bulge
DRUM = 33.97, 27.48, 5.32
COLUMNS = 4.6                # column axis, inside the roof edge
END_BAYS, SIDE_BAYS = 7, 14


def arc(shape, inset, x):
    """Half width of the plan at x, after moving the curve inward."""
    hx, hy, bulge = shape
    r = (hx*hx+bulge*bulge)/(2*bulge)
    return hy+bulge-r+sqrt((r-inset)**2-x*x)


def nodes(shape, inset, plaza, street):
    """Points along one side. Interior nodes stay on the column radii."""
    hx, hy, bulge = shape
    r = (hx*hx+bulge*bulge)/(2*bulge)
    end = asin((hx-COLUMNS)/(r-COLUMNS)) if shape is EAVE else asin((hx-inset)/(r-inset))
    xs = [(r-inset)*sin(end*(2*i/SIDE_BAYS-1)) for i in range(SIDE_BAYS+1)]
    xs[0], xs[-1] = -hx+street, hx-plaza
    return xs


def lens(shape, inset, plaza=None, street=None):
    """Counterclockwise outline, Grand Avenue side first."""
    xs = nodes(shape, inset, inset if plaza is None else plaza, inset if street is None else street)
    return ([(round(x, 3), round(-arc(shape, inset, x), 3)) for x in xs] +
            [(round(x, 3), round(arc(shape, inset, x), 3)) for x in xs[::-1]])


FOOT = lens(EAVE, 3.2)
PLACE = dict(name="Dorothy Chandler Pavilion", at=[-118.248897705, 34.056593197],
             group="attraction", angle=52.21, view=[0, 0, 13, 17.05, 60, -106],
             detail=70, replace=[FOOT],
             lot=dict(ground=lens(EAVE, -1), surface="plaza"))

CONCRETE = "ded7c8"
BRIGHT = "ebe5d8"
SHADE = "c0b8a8"
SHAFT = washed("e0d3ba")
GRANITE = ashlar("45474a")
DECK = "b9b6ac"
ROOF = "aaa89f"
GLASS = glass("2f3b45")
DOOR = glass("394650")
BRONZE = metal("77705f")
DARK = metal("4b4a46")
ROOM = warm("8d7a59")
FOYER = warm("a78d60")
CRYSTAL = glow("ffe7b4")


def band(m, outer, inner, z, top, tint, cap=None):
    """A hollow ring with one owner for each visible face."""
    m.sides(outer, z, outer, top, tint)
    m.sides(inner[::-1], z, inner[::-1], top, tint)
    for (a, b), (c, d) in zip(zip(outer, outer[1:]+outer[:1]), zip(inner, inner[1:]+inner[:1])):
        m.quad((*a, top), (*b, top), (*d, top), (*c, top), cap or tint)


def columns():
    """Axis points and the direction in which each fluted face looks."""
    xs = nodes(EAVE, COLUMNS, COLUMNS, COLUMNS)
    r = (EAVE[0]**2+EAVE[2]**2)/(2*EAVE[2])
    for i, x in enumerate(xs):
        y, turn = arc(EAVE, COLUMNS, x), asin(x/(r-COLUMNS))
        if i == 0:
            turn = -pi/4
        elif i == SIDE_BAYS:
            turn = pi/4
        yield x, -y, turn
        yield x, y, pi-turn
    half = arc(EAVE, COLUMNS, xs[-1])
    for i in range(1, END_BAYS):
        y = half*(2*i/END_BAYS-1)
        yield xs[-1], y, pi/2
        yield xs[0], y, -pi/2


def colonnade(m):
    # A deep vertical flute divides the outward face of the tapering shaft.
    fluted = [(-.78, -.86), (-.24, -.86), (-.17, -.5), (.17, -.5),
              (.24, -.86), (.78, -.86), (.78, .8), (-.78, .8)]
    plain = [(-.78, -.86), (.78, -.86), (.78, .8), (-.78, .8)]
    for x, y, a in columns():
        def ring(k):
            return [(x+k*(u*cos(a)-v*sin(a)), y+k*(u*sin(a)+v*cos(a)))
                    for u, v in (fluted if m.detail else plain)]
        m.prism(ring(1.07), .3, 26.55, SHAFT, cap=False, roof=ring(.86))


def glazing(m):
    """Tall staggered bronze frames. The same rooms stay lit at both scales."""
    ring = lens(EAVE, 7.1, 10.1, 7.1)
    m.sides(ring, 7.9, ring, 26.5, GLASS)
    n = SIDE_BAYS+1
    half = arc(EAVE, COLUMNS, EAVE[0]-COLUMNS)
    rows = [8.35, 11.4, 14.45, 17.5, 20.55, 23.6]
    bays = [(0, i, m.wall(ring[i], ring[i+1])) for i in range(SIDE_BAYS)]
    bays += [(1, i, m.wall(ring[n+i], ring[n+i+1])) for i in range(SIDE_BAYS)]
    for side, a, b in ((2, ring[n-1], ring[n]), (3, ring[-1], ring[0])):
        s = 1 if side == 2 else -1
        ys = [half*(2*i/END_BAYS-1)*s for i in range(END_BAYS+1)]
        limit = abs(a[1])
        ys[0], ys[-1] = -limit*s, limit*s
        bays += [(side, i, m.wall((a[0], ys[i]), (a[0], ys[i+1]))) for i in range(END_BAYS)]
    for side, i, wall in bays:
        w = wall.length/4
        plaza = side == 2 and 0 < i < END_BAYS-1
        for c in range(4):
            for r in range(5):
                k = (side*17+i*29+c*11+r*7+i*c*5+r*i*3) % 31
                foyer = plaza and r < 4 and k < 17
                if foyer or k < 3:
                    wall.panel((c+.5)*w, rows[r]+.12, w-.22, 2.75, FOYER if foyer else ROOM, .06)
        if plaza and i in (2, 3, 4):
            s = wall.length/2
            for z, wide, high in ((12.9, .95, 1.1), (14.0, .62, 2.2), (16.2, .28, 1.5)):
                wall.panel(s, z, wide, high, CRYSTAL, .16)
        if not m.detail:
            continue
        for c in range(4):
            wall.panel(c*w+.05, 7.9, .13, 18.6, BRONZE, .12)
            for r in range(6):
                # Alternate lights step half a row, as on the real screens.
                z = rows[r]+(1.35 if (c+i) % 2 and 0 < r else 0)
                wall.panel((c+.5)*w, z, w-.1, .12, BRONZE, .1)


def entrance(m):
    ring = lens(EAVE, 8.4, 11.4, 8.4)
    m.sides(ring, .3, ring, 7.9, GRANITE)
    n = SIDE_BAYS+1
    half = arc(EAVE, COLUMNS, EAVE[0]-COLUMNS)
    face = m.wall((ring[n-1][0], -half), (ring[n-1][0], half))
    bay = face.length/END_BAYS
    for i in range(1, END_BAYS-1):
        s = (i+.5)*bay
        face.panel(s, .35, bay-1.5, 5.3, DOOR, .06)
        for c in range(4):
            if (i*3+c) % 4 < 2:
                face.panel(s+(c-1.5)*1.5, .45, 1.28, 2.9, FOYER, .1)
        if m.detail:
            for c in range(5):
                face.panel(s+(c-2)*1.5, .35, .11, 5.3, BRONZE, .15)
            face.panel(s, 3.45, bay-1.5, .16, BRONZE, .16)
    # Lower foyers and service openings below the curved balconies.
    for start in (0, n):
        for i in range(1, SIDE_BAYS-1):
            wall = m.wall(ring[start+i], ring[start+i+1])
            if i % 4 == 1:
                continue
            wall.panel(wall.length/2, .8, wall.length-1.9, 4.4, DOOR, .06)
            for c in range(3):
                if (start+i*5+c*3) % 11 < 2:
                    wall.panel(wall.length/2+(c-1)*1.75, .95, 1.5, 4.1, ROOM, .1)
            if m.detail:
                for c in (-1.5, -.5, .5, 1.5):
                    wall.panel(wall.length/2+c*1.75, .8, .11, 4.4, BRONZE, .15)


def crown(m):
    beam = lens(EAVE, COLUMNS-.35)
    eave = lens(EAVE, 0)
    m.sides(beam, 26.55, beam, 28.05, SHAFT)
    m.sides(beam, 28.05, eave, 29.05, SHADE)
    m.sides(eave, 29.05, eave, 29.95, BRIGHT)
    # The gravel deck dips a little behind the pale roof edge.
    lip = lens(EAVE, .55)
    foot = lens(DRUM, -1.25)
    m.sides(eave, 29.95, lip, 29.95, BRIGHT)
    m.cap(lip, 29.9, DECK, holes=(foot[::-1],))
    top, inner = lens(DRUM, 0), lens(DRUM, .55)
    m.sides(foot, 29.9, top, 33.38, CONCRETE)
    m.sides(top, 33.38, inner, 33.4, BRIGHT)
    # Upper roof rises 35 cm to its middle.
    middle = [(x*.45, y*.45) for x, y in inner]
    m.sides(inner, 33.4, middle, 33.75, ROOF)
    m.cap(middle, 33.75, ROOF)
    if m.detail:
        # Joints in the pale fascia follow the structural bays.
        for wall in m.walls(eave):
            count = max(1, round(wall.length/3.8))
            for i in range(count):
                wall.panel((i+.5)*wall.length/count, 29.1, .07, .8, SHADE, .03)


def rooftop(m):
    # Two enclosed stair wells and the open equipment frame seen by the survey.
    for y in (-28.05, 28.05):
        m.box(-6.35, y, 33.36, 3.3, 1.55, .28, BRIGHT, bottom=False)
        m.quad((-7.72, y-.5, 33.66), (-4.98, y-.5, 33.66), (-4.98, y+.5, 33.66), (-7.72, y+.5, 33.66), DARK)
        if m.detail:
            for i in range(5):
                m.box(-7.35+i*.5, y, 33.66, .12, .94, .04, SHADE, bottom=False)
    m.box(-8.6, -36.75, 29.9, 3.4, 3.5, 1.85, metal("a5a69f"), bottom=False)
    for x in (-10.5, -6.75):
        m.box(x, -36.75, 32.05, .2, 4.2, .2, DARK)
    for y in (-38.8, -34.75):
        m.box(-8.6, y, 32.05, 3.9, .2, .2, DARK)
    if m.detail:
        for x in (-10.5, -6.75):
            for y in (-38.8, -34.75):
                m.box(x, y, 29.9, .18, .18, 2.2, DARK, bottom=False)
        for i in range(4):
            m.box(-9.8+i*.8, -36.75, 31.75, .4, 2.9, .09, DARK, bottom=False)
    # Paired floodlights stand along the roof edge.
    spots = [(s*53.4, y) for s in (-1, 1) for y in (-22, -7.5, 7.5, 22)]
    spots += [(x, s*(arc(EAVE, 1.1, x))) for s in (-1, 1) for x in (-34, -12, 12, 34)]
    for x, y in spots:
        a = atan2(y, x)
        m.box(x, y, 30.45, .5, 1.1, .45, DARK, a)
        if m.detail:
            m.box(x, y, 29.9, .14, .14, .55, DARK, bottom=False)


def build(m):
    base = lens(EAVE, 3.2)
    m.prism(base, 0, .3, CONCRETE, SHADE)
    entrance(m)
    # Concrete balcony front passes just behind the outer column faces.
    front, back = lens(EAVE, COLUMNS), lens(EAVE, COLUMNS+.45)
    glass_line = lens(EAVE, 7.1, 10.1, 7.1)
    band(m, front, back, 6.3, 8.85, CONCRETE, BRIGHT)
    for a, b, c, d in zip(back, back[1:]+back[:1], glass_line[1:]+glass_line[:1], glass_line):
        m.quad((*a, 7.92), (*b, 7.92), (*c, 7.92), (*d, 7.92), SHADE)
    glazing(m)
    colonnade(m)
    crown(m)
    rooftop(m)
    # Soft uplight under the canopy and pools at the plaza doors.
    for i, (x, y, a) in enumerate(columns()):
        if i % 2 == 0:
            m.light(x+1.5*sin(a), y-1.5*cos(a), 24.8, 5.2, "ffd6a0")
    for y in (-15.5, 0, 15.5):
        m.light(46, y, 4.3, 7.5, "ffd092")
