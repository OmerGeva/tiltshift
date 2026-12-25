"""390 Fulton Street, a deep one-storey shop behind a tall metal-panel front.

Local +Y faces Fulton Street. The long sides are party walls.
"""
from art import glass, lit, rectangle, window

PLACE = dict(name="390 Fulton Street", at=[-73.98717, 40.69103], angle=-27.616,
             group="building", detail=48, replace=[[-.7, 3, 4, 8]],
             anchor=[-.7, 22, 9.4], view=[-.7, 14, 4.5, 19.35, 52, 196])

# Survey outline, drawn 4 cm inside the shared property lines.
W, E, REAR, FRONT = -4.46, 2.98, -22.11, 23.34
PLAN = [(W, REAR), (5.11, REAR), (5.11, -7.31), (E, -7.31), (E, FRONT), (W, FRONT)]
ROOF = 6.96     # city roof height
PARAPET = 8.85  # estimate

WALL = "8d8780"
MEMBRANE = "a3a39e"
PANEL = "92969d"  # plain paint, since metal() glows at night
SEAM = "70757c"
CAP = "a9adb1"
BAND = "25282c"
PIER = "868b92"
FRAME = "4a5057"
UNIT = "b0afa7"
DUCT = "969b9d"
DARK = "454b50"


def front(m):
    w = m.wall((E, FRONT-.28), (W, FRONT-.28))  # s runs east to west
    n = w.length
    # The parapet stands well above the low roof behind it.
    w.box(n/2, 4.95, n, .42, PARAPET-4.95, PANEL, .07)
    w.box(n/2, PARAPET, n, .52, .12, CAP, .07)
    w.box(n/2, 3.85, n, .5, 1.1, BAND, .11)
    # Shopfront, set back under the sign band.
    w.panel(n/2, 0, n, .36, DARK, .05)
    for s, width in ((.3, .6), (3.95, .5), (n-.16, .32)):
        w.box(s, 0, width, .4, 3.85, PIER, .08)
    bays = ((.6, 3.7, 3), (4.2, n-.32, 3))
    for k, (a, b, count) in enumerate(bays):
        step = (b-a)/count
        for i in range(count):
            s = a+(i+.5)*step
            # A few lit panes, the same ones at both scales.
            pane = window("71838a") if (k, i) in ((0, 1), (1, 0), (1, 2)) else glass("4b5c66")
            w.panel(s, .12 if k == 0 else .36, step, 2.45 if k == 0 else 2.2, pane, .08)
            w.panel(s, 2.62, step, 1.23, glass("55676f"), .08)
        if m.detail:
            for i in range(count+1):
                w.panel(min(b-.04, max(a+.04, a+i*step)), .12, .08, 3.73, FRAME, .12)
        w.panel((a+b)/2, 2.53, b-a, .12, FRAME, .13)
    if m.detail:
        for i in range(1, 13):
            w.panel(i*n/13, 4.98, .045, PARAPET-5.02, SEAM, .3)
        w.panel(n/2, 4.95, n, .07, SEAM, .31)
        # Blank sign panel and slim downlight, without lettering.
        w.panel(n/2, 4.14, n-1.3, .52, "3a3e43", .38)
        w.panel(n/2, 3.89, n-.6, .05, lit("ffe3b4"), .38)
        for s in (2.12, 2.24):  # entrance pulls
            w.panel(s, .95, .035, .65, CAP, .14)


def condenser(m, x, y, w, d, h, fans=2):
    """Packaged unit on dunnage rails."""
    if m.detail:
        for dx in (-.36, .36):
            m.box(x+dx*w, y, ROOF, .14, d+.4, .32, DARK, bottom=False)
    m.box(x, y, ROOF+.3, w, d, h, UNIT, bottom=False)
    if not m.detail:
        return
    for i in range(fans):
        fx = x+w*((i+.5)/fans-.5)
        m.column(fx, y+d*.2, ROOF+.3+h, .43, .1, DARK, 10)
        m.column(fx, y+d*.2, ROOF+.4+h, .13, .05, UNIT, 6)
    for face in m.walls(rectangle(x, y, w, d))[::2]:
        for k in range(3):
            face.panel(w/2, ROOF+.55+k*h*.24, w*.78, .09, DUCT, .03)


def roof(m):
    # Low party-wall copings contain the membrane, stopping at the front.
    for x, y, w, d in ((W+.12, .4, .24, FRONT-REAR-1.2), (E-.12, 7.78, .24, 30.18),
                       (5.11-.12, -14.71, .24, 14.8), (.32, REAR+.12, 9.09, .24)):
        m.box(x, y, ROOF, w, d, .34, WALL, top=CAP, bottom=False)
    # Equipment runs front to back, as in the city's overhead photographs.
    condenser(m, -1.5, 15.3, 2.5, 2.1, 1.15)
    m.box(-1.8, 11, ROOF, 3.6, 4.6, .24, "b5b4ad", bottom=False)
    condenser(m, -.8, 5.4, 2.4, 2.1, 1.2)
    condenser(m, -.4, -3.9, 2.8, 2.7, 1.45)
    condenser(m, .5, -8.6, 2.9, 2.7, 1.45)
    m.box(-.6, -14.2, ROOF, 4.6, 2.9, .4, "b0afa8", bottom=False)
    # Main duct and branches along the western side.
    m.box(-3.1, -1.6, ROOF+.35, .75, 14.6, .6, DUCT, bottom=False)
    for y in (4.9, -3.6, -8.3):
        end = -2 if y > 0 else -1.8 if y > -5 else -.95
        m.box((-2.73+end)/2, y, ROOF+.42, end+2.73, .62, .46, DUCT, bottom=False)
    if m.detail:
        m.box(1.35, 19.2, ROOF, 1.2, 1.5, .75, DARK, top="70767a", bottom=False)
        for x, y in ((1.8, 9.4), (1.9, 1.2), (3.7, -11.8), (-3, -17.6)):
            m.column(x, y, ROOF, .22, .65, DUCT, 8, cap=DARK)
        for y in (13.4, 8.4, -11.6, -18.4):  # membrane laps
            m.box(-.74, y, ROOF, 6.9, .07, .025, "92928d", bottom=False)
        # Braces behind the free-standing parapet.
        for x in (W+1.1, -.74, E-1.1):
            m.beam((x, FRONT-.5, PARAPET-.45), (x, FRONT-2, ROOF+.03), .045, FRAME, 4)


def build(m):
    plan = [(x, y-.28 if y == FRONT else y) for x, y in PLAN]
    m.prism(plan, -.4, ROOF, WALL, cap=MEMBRANE)
    front(m)
    roof(m)
