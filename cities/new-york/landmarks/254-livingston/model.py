"""Four joined shop buildings filling the Bond Street end of one tax lot.

A narrow three-storey house, a one-storey shop, a two-storey corner shop and
a long market hall whose roof falls to Bond and Schermerhorn Streets.
Local +Y faces Livingston Street and local +X faces Bond Street.
"""
from art import brick, glass, metal, warm, window

PLACE = dict(name="254 Livingston Street", at=[-73.9840296, 40.6886146], angle=-27.12,
             group="building", view=[-2, 0, 4.5, 18.55, 52, -128], anchor=[-3, 0, 15.8],
             detail=48, replace=[[-.9, -1.9, 7, 7]])

BASE = -1.6
WEST, EAST = -27.77, 15.5
NORTH, SOUTH = 22.94, -29.28
HOUSE, CORNER, STEP = -19.1, -2.0, 13.75   # party lines
REAR, HALL = 1.9, -12.24                  # inner corner beside 240 Livingston

BUFF, TRIM = brick("bd9a78"), "e3d5bb"
CREAM, TAN = "ded3bd", brick("a9775c")
STUCCO, PLUM = "c9bda9", metal("70505a")
COPING, SHUTTER = "c9c3b6", metal("9ba3a5")
TAR, GRAVEL = "62646a", "85898b"
PANE, SHOP = glass("405766"), glass("4b6672")
STEEL, UNIT = metal("5b6165"), "c9cac5"


def parapet(m, x0, y0, x1, y1, z, top, tint):
    """An upstand with its outer face flush on the given rectangle."""
    m.box((x0+x1)/2, (y0+y1)/2, z, x1-x0, y1-y0, top-z, tint, top=COPING, bottom=False)


def unit(m, x, y, roof, top, w, d, along_x=False):
    """Packaged rooftop unit on the open steel dunnage seen from above."""
    foot = roof+.5
    m.box(x, y, foot, w, d, top-foot, UNIT)
    for s in (-1, 1):
        if along_x:
            m.box(x, y+s*d*.36, roof+.24, w+1.5, .2, .24, STEEL)
        else:
            m.box(x+s*w*.36, y, roof+.24, .2, d+1.7, .24, STEEL)
    if m.detail:
        m.column(x-w*.2, y, top, min(w, d)*.27, .05, "4c565b", 10)
        for s in (-1, 1):
            m.box(x+s*w*.36, y+(0 if along_x else d*.5+.6), roof, .16, .16, .24, STEEL, bottom=False)


def shops(m, w, start, end, n, head, trim, lights=(), shutters=(), door=2):
    """Recess-dark shop bays between piers. Bays named in lights are open."""
    step = (end-start)/n
    for i in range(n):
        x = start+(i+.5)*step
        wide = step-.62
        if i in shutters:
            w.panel(x, .3, wide, head-.3, SHUTTER, .05)
            if m.detail:
                for k in range(1, 6):
                    w.panel(x, .3+k*(head-.3)/6, wide, .05, "7d8588", .075)
            continue
        w.panel(x, .3, wide, head-.3, SHOP, .05)
        if i in lights:
            # One lit display panel, leaving the remainder of the bay dark.
            w.panel(x-wide*.23, .75, wide*.42, head-1.55, warm("9b7a58"), .085)
        if m.detail:
            for k in (1/3, 2/3):
                w.panel(x-wide/2+wide*k, .3, .08, head-.3, trim, .11)
            w.panel(x, head-.72, wide, .09, trim, .115)
            w.panel(x, .3, wide, .36, STEEL, .1)
            if i % door == 0:
                w.panel(x+wide*.17, .32, .06, 2.15, UNIT, .125)
    if m.detail:
        for i in range(n+1):
            w.box(start+i*step, BASE, .5, .16, head-BASE, trim, .08)


def openings(m, w, spots, z, width, height, occupied, trim):
    for i, x in enumerate(spots):
        w.panel(x, z, width, height, window("7d6a55") if i in occupied else PANE, .05)
        if m.detail:
            w.box(x, z-.16, width+.3, .2, .16, trim, .1)
            w.panel(x, z+height, width+.3, .24, trim, .08)
            w.panel(x, z+height*.5, width, .07, trim, .085)


def house(m):
    roof = 13.15
    ring = [(WEST+.06, REAR), (HOUSE, REAR), (HOUSE, NORTH), (WEST+.06, NORTH)]
    m.prism(ring, BASE, roof, BUFF, TAR)
    parapet(m, WEST+.06, NORTH-.4, HOUSE, NORTH, roof, 14.9, BUFF)
    parapet(m, HOUSE-.42, 7.3, HOUSE, NORTH-.4, roof, 13.85, BUFF)
    parapet(m, HOUSE-2.1, REAR, HOUSE, 7.3, roof, 15.65, BUFF)       # stair head
    unit(m, -25.1, 11.4, roof, 14.95, 2.4, 1.9)
    w = m.wall((HOUSE, NORTH), (WEST+.06, NORTH))
    c = w.length/2
    shops(m, w, .35, w.length-.35, 2, 3.45, TRIM, lights=(0,))
    w.panel(c, 3.6, w.length-.4, .85, PLUM, .13)
    for level, occupied in ((0, (2,)), (1, (0,))):
        openings(m, w, [1.6, c, w.length-1.6], 5.85+level*3.75, 1.55, 2.15, occupied, TRIM)
    w.box(c, 13.35, w.length, .34, .42, TRIM, .17)
    if m.detail:
        w.panel(c, 4.95, w.length, .2, TRIM, .09)
        w.panel(c, 12.55, w.length, .16, TRIM, .09)


def shop(m):
    roof = 5.65
    ring = [(HOUSE, REAR), (CORNER, REAR), (CORNER, NORTH), (HOUSE, NORTH)]
    w = m.wall((CORNER, NORTH), (HOUSE, NORTH))
    w.panel(w.length/2, BASE, w.length, roof-BASE, CREAM, 0)
    m.cap(ring, roof, TAR)
    parapet(m, HOUSE, NORTH-.42, CORNER, NORTH, roof, 6.55, CREAM)
    shops(m, w, .4, w.length-.4, 5, 3.7, TRIM, lights=(1, 3))
    w.panel(w.length/2, 4.0, w.length-1, 1.0, "4f6e86", .13)
    if m.detail:
        w.box(w.length/2, 5.35, w.length, .2, .16, TRIM, .1)
    unit(m, -6.0, 16.4, roof, 7.65, 2.5, 1.55)
    unit(m, -6.1, 4.8, roof, 7.35, 1.5, 2.5, True)
    unit(m, -17.8, 6.2, roof, 7.05, 1.0, 1.1)
    unit(m, -14.3, 3.4, roof, 7.15, 2.3, 1.3)
    if m.detail:
        m.box(-3.6, 5.0, roof+.45, 2.6, 2.0, .75, metal("89685d"))
        m.box(-4.5, 11.6, roof, .8, .9, .5, UNIT, bottom=False)
        for x in (-16.2, -14.7):
            m.box(x, 5.6, roof+.28, .13, 3.1, .13, STEEL)


def corner(m):
    roof, top = 7.25, 8.1
    ring = [(CORNER, STEP), (EAST, STEP), (EAST, NORTH), (CORNER, NORTH)]
    m.prism(ring, BASE, roof, TAN, GRAVEL)
    parapet(m, CORNER, NORTH-.38, EAST, NORTH, roof, top, TAN)
    parapet(m, EAST-.38, STEP+.38, EAST, NORTH-.38, roof, top, TAN)
    parapet(m, CORNER, STEP+.38, CORNER+.38, NORTH-.38, roof, top, TAN)
    parapet(m, CORNER, STEP, 10.0, STEP+.38, roof, 8.7, TAN)
    parapet(m, 10.0, STEP, EAST, STEP+.38, roof, top, TAN)
    m.box(4.6, 18.2, roof+.4, 2.7, 3.7, 1.52, UNIT)
    if m.detail:
        for x in (3.7, 5.5):
            m.box(x, 18.2, roof, .2, 4.5, .4, STEEL, bottom=False)
        for y in (17.2, 19.2):
            m.column(4.6, y, roof+1.92, .56, .06, "4c565b", 12)
        m.box(8.1, 15.1, roof, .8, .8, .75, UNIT, bottom=False)
    front, side = m.wall((EAST, NORTH), (CORNER, NORTH)), m.wall((EAST, STEP), (EAST, NORTH))
    for w, n, lights, rooms in ((front, 5, (0, 3), (1,)), (side, 3, (2,), (0,))):
        step = (w.length-.7)/n
        shops(m, w, .35, w.length-.35, n, 3.35, TRIM, lights=lights)
        w.panel(w.length/2, 3.5, w.length-.5, .7, "8e4f3f", .14)
        openings(m, w, [.35+(i+.5)*step for i in range(n)], 4.85, 2.05, 1.6, rooms, TRIM)
        w.box(w.length/2, 7.3, w.length+.3, .36, .3, TRIM, .18)


def hall(m):
    low, high, rim = 5.55, 7.85, 6.35
    west, x, y = HALL+.06, 14.1, -28.65       # foot of the two roof slopes
    ridge, eave = 9.4, -24.2
    # Street walls. The other sides stand against neighbouring buildings.
    south = m.wall((west, SOUTH), (EAST, SOUTH))
    bond = m.wall((EAST, SOUTH), (EAST, STEP))
    for w in (south, bond):
        w.panel(w.length/2, BASE, w.length, low-BASE, STUCCO, 0)
    upper = [(west, eave), (ridge, eave), (ridge, STEP), (CORNER, STEP), (CORNER, REAR), (west, REAR)]
    m.cap(upper, high, TAR)
    for a, b in ((3, 4), (4, 5), (5, 0)):
        m.quad((*upper[a], low), (*upper[b], low), (*upper[b], high), (*upper[a], high), CREAM)
    m.quad((x, y, low), (x, STEP, low), (ridge, STEP, high), (ridge, eave, high), TAR)
    m.quad((west, y, low), (x, y, low), (ridge, eave, high), (west, eave, high), TAR)
    m.tri((west, y, low), (west, eave, high), (west, eave, low), CREAM)
    # Dark gutter behind the projecting plum fascia.
    m.quad((x, y, low), (EAST-.2, SOUTH+.2, low), (EAST-.2, STEP, low), (x, STEP, low), "55585c")
    m.quad((west, SOUTH+.2, low), (EAST-.2, SOUTH+.2, low), (x, y, low), (west, y, low), "55585c")
    out = .85
    m.box((west+EAST+out)/2, SOUTH+.1-out/2+.1, 4.95, EAST+out-west, out+.2, rim-4.95, PLUM, top="7c6468")
    m.box(EAST-.1+out/2, (SOUTH+.2+STEP)/2, 4.95, out+.2, STEP-SOUTH-.2, rim-4.95, PLUM, top="7c6468")
    shops(m, south, .4, south.length-.4, 6, 3.9, TRIM, lights=(1, 4), shutters=(2,), door=3)
    shops(m, bond, .4, bond.length-.4, 9, 3.9, TRIM, lights=(0, 3, 7), shutters=(2, 5), door=3)
    # Plain red shelter over the west door on Schermerhorn Street.
    a, b = 3.4, 5.9
    m.quad(south.pt(a, 3.05, 1.7), south.pt(b, 3.05, 1.7), south.pt(b, 3.75, .1), south.pt(a, 3.75, .1), "b4473a")
    if m.detail:
        for s in (a, b):
            m.tri(south.pt(s, 3.05, 1.7), south.pt(s, 3.75, .1), south.pt(s, 3.05, .1), "9c3c32")
        south.panel((a+b)/2, 2.85, b-a, .2, "9c3c32", 1.7)
        for w in (south, bond):
            w.panel(w.length/2, 4.2, w.length-.8, .5, CREAM, .07)
    unit(m, 6.0, -14.6, high, 9.85, 3.0, 2.4)
    for u, v in ((-1.1, -12.2), (-1.1, -16.0), (-10.2, -15.9), (4.0, -17.7)):
        if m.detail:
            m.column(u, v, high, .2, .5, UNIT, 8)
            m.column(u, v, high+.5, .32, .12, UNIT, 8)
    if m.detail:
        for i in range(1, 5):
            v = eave+i*7.6
            m.quad((ridge-.05, v-.04, high+.02), (x, v-.04, low+.02), (x, v+.04, low+.02), (ridge-.05, v+.04, high+.02), "54575c")
        for u, v in ((-10, -29.6), (4, -29.6), (16.0, -20), (16.0, -4), (16.0, 9)):
            m.light(u, v, 1.6, 3.0, "ffc98c")


def build(m):
    house(m)
    shop(m)
    corner(m)
    hall(m)
