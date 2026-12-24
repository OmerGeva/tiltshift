"""The Samuel at Dupont Circle, a ten-storey brick apartment house of about 1966
wrapped around a pool court between N Street, 20th Street and New Hampshire Avenue."""
from math import atan2, cos, sin, pi
from zlib import crc32
from art import (brick, circle, edges, glass, pavers, rectangle,
                 warm, water, window, clear_glass)

PLACE = dict(
    name='The Samuel at Dupont Circle',
    at=[-77.0453425, 38.9069293],
    angle=0,
    group='building',
    order=90,
    detail=62,
    replace=[[0, 0, 4, 4]],
    view=[-3, 4, 12, 18.15, 53, 152],
    anchor=[-2, 16, 34],
)

ROOF = 28.87          # surveyed median above the ground at the centroid
FIRST = 4.24          # floor of the second storey
RISE = (ROOF-.5-FIRST)/9

# New Hampshire Avenue runs at an angle. (u, n) is along and across that wing.
U, N = (.5909, .8067), (.8067, -.5909)
AVE = atan2(U[1], U[0])


def wing(u, n):
    return (u*U[0]+n*N[0], u*U[1]+n*N[1])


CORE = [(9.66, -39.9), (26.5, -40.2), (26.68, 24.87), (-17.53, 25.12),
        (-44.93, -12.29), (-31.23, -22.32), wing(-16.5, -12.1), wing(-16.5, -7.25),
        wing(-10.5, -7.25), wing(-10.5, -12.1), (-9.1, 8.05), (9.7, 8.05),
        (9.66, -10.7), (14.08, -10.7), (14.08, -16.3), (9.66, -16.3)]

street = brick("875a4b")
court = brick("ab8068")
coping = "c9bda8"
gravel = "b9a588"
panel = "a3a8a6"
frame = "dcdcd6"
deck = "d9d6cd"
rail = glass("8ea5ad")
dark = [glass("44535d"), glass("4b5963"), glass("3e4c57")]
amber = [warm("5a5145"), window("4d5357"), warm("544b44")]
steel = "9aa1a2"


def pane(face, floor, bay):
    """The same scattered rooms are occupied near and far."""
    k = crc32(f"{face}/{floor}/{bay}".encode())
    return amber[k//7 % 3] if k % 100 < 17 else dark[k//7 % 3]


def strips(m, w, face, first, last, *, lobby=()):
    """Street front. Window bays alternate wide and narrow between brick piers,
    with pale panels under the glass and a low guard rail."""
    n = max(2, round((last-first)/3.72))
    step = (last-first)/n
    for i in range(n):
        s = first+step*(i+.5)
        width = step*(.75 if i % 2 == 0 else .5)
        for j in range(9):
            z = FIRST+j*RISE
            w.panel(s, z+.1, width, .86, panel, .07)
            w.panel(s, z+.96, width, RISE-1.06, pane(face, j, i), .07)
            if m.detail:
                w.panel(s, z-.1, width, .2, frame, .09)
                w.panel(s, z+.93, width, .07, frame, .13)
                w.panel(s+(width*.17 if i % 2 == 0 else 0), z+.96, .08, RISE-1.06, frame, .1)
        if i not in lobby:
            w.panel(s, 1.75, width, 2.1, pane(face, 10, i), .07)
            if m.detail:
                w.panel(s, 1.75, .08, 2.1, frame, .1)


def rooms(m, w, face, first, last, bay=3.7, skip=()):
    """Court front with wide sliding windows punched in lighter brick."""
    n = max(1, round((last-first)/bay))
    step = (last-first)/n
    for i in range(n):
        s = first+step*(i+.5)
        if any(a < s < b for a, b in skip):
            continue
        width = min(2.25, step*.62)
        for j in range(9):
            z = FIRST+j*RISE+.86
            w.panel(s, z, width, 1.42, pane(face, j, i), .06)
            if m.detail:
                w.panel(s, z-.1, width+.16, .1, frame, .1)
                w.panel(s, z, .07, 1.42, frame, .09)


def balconies(m, w, face, a, b, deep=1.5):
    """A stack of slabs with glazed guards in front of full-width doors."""
    s, width = (a+b)/2, b-a
    n = max(1, round(width/3))
    for j in range(9):
        z = FIRST+j*RISE
        for i in range(n):
            w.panel(a+width*(i+.5)/n, z+.2, width/n-.5, 2.1, pane(face, j, 20+i), .06)
        if m.detail:
            w.box(s, z-.12, width, deep, .2, deck, deep/2)
            w.panel(s, z+.2, width, .82, rail, deep-.05)
            w.box(s, z+1.04, width, .08, .07, frame, deep-.05)
            for x in (a+.04, b-.04):
                w.box(x, z+.08, .06, deep, 1.0, rail, deep/2)
        else:
            w.panel(s, z-.12, width, .95, deck, deep-.05)
            m.quad(w.pt(a, z+.1, 0), w.pt(a, z+.1, deep-.05),
                   w.pt(b, z+.1, deep-.05), w.pt(b, z+.1, 0), deck)
    w.box(s, ROOF-.1, width, deep, .22, deck, deep/2, top=gravel)


def screen(m, ring, z, h, wall, floor, thick=.28):
    """An open-topped enclosure, so equipment inside stays visible."""
    m.cap(ring, z+.06, floor)
    for a, b in edges(ring):
        w = m.wall(a, b)
        w.box(w.length/2, z, w.length, thick, h, wall, -thick/2, top=coping)


def unit(m, x, y, z, w, d, h, angle=0):
    """Packaged air handler with a short duct."""
    m.box(x, y, z, w, d, h, steel, angle, bottom=False, top="c6cbca")
    if m.detail:
        c, s = cos(angle), sin(angle)
        for k in (-.3, 0, .3):
            m.box(x+k*w*c, y+k*w*s, z+h, w*.17, d*.6, .16, "7d8788", angle, bottom=False)
        q = w*.5+1.1
        m.box(x-q*c, y-q*s, z, 2.2, d*.38, h*.55, steel, angle, bottom=False)


def roofscape(m):
    # Parapet with a pale coping around the whole ring.
    for i, w in enumerate(m.walls(CORE)):
        paint = street if i in (0, 1, 2, 3) else court
        w.box(w.length/2, ROOF, w.length, .3, .5, paint, -.15, top=coping)
    # Long plant room over the N Street wing, with a ribbed roof.
    north = [(-7.7, 8.7), (9.2, 8.7), (9.2, 17), (-16.6, 17)]
    top = ROOF+3.5
    m.prism(north, ROOF, top, court, "77746e")
    # Stair and lift head over 20th Street, in two levels.
    m.box(14.4, 11.2, ROOF, 8.6, 8.4, 4.3, court, top="8b867d", bottom=False)
    m.box(14.4, .3, ROOF, 8.6, 13.4, 3.4, court, top="6f6c68", bottom=False)
    # Open brick enclosure around the cooling tower at the bend.
    ring = [wing(-7.0, -23.2), wing(-7.0, -13.0), wing(2.3, -13.0), wing(3.5, -23.2)]
    screen(m, ring, ROOF, 3.5, court, "6e6456")
    x, y = wing(-1.0, -18.5)
    m.box(x, y, ROOF+.1, 4.3, 5.2, 2.7, steel, AVE, bottom=False, top="b9bfbd")
    m.column(x, y, ROOF+2.8, 1.65, .4, "8e9898", 16 if m.detail else 8, cap="3f484c")
    # Three smaller screened air handlers.
    for cx, cy, w, d, a in ((-8.9, 20.9, 12.2, 5.4, 0),
                            (*wing(-24.5, -21.5), 7.4, 4.0, AVE),
                            (17.5, -30.5, 7.6, 4.2, pi/2)):
        screen(m, rectangle(cx, cy, w, d, a), ROOF, 1.5, steel, "8d816e", .14)
        unit(m, cx+(-1.6 if w > 10 else .8*cos(a)), cy+(0 if w > 10 else .8*sin(a)),
             ROOF+.1, 4.6, 1.9, 1.75, a)
    # Low duct run and light well south of the lift head.
    m.box(18.3, -15.5, ROOF, .7, 17.5, .8, steel, bottom=False)
    m.box(21.2, 1.2, ROOF, 2.5, 3.9, .5, coping, top="4f4b46", bottom=False)
    if not m.detail:
        return
    for k in range(9):
        y = 9.3+k*.92
        west = -7.5-(y-8.7)*1.07
        m.box((west+8.9)/2, y, top, 8.9-west, .15, .1, "a5a199", bottom=False)
    for k in range(6):
        m.box(14.4, -5.4+k*2.1, ROOF+3.4, 8.2, .13, .1, "96928a", bottom=False)
    # Pierced brick courses along the plant rooms.
    for w in (m.wall(north[0], north[1]), m.wall(north[2], north[3]),
              m.wall((18.7, -6.4), (18.7, 7.0)), m.wall((10.1, 7.0), (10.1, -6.4))):
        n = int(w.length/2.1)
        for i in range(n):
            w.panel(w.length*(i+.5)/n, top-1.35, 1.35, .85, "6f5142", .04)
    for x, y in ((-3, 14.6), (3.2, 10.9), (7.1, 14.8), (7.2, 11.2)):
        m.column(x, y, top, .42, .75, "d8d9d4", 8)
    for x, y in ((23.6, 7.5), (22.4, -22.5), (20.8, -36.8), (7.9, 21.9),
                 wing(-31, -18), wing(-2, -26.4), wing(-15.5, -21)):
        m.column(x, y, ROOF, .4, .8, "d8d9d4", 8)
    # Fine guard rail set back from the parapet on the street sides.
    for a, b in (((25.9, -39.4), (25.9, 24.2)), ((25.9, 24.2), (-17.2, 24.4)),
                 ((-17.2, 24.4), (-44.0, -12.3))):
        m.wire((*a, ROOF+1.0), (*b, ROOF+1.0), .035, frame)


def canopy(m, w, s):
    """Porte cochere with branching concrete posts beneath tilted glass."""
    pale = "d9cfbe"
    width, z = 11.9, 5.1
    for side in (-1, 1):
        x = s+side*3.0
        w.box(x, .4, .6, .75, 3.7, pale, 3.7)
        base = w.pt(x, 4.0, 3.7)
        for ds in (-2.4, 2.4):
            m.beam(base, w.pt(x+ds, z, 5.0), .26, pale, 5, .18)
            m.beam(base, w.pt(x+ds, z, .7), .26, pale, 5, .18)
    for out in (.25, 5.35):
        w.box(s, z, width, .5, .38, steel, out)
    for side in (-1, 1):
        w.box(s+side*(width/2-.55), z, 1.1, 5.4, .38, steel, 2.8)
    a, b = s-width/2+1.1, s+width/2-1.1
    m.quad(w.pt(a, z+.3, 5.1), w.pt(b, z+.3, 5.1), w.pt(b, z+.3, .5), w.pt(a, z+.3, .5),
           clear_glass("8fc0c4"))
    if m.detail:
        for k in range(1, 6):
            w.box(a+(b-a)*k/6, z+.18, .12, 4.7, .16, frame, 2.8)
        for x in (s-3.6, s, s+3.6):
            m.light(*w.xy(x, 2.7), z-.15, 4.6, "ffc68a", True)


def courtyard(m):
    """Paved pool court with a round lawn, on the local slope."""
    paving = pavers("9c8f83")
    with m.drape():
        m.cap([(-9.0, 7.9), (-15.4, -.8), wing(-10.6, -7.1), wing(-16.4, -7.1), wing(-17, -10.4),
               (-20.5, -17.5), (-7.5, -23.5), (7.9, -23.5), (7.9, 7.9)], .24, paving)
        n = 28 if m.detail else 14
        m.cap(circle(-3.6, -12.6, 6.6, n), .32, "d2c8b6")
        m.cap(circle(-3.6, -12.6, 6.2, n), .4, "66824c")
        m.cap(circle(.6, .2, 4.1, n), .32, "ded5c4")
        m.cap(circle(.6, .2, 3.6, n), .4, water("4fb3bd"))
        for x, y, h in ((-13.6, -13.5, 8), (-11.6, -17.6, 7.2), (-7.6, -21.6, 5.4)):
            m.tree(x, y, .1, h, "hornbeam")
    if m.detail:
        for k in range(8):
            a = .5+k*.62
            m.box(.6+5.3*cos(a), .2+5.3*sin(a), .3, 1.8, .65, .32,
                  ("c9cf55", "4d6f86")[k % 2], a, bottom=False)
        for x, y in ((5.8, 5.6), (-6.8, 3.9), (6.0, -7.5), (-10.6, -8.2)):
            m.light(x, y, 2.7, 4.2, "ffd09a", True)


def build(m):
    faces = m.walls(CORE)
    m.cap(CORE, ROOF+.02, gravel)
    for i, w in enumerate(faces):
        z = -3
        a, b = w.a, w.b
        m.quad((*a, z), (*b, z), (*b, ROOF), (*a, ROOF), street if i in (0, 1, 2, 3) else court)

    # Blank brick returns hold the two street corners.
    east, north, avenue = faces[1], faces[2], faces[3]
    strips(m, east, 1, 2.2, east.length-3.2)
    door = 23.2
    lobby = (4, 5, 6)
    strips(m, north, 2, 8.4, north.length-2.2, lobby=lobby)
    strips(m, avenue, 3, 2.4, avenue.length-1.6)
    # Corner room below the blank wall and the glazed lobby.
    north.panel(4.6, 1.55, 5.4, 2.35, glass("50636b"), .08)
    north.panel(door, 1.2, 12.2, 3.6, glass("5d7178"), .14)
    for k in (-2, 1):
        north.panel(door+2.0*k, 1.3, 1.85, 3.3, warm("6f604c"), .17)
    north.box(door, 4.75, 12.6, .4, .3, frame, .2)
    if m.detail:
        for k in range(7):
            north.panel(door-6+2*k, 1.2, .12, 3.55, frame, .2)
        for w in (east, north, avenue):
            w.panel(w.length/2, ROOF-.42, w.length, .14, "7a4639", .05)
    canopy(m, north, door)

    # Court fronts. Balcony stacks keep the survey's shallow projections.
    west = faces[5]
    balconies(m, west, 5, 4.5, 7.4)
    balconies(m, west, 6, 10.9, 16.8)
    rooms(m, west, 5, .4, 19.6, 3.4, [(4, 8), (10, 17.3)])
    rooms(m, faces[7], 7, .6, 5.4, 4.8)
    inner = faces[9]
    balconies(m, inner, 9, 3.3, 10.9)
    inner = faces[10]
    balconies(m, inner, 10, 9.6, 15.8)
    rooms(m, inner, 10, .8, 18.4, 3.5, [(9.2, 16.2)])
    inner = faces[11]
    balconies(m, inner, 11, 5.6, 11.6)
    rooms(m, inner, 11, .6, 18.4, 3.6, [(5.2, 12)])
    inner = faces[15]
    balconies(m, inner, 15, 7.1, 13.0)
    rooms(m, inner, 15, .3, 23.3, 3.5, [(6.7, 13.4)])
    rooms(m, faces[13], 13, .6, 5.0, 4.4)
    # Pale base with shared rooms opening to the terrace.
    for i in (9, 10, 11, 15):
        w = faces[i]
        w.panel(w.length/2, 3.45, w.length, .5, deck, .08)
        n = max(2, round(w.length/3.1))
        for k in range(n):
            tint = warm("6d6857") if (k+i) % 4 == 1 else glass("56747b")
            w.panel(w.length*(k+.5)/n, .35, w.length/n-.4, 3.0, tint, .08)
    roofscape(m)
    courtyard(m)
