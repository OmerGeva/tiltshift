"""1776 I Street, a buff brick office block turning its corner with an open lantern."""
from math import cos, pi
from art import (rectangle, circle, brick, ashlar, glass, warm, metal,
                 pavers)

PLACE = dict(
    name='1776 I Street',
    at=[-77.0411622, 38.9009018],
    angle=0,
    group='building',
    detail=62,
    # The survey joins this block to 1722 I Street and 801 18th Street.
    # Clip this building and its entrance awning. Both neighbors stay.
    buildingCut=[
        [(-33.6, -25.5), (4.95, -25.5), (4.95, 36.1), (-33.6, 36.1)],
        [(-40.7, -10), (-33.2, -10), (-33.2, -4.5), (-40.7, -4.5)],
    ],
    view=[-14, 7, 16, 18.55, 52, 142],
)

BASE = -2
GROUND = 4.4            # estimated shop floor height
ROOF = 33.76            # survey median
FLOOR = (ROOF-GROUND)/9
WING = GROUND+8*FLOOR   # ninth floor parapet
TOP = 40.33             # survey maximum
CX, CY = -24.4, 27.1    # centre of the surveyed octagon

buff = brick("b7a287")
pale = ashlar("cfc0a6")
red = brick("93604e")
dark = metal("3f4244")
frame = metal("c9cbc3")
pane = glass("46545d")
room = warm("65706f")
white = "d5d7d3"
deck = pavers("776f6b")
iron = metal("7d979d")


def octagon(apothem):
    return circle(CX, CY, apothem/cos(pi/8), 8, pi/8)


def occupied(side, i, k):
    """A fixed scatter of rooms, identical at both levels of detail."""
    return (i*37 + k*61 + side*23 + i*k*17) % 11 < 2


def opening(m, w, s, z, side, i, k, width=1.72, height=2.12):
    if m.detail:
        w.panel(s, z-.12, width+.26, height+.24, frame, .05)
    w.panel(s, z, width, height, room if occupied(side, i, k) else pane, .09)
    if m.detail:
        w.panel(s, z, .09, height, frame, .12)
        w.panel(s, z+height*.72, width, .08, frame, .12)


def stations(piers):
    """One window in a narrow end bay and a pair in every full bay."""
    for a, b in zip(piers, piers[1:]):
        c = (a+b)/2
        yield from ((c-1.27, c+1.27) if b-a > 4 else (c,))


def wing(m, w, piers, side):
    slots = list(stations(piers))
    for i, s in enumerate(slots):
        for k in range(8):
            z = GROUND+k*FLOOR
            if k:
                w.panel(s, z-.38, 1.98, 1.02, red, .035)
            opening(m, w, s, z+.76, side, i, k)
    for a, b in zip(piers, piers[1:]):
        c, n = (a+b)/2, b-a-1.15
        w.panel(c, .35, n, 2.8, room if (round(a)+side) % 3 == 0 else pane, .07)
        w.panel(c, 3.15, n, .62, dark, .1)
        if m.detail and n > 3:
            for t in (-1, 0, 1):
                w.panel(c+t*n/3.1, .35, .1, 2.8, dark, .11)
    # Courses run behind the full-height piers.
    for z in ([GROUND-.42] + [GROUND+k*FLOOR+3.02 for k in range(7)] if m.detail
              else [GROUND-.42]):
        w.panel(w.length/2, z, w.length, .24, pale, .13)
    w.box(w.length/2, WING-.12, w.length, .5, .62, pale, -.12)
    for s in piers:
        w.box(s, BASE, .8, .5, WING+.75-BASE, buff, .02)
        w.box(s, WING+.75, 1.02, .78, .4, pale, .02)
        if m.detail:
            w.box(s, WING+1.15, .62, .5, .32, buff, .02)
            for k in range(5):
                w.panel(s, .25+k*.8, .81, .34, pale, .29)
    if m.detail:
        for a, b in zip(piers, piers[1:]):
            for z in (.72, 1.0):
                w.box((a+b)/2, WING+z, b-a-.8, .06, .06, iron, -.06)


def tower(m):
    # The recessed glass entrance fills the two lowest floors.
    low, sill = GROUND+FLOOR-1.05, GROUND+FLOOR
    m.prism(octagon(6.65), BASE, low, pane, cap=False)
    for i, w in enumerate(m.walls(octagon(6.65))):
        if i not in (1, 2, 3):
            continue
        third = w.length/3
        for j in range(3):
            w.panel(third*(j+.5), .1, third-.34, low-.5,
                    room if j != 1 else warm("a98969"), .06)
        for j in range(4):
            w.box(third*j, BASE, .12, .16, low-BASE, frame, .08)
        if m.detail:
            w.panel(w.length/2, 3.05, w.length, .11, frame, .15)
            if i == 2:
                m.column(*w.xy(w.length/2, .15), 0, 1.08, 2.65, dark, 12)
    for x, y in octagon(6.9)[1:5]:
        m.column(x, y, BASE, .36, low-BASE, metal("8b8c88"), 8, cap=False)
    m.prism(octagon(7.36), low, sill, dark, bottom=True)

    shaft = octagon(6.5)
    m.prism(shaft, sill, ROOF+.14, buff, deck)
    for i, w in enumerate(m.walls(shaft)):
        if i > 4:
            continue
        # Adjoining wings hide all but the top floor on the two inner diagonals.
        for k in range(1 if i in (1, 2, 3) else 8, 9):
            z = GROUND+k*FLOOR
            for j, s in enumerate((w.length/2-1.05, w.length/2+1.05)):
                opening(m, w, s, z+.72, 5+i, j, k, 1.62, 2.16)
            if m.detail:
                w.panel(w.length/2, z+.3, w.length, .2, pale, .04)
        w.panel(w.length/2, ROOF-.36, w.length, .5, pale, .07)

    # Eight tall piers and paired openings frame a roofless belvedere.
    ring = octagon(5.75)
    for i, (x, y) in enumerate(ring):
        a = pi/8+i*pi/4
        m.box(x, y, ROOF, 1.08, 1.18, TOP-ROOF-.3, buff, a)
        m.box(x, y, TOP-.3, 1.24, 1.34, .3, pale, a)
        px, py = octagon(6.35)[i]
        m.box(px, py, ROOF-2.7, .8, .95, 3.75, buff, a)
        m.box(px, py, ROOF+1.05, .95, 1.1, .28, pale, a)
        if i in (1, 2, 3, 4):
            m.light(CX+(px-CX)*1.08, CY+(py-CY)*1.08, ROOF+1.5, 3.4, "ffc27d")
    for w in m.walls(ring):
        c = w.length/2
        w.box(c, 38.0, w.length, .62, 1.25, buff)
        w.box(c, ROOF, .46, .5, 38.0-ROOF, buff)
        w.box(c, ROOF+.1, w.length, .5, .42, pale)
        if m.detail:
            w.panel(c, 38.38, w.length-1.1, .46, red, .34)
            w.box(c, ROOF+1.12, w.length, .07, .07, iron)
    if m.detail:
        hub = circle(CX, CY, .95, 12)
        m.edge(hub, 38.1, .1, white, 4)
        for i, (x, y) in enumerate(ring):
            t = .95/(5.75/cos(pi/8))
            m.wire((x, y, 38.3), (CX+(x-CX)*t, CY+(y-CY)*t, 38.1), .03, "d2d5d2")


def rooftop(m):
    """An estimated layout on the surveyed 3.05 m facade module.

    Counted from the south-west corner of the main roof, so that no position
    here depends on the overhead photo.
    """
    def at(i, j):
        return -30+3.05*i, -25.5+3.05*j

    def area(a, b, c, d):
        (x, y), (u, v) = at(a, b), at(c, d)
        return (x+u)/2, (y+v)/2, u-x, v-y

    # A light membrane roof wraps the dark paved terrace.
    for block in ((.5, 4, 4, 15), (4, 15.2, 7, 18)):
        m.cap(rectangle(*area(*block)), ROOF+.09, deck)
    # Mechanical penthouse with a sports court and a cooling well inside it.
    top, screen = ROOF+5, "c0beb6"
    m.prism([at(*q) for q in ((4, 4), (6, 4), (6, 7), (9, 7), (9, 12),
                              (6, 12), (6, 15), (5, 15), (4, 14))],
            ROOF, top, screen, white)
    for block in ((6, 14.9, 9, 15), (8.9, 12, 9, 14.9),
                  (6, 4, 9, 4.1), (8.9, 4.1, 9, 7)):
        x, y, w, d = area(*block)
        m.box(x, y, ROOF, w, d, 5, screen)
    m.cap(rectangle(*area(6, 12, 8.9, 14.9)), ROOF+.12, "56636c")
    x, y, w, d = area(7, 4.5, 8, 6.5)
    m.box(x, y, ROOF, w, d, 3.5, "9ba4a5")
    for t in (-.25, .25):
        m.column(x, y+d*t, ROOF+3.5, 1.2, .28, "4f5a5f", 12)
    # Terrace canopy beside the penthouse.
    x, y, w, d = area(1.75, 9.5, 3.25, 12)
    m.box(x, y, ROOF+2.9, w, d, .2, metal("62676a"))
    if m.detail:
        for u in (-.42, .42):
            for v in (-.42, .42):
                m.box(x+w*u, y+d*v, ROOF, .16, .16, 2.9, dark)
        m.cap(rectangle(*area(7, 13.5, 8, 14.8)), ROOF+.16, "82908f")
        for q in ((5, 13), (5, 8), (7, 11), (8, 9)):
            m.column(*at(*q), top, .72, .65, "bfc3c0", 10)
        for q in ((5, 11), (7, 9), (5, 9.5)):
            m.box(*at(*q), top, 1.7, 1.7, .75, "c8cbc6")
        for a, b in (((.5, 4), (.5, 15)), ((.5, 4), (4, 4)),
                     ((4, 18), (7, 18)), ((7, 18), (7, 15.2))):
            w = m.wall(at(*a), at(*b))
            w.box(w.length/2, ROOF+1.0, w.length, .06, .07, iron)
            w.row(max(2, round(w.length/2)), ROOF, 1.0, .06, iron)


def build(m):
    core = [(-30, -25.5), (4.9, -25.5), (4.9, 32.4), (-20.6, 32.4),
            (-20.6, 23.6), (-30, 23.6)]
    m.prism(core, BASE, ROOF, buff, white)
    m.prism([(-33, -13.9), (-30, -13.9), (-30, 23.97), (-33, 23.97)],
            BASE, WING, buff, deck)
    m.prism([(-20.95, 32.4), (4.9, 32.4), (4.9, 35.4), (-20.95, 35.4)],
            BASE, WING, buff, deck)

    west = m.wall((-33, 23.97), (-33, -13.9))
    wing(m, west, [23.97-y for y in (23.13, 20.09, 14, 7.98, 1.83, -4.27, -10.32, -13.38)], 0)
    north = m.wall((4.9, 35.4), (-20.95, 35.4))
    wing(m, north, [4.9-x for x in (3.72, .68, -5.38, -11.5, -17.55, -20.5)], 1)
    # Narrow returns beside the tower.
    for side, a, b in ((2, (-30.95, 23.97), (-33, 23.97)),
                       (3, (-20.95, 35.4), (-20.95, 33.65))):
        w = m.wall(a, b)
        for k in range(1, 8):
            opening(m, w, w.length/2, GROUND+k*FLOOR+.76, side, 0, k, 1.05, 2.12)

    # Set-back top floor, recessed south bay and plainer alley fronts.
    for side, a, b, first in ((11, (-30, 19), (-30, -14), 8),
                              (12, (4.5, 32.4), (-17.5, 32.4), 8),
                              (13, (-30, -14), (-30, -25.3), 0),
                              (14, (-13.8, -25.5), (4.9, -25.5), 0),
                              (15, (4.9, -25.5), (4.9, 4.9), 0)):
        w = m.wall(a, b)
        n = max(1, round(w.length/3.04))
        for i in range(n):
            for k in range(first, 9):
                opening(m, w, w.length*(i+.5)/n, GROUND+k*FLOOR+.76, side, i, k)
        w.box(w.length/2, ROOF, w.length, .34, .45, pale, -.17)
    # Close the clipped party walls where the neighbors stand taller.
    m.wall((4.92, 35.4), (4.92, 32.4)).panel(1.5, WING, 3, ROOF-WING, "aaa08f", 0)
    m.wall((-30, -25.48), (-33, -25.48)).panel(1.5, BASE, 3, ROOF-BASE, "aaa08f", 0)
    # Coping covers the roof joint with 1722 I Street.
    m.box(4.86, 18.8, ROOF-.1, .42, 27.2, .42, white)
    # Surveyed entrance awning on 18th Street.
    m.box(-37.2, -7.4, 3.0, 6.0, 2.82, .34, "4b4543")
    for y in (-8.55, -6.25):
        m.box(-39.9, y, BASE, .12, .12, 3-BASE, dark)

    tower(m)
    rooftop(m)
