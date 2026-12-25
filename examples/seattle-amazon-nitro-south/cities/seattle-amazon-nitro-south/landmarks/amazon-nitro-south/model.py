"""Amazon Nitro South, the eight-storey block at 7th and Blanchard, Seattle."""
from art import Paint, glass, metal, pavers, warm, washed

PLACE = dict(name="Amazon Nitro South", at=[-122.3398881, 47.6171859],
             group="attraction", angle=49.1, view=[-3, 0, 19, 18.45, 57, 22],
             detail=70, replace=[[[-32.3, -19.2], [26.9, -19.2], [26.9, 18.9], [-22.3, 18.9]]],
             lot=dict(ground=[[-36.2, -22.6], [28.2, -22.6], [28.2, 20.2], [-24.6, 20.2]],
                      surface="plaza"))

# Local frame: -Y faces Blanchard Street, +X faces 8th Avenue. Metres above mean grade.
SOFFIT, BRIDGE, PARAPET, DECK, ROOF, TOP = 9.4, 21.5, 34.75, 34.2, 38.75, 42.9
OUTER = [(-32.3, -19.2), (26.9, -19.2), (26.9, 18.9), (-22.3, 18.9)]
INNER = [(-31.8, -18.8), (26.5, -18.8), (26.5, 18.5), (-22.0, 18.5)]
STORE = [(-28.2, -16.2), (23.9, -16.2), (23.9, 15.9), (-19.8, 15.9)]
CORNER = [(-34.7, -21), (-14, -21), (-14, -15), (-27, -7), (-31, -7)]
LEVEL9 = [(-13, -18.4), (-2.2, -18.4), (-2.2, -13.3), (25.4, -13.3), (25.4, 16.9),
          (-19.9, 16.9), (-13, -10)]
PLANT = [(-12.6, -13.2), (-7.8, -13.2), (-7.8, -5.6), (17.2, -5.6), (17.2, 5), (-12.6, 5)]
FLOOR = (PARAPET-SOFFIT)/6
BAY = 3.0

NAVY = glass("1d3c63")
TONES = (glass("2a5688"), glass("16304f"), glass("356a9c"))
ROOM = warm("41597a")
LINE = metal("22303f")
WHITE = metal("d3dade")
CYAN = metal("36a5c9")
PALE = metal("aebcc0")
STONE = "a8a39a"
SHOP = glass("30454d")
FRIT = glass("a9bfbf")
CLEAR = glass("425c62")
AMBER = metal("e2a024")
SEDUM = Paint("6d7a4c")
HIGH_SEDUM = Paint("838a63")
PLANTING = Paint("4f7040")
DECKING = pavers("b5b0a6")
LOUVER = metal("56636c")


def pick(*key):
    """A repeatable value from 0 to 99."""
    n = 17
    for k in key:
        n = (n*131+k*7919+37) % 100003
    return (n*n//89) % 100


def skin(m, side, wall):
    """Unitized glass, scattered rooms and two-faced fins."""
    bays = round(wall.length/BAY)
    step = wall.length/bays
    band = 26 if side == 3 else 0
    for f in range(6):
        z = SOFFIT+f*FLOOR
        for i in range(bays):
            s = (i+.5)*step
            if s < band+step/2 and f < 3:
                continue
            n = pick(side, f, i)
            if n < 13:
                wall.panel(s, z+.5, step-.3, FLOOR-.8, ROOM, .04)
            elif m.detail and n > 50:
                wall.panel(s, z+.1, step-.08, FLOOR-.2, TONES[n % 3], .03)
        if m.detail and f:
            start = band if f < 3 else 0
            wall.panel((start+wall.length)/2, z-.06, wall.length-start, .12, LINE, .06)
    wall.panel(wall.length/2, SOFFIT-.02, wall.length, .3, LINE, .07)
    # A fin is pale from one direction and blue from the other.
    count = bays*2
    for i in range(1, count):
        s = i*wall.length/count
        half = 0
        while half < 11:
            n = pick(side, i, half, 5)
            low = 6 if s < band+.8 else 0
            dense = 62 if side == 3 and s < band else 50 if side != 3 else 34
            run = 2+n % 3
            if n < dense and half >= low:
                run = min(run, 12-half)
                fin(m, wall, s, SOFFIT+half*FLOOR/2+.12, run*FLOOR/2-.24)
                half += run+1
            else:
                half += 1


def fin(m, wall, s, z, h):
    r, d = .09, .55
    a, b = (s-r, .05), (s-r, d)
    c, e = (s+r, .05), (s+r, d)
    def p(q, height):
        return wall.pt(q[0], height, q[1])
    m.quad(p(a, z), p(b, z), p(b, z+h), p(a, z+h), WHITE)
    m.quad(p(e, z), p(c, z), p(c, z+h), p(e, z+h), CYAN)
    if m.detail:
        m.quad(p(b, z), p(e, z), p(e, z+h), p(b, z+h), PALE)


def bridge_band(m, wall):
    """Three fritted storeys on the plaza side, in line with the bridge that lands here."""
    length, h = 26, BRIDGE-SOFFIT+.15
    wall.box(length/2, SOFFIT-.15, length, .95, h, FRIT, .3, top=PALE)
    out = .81
    for f in range(3):
        z = SOFFIT+f*4.03
        for i in range(8):
            s = (i+.5)*length/8
            lit = pick(9, f, i) < 24
            if m.detail or lit:
                wall.panel(s, z+1.05, length/8-.12, 2.15, warm("7d8c88") if lit else CLEAR, out)
        if not m.detail:
            wall.panel(length/2, z+1.05, length, 2.15, CLEAR, out-.02)
    wall.panel(length/2, SOFFIT-.15, length, .5, AMBER, out+.03)
    for i in range(18):
        n = pick(4, i)
        z = SOFFIT+(n % 3)*2.0
        top = BRIDGE-(n % 2)*2.0
        s = .7+i*(length-1.4)/17
        if m.detail:
            wall.box(s, z, .12, .4, top-z, AMBER, out+.2)
        elif i % 2 == 0:
            wall.panel(s, z, .2, top-z, AMBER, out+.2)


def street_level(m):
    m.prism(STORE, 0, SOFFIT, SHOP, cap=False)
    for side, wall in enumerate(m.walls(STORE)):
        n = round(wall.length/4.3)
        step = wall.length/n
        for i in range(n):
            for f, (z, h) in enumerate(((.5, 3.7), (5.1, 3.3))):
                if pick(side, i, f, 8) < (38 if f == 0 else 20):
                    wall.panel((i+.5)*step, z, step-.35, h, warm("5a6e74"), .05)
            if m.detail:
                wall.panel(i*step+.09, 0, .18, SOFFIT, LINE, .08)
        wall.panel(wall.length/2, 4.35, wall.length, .55, LINE, .09)
    # Stone piers carry the overhang.
    for side, wall in enumerate(m.walls(OUTER)):
        n = round(wall.length/8.6)
        for i in range(n):
            wall.box((i+.12)*wall.length/n, 0, 1.0, 1.0, SOFFIT, STONE, -.95, top=False)
    # The glazed shopfront pushes out at the 7th Avenue corner.
    m.prism(CORNER, 0, 9.28, SHOP, cap=PALE)
    walls = m.walls(CORNER)
    for side in (0, 1, 3, 4):
        wall = walls[side]
        n = max(1, round(wall.length/3.4))
        step = wall.length/n
        for i in range(n):
            if pick(side, i, 21) < 45:
                wall.panel((i+.5)*step, .6, step-.4, 3.6, warm("5a6e74"), .05)
            if m.detail:
                wall.panel(i*step+.1, 0, .2, 8.5, LINE, .08)
        wall.panel(wall.length/2, 8.45, wall.length, .83, LINE, .1)
        wall.panel(wall.length/2, 4.5, wall.length, .6, LINE, .1)
    m.box(-34.0, -20.3, 0, 1.3, 1.3, 9.2, STONE, top=False)
    # Blank glass canopies with metal rims.
    walls = m.walls(OUTER)
    walls[0].box(35.3, 7.3, 28, 2.4, .25, metal("7f9596"), 1.2)
    walls[3].box(13, 7.3, 22, 1.3, .25, metal("7f9596"), .6)
    walls[2].box(42, 7.3, 13, 1.1, .25, metal("7f9596"), .55)


def rooftop(m):
    m.sides(INNER[::-1], DECK, INNER[::-1], PARAPET, LINE)
    for i in range(4):
        j = (i+1) % 4
        m.quad((*OUTER[i], PARAPET), (*OUTER[j], PARAPET), (*INNER[j], PARAPET), (*INNER[i], PARAPET), PALE)
    m.cap(INNER, DECK, DECKING)
    m.prism(LEVEL9, DECK, ROOF, glass("28465f"), cap=SEDUM)
    for side, wall in enumerate(m.walls(LEVEL9)):
        n = max(1, round(wall.length/3.3))
        for i in range(n):
            if pick(side, i, 33) < 20:
                wall.panel((i+.5)*wall.length/n, DECK+.4, wall.length/n-.3, 3.1, ROOM, .05)
            if m.detail:
                wall.panel((i+.5)*wall.length/n, DECK, .12, 4, LINE, .07)
        wall.panel(wall.length/2, ROOF-.55, wall.length, .55, LOUVER, .06)
    m.prism(PLANT, ROOF, TOP, LOUVER, cap=HIGH_SEDUM)
    if m.detail:
        m.edge(LEVEL9, ROOF+.05, .16, PALE, 4)
        m.edge(PLANT, TOP-.16, .16, PALE, 4)
        for wall in m.walls(PLANT):
            for z in (1.0, 2.0, 3.0):
                wall.panel(wall.length/2, ROOF+z, wall.length-.6, .3, LINE, .05)
    # Raised beds on the south terrace and a planted edge behind the plaza parapet.
    for x, y, w, d in ((-24.5, -13.8, 9, 4.6), (-20.3, -5.2, 5.2, 7), (-22.3, 5, 3.4, 7)):
        m.box(x, y, DECK, w, d, .55, "8b8377", top=PLANTING, bottom=False)
        if m.detail:
            for k in (-1, 0, 1):
                m.ellipsoid(x+k*w*.28, y+(k % 2)*d*.18, DECK+1, .75, .75, .6, PLANTING, 6, 4)


def build(m):
    street_level(m)
    m.sides(OUTER, SOFFIT, OUTER, PARAPET, NAVY)
    m.quad(*[(*p, SOFFIT) for p in OUTER[::-1]], washed("b9b2a6"))
    walls = m.walls(OUTER)
    for side, wall in enumerate(walls):
        skin(m, side, wall)
    bridge_band(m, walls[3])
    rooftop(m)
    for side, s in ((0, 12), (0, 40), (1, 19), (3, 13)):
        m.light(*walls[side].xy(s, -.5), 5.6, 10, "ffd9a4")
