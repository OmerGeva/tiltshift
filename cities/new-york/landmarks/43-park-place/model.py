"""The stalled Park Place tower, with the luffing crane still tied in."""
from art import glass, metal, rectangle

PLACE = dict(name="43 Park Place", at=[-74.00980262, 40.71371907], angle=-30.7,
             group="tower", detail=95, view=[0, 0, 126, 17.18, 59, 55],
             anchor=[0, 0, 196], replace=[[0, 0, 12, 10]])

PLAN = [(-13, -4.42), (-5.67, -4.42), (-5.67, -9.8), (13, -9.8),
        (13, 9.8), (-13, 9.8)]
STONE = "c1b9ae"
SILVER = metal("dce2df")
RED = metal("bf4732")
DARK = metal("414853")


def crane(m):
    x, y = -15, 3
    corners = rectangle(x, y, 2.45, 2.45)
    for a in corners:
        m.box(*a, 0, .23, .23, 207, RED)
    for wall in m.walls(corners):
        for j in range(0, 69, 1 if m.detail else 3):
            z = 3*j
            a, b = wall.pt(0, z), wall.pt(2.45, z)
            m.wire(a, wall.pt(2.45, z+(3 if m.detail else 9)), .08, RED)
            if m.detail:
                m.wire(a, b, .07, RED)
    for z in range(20, 181, 20):
        m.box(-13.5, y, z, 4, 2, .44, DARK)
    m.box(x-4, y, 207, 15, 4, 1.3, RED)
    if m.detail:
        for side in (-2, 2):
            for i in range(8):
                m.box(x-11+2*i, y+side, 208.3, .1, .1, 1.2, RED)
            m.box(x-4, y+side, 209.5, 14, .1, .1, RED)
    m.box(x-10, y, 208.3, 3, 3.8, 2.8, DARK)
    m.box(x+1, y-1, 208.3, 2.3, 2, 2.5, glass("859cac"))
    pivot = (x-7, y, 222)
    tip = (10, y, 250)
    for side in (-1, 1):
        m.beam((x, y+side, 208), pivot, .24, RED, 4)
        m.wire((x-11, y+side, 210), pivot, .09, DARK)
        m.beam((x+2, y+side, 208), tip, .19, RED, 4)
    m.wire(pivot, tip, .1, DARK)
    m.wire(tip, (10, y, 237), .06, DARK)
    m.box(10, y, 236, .62, .6, 1, RED)
    def chord(i, upper):
        t = i/21
        return (x+2+23*t-1.35*upper, y, 208+42*t+.75*upper)
    m.beam(chord(0, 1), chord(21, 1), .16, RED, 4)
    for i in range(21 if m.detail else 0):
        m.wire(chord(i, i%2), chord(i+1, 1-i%2), .1, RED)


def build(m):
    # Reflective curtain wall with narrow silver fins and dark spandrels.
    m.prism(PLAN, 0, 6, "394454", cap=False)
    m.prism(PLAN, 6, 110, glass("466481"), cap=False)
    panes = [glass(c) for c in ("527b99", "40617f", "6087a1", "486c89")]
    for wall in m.walls(PLAN):
        w = wall.length
        n = max(2, round(w/1.6))
        for i in range(n):
            s = (i+.5)*w/n
            wall.panel(s, .4, w/n-.13, 4.8, glass("273948"))
            wall.panel(s, 6, w/n-.1, 104, panes[(i*7+i//3)%4])
            if i%3 == 0:
                wall.box(i*w/n+.11, 5.6, .22, .33, 104.4, SILVER, .09)
        for j in range(26 if m.detail else 0):
            wall.panel(w/2, 6+4*j, w, .45, glass("354f68"), .1)
            wall.panel(w/2, 6.45+4*j, w, .085, metal("94afbf"), .12)
        wall.box(w/2, 5.25, w, .6, .42, DARK)
    # Open structural bays, with the west hoist and temporary mesh.
    m.box(0, 3, 110, 8, 9, 66, "847e78")
    m.box(-8, -5, 0, 2.8, 1.1, 187, "52605d")
    for x in (-9.5, -6.5):
        m.box(x, -5.6, 0, .21, .28, 187, metal("ccb580"))
    for j in range(40):
        z = 6+4*j if j < 26 else 110+4.7*(j-26)
        if j < 26 and m.detail:
            m.box(-8, -4.5, z, 2, .6, .3, DARK)
        if m.detail:
            m.box(-8, -5.65, z, 3, .22, .18, SILVER)
            m.wire((-9.45, -5.81, z), (-6.55, -5.81, z+3.9), .06, SILVER)
    for k in range(14):
        z = 110+4.7*k
        width = 25 if k < 10 else 20
        plan = rectangle(0, 1, width, 16)
        m.prism(plan, z, z+.37, STONE, bottom=True)
        for wall in m.walls(plan):
            n = round(wall.length/6)
            for j in range(n):
                m.box(*wall.xy(.35+j*wall.length/n, -.35), z+.37,
                      .63, .63, 4.33, "d6cfc3", bottom=False, top=False)
            wall.panel(wall.length/2, z+.37, wall.length-1, 1.24, "ae5943", -.8)
            if m.detail:
                wall.box(wall.length/2, z+1.61, wall.length-.7, .1, .1, RED, -.75)
    m.box(0, 1, 175.8, 20.4, 16.4, 12.2, STONE, bottom=True)
    for wall in m.walls(rectangle(0, 1, 20.4, 16.4)):
        for j in (1, 2):
            wall.panel(wall.length/2, 175.8+4*j, wall.length, .17, "897f72")
        wall.panel(2, 182, 1.4, 3, DARK)
    for x in (-7, 0, 7):
        for y in (-5, 7):
            m.box(x, y, 188, .6, .6, 7.4, STONE)
        m.box(x, 1, 195.4, .6, 12.6, .6, STONE)
    for y in (-5, 7):
        m.box(0, y, 193.8, 14.6, .5, .65, STONE)
    m.box(0, 1, 188, 6, 7, 3.5, "8c9091")
    crane(m)
