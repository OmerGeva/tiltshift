"""24–44 Kneeland Street, a narrow six-storey loft and its red corner shop.

Boston 3D survey footprint and roof heights. Openings, trim and shopfronts are
an original rendering from public photographs. See source.json.
"""
from art import ashlar, brick, glass, metal, warm, window

PLACE = dict(name="24–44 Kneeland Street", at=[-71.0618339, 42.3508538], angle=-17.5,
             group="building", view=[2, -1, 11, 19.6, 58, -40], detail=70,
             # Only this parcel. The survey joins it to the low shop at no. 20.
             buildingCut=[[3.14, .53, 39.7, 11.5]])

CREAM = brick("d9caa2")
STONE = ashlar("e6d9b6")
QUOIN = "e2d5b0"
BRICK = brick("7d4a3f")
RED = brick("a5362e")
REDTRIM = "8d2d28"
WHITE = "e9eae6"
FRAME = "2f3334"
ROOF = "585d60"
TAR = "50555a"
METAL = metal("aab0b1")
DARK = metal("5b6163")
PANE = glass("4a5a66")
SHOP = glass("36424a")
LIT = [window("6b6a62"), window("73706a"), window("65676a")]

# Survey plan, turned to the Kneeland Street frontage.
X0, X1, Y0, Y1 = -16.63, 12.86, -4.45, 4.23
E1, S1, N1 = 21.64, -4.83, 4.57
TOP, CORNER = 22.7, 11.0
FLOORS = [5.0 + 3.5*i for i in range(5)]
BAYS, PITCH = 6, (X1-X0)/6
# (floor, bay, sash) rooms in use at night, the same at both scales.
SOUTH = {(0, 1, 0), (0, 1, 1), (0, 4, 2), (1, 3, 1), (1, 5, 0), (2, 0, 1), (2, 0, 2),
         (2, 4, 0), (3, 2, 2), (4, 1, 1), (4, 5, 1), (4, 5, 2)}
NORTH = {(0, 6), (1, 2), (2, 7), (3, 4), (4, 1)}


def rect(x0, x1, y0, y1):
    return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]


def coping(m, x0, x1, y0, y1, z, h, wall, cap, t=.3):
    """Four parapet walls around a visible roof."""
    for x, y, w, d in (((x0+x1)/2, y0+t/2, x1-x0, t), ((x0+x1)/2, y1-t/2, x1-x0, t),
                       (x0+t/2, (y0+y1)/2, t, y1-y0-2*t), (x1-t/2, (y0+y1)/2, t, y1-y0-2*t)):
        m.box(x, y, z, w, d, h, wall, top=cap, bottom=False)


def sash(m, w, s, z, wide, tall, paint, frame=FRAME, out=.05):
    if m.detail:
        w.panel(s, z-.07, wide+.14, tall+.14, frame, out)
        w.panel(s, z, wide, tall, paint, out+.03)
        w.panel(s, z+tall*.5-.04, wide, .08, frame, out+.055)
    else:
        w.panel(s, z, wide, tall, paint, out)


def loft(m):
    south, east, north, west = m.walls(rect(X0, X1, Y0, Y1))
    long, deep = south.length, east.length
    south.panel(long/2, -1.2, long, TOP+1.2, CREAM, 0)
    for w in (east, north, west):
        w.panel(w.length/2, -1.2, w.length, TOP+1.2, BRICK, 0)
    m.cap(rect(X0, X1, Y0, Y1), TOP, ROOF)
    coping(m, X0, X1, Y0, Y1, TOP, .62, BRICK, "b9b4a6")

    # Two storey base, then four floors behind continuous piers.
    for j in range(BAYS+1):
        s = min(max(j*PITCH, .42), long-.42)
        south.box(s, 8.6, .84, .3, 13.1, CREAM, .15)
        south.box(s, -1.2, .84, .22, 9.4, STONE, .11)
        if m.detail:
            south.box(s, 20.95, 1.02, .42, .42, STONE, .21)
            south.box(s, 8.75, 1.0, .4, .3, STONE, .2)
            for k in range(8):
                south.panel(s, .7+k*.93, .86, .05, "b9ab87", .235)
    south.box(long/2, 21.7, long+.3, .62, .5, STONE, .31)
    south.box(long/2, 22.2, long+.5, .85, .3, STONE, .425)
    south.box(long/2, 22.5, long, .16, .84, CREAM, .08, "d8cfb8")
    south.box(long/2, 8.14, long, .46, .4, STONE, .23)
    south.box(long/2, 4.22, long, .42, .4, STONE, .21)
    if m.detail:
        for i in range(44):
            south.box((i+.5)*long/44, 21.48, .3, .42, .22, STONE, .21)

    for f, z in enumerate(FLOORS):
        for b in range(BAYS):
            mid = (b+.5)*PITCH
            if m.detail:
                south.box(mid, z+.36, PITCH-.86, .2, .16, STONE, .1)
                if f:
                    south.panel(mid, z-.42, PITCH-1.6, .5, STONE, .05)
            else:
                south.panel(mid, z+.55, 3.72, 2.25, FRAME, .035)
            for k in range(3):
                on = (f, b, k) in SOUTH
                paint = LIT[(f+b+k) % 3] if on else PANE
                if m.detail or on:
                    sash(m, south, mid+(k-1)*1.25, z+.6, 1.06, 2.15, paint, out=.05)
            if not m.detail:
                south.panel(mid, z+.6, 3.55, 2.15, PANE, .042)

    # Cream brick returns a little way around each street corner.
    for w, s in ((east, .3), (west, deep-.3)):
        w.panel(s, 0, .6, TOP+.6, QUOIN, .03)
        if m.detail:
            for k in range(26):
                w.panel(s+(.36 if w is east else -.36), .4+k*.86, .3, .43, QUOIN, .03)
    # A shallow brick pier on the blind party wall.
    east.box(1.75, CORNER, .7, .14, TOP+.5-CORNER, BRICK, .07)

    for f, z in enumerate(FLOORS):
        for b in range(9):
            s = 1.7+b*(long-3.4)/8
            on = (f, b) in NORTH
            sash(m, north, s, z+.7, 1.15, 1.9, LIT[(f+b) % 3] if on else PANE, out=.04)
            if m.detail:
                north.box(s, z+.5, 1.4, .16, .14, "a89e8b", .08)
    if m.detail:
        for s in (5.2, 13.5, 24):
            north.panel(s, .1, 1.3, 2.4, DARK, .05)

    shops(m, south)


def shops(m, w):
    signs = ("49423e", "2f3b4d", "c29a4c", "c5ccc9", "4b4543", "c9583c")
    for b, tint in enumerate(signs):
        mid = (b+.5)*PITCH
        wide = PITCH-.9
        w.panel(mid, .1, wide, 3.15, FRAME, .04)
        glow = b in (1, 3)
        for k in range(3):
            paint = warm("7d7058") if glow and k != 1 else SHOP
            if b == 5 and k != 2:
                paint = "6b6e6e"  # closed shutter
            w.panel(mid+(k-1)*wide/3, .45 if k != 1 else .15, wide/3-.12,
                    2.35 if k != 1 else 2.65, paint, .075)
        if b in (1, 2):
            a, c = mid-wide/2, mid+wide/2
            m.quad(w.pt(a, 2.95, 1.05), w.pt(c, 2.95, 1.05),
                   w.pt(c, 4.05, .1), w.pt(a, 4.05, .1), tint)
            w.panel(mid, 2.72, wide, .24, tint, 1.05)
            for s, flip in ((a, 0), (c, 1)):
                p = [w.pt(s, 2.95, .1), w.pt(s, 2.95, 1.05), w.pt(s, 4.05, .1)]
                m.tri(*(p[::-1] if flip else p), tint)
        else:
            w.box(mid, 3.2, wide, .3, .9, tint, .15)
        if glow:
            m.light(*w.pt(mid, 2.5, 1.0), 4, "ffc98c")


def bay_window(m, w, s, back, front, depth, lit=None):
    """A white oriel over the shops with a low hipped roof."""
    def ring(grow=0):
        b, f, d = back/2+grow, front/2+grow, depth+grow
        return [w.xy(s-b, 0), w.xy(s-f, d), w.xy(s+f, d), w.xy(s+b, 0)]
    low = [w.xy(s-back*.4, 0), w.xy(s-front*.4, depth*.5),
           w.xy(s+front*.4, depth*.5), w.xy(s+back*.4, 0)]
    m.sides(low, 4.9, ring(), 5.7, WHITE)
    m.prism(ring(), 5.7, 9.55, WHITE, cap=False)
    m.prism(ring(.2), 9.55, 9.85, WHITE, cap=WHITE, bottom=True)
    top = [w.xy(s-back*.42, 0), w.xy(s-front*.3, .12), w.xy(s+front*.3, .12), w.xy(s+back*.42, 0)]
    m.prism(ring(.2), 9.86, 10.45, "828d93", roof=top)
    p = ring()
    for i in range(3):
        face = m.wall(p[i], p[i+1])
        sash(m, face, face.length/2, 6.45, min(1.15, face.length*.62), 2.5,
             LIT[0] if i == lit else PANE)
        if m.detail:
            face.panel(face.length/2, 5.85, face.length*.72, .36, "d3d6d2", .04)


def corner(m):
    ring = rect(X1, E1, S1, N1)
    south, east, north, _ = m.walls(ring)
    for w in (south, east, north):
        w.panel(w.length/2, -1.2, w.length, CORNER+1.2, RED, 0)
        w.box(w.length/2, 4.85, w.length+.2, .34, .36, WHITE, .17)
        if m.detail:
            w.box(w.length/2, 9.95, w.length, .12, .14, REDTRIM, .06)
            w.box(w.length/2, 9.45, w.length, .1, .12, REDTRIM, .05)
    # The strips beyond the loft's ends close the slightly deeper shop.
    for y0, y1 in ((S1, Y0), (Y1, N1)):
        m.quad((X1, y1, -1.2), (X1, y0, -1.2), (X1, y0, CORNER+.35), (X1, y1, CORNER+.35), RED)
    m.cap(ring, CORNER, TAR)
    coping(m, X1+.01, E1, S1, N1, CORNER, .35, RED, "c9c6bd", .26)

    # The east and north bays are in the survey. The south bay is from photos.
    bay_window(m, south, 5.5, 3.1, 1.75, .95, 1)
    bay_window(m, east, 5.95, 4.28, 2.07, 1.28)
    bay_window(m, north, 4.63, 3.67, 1.68, 1.57, 0)
    sash(m, south, 1.75, 6.45, 1.1, 2.5, PANE)
    sash(m, south, 8.0, 6.45, .8, 2.5, PANE)
    sash(m, east, 1.95, 6.45, 1.15, 2.6, LIT[1])

    # Shops and the basement door at no. 44, under blank signs.
    south.panel(4.7, .1, 7.7, 3.4, FRAME, .04)
    south.panel(1.2, .1, 1.5, 2.6, "b8b9b2", .08)
    south.panel(3.5, .5, 2.4, 2.4, SHOP, .08)
    south.panel(6.8, .5, 2.6, 2.4, warm("7d7058"), .08)
    south.box(3.6, 3.5, 4.1, .34, .95, "d9b32f", .17)
    south.box(7.25, 3.5, 2.9, .5, 1.1, "d5d7d3", .25)
    east.panel(4.7, .1, 8.4, 3.4, "cfd0ca", .04)
    for s in (1.6, 4.6, 7.4):
        east.panel(s, .5, 1.9, 2.4, SHOP, .08)
    east.box(4.7, 3.5, 9.1, .5, 1.1, "d5d7d3", .25)
    north.panel(6.9, .1, 1.1, 2.4, DARK, .05)
    south.box(.24, -1.2, .48, .2, 6.0, REDTRIM, .1)
    m.light(*south.pt(6.8, 2.5, 1), 4, "ffbd80")
    if m.detail:
        for w in (south, east):
            for i in range(round(w.length/.42)):
                w.box(.21+i*.42, 4.66, .16, .26, .2, WHITE, .13)


def roof(m):
    # Survey bulkhead at 26.8 m and flue at 28.0 m, both on the rear wall.
    x0, x1, y0, y1 = -3.77, .32, -.08, Y1-.02
    m.prism(rect(x0, x1, y0, y1), TOP, 26.8, BRICK, cap="777b7b")
    m.box(-3.43, 3.73, 26.8, .68, .96, 1.2, BRICK, top="4a4644")
    m.box(1.0, 1.6, TOP, 1.25, 2.6, 2.3, metal("8fa392"), top="a3b5a5")
    # Three condensers stand together on steel, as in the 2023 aerial.
    m.box(-9.9, .9, TOP+.2, 5.2, 1.7, .16, DARK)
    for x in (-11.6, -9.9, -8.2):
        m.box(x, .9, TOP+.36, 1.2, 1.3, 1.34, "d5d9d8")
        if m.detail:
            m.column(x, .9, TOP+1.7, .45, .05, DARK, 12)
    m.box(-12.9, 3.0, TOP, .9, .9, .7, METAL)
    # The open rack and unit on the east half.
    m.box(6.3, .7, TOP+.35, 3.2, 1.4, .14, DARK)
    for x in (5.45, 7.05):
        m.box(x, .7, TOP+.49, 1.25, 1.1, 1.0, METAL)
    if m.detail:
        for x in (4.7, 7.9):
            for y in (0, 1.4):
                m.box(x, y, TOP, .1, .1, 1.95, DARK)
        for y in (0, 1.4):
            m.box(6.3, y, TOP+1.9, 3.3, .08, .08, DARK)
        for x in (4.7, 7.9):
            m.box(x, .7, TOP+1.9, .08, 1.4, .08, DARK)
        for y in (.45, 1.1, 1.75, 2.4):
            m.box(1.67, y, TOP+.9, .06, .06, 1.3, DARK)
        m.beam((8.8, -3.7, TOP+.2), (8.8, 0, TOP+.2), .07, METAL)
        m.beam((-13.2, -3.7, TOP+.2), (8.8, -3.7, TOP+.2), .07, METAL)
        m.column(-14.6, 1.6, TOP, .16, .9, METAL, 8)
        m.column(10.9, 2.5, TOP, .16, .9, METAL, 8)
    m.box(14.6, -.6, CORNER, 1.0, 1.4, .55, "a9aca7")
    m.box(19.2, 2.6, CORNER, .8, .8, .9, METAL)
    m.column(18.6, .6, CORNER, .28, .95, METAL, 8)


def build(m):
    loft(m)
    corner(m)
    roof(m)
