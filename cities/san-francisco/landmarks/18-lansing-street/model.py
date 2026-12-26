"""18 Lansing Street, the former Sorg printing house at First Street.

Local metres. +X runs northeast along Lansing Street to First Street and +Y
northwest along First Street. Heights are written as survey elevations and
lowered by BASE, the map's ground at the origin. See source.json.
"""
from math import cos, pi, sin
from zlib import crc32
from art import glass, metal, window, warm

BASE = 23.07
W, STEP, E = -20.4, -6.6, 17.55     # west end, roof step, First Street face
S, N = -13.05, 13.2                 # Lansing Street face, party wall
CORNER = 6.0                        # the ornate corner block starts here
GABLE = (-.7, 5.9)
ROOF, PARAPET = 44.7, 45.7
WING, WING_TOP = 39.85, 40.35
FOOT = 18.5                         # below the lowest pavement

PLACE = dict(name="18 Lansing Street", at=[-122.3938374, 37.7864078], angle=44.516,
             group="building", order=96, view=[0, -2, 11, 19.05, 54, 288], detail=60,
             anchor=[0, 0, 27],
             replace=[[(-19.6, -12.6), (17.9, -12.8), (18.1, 12.9), (-16.7, 12.9),
                       (-16.7, -.9), (-19.6, -.9)]])

STUCCO, DARK, SHADE = "96928b", "7b7a7b", "656568"
FRIEZE, TRIM, PALE = "6a7782", "aba9a2", "c6c6c0"
FRAME, BLACK = metal("bcc2c3"), metal("27292c")
DOOR, PENT, PENT_CAP = "92958f", "8e9192", "a3a6a5"
ROOF_TOP, WING_ROOF = "7f8386", "777b7e"
PANE = glass("3f5260")
COLUMNS = (0, .15, .5, .85, 1)      # narrow, wide, wide, narrow sash


def build(m):
    masses(m)
    lansing_street(m)
    first_street(m)
    rear(m)
    roof(m)


def block(m, x0, x1, y0, y1, z0, z1, tint, top=None):
    m.box((x0+x1)/2, (y0+y1)/2, z0-BASE, x1-x0, y1-y0, z1-z0, tint, top=top, bottom=False)


def masses(m):
    m.prism([(W, S), (STEP, S), (STEP, N), (-17.7, N), (-17.7, -3.9), (W, -3.9)],
            FOOT-BASE, WING-BASE, STUCCO, WING_ROOF)
    block(m, W, -17.7, -3.9, -.9, FOOT, 37.95, STUCCO, WING_ROOF)
    # The corner base stands behind its proud piers in the close view.
    inset = .32 if m.detail else 0
    m.prism([(STEP, S), (CORNER, S), (CORNER, S+inset), (E-inset, S+inset), (E-inset, N), (STEP, N)],
            FOOT-BASE, 35-BASE, STUCCO, False)
    block(m, STEP, E, S, N, 35, ROOF, STUCCO, ROOF_TOP)
    # Parapets, with the pale metal coping seen from the street.
    for x0, x1, y0, y1, z0, z1 in (
            (STEP, GABLE[0], S, S+.3, ROOF, PARAPET), (GABLE[1], E, S, S+.3, ROOF, PARAPET),
            (E-.3, E, S+.3, N, ROOF, PARAPET), (STEP, E-.3, N-.3, N, ROOF, 45.15),
            (W, STEP, S, S+.3, WING, WING_TOP), (W, W+.3, S+.3, -3.9, WING, WING_TOP),
            (-17.7, -17.4, -3.9, N, WING, WING_TOP)):
        block(m, x0, x1, y0, y1, z0, z1, STUCCO, PALE)


def lit_room(face, bay, floor):
    n = crc32(f"18-lansing/{face}/{bay}/{floor}".encode())
    if n % 100 >= 27:
        return None
    return (n >> 8) % 3, warm("5d6b70") if n >> 12 & 1 else window("536772")


def sash(m, wall, face, bay, floor, s, z0, z1, w, out=.05, cols=COLUMNS, rows=(0, .5, 1)):
    """One steel window. A lit loft shows through part of the glass only."""
    z, h = z0-BASE, z1-z0
    gap = 0 if m.detail else .1
    wall.panel(s, z, w, h, PANE, out+gap)
    room = lit_room(face, bay, floor)
    if room:
        i = min(room[0], len(cols)-2)
        a, b = cols[i], cols[i+1]
        wall.panel(s+w*((a+b)/2-.5), z+.08, w*(b-a)-.08, h-.16, room[1], out+gap*2.2+.02)
    if m.detail:
        for c in cols:
            wall.panel(s+(w-.09)*(c-.5), z, .09, h, FRAME, out+.05)
        for r in rows:
            wall.panel(s, z+(h-.08)*r, w, .08, FRAME, out+.06)


def arched_bay(m, wall, s, w, foot, head, spring=1.05):
    """Spandrel with rounded corners over a recessed bay. The wall is the outer face."""
    top, r = 35-BASE, spring
    z = head-BASE
    a, b = s-w/2, s+w/2
    wall.panel(s, z, w, top-z, DARK, 0)
    n = 5
    for corner, sign in ((a, 1), (b, -1)):
        arc = [(corner+sign*r*(1-sin(pi*i/2/n)), z-r*(1-cos(pi*i/2/n))) for i in range(n+1)]
        for p, q in zip(arc, arc[1:]):
            one, two, tip = wall.pt(*p), wall.pt(*q), wall.pt(corner, z)
            if sign > 0:
                m.tri(tip, two, one, DARK)
                m.quad(one, two, wall.pt(*q, -.32), wall.pt(*p, -.32), SHADE)
            else:
                m.tri(tip, one, two, DARK)
                m.quad(two, one, wall.pt(*p, -.32), wall.pt(*q, -.32), SHADE)
    x0, x1 = a+r, b-r
    m.quad(wall.pt(x0, z, -.32), wall.pt(x1, z, -.32), wall.pt(x1, z), wall.pt(x0, z), SHADE)


def corner_base(m, wall, face, bays, offset, street):
    """Two tall window levels per bay, between piers with pale feet."""
    edge = offset
    length = wall.length
    if m.detail:
        cuts = [offset]+[v for s, w in bays for v in (s-w/2, s+w/2)]+[length]
        for a, b in zip(cuts[::2], cuts[1::2]):
            wall.box((a+b)/2, FOOT-BASE, b-a, .32, 35-FOOT, DARK, -.16, top=False)
            wall.box((a+b)/2, street((a+b)/2)-BASE+.75, b-a+.1, .1, .42, PALE, .02)
        for s, w in bays:
            arched_bay(m, wall, s, w, 0, 34.55)
    else:
        wall.panel((edge+length)/2, FOOT-BASE, length-edge, 35-FOOT, DARK, .04)
    back = -.32 if m.detail else .04
    for i, (s, w) in enumerate(bays):
        wall.panel(s, FOOT-BASE, w, (34.55 if m.detail else 34.2)-FOOT, SHADE, back+.02+(0 if m.detail else .06))
        out = back+.07+(0 if m.detail else .07)
        sash(m, wall, face, i, 2, s, 31.35, 34.4, w-.35, out)
        low = 27.1 if face == "lansing" or i == 0 else 26.35
        sash(m, wall, face, i, 1, s, low, 29.65, w-.35, out, rows=(0, .27, 1))
        if m.detail:
            for z, h in ((31.12, .2), (29.72, .16), (29.95, .1)):
                wall.box(s, z-BASE, w, .16, h, TRIM, back+.08)


def cornice(m, wall, a, b):
    """Frieze and projecting moulding between the base and the plain upper floors."""
    s, w = (a+b)/2, b-a
    wall.panel(s, 34.95-BASE, w, .95, FRIEZE, .05 if m.detail else .1)
    wall.box(s, 34.78-BASE, w+.2, .28, .2, TRIM, .08)
    wall.box(s, 35.82-BASE, w+.5, .5, .42, TRIM, .2)
    if m.detail:
        wall.box(s, 35.66-BASE, w+.3, .32, .18, PALE, .12)
        n = round(w/.62)
        for i in range(n):
            wall.box(a+w*(i+.5)/n, 35.9-BASE, .3, .08, .24, PALE, .47)


def lansing_street(m):
    wall = m.wall((W, S), (E, S))
    x = lambda v: v-W
    street = lambda s: 25.9-(s/37.95)*2.85
    corner = [(x(9.05), 4.75), (x(14.45), 4.75)]
    corner_base(m, wall, "lansing", corner, x(CORNER), street)
    cornice(m, wall, x(CORNER), x(E))
    for i, (s, w) in enumerate(corner):
        sash(m, wall, "lansing", i, 3, s, 36.75, 39.75, 4.15)
        sash(m, wall, "lansing", i, 4, s, 41.15, 44.2, 4.15)
        z = street(s)
        wall.panel(s, z-.6-BASE, 4.1, 2.85, DOOR, -.2 if m.detail else .2)
        if m.detail:
            for k in (1, 2):
                wall.panel(s, z-.6+k*.95-BASE, 4.1, .05, SHADE, -.17)

    # The gabled entrance bay, one window narrower than its neighbours.
    s = x(sum(GABLE)/2)
    pair = (0, .5, 1)
    for floor, z0, z1 in ((2, 31.3, 34.2), (3, 36.6, 39.6), (4, 41.0, 44.0), (5, 45.25, 47.2)):
        sash(m, wall, "gable", 0, floor, s, z0, z1, 3.5, cols=pair)
    z = street(s)
    wall.panel(s, z-.5-BASE, 3.9, 29.3-z+.5, BLACK, .06 if m.detail else .14)
    if m.detail:
        # Horizontal bars and posts of the entrance gate, without lettering.
        for k in range(15):
            wall.panel(s, z+.2+k*.3-BASE, 3.7, .06, metal("4b4e51"), .1)
        for d in (-1.85, -.75, .75, 1.85):
            wall.box(s+d, z-.3-BASE, .1, .1, 29.4-z, BLACK, .14)
        for d in (-2.2, 2.2):
            wall.panel(s+d, z-.6-BASE, .3, 34.7-z, SHADE, .03)

    # Four plain bays climb west along Lansing Street.
    bays = [(-3.65, 3.7, 4), (-8.95, 3.2, 3), (-13.5, 3.2, 3), (-18.05, 3.2, 3)]
    for i, (c, w, top) in enumerate(bays):
        s = x(c)
        for floor, z0, z1 in ((2, 31.3, 34.1), (3, 36.35, 39.3), (4, 40.95, 44.0))[:top-1]:
            sash(m, wall, "west", i, floor, s, z0, z1, w)
        z = street(s)
        if i == 2:
            wall.panel(s, z-.6-BASE, 3.2, 3.1, DOOR, .05 if m.detail else .15)
        else:
            sash(m, wall, "west-low", i, 0, s-.5, 28.3, 29.2, .8, cols=(0, 1), rows=(0, 1))
        if m.detail:
            wall.box(s, 31.08-BASE, w+.25, .16, .18, TRIM, .06)
            wall.box(s+w/2+.6, 25-BASE, .55, .14, 9.6, STUCCO, .07)


def first_street(m):
    wall = m.wall((E, S), (E, N))
    street = lambda s: 23.03-.196*s
    pitch = wall.length/4
    bays = [(pitch*(i+.5), 5.0) for i in range(4)]
    corner_base(m, wall, "first", bays, 0, street)
    cornice(m, wall, 0, wall.length)
    for i, (s, w) in enumerate(bays):
        sash(m, wall, "first", i, 3, s, 36.75, 39.75, 4.6)
        sash(m, wall, "first", i, 4, s, 41.15, 44.2, 4.6)
        z = street(s)
        if i == 2:
            wall.panel(s, z-.7-BASE, 4.0, 3.5, DOOR, -.2 if m.detail else .2)
        if m.detail:
            wall.box(s, 25.85-BASE, w, .1, .16, PALE, -.22)
            if i != 2:
                wall.box(s, z+1.45-BASE, w, .1, .16, PALE, -.22)
            if i == 3:
                wall.panel(s-.6, 23.7-BASE, .7, 1.3, PANE, -.2)


def rear(m):
    """Court side of the west wing. No photograph shows it, so it stays plain."""
    wall = m.wall((-17.7, N), (-17.7, -.9))
    for i in range(3):
        for floor, z0 in ((2, 31.3), (3, 36.2)):
            sash(m, wall, "court", i, floor, 2.6+i*4.4, z0, z0+2.6, 2.6)


def roof(m):
    z = lambda v: v-BASE
    a, b = GABLE
    # Street gable in front of a flat-roofed loft.
    front = [(a, ROOF), (b, ROOF), (b, 47.65), ((a+b)/2, 48.42), (a, 47.75)]
    for y, flip in ((S, False), (S+.35, True)):
        p = [(x, y, z(h)) for x, h in front]
        for i in range(1, 4):
            m.tri(*((p[0], p[i+1], p[i]) if flip else (p[0], p[i], p[i+1])), STUCCO)
    for (x0, h0), (x1, h1) in zip(front[1:], front[2:]+front[:1]):
        m.quad((x0, S, z(h0)), (x0, S+.35, z(h0)), (x1, S+.35, z(h1)), (x1, S, z(h1)),
               PALE if x0 != x1 else STUCCO)
    block(m, a, b, S+.35, -6.3, ROOF, 47.46, PENT, PENT_CAP)
    # Roof rooms, each measured from the laser returns.
    block(m, 5.2, 11.5, -5.4, 5.0, ROOF, 47.45, PENT, PENT_CAP)
    block(m, STEP+.1, 6.75, 5.0, 12.85, ROOF, 47.52, PENT, PENT_CAP)
    block(m, -6.1, -.3, -5.7, -.7, ROOF, 47.5, PENT, PENT_CAP)
    block(m, 1.75, 6.7, 6.2, 10.5, 47.52, 48.2, PENT_CAP, PENT_CAP)
    block(m, -5.2, -1.8, -5.0, -1.9, 47.5, 48.5, PENT_CAP, PENT_CAP)
    block(m, 8.5, 11.1, 5.5, 8.1, ROOF, 45.95, PENT, PENT_CAP)
    block(m, 13.2, 15.4, -10.2, -7.9, ROOF, 45.45, PENT_CAP)
    # Glazed doors to the roof terraces.
    for p, q, tag, n in (((11.5, -5.4), (11.5, 5.0), "deck", 3), ((5.9, S+.35), (5.9, -6.3), "loft", 1)):
        wall = m.wall(p, q)
        for i in range(n):
            sash(m, wall, tag, i, 5, wall.length*(i+.5)/n, 44.95, 46.95, 2.3, cols=(0, .5, 1), rows=(0, 1))
    unit = metal("92989a")
    for x, y, w, d, h in ((3.2, .2, .9, 2.6, 1.0), (1.6, -3.6, 1.2, 1.0, .9),
                          (2.4, -1.0, 1.4, .8, .7), (-3.4, -9.6, 1.6, 2.6, .5),
                          (13.8, .2, 1.1, 1.1, .8), (15.3, .3, .9, 1.0, .9)):
        m.box(x, y, z(ROOF), w, d, h, unit, bottom=False)
    for x, y, w, d, h in ((-9.4, 5.6, .7, 1.7, .6), (-11.0, -1.2, 1.2, .5, .5),
                          (-9.4, -.4, .6, 1.6, .5), (-11.1, -3.6, 1.2, .5, .5)):
        m.box(x, y, z(WING), w, d, h, unit, bottom=False)
    if not m.detail:
        return
    for x in (13.3, 15.2):
        for y in (3.0, 9.5):
            m.box(x, y, z(ROOF), 1.5, .45, .45, "6d5a48", bottom=False)
    # Set-back terrace railings on the two street parapets.
    rail = metal("8c9294")
    for p, q, n in (((6.3, S+.2), (E-.2, S+.2), 7), ((E-.2, S+.2), (E-.2, N-.3), 15)):
        for h in (46.0, 46.3):
            m.beam((*p, z(h)), (*q, z(h)), .025, rail, 3)
        for i in range(n+1):
            t = i/n
            m.box(p[0]+(q[0]-p[0])*t, p[1]+(q[1]-p[1])*t, z(PARAPET), .05, .05, .6, rail, bottom=False)
