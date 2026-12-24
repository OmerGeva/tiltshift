"""C. C. Moore Building, 440-456 Mission Street. Metres. See source.json.

Local +X runs northeast along Mission Street. Local +Y runs northwest along
First Street. The Mission front is wall 0 and the First Street front is wall 3.
"""
from math import cos, pi, sin
from art import glass, metal, rectangle, warm, window

FOOTPRINT = [[-20.13, -16.5], [-19.68, -17.13], [19.56, -17.52], [19.95, 17.48],
         [18.58, 17.49], [-19.53, 17.14], [-19.84, 16.91]]
PLACE = dict(name="C. C. Moore Building", at=[-122.3975484, 37.7901733], angle=45.4,
             group="building", view=[-1, -2, 11, 19.4, 41, -14], detail=52,
             anchor=[0, 0, 26], replace=[FOOTPRINT])

X0, X1, Y0, Y1 = -20.0, 19.75, -17.35, 17.4
RING = [(X0, Y0), (X1, Y0), (X1, Y1), (X0, Y1)]
BELT, ROOF, TOP = 6.0, 21.1, 22.5     # shop cornice, roof deck, parapet
SILLS = (6.65, 10.15, 13.65, 17.15)
PANE = 2.6
REVEAL = .42                          # the windows sit behind the piers

CREAM, SHADE, LIGHT = "d9ceb3", "c5b99d", "e5dcc5"
STONE, DARK, FRAME = "8b867d", "736f69", "59605c"
PANES = [glass(c) for c in ("4c6470", "536b76", "465c68")]
LAMPS = [window(c) for c in ("e8bd7c", "f0cc94", "dcae70")]


def occupied(side, bay, floor):
    """The same scattered rooms are lit at both detail levels."""
    k = (side*7 + bay*5 + floor*3 + bay*floor*4 + bay*bay*2) % 17
    return (k % 3, (bay+floor) % 3) if k in (3, 8, 13) else None


def tudor(width, rise):
    """Left springing, shoulder, point, shoulder and right springing."""
    return [(-width/2, 0), (-width*.34, rise*.62), (0, rise),
            (width*.34, rise*.62), (width/2, 0)]


def head(w, s, z, width, rise, top, depth, back, tint, soffit):
    """Masonry above one pointed opening, with a visible underside."""
    curve = tudor(width, rise)
    for (a, u), (b, v) in zip(curve, curve[1:]):
        w.model.quad(w.pt(s+a, z+u, depth), w.pt(s+b, z+v, depth),
                     w.pt(s+b, top, depth), w.pt(s+a, top, depth), tint)
        w.model.quad(w.pt(s+a, z+u, back), w.pt(s+b, z+v, back),
                     w.pt(s+b, z+v, depth), w.pt(s+a, z+u, depth), soffit)


def post(w, s, z, width, depth, height, tint):
    """A projecting pier without a hidden back or bottom."""
    a, b = s-width/2, s+width/2
    for (u, p), (v, q) in (((a, 0), (a, depth)), ((a, depth), (b, depth)), ((b, depth), (b, 0))):
        w.model.quad(w.pt(u, z, p), w.pt(v, z, q), w.pt(v, z+height, q), w.pt(u, z+height, p), tint)


def ledge(w, z, height, back, front, tint, inset=0):
    a, b = inset, w.length-inset
    q = w.model.quad
    q(w.pt(a, z, front), w.pt(b, z, front), w.pt(b, z+height, front), w.pt(a, z+height, front), tint)
    q(w.pt(a, z+height, front), w.pt(b, z+height, front), w.pt(b, z+height, back), w.pt(a, z+height, back), tint)
    q(w.pt(a, z, back), w.pt(b, z, back), w.pt(b, z, front), w.pt(a, z, front), tint)
    q(w.pt(a, z, back), w.pt(a, z, front), w.pt(a, z+height, front), w.pt(a, z+height, back), tint)
    q(w.pt(b, z, front), w.pt(b, z, back), w.pt(b, z+height, back), w.pt(b, z+height, front), tint)


def diamond(w, s, z, r, tint, out):
    w.model.quad(w.pt(s-r, z, out), w.pt(s, z-r, out), w.pt(s+r, z, out), w.pt(s, z+r, out), tint)


def street(m, w, side, n, door=None, escape=None):
    """Tall Gothic bays, grouped windows and shopfronts on one street."""
    step = w.length/n
    wide = step*.735
    pier = step-wide
    # w stands on the recessed window plane.
    for j in range(n+1):
        size = pier/2 if j in (0, n) else pier
        s = j*step + (pier/4 if j == 0 else -pier/4 if j == n else 0)
        post(w, s, BELT, size, REVEAL, 20.5-BELT, CREAM)
        post(w, s, -2, size, REVEAL, 7, STONE)
        if j in (1, n-1):             # pilasters set off the end pavilions
            post(w, s, BELT, .55, REVEAL+.17, 20.5-BELT, LIGHT)
            w.box(s, 20.6, .62, .36, 2.6, STONE, REVEAL+.2)
        elif m.detail and 1 < j < n-1:
            post(w, s, BELT, .28, REVEAL+.1, 14.4, LIGHT)
        if m.detail:
            w.panel(s, .0, size, .75, "4b5450", REVEAL+.05)
    for j in range(n):
        s = (j+.5)*step
        end = j in (0, n-1)
        head(w, s, SILLS[3]+PANE-.45, wide, .95, 20.5, REVEAL, 0, CREAM, SHADE)
        for f, z in enumerate(SILLS):
            room = occupied(side, j, f)
            top = z+PANE+(.45 if f == 3 else 0)
            sash = wide/3.45
            slots = ((s-sash*1.2, sash), (s, sash*1.28), (s+sash*1.2, sash))
            if m.detail:
                for i, (u, width) in enumerate(slots):
                    lamp = room and i == room[0]
                    w.panel(u, z, width, top-z, LAMPS[room[1]] if lamp else PANES[(j+f+i)%3], .04)
                    w.panel(u, z+(top-z)*.5, width, .09, FRAME, .09)
            else:
                w.panel(s, z, wide, top-z, PANES[(j+f)%3], .04)
                if room:
                    u, width = slots[room[0]]
                    w.panel(u, z, width, top-z, LAMPS[room[1]], .1)
            if f:
                w.panel(s, z-.9, wide, .9, SHADE if end else CREAM, .17)
                if m.detail:
                    if end:
                        for i in (-1, 0, 1):
                            diamond(w, s+i*wide*.3, z-.46, .34, LIGHT, .23)
                    w.box(s, z-.12, wide, .28, .12, LIGHT, .14)
        # Slender colonettes run through all four upper storeys.
        for i in (-1, 1):
            u = s+i*wide*.202
            if m.detail:
                post(w, u, BELT+.4, .17, .3, 13.35, LIGHT)
            else:
                w.panel(u, BELT+.4, .19, 13.35, LIGHT, .22)
        if j == door:
            portal(m, w, s, wide)
        else:
            shop(m, w, s, wide, side, j)
    for z, h, front, tint in ((4.95, .68, REVEAL+.04, DARK), (5.63, .37, REVEAL+.34, STONE),
                              (20.5, 1.55, REVEAL+.04, DARK), (22.05, .45, REVEAL+.3, STONE)):
        ledge(w, z, h, 0, front, tint)
    if m.detail:
        for j in range(n*7):
            w.panel((j+.5)*w.length/(n*7), 5.36, .28, .24, STONE, REVEAL+.12)
        for j in range(n):
            if j in (0, n-1):
                for i in range(5):
                    diamond(w, (j+.5)*step+(i-2)*.66, 21.25, .29, "a39e92", REVEAL+.1)
            else:
                diamond(w, (j+.5)*step, 21.25, .25, "a39e92", REVEAL+.1)
    s = w.length-.32 if side == 0 else .32
    w.box(s, 20.6, .64, .36, 2.6, STONE, REVEAL+.2)
    if escape is not None:
        fire_escape(m, w, (escape+.5)*step, wide)


def corner(m):
    """Close the shared First and Mission corner without a seam."""
    a, b = X0+REVEAL, Y0+REVEAL
    for z, h, out, tint in ((-2, 6.95, REVEAL, STONE), (4.95, .68, REVEAL+.04, DARK),
                            (5.63, .37, REVEAL+.34, STONE), (6.0, 14.5, REVEAL, CREAM),
                            (20.5, 1.55, REVEAL+.04, DARK), (22.05, .45, REVEAL+.3, STONE)):
        m.box(a-out/2, b-out/2, z, out, out, h, tint)
    m.box(a-.3, b-.3, 20.6, .76, .76, 2.6, STONE)


def shop(m, w, s, wide, side, j):
    lit = (side*5+j*3) % 7 in (1, 4)
    w.panel(s, .55, wide, 4.4, glass("3d4c50"), .05)
    w.panel(s, -2, wide, 2.55, "4b5450", .12)
    # Only one display pane is lit in an occupied shop.
    if lit:
        w.panel(s-wide*.25, .8, wide*.42, 2.4, warm("d9ab6c"), .1)
    w.panel(s, 3.42, wide, .24, DARK, .16)
    if m.detail:
        for i in (-1, 0, 1):
            w.panel(s+i*wide*.31, .55, .11, 2.87, FRAME, .15)
        w.panel(s, 3.72, wide*.94, 1.0, "465352", .15)


def portal(m, w, s, wide):
    """Fifth bay on Mission: a pointed portal below a small balcony."""
    w.panel(s, 0, wide, 4.95, glass("38464b"), .05)
    w.panel(s, .1, 1.45, 2.4, warm("e3b36d"), .11)
    head(w, s, 3.35, 2.75, .85, 4.95, .85, .05, STONE, DARK)
    for i in (-1, 1):
        post(w, s+i*1.72, -2, .72, .85, 6.95, STONE)
        if m.detail:
            w.panel(s+i*1.72, 0, .72, .85, "56635d", .9)
            w.panel(s+i*.72, 0, .09, 3.45, metal("b69355"), .16)
    if m.detail:
        w.panel(s, 2.55, 2.7, .12, metal("b69355"), .16)
    w.box(s, 5.63, 4.5, 1.35, .42, STONE, .68)
    # Keep the balcony outline in the overview, and add balusters nearby.
    a, b = w.pt(s-2.15, 6.95, 1.25), w.pt(s+2.15, 6.95, 1.25)
    m.beam(a, b, .06, DARK, 4)
    if m.detail:
        for i in range(15):
            u = s-2.15+4.3*i/14
            m.beam(w.pt(u, 6.0, 1.25), w.pt(u, 6.95, 1.25), .028, DARK, 3)


def fire_escape(m, w, s, wide):
    iron = "b9ae95"
    a, b = s-wide*.5, s+wide*.5
    for f, z in enumerate(SILLS):
        w.box(s, z-.14, wide, .9, .12, iron, REVEAL+.5)
        m.beam(w.pt(a, z+.95, REVEAL+.93), w.pt(b, z+.95, REVEAL+.93), .045, iron, 3)
        if f:
            p, q = (a+.4, b-.5) if f % 2 else (b-.4, a+.5)
            m.beam(w.pt(p, SILLS[f-1], REVEAL+.65), w.pt(q, z-.1, REVEAL+.65), .1, iron, 3)
        if m.detail:
            for i in range(8):
                u = a+wide*i/7
                m.beam(w.pt(u, z-.02, REVEAL+.93), w.pt(u, z+.95, REVEAL+.93), .022, iron, 3)
            for u in (a, b):
                m.beam(w.pt(u, z+.95, REVEAL), w.pt(u, z+.95, REVEAL+.93), .035, iron, 3)


def side_walls(m, walls):
    east, north = walls[1], walls[2]
    for j in range(7):
        s = (j+.5)*east.length/7
        for f, z in enumerate(SILLS):
            room = occupied(1, j, f)
            east.panel(s, z+.15, 2.5, 2.1, PANES[(j+f)%3], .05)
            if room:
                east.panel(s-.62, z+.15, 1.16, 2.1, LAMPS[room[1]], .1)
            if m.detail:
                east.panel(s, z+.15, .1, 2.1, FRAME, .15)
                east.panel(s, z+1.15, 2.5, .09, FRAME, .19)
                east.box(s, z, 2.75, .22, .15, LIGHT, .11)
    # Survey returns show these pilaster tops above the low neighbour.
    for x in (-18.4, -14.2, -9.3, -4.5, 14.9):
        post(north, X1-x, 6.6, .5, .32, 15.6, SHADE)
    for w in (east, north):
        ledge(w, 22.22, .28, 0, .12, STONE)


def skylight(m, x, y):
    low, high = rectangle(x, y, 3.0, 2.8), rectangle(x, y, 1.9, .3)
    m.sides(low, ROOF, low, ROOF+.42, "bdbcb3")
    m.sides(low, ROOF+.42, high, ROOF+1.1, glass("90a4aa"))
    m.cap(high, ROOF+1.1, metal("c8cbc7"))
    if m.detail:
        for i in (-1, 0, 1):
            for v in (-1, 1):
                m.beam((x+i*.95, y+v*1.4, ROOF+.45), (x+i*.6, y+v*.15, ROOF+1.12), .045, "d9dad5", 3)


def hut(m, x0, x1, y0, y1, top, tint, roof="d5d3ca"):
    m.box((x0+x1)/2, (y0+y1)/2, ROOF, x1-x0, y1-y0, top-ROOF, tint, top=roof, bottom=False)


def rooftop(m):
    # Laser-survey positions are shifted 1.2 m east and .4 m north locally to
    # meet the municipal footprint.
    for x, y in ((-6.95, 9.85), (-2.2, 9.85), (2.75, 9.85), (7.4, 9.85),
                 (-6.95, 4.95), (-2.2, 4.95), (2.75, 4.95), (7.4, 4.95),
                 (-11.95, .1), (-6.95, .1), (2.75, .1), (7.4, .1),
                 (-11.95, -4.7), (-6.95, -4.7), (-2.2, -4.7)):
        skylight(m, x, y)
    hut(m, -.2, 10.7, 11.7, 16.95, 24.9, "c9c1ac")
    hut(m, -5.2, .9, -2.85, 3.15, 25.0, "d4cdba")
    hut(m, -5.2, .7, -13.0, -6.3, 25.7, "cbc3ae")
    hut(m, .7, 5.7, -13.0, -6.3, 24.6, "d4cdba")
    steel, dark = metal("aeb5b4"), metal("5f696a")
    # Twin cooling towers with open fan wells.
    for y in (5.35, -.5):
        m.box(11.1, y, 21.9, 2.65, 4.1, 5.65, steel, top=metal("8d9696"))
        for d in (-1, 1):
            m.column(11.1, y+d*.98, 27.55, .82, .07, dark, 12 if m.detail else 8)
        for a in (-1, 1) if m.detail else ():
            for b in (-1, 1):
                m.box(11.1+a*1.1, y+b*1.8, ROOF, .18, .18, .8, dark, top=False, bottom=False)
        if m.detail:
            for z in (22.5, 23.1, 23.7, 24.3):
                m.box(11.1, y, z, 2.73, 3.7, .16, dark, bottom=False)
    # Raised plant on the Mission side, then the lower equipment deck.
    m.box(14.4, -9.7, 22.6, 9.7, 3.1, 2.3, steel, top=metal("c2c7c4"))
    m.box(14.4, -9.7, ROOF, 9.3, 2.7, 1.5, dark, top=False, bottom=False)
    for i in range(4):
        m.box(9.75+i*2.4, -14.0, ROOF+.25, 1.95, 3.7, 1.5, metal("b9bfbc"), bottom=False)
        if m.detail:
            m.column(9.75+i*2.4, -14.0, 22.85, .62, .1, dark, 10)
    # Small condensers and a duct along the northeast parapet.
    for i in range(4):
        for x in (16.3, 18.0):
            m.box(x, 7.3-1.65*i, ROOF+.2, 1.15, 1.25, 1.4, metal("aab2b1"), bottom=False)
            if m.detail:
                m.column(x, 7.3-1.65*i, 22.7, .42, .07, dark, 8)
    m.box(16.1, 11.7, ROOF, 3.7, 1.4, 1.45, steel, bottom=False)
    m.box(16.6, 10.2, ROOF, 3.6, 1.5, 2.2, metal("c4c8c4"), bottom=False)
    m.box(16.3, -.7, ROOF, 1.7, 2.6, 1.8, steel, bottom=False)
    m.box(13.8, -1.9, ROOF, 1.7, 1.1, 3.4, steel, bottom=False)
    # Corner platform, storage tank and flue.
    m.prism([(19.0, 12.9), (19.0, 16.9), (15.1, 16.9)], ROOF, 22.35, "bfbcb1")
    m.column(17.75, 15.2, 22.35, 1.05, 2.3, metal("c9ccc8"), 14 if m.detail else 8)
    m.column(17.0, 16.75, 21.9, .32, 4.2, dark, 8)
    # The survey records this antenna at the First and Mission corner.
    x, y = -18.45, -15.85
    m.beam((x, y, ROOF), (x, y, 30.5), .1, metal("d3d5d1"), 6)
    for i in range(3):
        a = 2*pi*i/3+.5
        m.box(x+.38*cos(a), y+.38*sin(a), 26.5, .16, .34, 1.9, "d8d9d4", a)
    if m.detail:
        for x, y, h in ((-5.2, -5.6, .35), (8.2, -8.0, .35)):
            m.box(x+3, y, ROOF+.1, 6, .35, h, steel, bottom=False)


def build(m):
    # The recessed core is flush with the footprint on the two party sides.
    core = [(X0+REVEAL, Y0+REVEAL), (X1, Y0+REVEAL), (X1, Y1), (X0+REVEAL, Y1)]
    inner = [(X0+1.0, Y0+1.0), (X1-.65, Y0+1.0), (X1-.65, Y1-.45), (X0+1.0, Y1-.45)]
    m.sides(core, -3, core, TOP, CREAM)
    m.cap(core, TOP, "b5afa2", [inner])
    m.sides(inner[::-1], ROOF, inner[::-1], TOP, "c9c5b9")
    m.cap(inner, ROOF, "dcdad1")
    walls = m.walls(core)
    street(m, walls[0], 0, 8, door=4)
    street(m, walls[3], 3, 7, escape=3)
    corner(m)
    side_walls(m, walls)
    rooftop(m)
