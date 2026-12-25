"""1917 five-and-dime store with a white glazed front on 7th Street."""
from art import brick, ceramic, glass, metal, warm

PLACE = dict(
    name="Former Woolworth’s",
    at=[-77.0222329, 38.8951508],
    angle=0,
    group="attraction",
    detail=62,
    replace=[[0, 0, 4, 4]],
    view=[3, 0, 8, 19.35, 52, -62],
)

PLAN = [(-15.33, -10.64), (15.49, -10.62), (15.49, 10.52),
        (-15.97, 10.62), (-15.96, 6.85), (-15.34, 6.85)]
ROOF = 14.9
white = brick("eeeae0")
terra = "f3efe5"
relief = "d5cfc1"
cream = "ddd8c3"
red = "8f2f31"
black = metal("292d31")
dark = glass("40515f")
room = warm("4a5358")
steel = metal("b9bfbf")
fan = "3b4144"

END = 2.2
WINDOW = 2.36
# (bay, floor, half) of the few rooms in use after dark.
LIT = {(0, 1, 0), (0, 1, 1), (2, 0, 1), (3, 1, 0), (4, 0, 0), (4, 0, 1)}


def stroke(w, a, b, z0, z1, t, tint, out):
    """A slanted course of glazed brick. Needs a < b along the wall."""
    w.model.quad(w.pt(a, z0, out), w.pt(b, z1, out),
                 w.pt(b, z1+t, out), w.pt(a, z0+t, out), tint)


def front(m, w):
    n = 5
    step = (w.length-2*END)/n
    # Shop band and the two solid courses that bracket the upper floors.
    w.box(w.length/2, 4.35, w.length, .5, 1.05, terra, .02)
    w.box(w.length/2, 5.4, w.length, .62, .2, terra, .04)
    for i in range(n+1):
        if i in (0, n):
            s = END/2 if i == 0 else w.length-END/2
            for k in (-1, 1):
                w.box(s+k*(END/2-.17), 5.6, .32, .4, 8.75, terra)
            if m.detail:
                for j in range(13):
                    z = 6.05+j*.47
                    stroke(w, s-.72, s, z, z+.62, .1, relief, .05)
                    stroke(w, s, s+.72, z+.62, z, .1, relief, .05)
            # Simplified cartouche, a plain raised tablet.
            w.box(s, 12.95, .85, .3, .78, terra)
        else:
            w.box(END+i*step, 5.6, step-WINDOW-.3, .36, 7.0, white)
    for i in range(n):
        s = END+(i+.5)*step
        w.panel(s, 5.75, WINDOW, 6.75, red, .05)
        w.box(s, 8.72, WINDOW-.16, .22, .92, terra, .03)
        for floor, (z, h) in enumerate(((5.92, 2.66), (9.8, 2.54))):
            for half in (0, 1):
                x = s+(half-.5)*WINDOW*.485
                w.panel(x, z, WINDOW*.41, h,
                        room if (i, floor, half) in LIT else dark, .1)
                if m.detail:
                    w.panel(x, z+h*.5, WINDOW*.41, .09, red, .14)
        if m.detail:
            w.panel(s, 8.98, WINDOW-.75, .4, relief, .18)
        # Recessed ornamental panel under the cornice.
        w.panel(s, 13.02, WINDOW+.12, .74, relief, .05)
        if m.detail:
            for k in range(5):
                w.box(s+(k-2)*.46, 13.17, .24, .2, .44, terra)
    w.box(w.length/2, 12.6, w.length, .44, .17, terra)
    w.box(w.length/2, 14.0, w.length, .56, .32, terra)
    if m.detail:
        for k in range(42):
            w.box(w.length*(k+.5)/42, 14.32, .22, .8, .2, terra, .06)
    w.box(w.length/2, 14.52, w.length, 1.5, .24, terra, -.14)
    w.box(w.length/2, 14.76, w.length, 1.75, .74, terra, -.17, top="d9d4c8")


def shops(m, w):
    # South entrance in cream stucco, then two uneven dark storefronts.
    w.box(3.45, -2.5, 6.9, .5, 6.85, cream, .04)
    w.panel(3.55, .12, 4.7, 3.95, black, .32)
    for x, width, paint in ((1.98, 1.15, dark), (3.58, 1.65, room), (5.13, 1.05, dark)):
        w.panel(x, .3, width, 2.42, paint, .37)
    if m.detail:
        for k in range(4):
            a = 1.35+k*1.1
            stroke(w, a, a+1.1, 3.2, 3.82, .08, "555b60", .37)
            stroke(w, a, a+1.1, 3.82, 3.2, .08, "555b60", .39)
    w.box(3.65, 2.9, 5.5, 1.3, .34, black, .92)
    w.box(14.1, -2.5, 14.0, .24, 6.85, black, .02)
    for s in (6.98, 10.4, 20.9):
        w.box(s, -2.5, .5, .5, 6.85, terra, .04)
    w.panel(8.7, .3, 2.5, 2.75, dark, .19)
    for k in range(6):
        w.panel(11.5+k*1.68, 1.12, 1.46, 2.0, room if k in (1, 4) else dark, .19)
    w.box(14.0, 3.32, 13.2, 1.15, .3, black, .72)
    for s in (3.6, 8.7, 13.3, 18.1):
        m.light(*w.xy(s, 1.1), 2.75, 3.4, "ffc988")


def unit(m, x, y, w, d, h, fans=1):
    """Packaged roof plant with its fans facing the sky."""
    m.box(x, y, ROOF+.25, w, d, h, steel, bottom=False)
    if m.detail:
        m.box(x, y, ROOF, w*.86, d*.8, .25, fan, top=False, bottom=False)
        for i in range(fans):
            u = x+w*((i+.5)/fans-.5)
            for v in ((-.25, .25) if fans > 1 else (0,)):
                m.column(u, y+v*d, ROOF+.25+h, min(d*.21, .47) if fans > 1 else d*.34,
                         .07, fan, 8)


def roof(m):
    unit(m, -5.6, -3.6, 5.1, 2.3, 1.65, 4)
    unit(m, .4, -3.6, 5.3, 2.4, 1.95, 4)
    for x, y in ((-5.0, 6.3), (-.3, 6.3), (5.1, 2.2), (4.9, -2.6), (-10.7, -2.6)):
        unit(m, x, y, 2.6, 1.45, 1.15)
    # The southwest unit stands in shade. Two long air handlers that taper into the western duct run.
    for y in (2.1, -.7):
        m.prism([(-9.1, y-.35), (-8.4, y-.9), (-4.6, y-.9), (-3.2, y-.35),
                 (-3.2, y+.35), (-4.6, y+.9), (-8.4, y+.9), (-9.1, y+.35)],
                ROOF+.35, ROOF+1.8, steel)
        m.box(-11.2, y, ROOF+.55, 4.2, .7, .7, steel)
    m.box(-13.65, -1.9, ROOF+.4, .7, 8.7, .85, steel)
    m.box(-12.4, 6.9, ROOF, 1.8, 2.3, .55, "8d837c")
    if m.detail:
        pipe = "e2e3df"
        for x in (1.9, 3.1):
            m.box(x, .8, ROOF+.42, .18, 5.6, .18, pipe)
        for y in (3.5, 1.9, -1.3):
            m.box(2.5, y, ROOF+.6, 1.4, .18, .18, pipe)
        m.box(.2, -5.6, ROOF+.3, 6.0, .2, .2, pipe)
        m.box(1.8, 3.2, ROOF, .8, 1.7, 1.0, pipe)
        m.box(-14.6, 7.0, ROOF+.35, 1.6, .4, .4, steel)
        for x, y in ((-5, -7.2), (6.8, 5), (0, 9)):
            m.column(x, y, ROOF, .28, .55, steel, 7)


def build(m):
    m.prism(PLAN, -2.5, ROOF, brick("b9a58e"), "5b5a59")
    walls = m.walls(PLAN)
    # The front owns the visible white face, just proud of the party walls.
    walls[1].panel(walls[1].length/2, 4.2, walls[1].length, 10.4, white, .02)
    shops(m, walls[1])
    front(m, walls[1])
    for i in (0, 2, 3, 4, 5):
        w = walls[i]
        w.box(w.length/2, ROOF, w.length, .34, .42, "aaa295", -.17)
    # Plain alley elevation. Openings here are illustrative.
    rear = walls[5]
    for i in range(4):
        for floor, z in enumerate((5.9, 9.9)):
            rear.panel(rear.length*(i+.5)/4, z, 1.7, 2.1,
                       room if (i, floor) == (2, 1) else dark, .06)
    roof(m)
