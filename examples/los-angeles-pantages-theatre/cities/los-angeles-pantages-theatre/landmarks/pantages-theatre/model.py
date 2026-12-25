"""Hollywood Pantages Theatre, 1930: a two-storey arcade in front of a tall auditorium.

Z is measured from the Hollywood Boulevard sidewalk, on the negative Y side.
Walls, roofs, statue piers, canopy, blade and pylon follow 2023 federal lidar.
Ornament is reduced to plain original shapes and every sign face is blank.
"""
from art import ashlar, glass, lit, metal, rectangle, warm, washed

FRONT = [(-25.8, -31.2), (35.6, -31.2), (38.2, -28.4), (38.2, 5.6), (36.2, 8.9), (-25.8, 8.9)]
SITE = [(-30.5, -4.5), (-25.8, -4.5), (-25.8, -31.2), (35.6, -31.2), (38.2, -28.4),
        (38.2, 5.6), (36.2, 8.9), (24.4, 8.9), (24.4, 54.3), (24.9, 54.3), (24.9, 61.4),
        (16, 61.4), (16, 63.55), (-8, 63.55), (-8, 54.3), (-22.7, 54.3), (-24.4, 43), (-24.4, 8.9), (-30.5, 8.9)]
LOT = [(-31.4, -5.4), (-26.7, -5.4), (-26.7, -32.1), (36, -32.1), (39.1, -28.8),
       (39.1, 5.9), (36.6, 9.8), (25.4, 9.8), (25.4, 61.9), (16.5, 61.9), (16.5, 64.05),
       (-8.7, 64.05), (-8.7, 55.2), (-23.5, 55.2), (-25.3, 43.2), (-25.3, 9.8), (-31.4, 9.8)]

PLACE = dict(name="Pantages Theatre", at=[-118.32575, 34.10205], angle=.2,
             group="attraction", view=[4, 1, 8, 18.85, 56, -4], detail=70,
             replace=[SITE], lot=dict(ground=LOT, surface="plaza"))

STONE = ashlar("d9d5c9")
PLAIN = "cfcabd"          # plain rendered concrete, no openings
PIER = "e2ded3"
COPE = "ebe7dc"
SAGE = "b0ab7c"
SAGE_DARK = "86845f"
BLACK = metal("2b2b2f")
IRON = metal("4b4d4c")
SILVER = metal("b9bdbd")
PANE = glass("35434c")
SHOP = glass("2f3a41")
ROOM = warm("4a4a45")
STORE = warm("5b5548")
DECK = "b7b0a2"
WHITE = "e3e3de"
UNIT = metal("a9aca9")
SIGN = metal("59605f")
NEON = lit("ffb978")

ROOF, PARAPET, PIERTOP = 11.4, 13.3, 14.0
CX = .35                                   # centre of the blade, pylon and canopy


def solid(m, x0, y0, x1, y1, z0, z1, paint, top=None):
    m.box((x0+x1)/2, (y0+y1)/2, z0, x1-x0, y1-y0, z1-z0, paint, top=top, bottom=False)


def rim(m, x0, y0, x1, y1, z0, z1, paint, t=.35):
    """A parapet around a roof, without a lid."""
    solid(m, x0, y0, x1, y0+t, z0, z1, paint, COPE)
    solid(m, x0, y1-t, x1, y1, z0, z1, paint, COPE)
    solid(m, x0, y0+t, x0+t, y1-t, z0, z1, paint, COPE)
    solid(m, x1-t, y0+t, x1, y1-t, z0, z1, paint, COPE)


def shopfront(m, w, s, width, on, o=0):
    w.panel(s, .5, width, 2.75, STORE if on else SHOP, o+.04)
    w.panel(s, 3.45, width, 1.35, SAGE, o+.06)
    if m.detail:
        w.panel(s, 0, width, .5, BLACK, o+.07)
        w.panel(s, 3.8, width*.68, .5, SIGN, o+.1)
        w.box(s, 3.2, width, .3, .22, IRON, o+.12)
        for t in (-width/6, width/6):
            w.panel(s+t, .5, .08, 2.7, IRON, o+.08)


def relief(m, w, s, z, width, h, out=.07):
    """A generic sunburst panel. Original pattern, not a copy of the castings."""
    w.panel(s, z, width, h, SAGE, out)
    if m.detail:
        for i in range(5):
            t = (i-2)*width*.19
            w.panel(s+t, z+.15, width*.075, h*(.78-.13*abs(i-2)), SAGE_DARK, out+.04)
        w.box(s, z-.12, width+.16, .22, .12, COPE, .09)


def opening(m, w, s, width, on, z=6.95, h=2.75, o=0):
    w.panel(s, z, width, h, ROOM if on else PANE, o+.05)
    if m.detail:
        w.panel(s, z+h*.63, width, .1, IRON, o+.1)
        w.panel(s, z, .09, h*.63, IRON, o+.1)


def bay(m, w, s, on, shop, width=2.15):
    shopfront(m, w, s, 3.0, shop) if shop is not None else None
    w.panel(s, 4.95, width, 1.95, SAGE_DARK, .06)          # pierced metal grille
    if m.detail:
        for t in (-.75, -.38, .38, .75):
            w.panel(s+t, 5.05, .13, 1.7, SAGE, .1)
        w.panel(s, 5.05, .52, 1.05, BLACK, .11)
    opening(m, w, s, width, on)
    relief(m, w, s, 9.95, width, 1.2)


def pier(m, w, s, width=1.3, base=True):
    w.box(s, 0, width, .7, 12.75, PIER, .0, COPE)
    if base:
        w.box(s, 0, width*.72, .5, 4.9, BLACK, .3)
        if m.detail:
            w.box(s, 4.9, width*.46, .44, .5, BLACK, .3)
    if m.detail:
        for t in (-.36, 0, .36):
            w.panel(s+t, 5.9, .1, 6.5, "c4bfb2", .38)


def statue_bay(m, w, s, on, shop):
    """The projecting pier with its narrow window and an abstract rooftop figure."""
    for t in (-1.38, 1.38):
        w.box(s+t, 0, 1.55, 1.1, PIERTOP, PIER, -.05, COPE)
    w.box(s, 0, 1.25, .8, 13.1, STONE, -.2)
    if shop is not None:
        shopfront(m, w, s, 1.2, shop, .2)
    opening(m, w, s, 1.15, on, 6.2, 3.1, .2)
    relief(m, w, s, 9.75, 1.15, .95, .23)
    w.box(s, 10.95, 1.5, .75, .4, SAGE, .3)
    w.box(s, 11.35, .92, .62, 2.55, SAGE, .24)
    w.box(s, 13.9, .5, .48, .8, SAGE, .24)
    if m.detail:
        for t in (-.55, .55):
            w.box(s+t, 13.1, .3, .5, .62, SAGE, .24)
            w.box(s+t, 11.35, .2, .36, .8, SAGE_DARK, .42)


def frontage(m):
    m.prism(FRONT, 0, ROOF, STONE, DECK)
    south, corner, east, turn, north, west = m.walls(FRONT)
    for w, top in ((south, PARAPET), (corner, PARAPET), (east, PARAPET),
                   (turn, PARAPET), (north, PARAPET), (west, 12.3)):
        w.box(w.length/2, ROOF, w.length, .42, top-ROOF, STONE, -.21, COPE)
    # South wall distances start at the west corner.
    x = lambda v: v+25.8
    for k, v in enumerate((-18.6, -14.5, -10.4, 11.1, 15.2, 19.3, 28.0, 32.4)):
        bay(m, south, x(v), k in (1, 5, 6), k in (0, 1, 2, 4, 6))
    for v in (-16.55, -12.45, 13.15, 17.25, 30.2, 34.75):
        pier(m, south, x(v))
    for v, on, shop in ((-23.2, False, False), (-6.2, True, None),
                        (6.9, False, None), (23.6, False, True)):
        statue_bay(m, south, x(v), on, shop)
    bay(m, corner, corner.length/2, True, True, 1.9)
    y = lambda v: v+28.4
    for k, v in enumerate((-25.5, -21.1, -11.6, -7.0, -2.4)):
        bay(m, east, y(v), k in (1, 3), k in (0, 3))
    for v in (-27.6, -23.3, -9.3, -4.7):
        pier(m, east, y(v))
    statue_bay(m, east, y(-16.2), True, False)
    statue_bay(m, east, y(2.4), False, True)
    bay(m, turn, turn.length/2, False, False, 1.9)
    solid(m, -30.5, -4.5, -25.8, 8.9, 0, 9.3, PLAIN, DECK)
    if m.detail:
        rim(m, -30.5, -4.5, -25.8, 8.9, 9.3, 10.1, PLAIN, .3)
        for v in (7, 14, 21, 28):
            west.panel(v+3, .1, 1.3, 2.4, IRON, .05)
            west.panel(v+3, 6.6, 1.2, 1.8, PANE, .05)


def centre(m):
    """Stepped parapet, blank blade, bracket and lattice pylon."""
    solid(m, CX-4.95, -31.45, CX+4.95, -29.4, 0, 15.3, STONE, COPE)
    solid(m, CX-3.75, -31.6, CX+3.75, -28.6, 0, 16.2, PIER, COPE)
    solid(m, CX-3.05, -31.75, CX+3.05, -25.9, ROOF if not m.detail else 0, 17.1, STONE, COPE)
    w = m.wall((CX-3.05, -31.75), (CX+3.05, -31.75))
    for t in (-1.35, 1.35):
        opening(m, w, w.length/2+t, 1.15, t > 0, 7.4, 2.3)
        w.panel(w.length/2+t, 11.3, 1.2, 3.7, SAGE, .06)
        if m.detail:
            w.panel(w.length/2+t, 10.1, 1.1, .85, SAGE, .06)
            for i in range(5):
                w.panel(w.length/2+t+(i-2)*.22, 13.1, .08, 1.6, SAGE_DARK, .1)
            for i in range(3):
                w.box(w.length/2+t, 11.6+i*.48, .85-.15*i, .16, .2, SAGE_DARK, .1)
    if m.detail:
        for z in (15.4, 15.95, 16.5):
            w.panel(w.length/2, z, 5.9, .1, "bdb8aa", .04)
    # pylon on the roof behind the blade
    m.box(CX+.1, -28.3, 17.1, 1.9, 1.9, .45, PIER)
    m.box(CX+.1, -28.3, 17.5, 1.3, 1.3, 5.5, SAGE)
    m.box(CX+.1, -28.3, 23.0, .85, .85, 2.1, SAGE_DARK)
    for sx, sy in ((-1, -1), (1, -1), (1, 1), (-1, 1)):
        m.box(CX+.1+sx*.58, -28.3+sy*.58, 21.6, .24, .24, 2.6, SAGE)
    m.column(CX+.1, -28.3, 25.1, .16, 1.76, SILVER, 6, .03)
    if m.detail:
        for z in range(5):
            for a in m.walls(rectangle(CX+.1, -28.3, 1.3, 1.3)):
                a.panel(.65, 17.8+z*.98, .72, .62, SAGE_DARK, .04)
    # blank double-sided blade with a restrained neon edge
    m.box(CX, -32.55, 7.8, .5, 1.6, 17.7, SIGN)
    m.box(CX, -32.55, 25.5, .5, 1.1, .78, SIGN)
    for w in m.walls(rectangle(CX, -32.55, .5, 1.6))[1::2]:       # the two broad faces
        for s in (.09, 1.51):
            w.panel(s, 7.9, .09, 17.5, NEON, .05)
        w.panel(.8, 8.2, .98, 16.9, "8f9593", .04)
        if m.detail:
            for i in range(9):
                w.panel(.8, 8.1+i*2.12, 1.3, .07, SILVER, .07)
    m.box(CX, -30.4, 23.55, .18, 3.0, .2, IRON)
    m.wire((CX, -28.9, 22.4), (CX, -31.8, 23.5), .07, IRON)
    for sx in (-1, 1):
        m.wire((CX, -32.4, 23.6), (CX+sx*7.5, -30.9, 14.1), .025, IRON)


def canopy(m):
    x0, x1, y0, y1 = -7.6, 8.3, -35.1, -31.2
    solid(m, x0, y0, x1, y1, 4.75, 6.05, SIGN, DECK)
    m.quad((x0, y1, 4.74), (x1, y1, 4.74), (x1, y0, 4.74), (x0, y0, 4.74), lit("ffd9a0"))
    solid(m, x0-.08, y0-.08, x1+.08, y0+.22, 6.05, 6.7, SAGE, COPE)
    for x in (x0, x1):
        solid(m, x-.08, y0+.22, x+.08, y1, 6.05, 6.7, SAGE, COPE)
    front = m.wall((x0, y0), (x1, y0))
    mid = CX-x0
    front.panel(mid, 4.95, 14.9, .95, washed("d8d6cc"), .03)      # blank reader board
    for z in (4.76, 6.0):
        front.panel(front.length/2, z, front.length, .07, NEON, .1)
    for i, h in enumerate((.35, .7, 1.05)):
        front.box(mid, 6.7 if not i else 6.35+.35*i, 5.4-1.6*i, .26, .35, SAGE, .04-.02*i)
    if m.detail:
        for side, w in ((-1, m.wall((x0, y1), (x0, y0))), (1, m.wall((x1, y0), (x1, y1)))):
            w.panel(w.length/2, 4.95, 3.2, .95, washed("d8d6cc"), .03)
        for i in range(9):
            front.box(front.length*i/8, 6.0, .3, .2, .82, SILVER, .14)
        front.box(mid, 6.1, 4.7, .16, .62, SIGN, .16)
    for sx in (-1, 1):                         # the two star-studded lances
        a, b = (CX+sx*3.4, -34.4, 6.7), (CX+sx*3.75, -31.9, 10.6)
        m.beam(a, b, .09, SILVER, 4)
        if m.detail:
            x, y, z = ((p+q)/2 for p, q in zip(a, b))
            for dx, dz in ((.5, .12), (.36, .4), (.12, .5)):
                m.beam((x-dx, y, z-dz), (x+dx, y, z+dz), .06, SILVER, 3)
    # open entrance under the canopy
    door = m.wall((-4.4, -31.45), (5.1, -31.45))
    front = m.wall((-4.4, -31.8), (5.1, -31.8))
    front.panel(4.75, .1, 8.8, 4.3, STORE, .02)
    if m.detail:
        for i in range(8):
            front.box(.35+i*8.8/7, 0, .16, .12, 4.5, IRON, .08)
        front.panel(4.75, 2.75, 8.8, .14, IRON, .1)
    for x in (-4.6, 0.35, 5.3):
        m.light(x, -33.4, 4.3, 6.5, "ffc27a")


def auditorium(m):
    x0, x1, s, mid, n = -21.45, 21.45, 4.4, 40.6, 54.3
    eave, ridge = 21.7, 23.25
    solid(m, x0, s, x1, mid, 0, eave, PLAIN, False)
    for a, b in (((x0, eave), (0, ridge)), ((0, ridge), (x1, eave))):
        m.quad((a[0], s, a[1]), (b[0], s, b[1]), (b[0], mid, b[1]), (a[0], mid, a[1]), WHITE)
    solid(m, x0+3, s, x1-3, s+.6, eave, 23.9, PLAIN, COPE)
    solid(m, x0, s, x0+3, s+.6, eave, 23.0, PLAIN, COPE)
    solid(m, x1-3, s, x1, s+.6, eave, 23.0, PLAIN, COPE)
    for x in (x0, x1-.35):
        solid(m, x, s+.6, x+.35, 10.4, eave, 22.95, PLAIN, COPE)
        solid(m, x, 10.4, x+.35, mid, eave, 22.05, PLAIN, COPE)
    solid(m, x0, mid, x1, n, 0, 22.5, PLAIN, DECK)
    rim(m, x0, mid, x1, n, 22.5, 23.85, PLAIN, .4)
    solid(m, -22.7, 47, x0, n, 0, 22.9, PLAIN, COPE)
    # smoke vent housing above the stage
    solid(m, -6.9, 45.2, 6.9, 50.2, 22.5, 29.3, UNIT, "8d918f")
    rim(m, -6.9, 45.2, 6.9, 50.2, 29.3, 30.8, UNIT, .22)
    if m.detail:
        for w in m.walls([(-6.9, 45.2), (6.9, 45.2), (6.9, 50.2), (-6.9, 50.2)]):
            for i in range(5):
                w.panel(w.length/2, 23.6+i*1.1, w.length-.8, .42, IRON, .04)
        for i in range(9):
            solid(m, -6.4+1.45*i, 45.45, -5.4+1.45*i, 49.95, 29.3, 29.5, IRON)
        for w in (m.wall((x1, s), (x1, n)), m.wall((x0, n), (x0, s))):
            for v in (12.4, 24.8, 37.2):
                w.box(v, 0, .7, .3, 21.6, "c5c0b2", .1)
            w.panel(w.length/2, 15.3, w.length, .35, "bbb6a8", .28)
        south = m.wall((x0, s), (x1, s))
        south.panel(south.length/2, 19.6, south.length, .3, "bbb6a8", .05)
        back = m.wall((x1, n), (x0, n))
        back.panel(back.length/2, 15.3, back.length, .35, "bbb6a8", .05)
        for x in (-18.6, 18.6):
            for y in (13.5, 22, 30.5):
                m.box(x, y, 21.75, 1.2, .8, .6, UNIT, bottom=False)
        for y in (12, 18.5, 25, 34):
            m.column(0, y, 23.2, .32, .55, UNIT, 8)


def sides(m):
    """Low exits, passages and the loading dock at the rear. Shown at local height."""
    for x in (-24.4, 21.45):
        solid(m, x, 11.2, x+2.95, 19, 0, 6.6, PLAIN, DECK)
        solid(m, x+.3, 19, x+2.65, 43, 0, 2.1, PLAIN, DECK)
    solid(m, -8, 54.3, 16, 56, 0, 4.5, PLAIN, DECK)
    solid(m, -8, 56, 16, 63.55, 0, 2.2, PLAIN, DECK)
    solid(m, 16, 54.3, 24.9, 61.4, 0, 4.9, PLAIN, DECK)
    if m.detail:
        w = m.wall((24.4, 11.2), (24.4, 19))
        w.panel(3.9, .1, 1.8, 2.3, IRON, .05)
        w.panel(3.9, 3.7, 1.3, 1.3, PANE, .05)
        dock = m.wall((24.9, 54.3), (24.9, 61.4))
        dock.panel(3.5, .1, 4.4, 3.6, IRON, .05)
        for a, b in (((24.05, 19.2, 3.1), (24.05, 43, 3.1)), ((24.05, 19.2, 2.65), (24.05, 43, 2.65))):
            m.wire(a, b, .035, IRON)
            m.wire((-a[0], *a[1:]), (-b[0], *b[1:]), .035, IRON)


def equipment(m):
    solid(m, -17.2, -13.9, 17.2, 4.4, ROOF, 14.8, PLAIN, DECK)          # foyer roof
    solid(m, 7.8, -19.4, 17.6, -13.9, ROOF, 14.8, PLAIN, DECK)
    solid(m, 20.4, -12.6, 26.2, -3.2, ROOF, 13.8, UNIT)
    solid(m, 24.2, -9.2, 26.2, -4, 13.8, 14.4, UNIT)
    solid(m, 13.6, -24.2, 21.4, -20.2, ROOF, 13.9, UNIT)
    solid(m, 27.4, -9.3, 29.4, -2.2, ROOF, 13.2, UNIT)
    solid(m, 5.4, -29.2, 7.4, -21.6, ROOF, 13.0, PLAIN, DECK)
    solid(m, 12.8, -.4, 17.2, 4.3, 14.8, 16.3, UNIT)
    solid(m, 4.4, -1.6, 6.2, 3.8, 14.8, 17.2, UNIT)
    solid(m, 8.8, -1.2, 10.4, 2.6, 14.8, 17.6, UNIT)
    if m.detail:
        for i in range(11):
            m.box(-22.8+3.05*i, -16.4, ROOF, 1.7, .95, .55, "a8644e", bottom=False)
        for x in (21.9, 24.4):
            m.column(x, -11, 13.8, .75, .35, IRON, 10)
        for x in (15.6, 19.3):
            m.column(x, -22.2, 13.9, .8, .3, IRON, 10)
        for a, b in (((6.2, -2.4), (17, -2.4)), ((26.8, -20), (26.8, -10)), ((9, -20.4), (13.4, -23))):
            m.beam((*a, 15.1 if a[1] == -2.4 else 11.6), (*b, 15.1 if a[1] == -2.4 else 11.6), .16, UNIT, 5)


def build(m):
    frontage(m)
    centre(m)
    canopy(m)
    auditorium(m)
    sides(m)
    equipment(m)
