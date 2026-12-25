"""TELUS Harbour (formerly TELUS House), 25 York Street, Toronto.

A slim glass slab between two taller glass screens, resting on concrete
columns and a dark picture-frame podium. +X runs along Bremner Boulevard.
"""
from math import cos, pi, sin
from zlib import crc32

from art import ashlar, clear_glass, edges, glass, metal, warm, washed

# The podium reaches past the tower at both ends. North stops at the station link.
# On the south the columns mark the ground line, and the garage drive runs up to it.
OUTLINE = [[-37.5, -15.4], [-34, -15.4], [-34, -16.9], [34, -16.9], [34, -15.4], [49.4, -15.4],
           [49.4, 16.1], [34, 16.1], [34, 20.7], [-34, 20.7], [-34, 16.1], [-37.5, 16.1]]
GROUND = [[-38.5, -16.4], [-35, -16.4], [-35, -21.5], [12, -21.5], [12, -17.6],
          [35, -17.6], [35, -16.4], [50.4, -16.4],
          [50.4, 17.1], [35, 17.1], [35, 21.3], [-35, 21.3], [-35, 17.1], [-38.5, 17.1]]

PLACE = dict(name="TELUS Harbour", at=[-79.38090848, 43.64344204], angle=16.35,
             group="attraction", view=[2, 0, 62, 17.6, 62, 36], anchor=[0, 0, 137],
             detail=65, replace=[OUTLINE], lot=dict(ground=GROUND, surface="plaza"))

LOBBY = 7.4        # underside of the podium frame
BASE = 18.2        # first office floor
ROOF = 121.7
SOUTH_TOP = 136.1
NORTH_TOP = 129.7
FLOORS = 26
RISE = (ROOF - BASE) / FLOORS
BAY = 1.5

GLASS = glass("6b93b3")
CORNER = glass("4d6b80")
SHADE = glass("33424d")
SCREEN = clear_glass("9fc4da")
WHITE = metal("e3e8ea")
BLADE = metal("c3ccd1")
STEEL = metal("ccd4d8")
MULLION = metal("a9b9c4")
DARK = metal("4d4847")
LINING = washed("d8c49d")
CONCRETE = ashlar("c7c3ba")
ROOFING = "dfe1de"
LOUVRE = metal("626b70")
ROOM = warm("86a1b3")
CANOPY = "c9cdcb"
PLANTING = "71845b"

BODY = [(-27, -20.1), (27, -20.1), (27, -19.4), (31.5, -19.4), (31.5, -14.7), (32.5, -14.7),
        (32.5, 15.3), (31.5, 15.3), (31.5, 20.1), (27, 20.1), (27, 20.7), (-27, 20.7),
        (-27, 20.1), (-31.5, 20.1), (-31.5, 15.3), (-32.5, 15.3), (-32.5, -14.7),
        (-31.5, -14.7), (-31.5, -19.4), (-27, -19.4)]


def block(m, w, s, e, n, z, top, tint, roof=None, bottom=False):
    m.box((w+e)/2, (s+n)/2, z, e-w, n-s, top-z, tint, top=roof, bottom=bottom)


def occupied(side, floor):
    """Short runs of lit bays, identical at both scales."""
    count = {0: 36, 1: 20, 2: 36, 3: 20}[side]
    bay, run = 0, []
    while bay < count:
        seed = crc32(f"{side}/{floor}/{bay}".encode())
        n = 1 + seed % 3
        if (seed >> 8) % 100 < 10 and bay+n <= count:
            run.append((bay, n))
            bay += n
        bay += 1
    return run


def facade(m, face, side):
    """A long curtain wall. Continuous white blades sit over narrow mullions."""
    s, bays = face.length/2, round(face.length/BAY)
    if m.detail:
        for i in range(1, bays):
            face.panel(i*BAY, BASE, .11 if i % 3 else .2, ROOF-BASE, MULLION, .07)
    for f in range(FLOORS):
        z = BASE+f*RISE
        if m.detail:
            face.box(s, z-.12, face.length, .42, .3, WHITE, .12)
            face.panel(s, z+.62, face.length, .16, BLADE, .13)
        else:
            face.panel(s, z-.12, face.length, .62, WHITE, .12)
        for bay, n in occupied(side, f):
            face.panel((bay+n/2)*BAY, z+.86, n*BAY-.16, RISE-1.15, ROOM, .1)
    face.panel(s, ROOF-.3, face.length, .55, WHITE, .14)


def tower(m):
    walls = m.walls(BODY)
    for i, face in enumerate(walls):
        # South and north corner bays read darker behind the outer screen.
        tint = WHITE if i in (3, 7, 13, 17) or face.length < 1.1 else CORNER if face.length < 6 else GLASS
        m.quad(face.pt(0, BASE), face.pt(face.length, BASE), face.pt(face.length, ROOF+.25),
               face.pt(0, ROOF+.25), tint)
    m.cap(BODY, ROOF, ROOFING)
    m.cap(BODY[::-1], BASE, DARK)
    for face, side in ((walls[0], 0), (walls[5], 1), (walls[10], 2), (walls[15], 3)):
        facade(m, face, side)
        for t in (0, face.length):
            face.box(t, BASE, .55, .5, ROOF-BASE+.4, WHITE, .12)
        if side % 2:
            for t in (-1.5, 1.5):
                face.box(face.length/2+t, BASE, .26, .4, ROOF-BASE+.3, WHITE, .16)
    for i in (2, 8, 12, 18):
        face = walls[i]
        for f in range(FLOORS):
            face.panel(face.length/2, BASE+f*RISE-.12, face.length, .5, BLADE, .13)
    if m.detail:
        for i in (3, 7, 13, 17):
            for f in range(0, FLOORS):
                walls[i].panel(walls[i].length/2, BASE+f*RISE, walls[i].length, .12, BLADE, .05)


def sheet(m, a, b, y, z, top, sign):
    """Both sides of a very thin glass plane."""
    p = [(a, y-.03, z), (b, y-.03, z), (b, y-.03, top), (a, y-.03, top)]
    q = [(b, y+.03, z), (a, y+.03, z), (a, y+.03, top), (b, y+.03, top)]
    m.quad(*(p if sign < 0 else q), SCREEN)
    if m.detail:
        m.quad(*(q if sign < 0 else p), SCREEN)


def screen(m, sign, y, top):
    """One 68 m screen, held off the roof by steel frames at 4.5 m."""
    low = BASE-3.7
    inner = y-sign*2.9
    sheet(m, -34, 34, y, ROOF+.3, top, sign)
    sheet(m, -33.9, 33.9, y, low, BASE-.15, sign)
    for e in (-1, 1):
        sheet(m, *sorted((e*31.7, e*34)), y, BASE, ROOF+.3, sign)
        m.box(e*34, y, low, .24, .24, top-low, STEEL)
        m.box(e*31.6, y, low, .24, .24, top-low, STEEL)
        # The return bay is an open ladder with a brace on each floor.
        for f in range(FLOORS+1):
            z = BASE+f*RISE
            m.box(e*32.85, y, z-.1, 2.3, .14, .24, STEEL, top=None if m.detail else False, bottom=m.detail)
            if m.detail:
                m.wire((e*33.9, y, z), (e*31.6, y-sign*2.3, z), .07, STEEL)
                if f < FLOORS:
                    m.wire((e*31.65, y-sign*2.3, z), (e*33.9, y, z+RISE), .055, STEEL)

    rows = round((top-ROOF)/3.6)
    for r in range(1, rows+1):
        z = ROOF+(top-ROOF)*r/rows
        m.box(0, y, z-.2, 68, .2, .2, STEEL)
    for z in (low, BASE-.4):
        m.box(0, y, z, 68, .2, .22, STEEL)
    m.box(0, inner, top-3, 63, .24, .24, STEEL)
    for i in range(15):
        x = -31.5+4.5*i
        m.box(x, y, ROOF, .18, .22, top-ROOF, STEEL)
        m.box(x, inner, ROOF, .26, .26, top-ROOF-2.76, STEEL)
        m.box(x, (y+inner)/2, top-3, .16, 2.7, .2, STEEL)
        if m.detail:
            m.box(x, y, top, .16, .16, .7, WHITE)
            m.box(x, y, low, .16, .2, BASE-low, STEEL)
            m.beam((x, inner, ROOF+.2), (x, y, ROOF+(top-ROOF)*.42), .09, STEEL, 4)
            m.beam((x, inner, ROOF+(top-ROOF)*.42), (x, y, top-.4), .09, STEEL, 4)
            if i < 14:
                p, q = ((inner, y) if i % 2 else (y, inner))
                m.beam((x, p, top-2.9), (x+4.5, q, top-2.9), .09, STEEL, 4)
    if m.detail:
        for i in range(46):
            x = -33.75+BAY*i
            m.box(x, y, ROOF+.3, .07, .1, top-ROOF-.3, MULLION, top=False, bottom=False)
            m.box(x, y, low, .07, .1, 3.5, MULLION, top=False, bottom=False)


def roof(m):
    block(m, -18.9, -10.2, 18.9, 10.8, ROOF, ROOF+6.5, WHITE, ROOFING)
    for x, y in ((-16.1, 7.3), (16.1, 7.3), (16.1, -6.7)):
        m.box(x, y, ROOF+6.5, 1.9, 4.6, .22, LOUVRE)
    # Window-washing track and crane follow the edge of the deck.
    if m.detail:
        for inset in (0, 1.6):
            w, d, r = 28.6-inset, 14.4-inset, 3.4-inset
            path = []
            for cx, cy, start in ((1, 1, 0), (-1, 1, 1), (-1, -1, 2), (1, -1, 3)):
                for k in range(5):
                    t = (start+k/4)*pi/2
                    path.append((cx*(w-r)+r*cos(t), .3+cy*(d-r)+r*sin(t)))
            for a, b in edges(path):
                m.beam((*a, ROOF+.25), (*b, ROOF+.25), .1, LOUVRE, 4)
        for face in m.walls([(-18.9, -10.2), (18.9, -10.2), (18.9, 10.8), (-18.9, 10.8)]):
            face.panel(face.length/2, ROOF+3.7, face.length-2, 1.5, BLADE, .05)
    m.box(26.4, -7.2, ROOF+.3, 2.2, 3.1, 2.3, STEEL)
    m.beam((26.4, -7.2, ROOF+2.9), (19.9, 1.4, ROOF+5.4), .22, STEEL, 4)


def podium(m):
    """Two glazed ends set deep in a dark horizontal tube."""
    top = BASE-.1
    block(m, -37.5, -15.4, 49.4, -14.7, LOBBY, top, DARK, bottom=True)
    block(m, -37.5, 15.4, 49.4, 16.1, LOBBY, top, DARK, bottom=True)
    for a, b, face in ((-37.5, -31.3, -34.5), (31.3, 49.4, 46.4)):
        block(m, a, -14.7, b, 15.4, top-.95, top, DARK, ROOFING, True)
        block(m, a, -14.7, b, 15.4, LOBBY, LOBBY+.95, DARK, LINING, True)
        z, h = LOBBY+.95, top-LOBBY-1.9
        e = -1 if face < 0 else 1
        wall = m.wall((face, -14.7), (face, 15.4)) if e > 0 else m.wall((face, 15.4), (face, -14.7))
        s, n = wall.length/2, 14
        step = wall.length/n
        wall.panel(s, z, wall.length, h, GLASS, 0)
        for i in range(n):
            for r in range(3):
                if (i*5+r*7+i*r+(e > 0)*3) % 9 < 3:
                    wall.panel((i+.5)*step, z+r*h/3+.12, step-.16, h/3-.24, ROOM, .04)
            if m.detail and i:
                wall.box(i*step, z, .09, .16, h, STEEL, .08)
        for r in (1, 2):
            wall.panel(s, z+r*h/3-.07, wall.length, .14, STEEL, .06)
        # Pale lining of the reveal, washed by light after dark.
        outer = -37.5 if e < 0 else 49.4
        lo, hi = sorted((face, outer))
        m.quad((lo, 15.36, z), (hi, 15.36, z), (hi, 15.36, z+h), (lo, 15.36, z+h), LINING)
        m.quad((hi, -14.66, z), (lo, -14.66, z), (lo, -14.66, z+h), (hi, -14.66, z+h), LINING)
        m.light((lo+hi)/2, 0, LOBBY+2, 13, "ffcf8d")
    # Service bays and dark panels behind the columns.
    block(m, -31.4, 15.4, 31.4, 19.9, 0, BASE, DARK, False)
    m.wall((-31.3, -13.1), (31.3, -13.1)).panel(31.3, LOBBY, 62.6, BASE-LOBBY, DARK, 0)
    if m.detail:
        wall = m.wall((-37.5, -15.4), (49.4, -15.4))
        for z in (10.1, 12.8, 15.5):
            wall.panel(wall.length/2, z, wall.length, .06, LOUVRE, .03)
        for x in (-8.6, -3.1, 1.4, 6.8):
            wall.panel(37.5+x, 13.4, 2.1, 1.05, SHADE, .05)
            wall.panel(37.5+x, 13.32, 2.2, .1, STEEL, .07)
    # Garden terrace on the east wing.
    for x, y, w, d in ((38.2, 9.6, 2.1, 5.4), (38.2, 1.8, 2.1, 5.2), (38.2, -9.1, 2.4, 5.4)):
        m.box(x, y, top, w, d, .5, STEEL, top=PLANTING, bottom=False)
    m.tree(38.2, 5.4, top, 3.4)


def lobby(m):
    ring = [(-33, -13.1), (43.5, -13.1), (43.5, 10.9), (31.4, 10.9), (31.4, 15.4), (-33, 15.4)]
    for i, face in enumerate(m.walls(ring)):
        s, n = face.length/2, max(1, round(face.length/3))
        step = face.length/n
        face.panel(s, 0, face.length, LOBBY, SHADE, 0)
        for j in range(n):
            if i in (0, 1, 5) and (j*5+i*3) % 7 < 3:
                face.panel((j+.5)*step, .35, step-.2, 4.4, ROOM, .05)
            if m.detail:
                face.box(j*step, 0, .12, .24, LOBBY, STEEL, .06)
        face.panel(s, 4.85, face.length, .16, STEEL, .08)
    for x in (-30.7, -22.4, -13.5, -4.5, 4.5, 13.5, 22.4, 30.7):
        m.box(x, -16.15, 0, 1.25, 1.25, BASE, CONCRETE, top=False, bottom=False)
    for x in (-30.7, 30.7):
        m.box(x, 16.8, 0, 1.25, 1.25, BASE, CONCRETE, top=False, bottom=False)
    # Low entrance canopy, vestibule and a pair of revolving doors.
    block(m, -29.2, -20.8, 11.3, -16.9, 4.2, 4.55, CANOPY, bottom=True)
    block(m, -29.2, -15.4, 11.3, -14.4, 4.2, 4.55, CANOPY, bottom=True)
    if m.detail:
        block(m, -25.5, -17.6, -23.2, -13.1, 0, 4.15, GLASS, False)
        for x in (-1.55, 1.45):
            m.column(x, -14.3, 0, 1.24, 3.2, GLASS, 14, cap=STEEL)
        for x in (-28.4, -18, -9, 0, 9, 10.6):
            m.column(x, -20.2, 0, .1, 4.2, STEEL, 6)
    # The garage drive passes between the last two south columns.
    drive = m.wall((23.1, -13.1), (30, -13.1))
    drive.panel(3.45, 0, 6.9, 4.7, DARK, .2)
    drive.panel(3.45, .1, 6.1, 4.0, LOUVRE, .26)
    for x in (-22, -9, 4):
        m.light(x, -15.9, 1.6, 5, "ffd08f")


def build(m):
    tower(m)
    screen(m, -1, -19.35, SOUTH_TOP)
    screen(m, 1, 20.0, NORTH_TOP)
    roof(m)
    podium(m)
    lobby(m)
