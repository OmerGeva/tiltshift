"""Delano Miami Beach, 1685 Collins Avenue. Collins is west, 17th Street north.

Metres east, north and up from 1.4 m NAVD88. Outlines and levels follow the
2024 federal laser survey. The rebuilt east terrace and finishes are estimates.
"""
from math import hypot
from art import glass, metal, pavers, warm, water

STUCCO = "f1eee6"
TRIM = "fbfaf5"
SHADE = "d9d7d0"
ROOF = "dcdad3"
PANE = glass("4d6472")
DOOR = glass("2f5a5c")
ROOM = warm("b9a78c")
STEEL = metal("9aa1a3")
FAN = "4a4f52"
PAVING = pavers("c9b8a2")
HEDGE = "4f7443"
CLOTH = "f7f4ec"

# Walls above the podium, counterclockwise. The teeth give side rooms a sea view.
SOUTH = [(-7.1, 1.2), (-8.3, -1.75), (-7.1, -2.4), (-7.1, -6.4), (-5.7, -6.4),
         (-5.7, -10.3), (11.6, -9.95), (11.6, -6), (12.6, -6), (12.6, 1.4)]
NORTH = [(12.6, 1.4), (16.3, .4), (16.75, 1.6), (20.25, .5), (20.7, 1.7), (30.05, 1.95),
         (30.05, 5.95), (31.5, 6.6), (30.05, 10), (31.35, 13.65), (30.05, 14), (30.05, 18),
         (20.2, 17.75), (20.05, 17.1), (17.5, 17.1), (17.05, 18.25), (13.65, 17), (12.9, 18.2),
         (9.5, 16.85), (8.9, 18.1), (5.4, 16.75), (4.95, 17.9), (1.5, 16.7), (1.3, 17.15),
         (-6.3, 17.05), (-6.3, 13.1), (-7.5, 13.1), (-7.5, 9), (-8.65, 8.5), (-7.4, 5.5),
         (-8.55, 4.95), (-8.5, 1.5), (-7.1, 1.2)]
SHOULDER = [(-7.1, 1.2), (-8.3, -1.75), (-7.1, -2.4), (-4.2, -3.5), (-3.4, -.2)]
PODIUM = [(-7.1, -10.45), (11.6, -10), (33.2, -9.25), (33.2, -6.4), (44.2, -6.25), (44.2, 2.9),
          (48.6, 3), (54.3, 15.9), (54.3, 18.1), (30, 18), (-7.7, 17.1)]
PORCH = [(-14.7, -5.9), (-7.1, -3.5), (-7.5, 9.7), (-14.7, 12.1)]
PLATFORM = [(-14.7, -5.9), (-13.9, -8.2), (-12.2, -10.45), (-7.1, -10.45), (-7.7, 17.1),
            (-13.1, 17), (-14.3, 14.8), (-14.7, 12.1)]
CROWN = [(-8.5, 1.5), (-4.25, .05), (.05, 1.8), (.05, 5.2), (-4.3, 6.65), (-8.55, 5)]

PLACE = dict(name="Delano Miami Beach", at=[-80.1294, 25.79208], angle=0, group="attraction",
             view=[9, 3, 25, 19.05, 62, 122], anchor=[-4, 3.3, 57], detail=60,
             replace=[PODIUM, PORCH],
             lot=dict(ground=[-22, -11.3, 56, 20.2], surface="plaza"))

SILL, PITCH = 9.85, 3.03

# wall index: [(metres along the wall, or from its end when negative, width)]
SOUTH_ROOMS = {0: [(-1.15, 1.9)], 1: [(.68, .85)], 2: [(2.9, 2.1)], 5: [(4.2, .8), (7.7, .8), (12.9, .8)],
               8: [(1.5, 1.9), (5.5, 1.8)]}
NORTH_ROOMS = {0: [(-1.15, 1.9)], 1: [(.62, .85)], 2: [(-1.15, 1.9)], 3: [(.62, .85)],
               4: [(2.2, 2.3)], 6: [(.85, 1.05)], 7: [(1.2, 1.9)], 8: [(-1.2, 1.9)], 9: [(.67, .85)],
               11: [(4.8, .85), (7.5, .85)],
               14: [(.6, .75)], 15: [(1.25, 2)], 16: [(.7, .85)], 17: [(1.25, 2)],
               18: [(.7, .85)], 19: [(1.25, 2)], 20: [(.62, .8)], 21: [(1.25, 2)],
               23: [(1.2, .85), (3, .85)], 26: [(1.4, 2.2)], 27: [(.62, .85)], 28: [(1.15, 1.9)],
               29: [(.68, .8)], 30: [(.68, 1.05), (2.78, 1.05)], 31: [(.72, .85)]}
# Framed boxes wrap these corners: the broad window, then the return.
BOXES = {"S": {4: (2.35, 2.9), 5: (.72, 1.35), 6: (1.5, 2.6)}, "N": {10: (2.35, 2.9), 11: (.72, 1.35),
         23: (6.88, 1.35), 24: (1.6, 2.9)}}


def inset(ring, d):
    """Move every wall inward by the same amount."""
    out = []
    for i, (x, y) in enumerate(ring):
        (a, b), (c, e) = ring[i-1], ring[(i+1) % len(ring)]
        p, q = hypot(x-a, y-b), hypot(c-x, e-y)
        n1, n2 = (-(y-b)/p, (x-a)/p), (-(e-y)/q, (c-x)/q)
        k = d/max(.35, 1+n1[0]*n2[0]+n1[1]*n2[1])
        out.append((x+(n1[0]+n2[0])*k, y+(n1[1]+n2[1])*k))
    return out


def tray(m, ring, z, deck, top, tint, floor, d=.28):
    """Walls, a parapet with thickness, and the roof between."""
    inner = inset(ring, d)
    m.sides(ring, z, ring, top, tint)
    m.sides(ring, top, inner, top, TRIM)
    m.sides(inner[::-1], deck, inner[::-1], top, tint)
    m.cap(inner, deck, floor)


def occupied(wall, floor, k=0):
    return (wall*7+floor*11+k*5+wall*floor*3) % 19 < 4


def pane(m, face, s, z, w, h, on, out=.05):
    face.panel(s, z, w, h, ROOM if on else PANE, out)
    if m.detail:
        if w > 1.5:
            for t in (-.25, .25):
                face.panel(s+t*w, z, .07, h, TRIM, out+.03)
        face.panel(s, z+h*.5, w, .06, TRIM, out+.03)
        face.panel(s, z-.13, w+.16, .13, SHADE, out+.02)


def rooms(m, ring, plan, boxes, floors, seed):
    faces = m.walls(ring)
    for i, spots in plan.items():
        face = faces[i]
        for k, (s, w) in enumerate(spots):
            s = s if s > 0 else face.length+s
            for f in range(floors):
                pane(m, face, s, SILL+f*PITCH, w, 1.45, occupied(i+seed, f, k))
    for i, (s, w) in boxes.items():
        face = faces[i]
        for f in range(10):
            z = SILL+f*PITCH
            if w > 2 or m.detail:
                face.panel(s, z-.16, w+.36, 1.78, TRIM, .34)
            face.panel(s, z, w, 1.42, ROOM if occupied(i+seed, f) else PANE, .37)
            if m.detail:
                # Top, underside and closed end of the projecting frame.
                a, b = s-w/2-.18, s+w/2+.18
                for q, flip in ((z+1.62, 0), (z-.16, 1)):
                    p = [face.pt(a, q, .34), face.pt(b, q, .34), face.pt(b, q), face.pt(a, q)]
                    m.quad(*(p[::-1] if flip else p), SHADE if flip else TRIM)
                for e, flip in ((a, 0), (b, 1)):
                    p = [face.pt(e, z-.16), face.pt(e, z-.16, .34), face.pt(e, z+1.62, .34), face.pt(e, z+1.62)]
                    m.quad(*(p[::-1] if flip else p), TRIM)
                if w > 2:
                    for t in (-.25, .25):
                        face.panel(s+t*w, z, .07, 1.42, TRIM, .4)
                face.panel(s, z+.71, w, .06, TRIM, .4)
    return faces


def tower(m):
    tray(m, SOUTH, 8.8, 39.85, 41.1, STUCCO, ROOF)
    tray(m, NORTH, 8.8, 43.5, 44.25, STUCCO, ROOF)
    m.prism(SHOULDER, 39.85, 44.25, STUCCO, ROOF)
    m.cap(SOUTH[::-1], 8.8, SHADE)
    m.cap(NORTH[::-1], 8.8, SHADE)
    rooms(m, SOUTH, SOUTH_ROOMS, BOXES["S"], 10, 2)
    faces = rooms(m, NORTH, NORTH_ROOMS, BOXES["N"], 11, 13)
    # Top storey windows continue above the south bay and the framed corners.
    shoulder = m.walls(SHOULDER)
    pane(m, shoulder[0], 2.05, SILL+10*PITCH, 1.9, 1.45, False)
    pane(m, shoulder[1], .68, SILL+10*PITCH, .85, 1.45, True)
    for i, s, w in ((24, 2, 3.4), (23, 5.3, 4), (10, 2, 3)):
        pane(m, faces[i], s, SILL+10*PITCH, w, 1.45, False)
    # Balconies at the southeast corner.
    face = faces[5]
    for f in range(10):
        z = 11.8+f*PITCH
        face.panel(2, z+1, 3.3, 1.75, ROOM if f in (2, 7) else PANE, .05)
        if m.detail:
            face.box(2, z-.12, 3.8, .55, 1.12, TRIM, .28)
        else:
            face.panel(2, z-.12, 3.8, 1.12, TRIM, .5)


def fin(m, foot, way, base):
    """One swept blade. `way` points out from the middle of the crown."""
    # height, inner and outer edge measured from the wall
    steps = [(base, -.1, .12), (47.9, -.1, .62), (52.3, -1.65, 1.2), (53.7, -1.4, 1.42),
             (54.6, -.75, 1.52), (55.3, .1, 1.6), (56.05, 1.35, 1.66)]
    (x, y), (u, v) = foot, way
    half = .24

    def at(r, side, z):
        return (x+u*r-v*half*side, y+v*r+u*half*side, z)
    for (z, a, b), (z2, a2, b2) in zip(steps, steps[1:]):
        m.quad(at(b, -1, z), at(b, 1, z), at(b2, 1, z2), at(b2, -1, z2), TRIM)
        m.quad(at(a, 1, z), at(a, -1, z), at(a2, -1, z2), at(a2, 1, z2), TRIM)
        m.quad(at(a, -1, z), at(b, -1, z), at(b2, -1, z2), at(a2, -1, z2), TRIM)
        m.quad(at(b, 1, z), at(a, 1, z), at(a2, 1, z2), at(b2, 1, z2), TRIM)
    z, a, b = steps[-1]
    m.quad(at(a, -1, z), at(b, -1, z), at(b, 1, z), at(a, 1, z), TRIM)


def crown(m):
    m.prism(CROWN, 39.85, 51.8, STUCCO, cap=False)
    lip = inset(CROWN, -.42)
    m.sides(CROWN, 51.6, lip, 51.8, SHADE)
    tray(m, lip, 51.8, 52.35, 53.35, TRIM, ROOF, .4)
    if m.detail:
        band = inset(CROWN, -.16)
        m.prism(band, 50.55, 50.8, TRIM, bottom=True)
        # The four sloping faces keep a plain framed panel, without lettering.
        for i, face in enumerate(m.walls(CROWN)):
            if i in (0, 1, 3, 4):
                face.panel(face.length/2, 46.2, 3.55, 3.7, SHADE, .05)
                face.panel(face.length/2, 46.32, 3.3, 3.46, STUCCO, .08)
    fin(m, (-8.52, 3.25), (-1, 0), 41)
    fin(m, (.05, 3.55), (1, 0), 43.5)
    fin(m, (-4.28, 6.65), (0, 1), 43.5)
    fin(m, (-4.25, .05), (0, -1), 41)
    m.box(-8.62, 3.25, 9, .45, .44, 32, TRIM, top=False, bottom=False)
    for x, y in ((-10.5, 7), (-10.5, -.5), (1.5, 8), (1, -1.5)):
        m.light(x, y, 46.5, 7.5, "ffe2b4")


def rooftop(m):
    m.prism([(.05, 1.7), (1.85, 1.7), (1.85, 5.3), (.05, 5.3)], 43.5, 46.9, STUCCO, ROOF)
    m.box(7.1, 6.5, 43.5, 6, 4.2, 4.6, STUCCO, top=ROOF)
    m.box(7.5, 2.9, 43.5, 6.8, 3, 4.1, STUCCO, top=ROOF)
    m.box(18.75, 11.6, 43.5, 3.9, 3.8, 6, STUCCO, top=ROOF)
    m.box(4, -8.3, 39.85, 4.7, 3.3, 2.95, STUCCO, top=ROOF)
    # Rebuilt cooling plant and its screen, after the 2024 survey.
    for y in (7.2, 13.4):
        m.box(26, y, 44, 3, 5.7, 2.1, STEEL, top=SHADE)
        for i in range(2):
            for j in range(3):
                x, v = 25.28+i*1.44, y-1.85+j*1.85
                if m.detail:
                    m.column(x, v, 46.1, .6, .16, FAN, 8)
    for x in (23.7, 28.4):
        m.box(x, 10.3, 43.5, .15, 12.6, 2.5, TRIM)
    if m.detail:
        m.box(13.6, 5.2, 43.5, 4.2, 1.5, 1.3, STEEL)
        m.box(13.4, 9, 43.5, 2.2, 2, 1.6, STEEL)
        m.box(.5, 12, 43.5, 1.5, 2.6, .5, FAN)
        for y in (3.4, 7.6):
            m.beam((11, y, 44.2), (17, y, 44.2), .2, STEEL, 4)


def podium(m):
    tray(m, PODIUM, -.4, 8.8, 9.6, STUCCO, pavers("d8cfbf"))
    side, south, step, rear, east, notch, slant, end, north_e, north, west = m.walls(PODIUM)
    for face, spots in ((north, [2+i*2.55 for i in range(14)]), (north_e, [3+i*3.6 for i in range(6)])):
        for i, s in enumerate(spots):
            for z in (1.7, 5.7):
                on = (i*5+int(z)) % 7 == 0
                face.panel(s, z, 1.5, 1.75, ROOM if on else PANE, .05)
                if m.detail:
                    face.panel(s, z+.85, 1.5, .07, TRIM, .08)
                    face.panel(s, z-.14, 1.66, .14, SHADE, .07)
    for face, n in ((side, 6), (south, 8)):
        for i in range(n):
            face.panel((i+.5)*face.length/n, 5.4, 1.2, 1.7, PANE, .05)
    # Tall garden openings under a shallow concrete canopy.
    for face, n in ((east, 3), (rear, 3), (slant, 4)):
        w = face.length/n
        for i in range(n):
            face.panel((i+.5)*w, .7, w-.8, 5.1, ROOM if (i+n) % 3 == 0 else DOOR, .05)
            if m.detail:
                for t in (-.25, .25):
                    face.panel((i+.5)*w+t*(w-.8), .7, .08, 5.1, TRIM, .09)
        face.box(face.length/2, 6.65, face.length, 1, .4, TRIM, .5)
    if m.detail:
        for face in (north, north_e, side, south):
            face.box(face.length/2, 8.35, face.length, .3, .22, TRIM, .1)


def terrace(m):
    z = 8.8
    m.box(41.4, 10.6, z, 14.6, 5.4, .45, TRIM)
    m.quad(*[(x, y, z+.5) for x, y in ((34.5, 8.3), (48.3, 8.3), (48.3, 12.9), (34.5, 12.9))], water("63c3ca"))
    # Cabana canopies along 17th Street.
    for x in (35, 40, 45, 50):
        m.box(x, 16.1, z+2.6, 4.4, 2.4, .22, CLOTH)
        if m.detail:
            for u in (-2.05, 2.05):
                m.box(x+u, 15.05, z, .1, .1, 2.6, TRIM, top=False, bottom=False)
            m.box(x, 16.3, z, 2.6, .9, .5, "c7a983")
    if m.detail:
        for i in range(17):
            for j in range(6):
                if (i+j) % 2 == 0:
                    x, y = 14.4+i*1.5, -6.7+j*1.05
                    m.quad(*[(x+a, y+b, z+.04) for a, b in ((0, 0), (1.5, 0), (1.5, 1.05), (0, 1.05))], "c3b096")
        for i in range(7):
            m.box(35.5+i*2, 6.5, z, .8, 1.9, .42, CLOTH)
    for x, y in ((33, 14), (38, 14.3), (43.5, 14.3), (33, 6.8), (38.5, 5), (43, 5), (47.5, 6.5), (30.8, -7.8), (24, -8)):
        m.tree(x, y, z, 5.2, "palm")
    m.light(41, 10, 10.5, 9, "8fdcdf")
    m.light(22, -4, 10.5, 8, "ffcf93")


def entrance(m):
    m.prism(PLATFORM, -.3, 2, TRIM, pavers("cdbfae"))
    for i in range(5):
        m.box(-14.6-(5-i)*.24, 3.25, -.3, (5-i)*.48, 9.4, .7+i*.4, TRIM)
    # Porch roof with a deeper centre lip.
    m.prism(PORCH, 7.2, 9.1, STUCCO, cap=False, bottom=True)
    tray(m, PORCH, 9.1, 9.12, 9.9, STUCCO, ROOF, .3)
    m.prism([(-14.7, -1.7), (-14.7, 8.2), (-15.4, 8.2), (-15.9, 7.1), (-15.9, -.6), (-15.4, -1.7)][::-1],
            7.75, 8.2, TRIM, bottom=True)
    for y in (-5.2, 11.3):
        m.box(-14.1, y, 2, 1.1, 1.1, 5.2, STUCCO, top=False, bottom=False)
    for y in (-.4, 6.9):
        m.column(-14.2, y, 2, .5, 5.75, TRIM, 8, cap=False, phase=.3927)
    # Lobby glazing set in the shade of the porch.
    for y, w in ((-1.6, 2.6), (3.2, 4.6), (7.9, 2.6)):
        m.quad((-7.85, y+w/2, 2.1), (-7.85, y-w/2, 2.1), (-7.85, y-w/2, 6.4), (-7.85, y+w/2, 6.4), DOOR)
        if m.detail:
            for t in (-.25, .25):
                m.box(-7.9, y+t*w, 2.1, .08, .1, 4.3, TRIM)
    # White drapes drawn towards the columns.
    drapes = [(-5, -2.7, -4.7), (-.6, -2.7, -.9), (0, 2.6, .2), (6.5, 3.9, 6.3), (7.1, 9, 7.4), (11, 9, 10.8)]
    for root, reach, low in drapes:
        near = low+(.75 if reach > root else -.75)
        top, foot = sorted((root, reach)), sorted((low, near))
        p = [(-13.9, top[1], 7.2), (-13.9, top[0], 7.2), (-14, foot[0], 2.1), (-14, foot[1], 2.1)]
        m.quad(*p, CLOTH)
        m.quad(*p[::-1], CLOTH)
    m.light(-11, 3.2, 5, 7.5, "ffc987", False)
    if m.detail:
        m.column(-11, 3.2, 5, .75, .9, warm("e8d2ab"), 8, .45)
        for y in (-1.6, 8.1):
            m.box(-16, y, -.1, 2.7, .35, 2.5, TRIM)
    # Clipped planting leaves the centre walk open to Collins Avenue.
    for y, d in ((-6.9, 8), (14.2, 9.6)):
        m.box(-18, y, -.1, 3, d, 1.5, HEDGE)
    for x, y in ((-18.5, -8.5), (-18.3, -4.3), (-18.3, 11.2), (-18.5, 17)):
        m.tree(x, y, 0, 8.5, "palm")


def build(m):
    m.quad(*[(x, y, .05) for x, y in ((-21.5, -2.6), (-14.7, -2.6), (-14.7, 9.1), (-21.5, 9.1))], PAVING)
    podium(m)
    tower(m)
    crown(m)
    rooftop(m)
    terrace(m)
    entrance(m)
