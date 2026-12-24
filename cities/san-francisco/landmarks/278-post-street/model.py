"""278 Post Street, the 1910 store on the corner of Stockton. Metres, see source.json.

+X runs east along Post Street and +Y north along Stockton Street. Z starts at
the middle of the site. Stockton climbs about three metres along the frontage.
"""
from math import cos, pi, sin
from art import glass, lit, metal, window

# DataSF outline, turned to the street grid and simplified below 10 cm.
PLAN = [(-13.55, -20.12), (10.08, -20.12), (10.5, 2.3), (17.25, 2.38), (17.25, 17.6), (-13.55, 17.68)]
PLACE = dict(name="278 Post Street", at=[-122.4065752, 37.7888072], angle=9.1,
             group="building", order=180, view=[-1, -2, 13, 18.75, 57, 42], detail=54,
             replace=[[list(p) for p in PLAN]])

BASE, BELT, SHAFT, CORNICE, LEDGE, ROOF, TOP = 7.6, 10.75, 11.55, 21.0, 22.8, 26.95, 28.0
SIGN = 40.7  # Surveyed peak above the site
STONE, PALE, WALL = "ddd6c7", "ebe5d8", "a79d90"
DARK, IRON, SASH = "383a3d", metal("25282b"), "2b2e31"
PANE, SHOP = glass("43545f"), glass("3b4c57")
ROOM, STORE = window("55606a"), window("56626a")
INSET = .4   # Wall plane behind the pilaster faces, which stay on the outline
FLOORS = [(7.95, 2.3), (12.1, 2.15), (15.3, 2.15), (18.5, 2.05)]


def occupied(side, floor, bay):
    return (bay*7+floor*5+side*3+bay*floor) % 11 in (0, 4)


def street(w, side, count, margin, grade):
    """The dressed frontages. 's' runs from the left end, seen from the street."""
    m, L = w.model, w.length
    step = (L-2*margin)/count
    at = [margin+step*(i+.5) for i in range(count)]
    piers = [margin+step*i for i in range(count+1)]

    # Dark two-storey shopfront with a stepped sill along the hill.
    joined = side == 0
    for i, s in enumerate(at):
        sill = max(grade(s-step/2), grade(s+step/2))+.45
        wide = step-(.42 if joined and i > 1 else .95)
        door = (side == 1 and i in (3, 4)) or (joined and i in (0, 3))
        if door:
            sill = grade(s)+.08
        for k, (z, h) in enumerate(((sill, 3.65-sill), (4.35, 2.35))):
            if not m.detail:
                w.panel(s, z, wide, h, STORE if (i+k*2+side) % 4 == 0 else SHOP, .04)
                continue
            for j in range(3):
                pane = STORE if (i*2+j+k*3+side) % 5 in (0, 2) else SHOP
                w.panel(s+wide*(j-1)/3, z, wide/3-.07, h, pane, .04)
            w.box(s, z-.12, wide+.1, .14, .12, metal("55585b"), .07)
            w.box(s, z+h, wide+.1, .14, .1, metal("55585b"), .07)
        if m.detail and door:
            w.box(s, sill+2.35, wide, .16, .14, IRON, .08)
            w.panel(s, sill, .08, 2.35, IRON, .09)
    for i, s in enumerate(piers):
        if joined and i in (3, 4):
            w.box(s, 3.65, .3, .2, 3.3, DARK, .1)
            continue
        z = grade(s)-1
        w.box(s, z, .82, .36, 6.95-z, DARK, .18)
        if m.detail:
            w.box(s, 6.6, .98, .46, .3, "46494c", .23)
    w.box(L/2, 3.75, L, .2, .5, DARK, .1)
    w.box(L/2, 6.95, L+.3, .58, .65, DARK, .24, top="55585b")
    if joined:
        w.box(at[3], 3.35, step*1.15, 1.7, .28, metal("595d60"), .85)
        if m.detail:
            w.panel(at[3], 3.39, step*1.05, .13, lit("ffe0ab"), 1.72)

    # Plain storey of broad square openings, then the belt course.
    for f, (z, h) in enumerate(FLOORS):
        for i, s in enumerate(at):
            on = occupied(side, f, i)
            wide = 2.55 if f == 0 else 2.35
            if not m.detail:
                w.panel(s, z, wide, h, ROOM if on else PANE, .04)
                continue
            w.panel(s, z-.07, wide+.16, h+.14, SASH, .02)
            for j in (-1, 1):
                c = s+j*(wide/4+.04)
                each = wide/2-.22
                lamp = on and (j > 0 or (i+f) % 3 == 0)
                w.panel(c, z, each, h, ROOM if lamp else PANE, .045)
                w.panel(c, z+h*.52, each, .07, SASH, .07)
            w.box(s, z-.02, .2, .2, h+.04, STONE if f else SASH, .1)
            w.box(s, z-.2, wide+.35, .26, .15, STONE, .13)
            if f:
                w.box(s, z+h+.05, wide+.2, .16, .14, STONE, .08)
    if m.detail:
        for s in piers:
            w.panel(s, BASE+.1, 1.05, BELT-BASE-.1, "b8ae9f", .05)
    w.box(L/2, BELT, L+.24, .62, .48, STONE, .24, top=PALE)
    w.box(L/2, BELT+.48, L+.4, .74, .32, PALE, .3)

    # Giant pilasters, paired around the corner piers.
    for i, s in enumerate([.62]+piers+[L-.62]):
        wide = 1.05 if 0 < i <= len(piers) else 1.12
        w.box(s, SHAFT, wide, INSET, CORNICE-SHAFT, PALE, INSET/2)
        if not m.detail:
            continue
        w.box(s, SHAFT, wide+.22, .52, .42, STONE, .26)
        for j in range(4):
            w.panel(s+wide*(j-1.5)/4.7, SHAFT+.75, .075, 7.55, "bfb7a8", INSET+.015)
        # A simplified leafy capital, wider at the top.
        for k, (z, e) in enumerate(((20.02, .08), (20.32, .2), (20.62, .34))):
            w.box(s, z, wide+e, .44+e*.6, .24, STONE if k % 2 else PALE, .22+e*.3)

    # Entablature and projecting cornice.
    w.box(L/2, CORNICE, L+.1, .55, .72, STONE, .26)
    w.box(L/2, CORNICE+.72, L+.3, .78, .38, PALE, .35)
    w.box(L/2, CORNICE+1.1, L+1.2, 1.35, .7, PALE, .52)
    if m.detail:
        n = round(L/.62)
        for i in range(n):
            w.box((i+.5)*L/n, CORNICE+.86, .28, .3, .23, STONE, .87)

    # The dark iron balustrade on the ledge.
    a, b = -.75, L+.75
    if side == 1:
        a = .1
    else:
        b = L-.1
    mid, run = (a+b)/2, b-a
    w.box(mid, LEDGE+.95, run, .1, .1, IRON, .9)
    w.box(mid, LEDGE+.1, run, .08, .09, IRON, .9)
    n = count*2+2 if m.detail else count
    for i in range(n+1):
        w.box(a+.06+(run-.12)*i/n, LEDGE, .12, .12, 1.12, IRON, .9)
    if m.detail:
        n = round(run/.42)
        for i in range(n):
            w.panel(a+run*(i+.5)/n, LEDGE+.19, .055, .76, IRON, .9)
            w.panel(a+run*(i+.5)/n, LEDGE+.53, .24, .07, IRON, .9)


def attic(w, side, count, margin):
    """The top storey stands back behind the balustrade."""
    m, L = w.model, w.length
    step = (L-2*margin)/count
    for i in range(count):
        s = margin+step*(i+.5)
        on = occupied(side, 5, i)
        if not m.detail:
            w.panel(s, 23.35, 2.3, 2.1, ROOM if on else PANE, .04)
            continue
        w.panel(s, 23.28, 2.46, 2.24, SASH, .02)
        for j in (-1, 1):
            w.panel(s+j*.6, 23.35, 1.04, 2.1, ROOM if on and j < 0 else PANE, .045)
            w.panel(s+j*.6, 24.45, 1.04, .07, SASH, .07)
        w.box(s, 23.2, 2.6, .2, .12, STONE, .1)
    if m.detail:
        for i in range(count+1):
            w.box(margin+step*i, LEDGE, .8, .14, 3, PALE, .07)
    w.box(L/2, 25.8, L+.1, .3, .3, PALE, .14)
    w.box(L/2, 27.45, L+.5, .62, .55, PALE, .2)


def plain(w, columns, floors, side, low=0):
    """Party walls and the alley side are simple estimates."""
    for f in range(low, floors):
        for i in range(columns):
            s = w.length*(i+.5)/columns
            on = occupied(side, f, i)
            w.panel(s, 8.2+f*3.4, 1.35, 1.9, ROOM if on else PANE, .04)
            if w.model.detail:
                w.box(s, 8.05+f*3.4, 1.6, .18, .14, STONE, .09)
                w.panel(s, 9.15+f*3.4, 1.35, .07, SASH, .07)


def equipment(m, x, y, z, w, d, h, tint, fans=0):
    m.box(x, y, z, w, d, h, tint, bottom=False)
    if not m.detail:
        return
    for sx, sy, ww, dd in ((0, -d/2-.03, w, .06), (0, d/2+.03, w, .06)):
        for j in range(max(1, round(h/.5))):
            m.box(x+sx, y+sy, z+.2+j*.5, ww*.86, dd, .13, "858d90", bottom=False)
    for i in range(fans):
        c = x+w*((i+.5)/fans-.5)
        r = min(w/fans, d)*.38
        m.column(c, y, z+h, r, .28, metal("6b7579"), 14, cap="2f373b")
        m.box(c, y, z+h+.28, r*1.8, .1, .05, metal("aab1b3"), bottom=False)
        m.box(c, y, z+h+.28, .1, r*1.8, .05, metal("aab1b3"), bottom=False)


def billboard(m):
    """Blank roof sign, facing the corner of the square across the junction."""
    x, y, a = -4.3, -11.2, -pi/4
    ca, sa = cos(a), sin(a)

    def at(u, v):
        return x+u*ca-v*sa, y+u*sa+v*ca
    wide, low = 13.2, 29.4
    m.box(*at(0, 0), low, wide, .38, SIGN-low, "d9dcda", a)
    m.box(*at(0, -.35), low-.35, wide+.3, 1, .14, IRON, a)
    n = 5 if m.detail else 3
    for i in range(n):
        u = wide*(i/(n-1)-.5)*.92
        front, back = at(u, .32), at(u, 3.3)
        m.beam((*front, ROOF), (*front, SIGN-.3), .13, IRON, 4)
        m.beam((*back, ROOF), (*front, SIGN-2.6), .11, IRON, 4)
        if m.detail:
            half = at(u, 1.8)
            m.beam((*front, 29.6), (*half, 32), .07, IRON, 4)
            lamp = at(u, -1.25)
            m.beam((*at(u, -.3), low-.2), (*lamp, low-.1), .05, IRON, 4)
            m.box(*lamp, low-.12, .7, .22, .16, metal("686d70"), a)
    if m.detail:
        for z in (30.6, 33.6, 36.6, 39.4):
            m.beam((*at(-wide*.46, .4), z), (*at(wide*.46, .4), z), .07, IRON, 4)


def roof(m):
    # Service zone along the east half, as on the overhead view.
    z = ROOF
    m.box(5.3, 12.6, z, 5.6, 3.1, 2.6, "c9c7be", bottom=False)
    equipment(m, 6.3, 6.2, z+.25, 4.6, 3, 2.1, "b9c0c1", 2)
    equipment(m, 2.4, .6, z+.25, 2.5, 5.6, 1.7, "c8c5bb", 0)
    equipment(m, 6.7, -3.2, z+.25, 3.2, 2.5, 1.5, "adb5b7", 1)
    m.box(14, 9.5, z, 2.2, 3.4, 1.4, "bcc2c2", bottom=False)
    if not m.detail:
        return
    # A pale walkway behind the Stockton parapet, ducts, pipes and hatches.
    m.box(-9.9, 1.6, z, 2.5, 27.5, .06, "e6e1d5", bottom=False)
    m.box(4.4, 3.1, z+.5, .8, 6.2, .7, metal("c4c9c9"))
    m.box(5.9, .2, z+.5, 3.4, .75, .7, metal("c4c9c9"))
    m.box(14, 5, z+.1, 1.5, 1.5, .8, "d2d2ca")
    m.box(14, 14.3, z+.1, 1.7, 2.2, 1, "aeb6b7")
    m.column(6.9, -8.8, z, 1.45, .4, "d7cfbd", 16)
    m.column(6.9, -8.8, z+.4, .4, .7, metal("9aa2a4"), 10)
    for i in range(4):
        m.column(-.6, 5.5+i*2.5, z, .28, .8+.15*(i % 2), metal("a5acad"), 8)
    m.box(-3.6, 12.4, z, 2.4, 3.6, .55, "c0c4c1", bottom=False)
    m.quad((-4.6, 10.8, z+.57), (-2.6, 10.8, z+.57), (-2.6, 14, z+.57), (-4.6, 14, z+.57), PANE)


def build(m):
    i = INSET
    x0, y0 = -13.55+i, -20.12+i
    core = [(x0, y0), (10.08, y0), *PLAN[2:5], (x0, 17.68)]
    m.sides(core, -3.4, core, BASE, DARK)
    m.sides(core, BASE, core, LEDGE, WALL)
    m.cap(core, LEDGE, "bdb9ae")

    # Set back on both streets, flush with the alley and the party walls.
    x1, y1 = -13.55+1.75, -20.12+1.75
    top = [(x1, y1), (10.08, y1), *PLAN[2:5], (x1, 17.68)]
    inner = [(x1+.4, y1+.4), (9.68, y1+.4), (10.1, 2.7), (16.85, 2.78), (16.85, 17.2), (x1+.4, 17.28)]
    for j, (a, b) in enumerate(zip(top, top[1:]+top[:1])):
        w = m.wall(a, b)
        w.panel(w.length/2, LEDGE, w.length, TOP-LEDGE, "d3ccbe" if j in (0, 5) else WALL, 0)
    m.sides(inner[::-1], ROOF, inner[::-1], TOP, "c5c1b6")
    m.cap(top, TOP, PALE, [inner])
    m.cap(inner, ROOF, "d3d3cc")

    south = m.wall((x0, y0), (10.08, y0))
    west = m.wall((x0, 17.68), (x0, y0))
    street(south, 0, 5, 2.15, lambda s: -1.5+.35*s/23.2)
    street(west, 1, 8, 2.3, lambda s: 1.5-3*s/37.4)
    attic(m.wall((x1, y1), (10.08, y1)), 0, 5, 1.2)
    attic(m.wall((x1, 17.68), (x1, y1)), 1, 8, 1.6)
    plain(m.wall((17.25, 17.6), (x0, 17.68)), 7, 5, 2)
    plain(m.wall((10.08, y0), (10.5, 2.3)), 4, 5, 3, 3)
    billboard(m)
    roof(m)
