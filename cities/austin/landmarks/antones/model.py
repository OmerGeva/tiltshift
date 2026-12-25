"""Antone’s Nightclub · Austin, Texas.

A pale brick former motor showroom in the middle of its low East Fifth
Street block. The block is drawn as the early 2023 survey recorded it.
"""
from art import (along, ashlar, brass, brick, glass, lit, metal, rectangle, warm, washed)

PLACE = {'name': 'Antone’s Nightclub',
 'at': [-97.74031782, 30.26604771],
 'angle': -17.87,
 'group': 'attraction',
 'order': 36,
 'view': [-6.62, 17.2, 4.2, 21.15, 56, 229],
 'detail': 67,
 'replace': [[0.22, 0.01, 3, 3]],
 'frame': 721,
 'anchor': [-6.62, 19, 10.4],
 'clear': [[-6.51, 20.9, 15, 5]]}

# Party walls from west to east are breaks in the 2017 returns. The street and
# alley lines and the east end keep the municipal outline.
WEST, SHOP, CLUB, HOUSE, HALL, EAST = -41.35, -27.6, -13.97, .73, 14.35, 42.17
BACK, FRONT = -19.55, 19.55
BASE = -3.3

BUFF = brick("cdbf9f")
SIDE = brick("a8987d")
TRIM = ashlar("d9ccb0")
INK = metal("22252b")
DARK = glass("2b333b")
ROOM = warm("6f553a")
WHITE_ROOF = "d3d1ca"
STEEL = metal("a9adad")


def shell(m, x0, x1, y0, y1, rear, street, paint, deck, rims, *, thick=.32, lip=None):
    """A deck that drains toward the alley, inside a parapet.

    'rims' gives the tops of the back, front, west and east parapets.
    """
    low = min(rear, street)
    m.prism([(x0,y0),(x1,y0),(x1,y1),(x0,y1)], BASE, low, paint, cap=False)
    m.quad((x0,y0,rear), (x1,y0,rear), (x1,y1,street), (x0,y1,street), deck)
    x, y, w, d = (x0+x1)/2, (y0+y1)/2, x1-x0, y1-y0
    for v, rim in ((y0+thick/2, rims[0]), (y1-thick/2, rims[1])):
        m.box(x, v, low, w, thick, rim-low, paint, top=lip, bottom=False)
    for u, rim in ((x0+thick/2, rims[2]), (x1-thick/2, rims[3])):
        m.box(u, y, low, thick, d-2*thick, rim-low, paint, top=lip, bottom=False)


def unit(m, x, y, z, w=1.35, d=1.2, h=1.0, tint="b9bbb6"):
    """A small packaged cooler on a kerb."""
    m.box(x, y, z, w, d, h, tint, bottom=False)
    if m.detail:
        m.box(x, y, z, w+.22, d+.22, .17, "8d8d87", bottom=False)
        m.column(x, y, z+h, min(w,d)*.33, .1, "59636a", 10)


def panes(m, w, s, z, width, h, cols, rows, frame, on=(), *, out=.05, lamp=ROOM):
    """Steel sash. The same rooms stay lit when the bars drop out."""
    step = width/cols
    run = []
    for i in range(cols+1):
        if i < cols and i not in on:
            run.append(i)
            continue
        if run:
            w.panel(s-width/2+step*(run[0]+len(run)/2), z, step*len(run), h, DARK, out)
            run = []
        if i < cols:
            w.panel(s-width/2+step*(i+.5), z, step, h, lamp, out)
    if m.detail:
        for i in range(cols+1):
            w.panel(s-width/2+step*i, z, .11 if i in (0,cols) else .07, h, frame, out+.05)
        for j in range(rows+1):
            w.panel(s, z+(h-.07)*j/rows, width, .07, frame, out+.06)


def marquee(m, w, s, z, reach, half, h):
    """A blunt V over the door. Both reader boards are left blank."""
    nose = .24
    a, b = w.xy(s-half, .04), w.xy(s-nose, reach)
    c, d = w.xy(s+nose, reach), w.xy(s+half, .04)
    m.prism([a,b,c,d], z, z+h, INK, bottom=True)
    board = lit("f3efe2")
    for p, q in ((a,b),(c,d)):
        side = m.wall(p, q)
        n = side.length
        side.panel(n/2, z+.17, n-.36, h-.34, board, .04)
        if m.detail:
            for j in (1,2):
                side.panel(n/2, z+.17+(h-.34)*j/3, n-.36, .035, "8b8a84", .07)
            count = 9
            for j in range(count):
                m.box(*side.xy(n*(j+.5)/count, -.07), z-.1, .11, .11, .1, lit("ffc36b"))
    for t in (.3, .72):
        x, y = along(c, d, t)
        m.light(x, y, z-.25, 2.7, "ffbd74")
        x, y = along(a, b, t)
        m.light(x, y, z-.25, 2.7, "ffbd74")
    # An abstract blue tube in place of the lettering, above the west board.
    side = m.wall(c, d)
    n = side.length
    tube = lit("4f8dff")
    y0, y1 = z+h+.26, z+h+1.12
    loop = [(.35,y0+.18),(.6,y0),(n-.6,y0),(n-.35,y0+.18),(n-.35,y1-.18),(n-.6,y1),(.6,y1),(.35,y1-.18)]
    m.rail([side.pt(u,v,-.12) for u,v in loop], .06, tube, 4, True)
    if m.detail:
        m.beam(side.pt(.75,(y0+y1)/2,-.12), side.pt(n-.75,(y0+y1)/2,-.12), .045, tube, 4)
        for u in (.8, n/2, n-.8):
            m.beam(side.pt(u,z+h,-.2), side.pt(u,y1,-.2), .035, INK, 4)
    m.light(*side.pt(n/2, y0+.4, .4), 3.6, "4c7dff")


def club(m):
    rear, roof, front = 7.5, 7.9, 8.74
    x0, x1 = CLUB, HOUSE
    door, half, deep, head = (x0+x1)/2, 1.95, 2.7, 3.62
    # The entrance is a real recess below the upper floor.
    m.prism([(x0,BACK),(x1,BACK),(x1,FRONT),(door+half,FRONT),(door+half,FRONT-deep),
             (door-half,FRONT-deep),(door-half,FRONT),(x0,FRONT)], BASE, head, SIDE, cap=False)
    m.prism([(x0,BACK),(x1,BACK),(x1,FRONT),(x0,FRONT)], head, rear, SIDE, cap=False)
    m.quad((x0,BACK,rear), (x1,BACK,rear), (x1,FRONT,roof), (x0,FRONT,roof), WHITE_ROOF)
    # The party walls step down five times on the way to the alley.
    steps = ((BACK,-12.4,7.91), (-12.4,-4.4,8.07), (-4.4,3.6,8.23), (3.6,11.6,8.42), (11.6,FRONT-.4,8.71))
    for a, b, top in steps:
        for u in (x0+.17, x1-.17):
            m.box(u, (a+b)/2, rear, .34, b-a, top-rear, SIDE, top="c9c0ab", bottom=False)
    m.box(door, FRONT-.2, rear, x1-x0, .4, front-rear, BUFF, top=TRIM, bottom=False)
    f = FRONT-deep
    m.quad((door-half,FRONT,head-.02),(door-half,f,head-.02),(door+half,f,head-.02),
           (door+half,FRONT,head-.02), washed("e6d6b8"))
    m.box(door, FRONT-deep/2, -.4, 2*half, deep, .72, "8f887c", bottom=False)
    inner = m.wall((door+half,f), (door-half,f))
    inner.panel(half, .32, 2*half, head-.34, washed("b98d5c"), .02)
    inner.panel(half, .32, 1.9, 2.2, "4a3022", .05)
    inner.panel(half, 2.72, 2.5, .5, ROOM, .05)
    if m.detail:
        inner.panel(half, .32, .06, 2.2, INK, .08)
        for u in (-.16,.16):
            inner.panel(half+u, 1.0, .05, .5, brass("cfb974"), .09)
    for a, b in (((door+half,FRONT),(door+half,f)), ((door-half,f),(door-half,FRONT))):
        side = m.wall(a, b)
        panes(m, side, deep/2, .5, deep-.5, 2.5, 3, 3, INK, (1,), out=.03)
    m.light(door, FRONT-1.1, 3.1, 4.6, "ffc27c")

    w = m.wall((x1,FRONT), (x0,FRONT))
    c = w.length/2
    # Pale face brick, laid around the entrance and three wide bays.
    w.panel((c-half)/2, BASE, c-half, head-BASE, BUFF, .02)
    w.panel(w.length-(c-half)/2, BASE, c-half, head-BASE, BUFF, .02)
    w.panel(c, head, w.length, front-head, BUFF, .02)
    bays = (c-4.75, c, c+4.75)
    wide = 3.5
    lights = ((2,), (0,1), ())
    for i, s in enumerate(bays):
        panes(m, w, s, 5.2, wide, 1.95, 3, 4, INK, lights[i])
        w.box(s, 5.02, wide+.4, .24, .17, TRIM, .1)
        if m.detail:
            w.panel(s, 7.15, wide+.3, .24, brick("b9a987"), .06)
        if i == 1:
            continue
        w.panel(s, .1, wide, .36, INK, .05)
        panes(m, w, s, .46, wide, 2.42, 4, 2, INK, (1,) if i == 0 else (2,3))
        panes(m, w, s, 2.98, wide, .6, 6, 1, INK, ())
        w.box(s, 2.86, wide, .16, .13, INK, .07)
        # Faded paint on the old sign band, with no lettering.
        w.panel(s+(-.2 if i == 0 else .2), 4.0, wide+.7, .74, "dccbaa", .06)
        if m.detail:
            w.panel(s, 3.6, wide+.3, .24, brick("b9a987"), .06)
    # Two corbelled courses below a plain parapet.
    w.box(c, 7.62, w.length, .22, .16, TRIM, .11)
    w.box(c, 7.78, w.length, .4, .2, TRIM, .2)
    if m.detail:
        w.box(c, 7.47, w.length, .12, .1, TRIM, .06)
        w.box(c, front, w.length+.08, .5, .09, TRIM, -.17)
    # Ribbed metal hood over the door.
    for j in range(3):
        w.box(c, 3.3+j*.17, 2*half+.3, .5+.12*j, .15, STEEL, .25+.06*j)
    marquee(m, w, c, 3.86, 2.3, 2.45, 1.32)
    for s in (-1,1):
        m.wire(w.pt(c+.9*s,7.35,.05), w.pt(c+.35*s,5.18,1.75), .03, INK)
    # Coolers stand where the returns rise above the deck.
    for x, y, a, b, h in ((-10,14.3,1.2,1.6,1.2), (-3.5,14.3,1.2,1.7,1.2),
                          (-2.9,10.3,2.5,2.2,1.25), (-3.5,6.1,1.9,2.6,1.1), (-10.7,.3,1.2,1.8,1.1)):
        unit(m, x, y, rear+(roof-rear)*(y-BACK)/(FRONT-BACK), a, b, h)
    if m.detail:
        for x, y in ((-6.6,-3.1), (-9.4,-8), (-5.6,-12.2)):
            m.column(x, y, rear, .32, .75, "8b8f90", 8)
        m.box(-3.4, 3, rear, .4, 3.4, .55, STEEL, bottom=False)
        m.box(-7.6, -10.2, rear, 5.2, .3, .42, STEEL, bottom=False)


def russian_house(m):
    low = 4.98
    red, tan = brick("8b3034"), "a98a5c"
    x0, x1 = HOUSE, HALL
    shell(m, x0, x1, BACK, FRONT, 3.68, 4.5, red, "8f8c86", (3.8,low,4.62,4.62))
    w = m.wall((x1,FRONT), (x0,FRONT))
    c = w.length/2
    for width, z, top in ((6.6,low,5.55), (3.9,5.55,6.12)):
        w.box(c, z, width, .34, top-z, red, -.17, top=tan)
    w.panel(c, .05, 3.7, 3.35, "4b1f20", .05)
    panes(m, w, c, .08, 1.9, 2.4, 2, 1, "6b2426", (1,), out=.1)
    w.box(c, 3.4, 4.1, .16, .9, "6d2328", .08)
    for s, width in ((2.45,3.1), (w.length-2.45,3.3)):
        panes(m, w, s, .95, width, 2.7, 4, 2, tan, (2,) if s < c else ())
        if m.detail:
            w.panel(s, .78, width+.3, .18, tan, .08)
            w.panel(s, 3.65, width+.3, .18, tan, .08)
            w.panel(s, 4.25, width, .3, tan, .05)
    for x, y, a, b, h in ((11.4,8.6,1.8,1.2,1.1), (3.6,6.9,1.7,1.2,1.1),
                          (11.4,-1.3,1.8,1.2,1.2), (3.8,-12.1,1.8,1.1,1.0), (11.5,-10.2,1.8,1.1,1.0)):
        unit(m, x, y, 3.68+.82*(y-BACK)/(FRONT-BACK), a, b, h)
    if m.detail:
        m.box(8, 1.5, 4.0, .5, 2.6, .85, STEEL, .6, bottom=False)


def trinity_hall(m):
    step, rim = 1.1, 5.21
    coal, stone, red = brick("4a4a4b"), ashlar("8f7157"), brick("713e33")
    shell(m, HALL, EAST, step, FRONT, 4.2, 4.72, coal, WHITE_ROOF, (4.45,rim,4.75,rim), lip="5b5b5a")
    # The rear half of the hall is almost a metre lower.
    shell(m, HALL, EAST, BACK, step, 2.9, 3.35, coal, WHITE_ROOF, (3.05,3.35,3.6,4.2), lip="5b5b5a")
    w = m.wall((EAST,FRONT), (HALL,FRONT))
    n = w.length
    # Stone piers mark the corner entrance.
    w.box(3.0, .02, 2.3, .14, 3.5, "33302f", .05)
    panes(m, w, 3.0, .05, 1.8, 2.35, 2, 1, "4c1d1b", (), out=.14)
    w.panel(7.1, .4, 4.2, 3.3, red, .05)
    for s in (.62, 4.55, 9.6):
        w.box(s, BASE, 1.05, .62, 5.75-BASE, stone, .13)
    left, bay = 10.4, (n-10.4)/3
    for i in range(3):
        s = left+bay*(i+.5)
        panes(m, w, s, 1.25, bay-.8, 2.25, 6, 1, INK, ((1,2),(4,),(0,3))[i])
        w.box(left+bay*(i+1)-.16, BASE, .3, .34, 5.35-BASE, INK, .15)
    w.box(left/2+n/2, 3.85, n-left, .14, .14, INK, .06)
    e = m.wall((EAST,BACK), (EAST,FRONT))
    n = e.length
    for s in (n-.62, n-5.4):
        e.box(s, BASE, 1.05, .62, 5.75-BASE, stone, .13)
    e.panel(n-3, .4, 3.7, 3.3, red, .05)
    bay = (n-6.2)/5
    for i in range(5):
        s = bay*(i+.5)
        if i:
            panes(m, e, s, 1.1, bay-.8, 2.1, 4, 1, INK, (1,) if i in (2,4) else ())
        e.box(bay*i+.2, BASE, .3, .34, (5.35 if bay*i > step-BACK else 4.3)-BASE, INK, .15)
    for x, y, z in ((17.4,16.8,4.6), (25.9,16.4,4.6), (29.9,3.5,4.2), (37,3.5,4.2),
                    (20.8,-5.1,3.2), (33.2,-5.2,3.2), (38.4,-8.8,3.1), (26.6,-10,3.05), (32.3,-11,3.05)):
        unit(m, x, y, z, 1.8, 1.3, 1.1)
    if m.detail:
        for x, y in ((26.4,-13.2), (25.6,-16.4), (29.9,-16.2)):
            m.column(x, y, 2.9, .4, .9, "8b8f90", 8)


def restaurant(m):
    """The brown brick corner. Its openings are estimates and stay plain."""
    brown = brick("7f6650")
    shell(m, WEST, SHOP, BACK, FRONT, 5.12, 5.12, brown, WHITE_ROOF, (5.27,5.45,5.45,5.3), lip="9a8d7b")
    shell(m, SHOP, CLUB, BACK, FRONT, 4.2, 4.48, brown, "b5afa3", (4.9,4.91,4.6,4.6), lip="9a8d7b")
    for a, b, rim, count, on in (((CLUB,FRONT),(SHOP,FRONT),4.91,3,(1,)),
                                 ((SHOP,FRONT),(WEST,FRONT),5.45,3,(0,)),
                                 ((WEST,FRONT),(WEST,BACK),5.45,8,(1,2,5))):
        w = m.wall(a, b)
        bay = w.length/count
        for i in range(count):
            s = bay*(i+.5)
            panes(m, w, s, .7, bay-1.15, 2.6, 3, 2, INK, (1,) if i in on else ())
            if m.detail:
                w.box(s, .55, bay-.95, .2, .15, TRIM, .07)
                w.panel(s, 3.3, bay-.95, .24, brick("6b5442"), .06)
        w.box(w.length/2, rim-.5, w.length, .2, .2, brick("93795f"), .08)
    # Raised pier caps on the corner building.
    for y in (FRONT-.35, 8.5, -2.5, -12.5):
        m.box(WEST+.35, y, 5.3, .9, .9, .75, brown, top="9a8d7b", bottom=False)
    m.box(SHOP-.5, FRONT-.35, 5.3, .9, .9, .75, brown, top="9a8d7b", bottom=False)
    # Twin ducts turn down to a cooler near the street.
    for x in (-22, -19.8):
        m.box(x, 13.3, 4.75, .85, 8.4, .8, STEEL)
    m.box(-20.9, 8.6, 4.75, 3.05, 1.0, .9, STEEL)
    unit(m, -19.7, 4.4, 4.35, 2.3, 4.4, 1.75)
    unit(m, -22.4, -1.2, 4.3, 2.4, 3.6, 1.6)
    for x, y, z, a, b, h in ((-20.1,-5,4.3,2.5,1.6,1.5), (-21.7,-9.7,4.25,2.6,1.7,1.45),
                             (-31.7,-1.3,5.12,1.6,2.5,1.8), (-36.6,-9.5,5.12,1.3,2.4,1.6), (-31.2,-14.6,5.12,1.4,2.4,1)):
        unit(m, x, y, z, a, b, h)
    if m.detail:
        unit(m, -17.4, -11.8, 4.22, 2.3, 1.1, 1)
        unit(m, -36.7, -14.4, 5.12, 1.2, 2, 1.1)
        m.box(-25.2, 3.3, 4.35, 1.1, 2.7, 1.2, STEEL, bottom=False)


def build(m):
    club(m)
    russian_house(m)
    trinity_hall(m)
    restaurant(m)
