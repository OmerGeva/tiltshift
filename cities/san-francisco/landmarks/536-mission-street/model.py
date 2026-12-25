"""536 Mission Street. An original reconstruction in metres. See source.json.

Local +X follows Mission Street to the northeast, +Y runs back to the alley.
Three joined parts: a stepped concrete and brick wing with two round shafts,
a glazed link behind a sunken court, and a 1920s loft on the Ecker corner.
"""
from math import cos, sin, pi
from zlib import crc32
from art import brick, circle, glass, metal, pavers, window

WEST, EAST = -26.0, -1.95
PIT = [(4.4, -27.6), (12.5, -27.6), (12.5, -8.9), (3.2, -8.9), (3.2, -26.4)]
PLACE = dict(name="536 Mission Street", at=[-122.3989141, 37.7892735], angle=45,
             group="building", order=94, view=[-1, -13, 11, 19.6, 41, -40], detail=54,
             cut=[[(-1.8, -27.6), (12.5, -27.6), (12.5, -9), (-1.8, -9)]],
             replace=[[(-29.8, -1.2), (-24.4, -1.2), (-24.4, -31.4), (-1.3, -31.4), (-1.3, -11),
                       (12.2, -11), (12.2, -31.9), (27.5, -31.9), (27.5, 26.2), (-29.8, 26.2)]])

CONCRETE, PALE = "b9b0a1", "c8c0b2"
BRICK, PINK, TRIM = brick("8f5646"), "c6a496", "d2b4a6"
DARK, FRAME = glass("3a3f40"), metal("4a4b49")
ROOF, WHITE, PLANT = "c9c5bb", "d8d5cc", "a3a6a3"
ROOMS = [window("a98f68"), window("9a8362"), window("b59b74")]

# Floor heights, then each floor edge on Mission Street, the alley and the west.
Z = [0, 3.0, 6.0, 9.7, 13.4, 17.1, 20.8, 24.5]
FRONT = [-26.9, -27.6, -27.8, -28.6, -30.0, -31.6, -31.6]
BACK = [21.4, 22.0, 22.2, 23.0, 24.4, 26.0, 26.0]
SIDE = [-23.4, -24.2, -24.2, -24.4, -25.2, WEST, WEST]


def occupied(*key):
    """The same scattered rooms in both levels of detail."""
    n = crc32("/".join(str(int(k)) for k in key).encode()) >> 5
    return n % 100 < 18, n // 100


def strip(m, wall, s0, s1, z, h, n, key, out=.06):
    """One dark sheet, a few lit rooms, and mullions close up."""
    wall.panel((s0+s1)/2, z, s1-s0, h, DARK, out)
    w = (s1-s0)/n
    for i in range(n):
        on, pick = occupied(key, i, z*10)
        if on:
            wall.panel(s0+(i+.5)*w, z+.12, w-.16, h-.24, ROOMS[pick % 3], out+.05)
    if m.detail:
        for i in range(n+1):
            wall.panel(s0+i*w, z, .1, h, FRAME, out+.09)


def rounded(front, west, back, east=EAST, r=4.0, face=-27.6):
    """A floor whose court corner is a quarter circle."""
    arc = [(east-r+r*cos(a), face+r+r*sin(a)) for a in [-pi/2+pi/2*i/6 for i in range(7)]]
    lead = [(west, front), (-9.3, front)]
    if front != face:
        lead.append((-9.3, face))
    return lead+arc+[(east, back), (west, back)]


def shaft(m, y, front):
    """A round stair shaft. Its top slopes, with one squared corner."""
    x, r = -9.3, 3.35
    m.column(x, y, -1.4, r, 27.3, CONCRETE, 28, cap=False)
    sign = 1 if front else -1
    ring = []
    for px, py in circle(x, y, r, 28):
        if px < x-.01 and (py-y)*sign > .01:
            if not ring or ring[-1] != (x-r, y+sign*r):
                ring.append((x-r, y+sign*r))
        else:
            ring.append((px, py))
    top = [30.0+(py-y)/r*1.7*sign for _, py in ring]
    for i, a in enumerate(ring):
        j = (i+1) % len(ring)
        b = ring[j]
        m.quad((*a, 25.9), (*b, 25.9), (*b, top[j]), (*a, top[i]), CONCRETE)
        m.tri((x, y, 30.0), (*a, top[i]), (*b, top[j]), PALE)
    if m.detail:
        for z in (3.4, 7.1, 10.8, 14.5, 18.2, 21.9):
            m.column(x, y, z, r+.025, .1, "877f73", 28, cap=False)


def rim(m, ring, inner, z, top, paint, roof, roof_z, holes=()):
    """A parapet with a visible inside face and a flat roof."""
    m.sides(ring, z, ring, top, paint)
    m.cap(ring, top, paint, [inner])
    m.sides(inner[::-1], roof_z, inner[::-1], top, paint)
    m.cap(inner, roof_z, roof, holes)


def wing(m):
    # Ground to sixth floor. The slabs step out as they rise, front and back.
    for i in range(6):
        lo, hi = Z[i]+(.5 if i else -1.4), Z[i+1]-.55
        front, back, side = FRONT[i]+1.4, BACK[i]-1.4, SIDE[i]+.35
        glassy = i in (0, 2)
        body = rounded(front, side, back, EAST-.12, 3.9, -27.45 if i else -26.4)
        m.prism(body, lo, hi, DARK if glassy else BRICK, cap=False)
        # Mission Street, left of the shaft: glass below, curved brick above.
        w = m.wall((side, front), (-12.4, front))
        if i < 3:
            strip(m, w, .3, w.length, max(lo, .15), hi-max(lo, .15), 6, 10+i)
        else:
            strip(m, w, .2, 2.3, lo, hi-lo, 1, 20+i)
            edge = FRONT[i]+.35
            m.box(-14.8, (edge+front)/2, lo, 4.8, front-edge, hi-lo, DARK, top=False, bottom=False)
            strip(m, m.wall((-17.2, edge), (-12.4, edge)), 0, 4.8, lo, hi-lo, 3, 30+i)
            bow = [(-21.0, front), (-21.0, edge+.5), (-19.0, edge+.5)]
            bow += [(-19+1.7*sin(a), edge+2.2-1.7*cos(a)) for a in (pi/8, pi/4, 3*pi/8, pi/2)]
            for a, b in zip(bow, bow[1:]):
                m.quad((*a, lo), (*b, lo), (*b, hi), (*a, hi), BRICK)
        # Court side, continuous ribbon windows behind the curved corner.
        if i > 1:
            strip(m, m.wall((EAST-.12, -22.4), (EAST-.12, -11.6)), 0, 10.8, lo, hi-lo, 7, 40+i)
        # Alley side.
        w = m.wall((-12.4, back), (side, back))
        strip(m, w, .3, w.length-(2 if i > 2 else .4), max(lo, .15), hi-max(lo, .15), 6, 50+i)
        # West side: brick bays with separate windows.
        w = m.wall((side, -2.4), (side, front))
        if i:
            for j in range(4):
                strip(m, w, 2.1+j*5.7, 5.1+j*5.7, lo, hi-lo, 2, 60+i*5+j)
        else:
            strip(m, w, .4, w.length-.4, .15, hi-.15, 9, 60)
    for i in range(1, 6):
        m.prism(rounded(FRONT[i], SIDE[i], BACK[i]), Z[i]-.55, Z[i]+.5, CONCRETE, bottom=True)

    # The seventh floor has open terraces beside the shaft.
    slab = [(WEST, -31.6), (EAST, -31.6), (EAST, 26), (WEST, 26)]
    m.prism(slab, 20.15, 20.95, CONCRETE, bottom=True)
    body = [(-25.7, -26.6), (-16.6, -26.6), (-16.6, -31.3), (-11, -31.3), (-11, -27.2),
            (EAST-.1, -27.2), (EAST-.1, 25.6), (-25.7, 25.6)]
    m.prism(body, 20.95, 24.0, BRICK, cap=False)
    strip(m, m.wall(body[0], body[1]), .4, 8.7, 20.95, 3.05, 4, 71)
    strip(m, m.wall(body[2], body[3]), 0, 4.2, 20.95, 3.05, 3, 72)
    strip(m, m.wall(body[1], body[2]), .1, 4.6, 20.95, 3.05, 3, 73)
    strip(m, m.wall(body[4], body[5]), 5, 8.9, 20.95, 3.05, 2, 74)
    strip(m, m.wall(body[5], (EAST-.1, -11.6)), 0, 15.6, 20.95, 3.05, 10, 75)
    strip(m, m.wall((-12.4, 25.6), (-25.7, 25.6)), .3, 13, 20.95, 3.05, 8, 76)
    m.box(-25.8, -29, 20.95, .35, 4.9, 3.05, BRICK, top=False, bottom=False)
    for a, b in (((-25.6, -31.45), (-16.7, -31.45)), ((-5.9, -31.45), (-2.1, -31.45)),
                 ((-2.1, -31.45), (-2.1, -27.3))):
        w = m.wall(a, b)
        w.panel(w.length/2, 21.05, w.length, .85, glass("58666a"), 0)
        if m.detail:
            m.beam((*a, 22), (*b, 22), .05, FRAME, 4)

    # The roof edge, with the skylit openings above the west terrace.
    inner = [(WEST+.55, -31.05), (EAST-.55, -31.05), (EAST-.55, 25.45), (WEST+.55, 25.45)]
    hole = [(-24.6, -30.4), (-16.9, -30.4), (-16.9, -27.4), (-24.6, -27.4)]
    rim(m, slab, inner, 24.0, 25.9, CONCRETE, ROOF, 24.6, [hole])
    m.cap(slab, 24.0, CONCRETE, [hole])
    m.sides(hole[::-1], 24.0, hole[::-1], 24.6, CONCRETE)
    for i in range(1, 6):
        m.box(-24.6+i*7.7/6, -28.9, 24.0, .32, 3, .58, CONCRETE)

    shaft(m, -28.7, True)
    shaft(m, 22.8, False)

    # Service bay on the west, between two square shafts.
    for y0, y1 in ((-2.3, 2.7), (20.9, 26.05)):
        m.box(-27.9, (y0+y1)/2, -1.4, 6.1, y1-y0, 30.3, CONCRETE, top=PALE)
    m.box(-28.1, 11.8, -1.4, 5.0, 18.2, 26.6, BRICK, top=ROOF)
    m.box(-30.5, 11.8, 23.8, .5, 18.2, 5.0, CONCRETE)
    w = m.wall((-30.6, 20.9), (-30.6, 2.7))
    for i in range(1, 7):
        w.panel(9.1, Z[i]-.5, 18.2, 1.0, CONCRETE, .06)
        for j in range(3):
            strip(m, w, 1.6+j*5.6, 5.4+j*5.6, Z[i]+.5, 2.4, 2, 90+i*4+j)

    # Rooftop plant. Outlines and heights follow the laser survey.
    for x, y, w, d, top in ((-13.75, 9.7, 6.6, 11.4, 28.1), (-13.75, -6.1, 4.5, 6.9, 28.1),
                            (-14.0, -15.8, 6.8, 11.8, 28.1), (-15.0, -18.6, 4.6, 6.0, 30.0)):
        m.box(x, y, 24.6, w, d, top-24.6, WHITE, bottom=False)
    if m.detail:
        for x, y, w, d, h in ((-20.7, 12.6, 6.6, 2, 1.2), (-20.5, 19.3, 7.2, .8, 1.5),
                              (-6, 12.6, 6.8, 1.5, 1.1), (-20.6, -14, 6.8, 2.4, 1.2),
                              (-6, -19.7, 6.8, 2, 1.0), (-13, 2.7, 21.8, .7, 1.3),
                              (-26.6, 8.0, 3.8, 4.2, 3.6)):
            m.box(x, y, 24.62, w, d, h, PLANT, bottom=False)
        m.box(-15.0, -18.6, 30.0, 2.6, 4.2, .12, FRAME, bottom=False)


def link(m):
    ring = [(-2.05, -11.6), (12.55, -11.6), (12.55, 3), (-2.05, 3)]
    inner = [(-1.6, -11.1), (12.1, -11.1), (12.1, 2.6), (-1.6, 2.6)]
    rim(m, ring, inner, 3.0, 25.9, CONCRETE, ROOF, 24.6)
    m.cap(ring, 3.0, CONCRETE)
    # Set back at the court and the lobby.
    m.box(5.2, -6.0, -3.9, 14.4, 6, 6.9, DARK, top=False, bottom=False)
    lobby = m.wall((-1.9, -9.0), (12.4, -9.0))
    for s in (3.0, 6.2):
        lobby.panel(s, .3, 2.5, 2.4, ROOMS[2], .06)
    front = m.wall(*ring[:2])
    for i in range(2, 7):
        strip(m, front, .1, 14.5, Z[i]+.5, Z[i+1]-Z[i]-1.05 if i < 6 else 2.7, 9, 110+i)
    # Sloping glass canopy over the entrance.
    a, b, c, d = (-1.9, -17, 6.2), (12.5, -17, 6.2), (12.5, -11.66, 9.2), (-1.9, -11.66, 9.2)
    m.quad(a, b, c, d, glass("4c5a62"))
    m.box(5.3, -17, 5.3, 14.4, .3, .95, metal("6b6260"))
    m.quad((-1.9, -16.9, 5.4), (12.5, -16.9, 5.4), (12.5, -11.7, 5.4), (-1.9, -11.7, 5.4), CONCRETE)
    if m.detail:
        for i in range(10):
            x = -1.9+14.4*i/9
            m.beam((x, -17, 6.25), (x, -11.7, 9.25), .05, FRAME, 4)
        for t in (1/3, 2/3):
            y, z = -17+5.3*t, 6.25+3*t
            m.beam((-1.9, y, z), (12.5, y, z), .05, FRAME, 4)
    # Sloped plant screen and the two cooling towers.
    x0, x1, y0, y1 = -2.0, 11.0, -3.4, 2.95
    foot = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    high = [30.2, 30.2, 27.2, 27.2]
    for i in range(4):
        j = (i+1) % 4
        m.quad((*foot[i], 24.6), (*foot[j], 24.6), (*foot[j], high[j]), (*foot[i], high[i]), WHITE)
    m.quad(*[(*p, z) for p, z in zip(foot, high)], WHITE)
    m.box(4.4, -6.7, 24.6, 11.0, 4.4, 2.6, PLANT, bottom=False)
    for x in (1.3, 7.5):
        m.column(x, -6.7, 27.2, 2.2, 2.4, WHITE, 16, cap=False)
        m.column(x, -6.7, 28.2, 2.15, .1, FRAME, 16)


def court(m):
    """Sunken brick court, the entrance bridge beside it and the round stair."""
    floor = -3.9
    m.cap(PIT, floor, pavers("8f5f50"))
    for a, b in zip(PIT, PIT[1:]+PIT[:1]):
        if a[1] == b[1] == -8.9:
            continue
        m.quad((*b, floor), (*a, floor), (*a, .12), (*b, .12), CONCRETE)
    m.box(5.2, -9.0, floor, 14.4, .2, 3.9, DARK, top=False, bottom=False)
    # Bridge and forecourt paving, just above the pavement.
    m.box(.62, -19.5, -.7, 5.05, 16.2, .92, pavers("9a6656"), bottom=False)
    m.box(5.2, -10.3, -.35, 14.4, 2.4, .57, pavers("9a6656"))
    rail = [(12.4, -27.75), (4.35, -27.75), (3.05, -26.45), (3.05, -17.5)]
    for a, b in zip(rail, rail[1:]):
        w = m.wall(a, b)
        w.box(w.length/2, .1, w.length, .3, .75, PALE)
    m.column(7.0, -10.9, floor, 1.7, 9.3, CONCRETE, 16, cap=False)
    for z in (-1.2, 1.9, 4.2):
        m.column(6.7, -15.0, z, 1.9, 1.1, CONCRETE, 16)
    m.column(6.7, -15.0, floor, .3, 8, CONCRETE, 6)
    m.box(11.6, -22, floor, 1.5, 8.5, .7, CONCRETE, top="5d7b45")
    if m.detail:
        m.column(7.6, -23.0, floor, 1.9, .5, PALE, 20)
        for x, y in ((5.4, -19.4), (8.0, -19.4), (10, -26)):
            m.box(x, y, floor+.7, 1.8, .9, .07, FRAME)
        for a, b in zip(rail, rail[1:]):
            m.beam((*a, 1.15), (*b, 1.15), .04, FRAME, 4)
        for x in (-4.6, -2.2, .2):
            m.column(x, -29.6, 0, .07, 10.2, metal("d0d2d0"), 6)
    m.light(5, -14, 3.5, 7, "ffc98c")


def loft(m):
    ring = [(-1.9, 3.05), (12.6, 3.05), (12.6, -31.9), (27.05, -31.9), (27.05, 26.1), (-1.9, 26.1)]
    inner = [(-1.5, 3.45), (13, 3.45), (13, -31.5), (26.65, -31.5), (26.65, 25.7), (-1.5, 25.7)]
    m.sides(ring, -1.4, ring, 5.0, PINK)
    rim(m, ring, inner, 5.0, 22.0, PINK, ROOF, 21.1)
    mission, ecker, alley = m.wall(ring[2], ring[3]), m.wall(ring[3], ring[4]), m.wall(ring[4], ring[5])
    plaza = m.wall(ring[1], ring[2])
    for k, (w, bays) in enumerate(((mission, 3), (ecker, 12), (alley, 6))):
        pitch = w.length/bays
        for f in range(4):
            z = 6.75+f*3.72
            for i in range(bays):
                s = (i+.5)*pitch
                on, pick = occupied(k+7, f, i)
                w.panel(s, z, 3.6, 2.35, ROOMS[pick % 3] if on else glass("4b5d66"), .04)
                if m.detail:
                    w.box(s, z-.16, 3.8, .22, .16, TRIM, .08)
                    for t in (-.6, .6):
                        w.panel(s+t, z, .09, 2.35, FRAME, .09)
        # Belt course and the plain cornice.
        w.box(w.length/2, 4.95, w.length+.3, .3, .4, TRIM, .1)
        w.box(w.length/2, 21.15, w.length+.7, .7, .5, TRIM, .2)
        if m.detail:
            w.box(w.length/2, 20.55, w.length+.2, .2, .2, TRIM, .06)
            for i in range(bays+1):
                w.panel(min(w.length-.25, max(.25, i*pitch)), 5.4, .5, 15.1, TRIM, .05)
    # Brick base with dark arches on Mission, wrapping one bay of Ecker.
    mission.panel(7.225, -1.4, 14.45, 6.3, BRICK, .08)
    ecker.panel(2.5, -1.4, 5, 6.3, BRICK, .08)
    plaza.panel(24.9, -3.9, 20, 8.8, BRICK, .08)
    for i in range(3):
        mission.arch((i+.5)*mission.length/3, 0, 3.0, 3.9, DARK, .14, 8 if m.detail else 4)
    ecker.arch(2.5, 0, 3.0, 3.9, DARK, .14, 8 if m.detail else 4)
    for w, bays, first in ((ecker, 12, 1), (alley, 6, 0)):
        pitch = w.length/bays
        for i in range(first, bays):
            on, pick = occupied(bays, i, 3)
            w.panel((i+.5)*pitch, .9, 3.6, 3.3, ROOMS[pick % 3] if on else DARK, .06)
            if m.detail:
                w.panel((i+.5)*pitch, .9, .1, 3.3, FRAME, .1)
    # The court wall is almost blank.
    for f in range(4):
        plaza.panel(27.6, 7.2+f*3.72, .8, 1.5, DARK, .05)

    # Rooftop plant and duct runs from the laser survey.
    for x, y, w, d, top in ((10.3, 22.9, 7.9, 5.6, 24.0), (9.7, 17.3, 6.3, 5.4, 25.5),
                            (9.5, 12.0, 6.0, 5.1, 24.2), (15.6, 8.1, 5.6, 2.4, 24.0),
                            (15.4, -23.7, 4.6, 5.7, 26.7), (15.9, -28.5, 5.2, 2.8, 24.0),
                            (14.6, -17.7, 2.9, 6.0, 24.0), (1.5, 9.4, 5.6, 8.6, 23.0)):
        m.box(x, y, 21.1, w, d, top-21.1, WHITE, bottom=False)
    if m.detail:
        for x, y, w, d, h in ((18.6, 11.9, 7, .9, .9), (21.4, 6.5, .9, 11, .9),
                              (17.6, 1.4, 1.8, 7, 1.7), (22.6, .6, 1.2, 1.2, 1.1),
                              (22.4, -15.5, .8, 9, .6), (20.6, 20.5, 2.2, 1.6, .8)):
            m.box(x, y, 21.12, w, d, h, PLANT, bottom=False)


def build(m):
    wing(m)
    link(m)
    court(m)
    loft(m)
