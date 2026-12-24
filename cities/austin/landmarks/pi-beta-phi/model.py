"""Pi Beta Phi chapter house · 2300 San Antonio Street, Austin, Texas."""
from art import brick, glass, metal, pavers, standing_seam, warm
from details import doric, hip, shrub

# +X faces San Antonio Street. The whole plan turns with the West Campus grid.
PLACE = dict(name="Pi Beta Phi", at=[-97.7430045, 30.2868617], angle=-5.9,
             group="attraction", view=[2, -2, 5.5, 19.8, 57, -72], detail=60,
             replace=[[(-4, -18), (6.4, -18), (6.4, 13.6), (-11, 13.6), (-11, 7), (-4, 7)]],
             anchor=[1.2, -2.5, 14.4])

WHITE = brick("eeebe2")
TRIM = "faf7ee"
SASH = "b9c4b3"
ROOF = standing_seam("c0c1b9")
LAWN = "7fa765"
IRON = "2c3031"
PAVING = pavers("b0705a")

EAVE, RIDGE = 10.2, 12.0
FLOORS = ((.85, 2.35), (4.25, 1.95), (7.4, 1.75))
COLUMNS = [8.5-4.14*i for i in range(6)]
BAYS = [(a+b)/2 for a, b in zip(COLUMNS, COLUMNS[1:])]
ENTRY = BAYS[2]


def lit_room(side, bay, floor):
    return (side*37+bay*bay*29+bay*41+floor*53+bay*floor*19) % 97 % 10 < 3


def opening(m, wall, s, z, w, h, lit):
    """Multi-pane sash in a flat white surround. The lit bays match at both scales."""
    pane = warm("52626a") if lit else glass("4b5f69")
    if not m.detail:
        wall.panel(s, z, w, h, pane, .06)
        return
    wall.panel(s, z-.07, w+.2, h+.16, SASH, .04)
    wall.panel(s, z, w, h, pane, .075)
    wall.panel(s, z+h/2-.035, w, .07, SASH, .105)
    for k in (-1, 1):
        wall.panel(s+k*w/6, z, .04, h, SASH, .095)
    for k in (.25, .75):
        wall.panel(s, z+h*k-.02, w, .04, SASH, .1)
    wall.box(s, z-.2, w+.36, .24, .13, TRIM, .08)


def windows(m, wall, side, stations, floors=(0, 1, 2), width=1.25):
    for j, s in enumerate(stations):
        for i in floors:
            z, h = FLOORS[i]
            opening(m, wall, s, z, width, h, lit_room(side, j, i))


def railing(m, a, b, z, h, step=.24):
    """Black iron rail between two plan points."""
    (x0, y0), (x1, y1) = a, b
    n = max(1, round((abs(x1-x0)+abs(y1-y0))/step))
    for v in (z+.1, z+h):
        m.wire((x0, y0, v), (x1, y1, v), .035, IRON)
    for i in range(n+1):
        x, y = x0+(x1-x0)*i/n, y0+(y1-y0)*i/n
        m.wire((x, y, z+.1), (x, y, z+h), .016, IRON)


def chimney(m, x, y):
    m.box(x, y, 10.9, 2.95, .92, 2.7, WHITE, top=False, bottom=False)
    m.box(x, y, 13.6, 3.13, 1.08, .2, TRIM, top="5d5b56")


def body(m):
    m.prism([(-4.4, -19.4), (6.8, -19.4), (6.8, 14.4), (-11.7, 14.4), (-11.7, 5.8), (-4.4, 5.8)],
            -.8, 9.86, WHITE, cap=False)
    # One continuous white eave, with the low pitched metal roofs sitting on it.
    m.prism([(-4.8, -19.8), (7.2, -19.8), (7.2, 14.8), (-12.1, 14.8), (-12.1, 5.4), (-4.8, 5.4)],
            9.86, EAVE, TRIM, cap=False, bottom=True)
    hip(m, 1.2, -2.5, EAVE, 12, 34.6, RIDGE-EAVE, ROOF)
    n, s, e = 14.8, 5.4, -3.6
    a, b = (-9.2, 10.1, 10.56), (e, 10.1, 10.56)
    m.quad((-12.1, s, EAVE), (e, s, EAVE), b, a, ROOF)
    m.quad((e, n, EAVE), (-12.1, n, EAVE), a, b, ROOF)
    m.tri((-12.1, n, EAVE), (-12.1, s, EAVE), a, ROOF)
    chimney(m, 1.3, 7.85)
    chimney(m, 1.8, -14.1)
    # Flat-roofed service end on the alley.
    m.box(-15, 9.9, -.8, 6.6, 8, 8, WHITE, top=False, bottom=False)
    m.box(-15.05, 9.9, 7.2, 6.8, 8.3, .3, TRIM, top="8da3a3")


def portico(m):
    x0, x1, y0, y1 = 6.7, 11.2, -12.7, 9.0
    hi = 10.36
    m.quad((x0, y0, hi), (x1, y0, EAVE), (x1, y1, EAVE), (x0, y1, hi), ROOF)
    m.box(9.2, (y0+y1)/2, 9.46, 4, y1-y0, EAVE-9.46, TRIM, top=False)
    m.tri((7.2, y0, EAVE), (x1, y0, EAVE), (7.2, y0, 10.342), TRIM)
    m.tri((x1, y1, EAVE), (7.2, y1, EAVE), (7.2, y1, 10.342), TRIM)
    m.box(9.05, -1.85, -.6, 4.5, 21.9, .8, PAVING, bottom=False)
    for y in COLUMNS:
        m.box(10.62, y, .2, .92, .92, .24, TRIM, bottom=False)
        doric(m, 10.62, y, .44, 9.02, .37, TRIM, TRIM)


def entrance(m):
    wall = m.wall((6.8, -19.4), (6.8, 14.4))
    s = ENTRY+19.4
    # Deep white surround, transom lights and the small iron balcony above.
    for k in (-1, 1):
        wall.box(s+k*1.4, .2, .42, .5, 3.05, TRIM, .25)
    wall.box(s, 3.25, 3.5, .7, .5, TRIM, .35)
    wall.box(s, 3.75, 3.9, 1.2, .16, TRIM, .6)
    wall.panel(s, .2, 2.4, 3.05, TRIM, .05)
    wall.panel(s, 2.62, 2.1, .46, warm("76706a"), .09)
    for k in (-1, 1):
        wall.panel(s+k*.53, .3, .98, 2.2, "e4e2d8", .09)
        if m.detail:
            wall.panel(s+k*.53, 1.15, .6, 1.15, glass("4b5f69"), .12)
    if m.detail:
        for k in range(1, 6):
            wall.panel(s-1.05+k*.35, 2.62, .05, .46, TRIM, .12)
        front = 6.8+1.1
        lo, up = ENTRY-1.85, ENTRY+1.85
        railing(m, (front, lo), (front, up), 3.91, .95, .2)
        railing(m, (6.85, lo), (front, lo), 3.91, .95, .2)
        railing(m, (6.85, up), (front, up), 3.91, .95, .2)
        for k in (-1, 1):
            m.box(7.0, ENTRY+k*2.0, 2.15, .28, .26, .52, IRON)
    for k in (-1, 1):
        m.light(7.25, ENTRY+k*2.0, 2.4, 3.6, "ffc47d", True)


def facades(m):
    east = m.wall((6.8, -19.4), (6.8, 14.4))
    ys = [-17.6, -14.6, *BAYS[::-1], 11.7]
    for j, y in enumerate(ys):
        for i, (z, h) in enumerate(FLOORS):
            if abs(y-ENTRY) < .1 and i == 0:
                continue
            if abs(y-ENTRY) < .1 and i == 1:
                z, h = 3.98, 2.3  # Tall opening onto the balcony.
            opening(m, east, y+19.4, z, 1.35, h, lit_room(0, j, i))
    windows(m, m.wall((-4.4, -19.4), (6.8, -19.4)), 1, [1.9, 5.6, 9.3])
    windows(m, m.wall((-4.4, 5.8), (-4.4, -19.4)), 2, [2.1+3.5*i for i in range(7)])
    windows(m, m.wall((-11.7, 5.8), (-4.4, 5.8)), 3, [1.8, 5.2], (1, 2))
    low = m.wall((-18.3, 5.9), (-11.7, 5.9))
    alley = m.wall((-18.3, 13.9), (-18.3, 5.9))
    windows(m, low, 4, [1.7, 4.9], (0, 1))
    windows(m, alley, 5, [2, 6], (1,))
    alley.panel(4, -.1, 2.6, 2.5, "78817f", .06)
    # Slim awning over the brick terrace in the angle of the wings.
    m.box(-13.8, 4.75, 3.45, 7.4, 1.9, .14, TRIM, top="8d9996")
    for x in (-17.2, -10.4):
        m.box(x, 3.95, -.1, .13, .13, 3.55, TRIM, top=False, bottom=False)


def yard(m):
    with m.drape():
        for x0, x1, y0, y1 in ((11.4, 17.1, -18, -7.9), (7.3, 11.4, -18, -12.9),
                               (11.4, 17.1, -3.6, .3), (11.4, 17.1, 4.4, 8.9)):
            m.quad((x0, y0, .16), (x1, y0, .16), (x1, y1, .16), (x0, y1, .16), LAWN)
        for y0, y1 in ((-6.95, -4.75), (1.05, 3.45)):
            m.quad((11.3, y0, .24), (17.3, y0, .24), (17.3, y1, .24), (11.3, y1, .24), PAVING)
    # White brick piers and iron panels step back at the two walks.
    for a, b in ((-18, -7.2), (-4.5, .8), (3.7, 8.9)):
        n = max(1, round((b-a)/2.7))
        m.box(17.3, (a+b)/2, -.4, .3, b-a, .85, WHITE, top=TRIM, bottom=False)
        for i in range(n+1):
            y = a+(b-a)*i/n
            m.box(17.3, y, -.4, .46, .46, 1.9, WHITE, top=False, bottom=False)
            m.box(17.3, y, 1.5, .56, .56, .1, TRIM)
            if m.detail and i < n:
                railing(m, (17.3, y+.23), (17.3, y+(b-a)/n-.23), .45, .75, .3)
    if m.detail:
        for y in (-11.4, -10.2, -9.0, -2.9, -.8, 5.4, 6.6, 7.8):
            shrub(m, 12.0, y, 0, .46, "557b45", 7)
        for y in (-18.4, -17.2, -16, -14.8, -13.6):
            shrub(m, 7.7, y, 0, .5, "4f7541", 7)


def build(m):
    body(m)
    portico(m)
    facades(m)
    entrance(m)
    yard(m)
