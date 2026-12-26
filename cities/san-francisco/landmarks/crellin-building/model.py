"""Crellin Building, 617 Mission Street and 101 New Montgomery, 1908. See source.json.

Local +X runs southeast along New Montgomery Street, +Y northeast along Mission
Street. The L plan has street walls on Mission, New Montgomery and Minna.
"""
from art import brick, glass, metal, window

PLACE = dict(name="Crellin Building", at=[-122.4000336, 37.7874242], angle=-44.55,
             group="building", view=[-7, -2, 11, 19.35, 49, 122], detail=52,
             replace=[[[-19.9, -18.1], [4.6, -18.2], [5.1, .1], [30.0, .3], [30.0, 12.8], [-19.4, 12.8]]])

X0, X1, X2 = -19.4, 4.95, 29.7     # Mission wall, New Montgomery end, Minna wall
Y0, Y1, Y2 = -17.5, .1, 13.0       # New Montgomery wall, inner party line, Mission end
DEEP = .42                         # window plane behind the pilaster face
ROOF, TOP = 24.35, 24.95           # deck and cornice
PLAN = [(X0, Y0), (X1, Y0), (X1, Y1), (X2, Y1), (X2, Y2), (X0, Y2)]

BUFF = "c8ae80"
WALL = brick("c3a878")
PIER = brick("cdb387")
HOUSE = "c4b698"
TRIM = "d9c5a0"
SHADE = "a98c5c"
INK = "34312f"
FRAME = "2d2e2e"
DARK = glass("39444a")
PANE = glass("5f737c")
BLIND = glass("a9b0ad")
LAMP = window("7a7c76")
DECK = "b1b3ae"
DUCT = metal("a9afb1")
UNIT = metal("c3c7c7")

# Sill and head of floors two to six. Fire escape decks were measured, openings judged by eye.
ROWS = [(6.6, 9.05), (9.95, 12.55), (13.62, 16.25), (17.3, 19.85), (20.95, 22.75)]
DECKS = [6.35, 9.65, 13.3, 17.0, 20.6]


def bar(w, s0, s1, z0, z1, back, front, tint, under=False, ends=True, top=True):
    """A projecting strip on a wall. Its hidden back is left out."""
    m, p = w.model, w.pt
    m.quad(p(s0, z0, front), p(s1, z0, front), p(s1, z1, front), p(s0, z1, front), tint)
    if top:
        m.quad(p(s0, z1, front), p(s1, z1, front), p(s1, z1, back), p(s0, z1, back), tint)
    if under:
        m.quad(p(s0, z0, back), p(s1, z0, back), p(s1, z0, front), p(s0, z0, front), tint)
    if ends:
        m.quad(p(s0, z0, back), p(s0, z0, front), p(s0, z1, front), p(s0, z1, back), tint)
        m.quad(p(s1, z0, front), p(s1, z0, back), p(s1, z1, back), p(s1, z1, front), tint)


def course(m, out, z0, z1, tint, inner=-.3):
    """A moulding around the Mission and New Montgomery corner, and one on Minna."""
    m.prism([(X0-out, Y0-out), (X1, Y0-out), (X1, Y0-inner), (X0-inner, Y0-inner),
             (X0-inner, Y2), (X0-out, Y2)], z0, z1, tint, bottom=True)
    m.prism([(X2+inner, Y1), (X2+out, Y1), (X2+out, Y2), (X2+inner, Y2)], z0, z1, tint, bottom=True)


def tint_of(face, row, bay, part):
    k = (face*29 + row*13 + bay*19 + row*bay*7) % 17
    if k in (3, 8, 14):
        return LAMP if part != (row+bay) % 3 else PANE
    return BLIND if (k*3+part) % 5 in (1, 2) else PANE


def triple(m, w, c, lo, hi, wide, face, row, bay):
    """Three double-hung windows in one dark frame."""
    w.panel(c, lo, wide, hi-lo, FRAME, -DEEP)
    each = wide/3
    for k in range(3):
        s = c+(k-1)*each
        w.panel(s, lo+.12, each-.2, hi-lo-.24, tint_of(face, row, bay, k), -DEEP+.04)
        if m.detail:
            mid = lo+(hi-lo)*.52
            bar(w, s-each/2+.1, s+each/2-.1, mid-.045, mid+.045, -DEEP+.04, -DEEP+.1, FRAME, ends=False)
    if m.detail:
        for s in (c-each/2, c+each/2):
            bar(w, s-.09, s+.09, lo, hi, -DEEP, -DEEP+.12, FRAME, top=False)


def escape(m, w, c, half, out, drop):
    """Iron fire escape. Decks and stairs stay at both scales, rails up close."""
    for i, z in enumerate(DECKS):
        w.box(c, z-.09, half*2, out, .09, INK, out/2+.02)
        if m.detail:
            for h in (.45, .9):
                path = [w.pt(c-half, z+h, .02), w.pt(c-half, z+h, out), w.pt(c+half, z+h, out), w.pt(c+half, z+h, .02)]
                for a, b in zip(path, path[1:]):
                    m.beam(a, b, .028, INK, 3)
            for k in range(8):
                s = c-half+2*half*k/7
                m.beam(w.pt(s, z, out), w.pt(s, z+.9, out), .02, INK, 3)
        if i < 4:
            a, b = (c-1.0, c+.9) if i % 2 else (c+.9, c-1.0)
            for o in (out-.12, out-.6) if m.detail else (out-.3,):
                m.beam(w.pt(a, z, o), w.pt(b, DECKS[i+1], o), .05, INK, 3)
            if m.detail:
                for k in range(1, 10):
                    t = k/10
                    s, q = a+(b-a)*t, z+(DECKS[i+1]-z)*t
                    m.quad(w.pt(s-.1, q, out-.12), w.pt(s+.1, q, out-.12), w.pt(s+.1, q, out-.6), w.pt(s-.1, q, out-.6), INK)
    # Gooseneck ladder over the cornice.
    if drop:
        for s in (c+half-.75, c+half-.35) if m.detail else (c+half-.55,):
            m.beam(w.pt(s, DECKS[4], .95), w.pt(s, TOP+1.0, .95), .035, INK, 3)
            m.beam(w.pt(s, TOP+1.0, .95), w.pt(s, TOP+.6, -.3), .035, INK, 3)


def shop(m, w, a, b, face, bay):
    c, wide = (a+b)/2, b-a
    if (face, bay) == (0, 3):
        # Deep office entrance at the south end of New Montgomery.
        w.panel(c, -.8, wide, 5.7, SHADE, -.55)
        w.panel(c, 0, 2.6, 2.9, FRAME, -.5)
        for s in (c-.63, c+.63):
            w.panel(s, .1, 1.12, 2.6, window("8f8670"), -.45)
        w.panel(c, 3.15, 2.6, 1.1, DARK, -.5)
        if m.detail:
            m.light(*w.pt(c, 3.3, .3), 5, "ffc98a")
        return
    if face == 2:
        # Service side: a loading door and plain shutters, estimated.
        w.panel(c, -.8, wide, 5.7, SHADE, -.5)
        w.panel(c, -.3, wide-.7, 3.7, "6f6d66", -.45)
        w.panel(c, 3.65, wide-.7, .9, DARK, -.45)
        return
    w.panel(c, -.8, wide, 1.25, FRAME, -.46)
    w.panel(c, .45, wide, 4.45, DARK, -.48)
    warm_at = {(0, 0): (0, 2), (0, 2): (1,), (1, 4): (1, 2), (1, 2): (0,), (1, 0): (2,)}
    for k in warm_at.get((face, bay), ()):
        w.panel(a+wide*(k+.5)/3, .6, wide/3-.2, 2.35, window("8b7d66"), -.43)
    if m.detail:
        for k in range(4):
            s = a+.05+(wide-.1)*k/3
            bar(w, s-.05, s+.05, .45, 4.9, -.48, -.36, FRAME, top=False)
        bar(w, a, b, 3.05, 3.2, -.48, -.36, FRAME, under=True, ends=False)


def facade(m, w, bays, face):
    corner = 1.9
    pitch = (w.length-corner)/bays
    pier = 2.0
    half = (pitch-pier)/2
    for i in range(bays+1):
        s = corner/2+pitch*i
        lo = 0 if i == 0 else s-pier/2
        hi = w.length if i == bays else s+pier/2
        bar(w, lo, hi, -.8, 4.9, -.6, 0, PIER, top=False)
        # Wide wall strips carry a slimmer raised pilaster up to floor five.
        bar(w, lo, hi, 5.3, 23.6, -.5, -.14, WALL, top=False)
        plo, phi = lo if i == 0 else lo+.33, hi if i == bays else hi-.33
        bar(w, plo, phi, 5.6, 20.05, -.14, 0, PIER)
        if m.detail:
            bar(w, plo-.05, phi+.05, 19.72, 20.05, 0, .1, TRIM, under=True)
            bar(w, plo-.02, phi+.02, 19.3, 19.42, 0, .05, TRIM, under=True)
            bar(w, lo+.03, hi-.03, 4.55, 4.75, 0, .05, TRIM, under=True, ends=False)
    for b in range(bays):
        c = corner/2+pitch*(b+.5)
        a, z = c-half, c+half
        shop(m, w, a, z, face, b)
        edges = [5.3]+[q for r in ROWS for q in r]+[23.6]
        for lo, hi in zip(edges[::2], edges[1::2]):
            bar(w, a, z, lo, hi, -DEEP, -.14, WALL, under=True, ends=False)
        for r, (lo, hi) in enumerate(ROWS):
            triple(m, w, c, lo, hi, half*2, face, r, b)
            bar(w, a-.12, z+.12, lo-.2, lo, -.14, .04, TRIM, under=True, ends=m.detail)
            if m.detail:
                bar(w, a, z, hi, hi+.16, -.14, -.05, TRIM, under=True)
        if m.detail:
            # Raised frame around each top-floor opening.
            for s0, s1, z0, z1 in ((a-.62, a-.5, 20.5, 23.2), (z+.5, z+.62, 20.5, 23.2), (a-.62, z+.62, 23.2, 23.34)):
                bar(w, s0, s1, z0, z1, -.14, -.07, TRIM, under=True)


def duct(m, path, z0, z1, width):
    """A rectangular duct along a path, with mitred corners."""
    h = width/2
    way = []
    for a, b in zip(path, path[1:]):
        n = ((b[0]-a[0])**2+(b[1]-a[1])**2)**.5
        way.append(((b[0]-a[0])/n, (b[1]-a[1])/n))
    right, left = [], []
    for i, (x, y) in enumerate(path):
        u, v = way[max(i-1, 0)], way[min(i, len(way)-1)]
        k = h/(1+u[0]*v[0]+u[1]*v[1])
        dx, dy = (u[1]+v[1])*k, -(u[0]+v[0])*k
        right.append((x+dx, y+dy))
        left.append((x-dx, y-dy))
    m.prism(right+left[::-1], z0, z1, DUCT, bottom=m.detail)


def rooftop(m):
    m.cap([(X0+.6, Y0+.6), (X1, Y0+.6), (X1, Y1), (X2-.6, Y1), (X2-.6, Y2), (X0+.6, Y2)], ROOF, DECK)
    # Large packaged cooling unit with two looping supply ducts.
    m.box(-8.85, 5.05, ROOF, 11.3, 4.2, 27.4-ROOF, UNIT, top="cdd0cf", bottom=False)
    duct(m, [(-12.4, 9.7), (-16.1, 9.7), (-16.1, .15), (-2.9, .15), (3.4, 6.3), (14.8, 6.3)], 25.3, 26.52, 1.75)
    duct(m, [(-7.3, 7.2), (-7.3, 11.4), (-2.6, 11.4)], 25.7, 27.0, 1.7)
    duct(m, [(-5.5, 9.0), (-1.7, 9.0), (.7, 11.35), (11.1, 11.35), (11.1, 8.75), (3.6, 8.75)], 25.35, 26.65, 1.5)
    duct(m, [(12.0, 9.9), (16.7, 9.9), (16.7, 5.6)], 25.1, 26.3, 1.2)
    # Stair and lift houses by the inner corner, then the Minna wing stair.
    m.box(.9, -9.1, ROOF, 7.9, 4.95, 27.95-ROOF, HOUSE, top="c5c3ba", bottom=False)
    m.box(1.85, -4.15, ROOF, 6.2, 4.95, 27.92-ROOF, HOUSE, top="c5c3ba", bottom=False)
    m.box(20.7, 2.4, ROOF, 6.4, 4.2, 27.9-ROOF, HOUSE, top="c5c3ba", bottom=False)
    m.box(12.2, 2.75, ROOF, 6.0, 2.3, .8, "a7aaa6", bottom=False)
    if m.detail:
        for x in (-13.1, -9.9, -6.7):
            m.column(x, 5.05, 27.4, 1.0, .25, "5b6163", 14)
            m.column(x, 5.05, 27.65, .28, .06, DUCT, 8)
        for x in (-11.5, -8.3, -5.1):
            m.box(x, 2.93, ROOF+.5, 1.7, .06, 1.8, "767d7f", bottom=False)
        m.box(-3.09, -9.4, ROOF, .06, .95, 2.05, FRAME, bottom=False)
        m.box(20.7, .27, ROOF, .95, .06, 2.05, FRAME, bottom=False)
        for x, y in ((-13, -10), (-8.5, -3.2), (25.8, 9.3)):
            m.column(x, y, ROOF, .12, .9, DUCT, 8)


def build(m):
    d = .5
    core = [(X0+d, Y0+d), (X1, Y0+d), (X1, Y1), (X2-d, Y1), (X2-d, Y2), (X0+d, Y2)]
    m.prism(core, -.8, ROOF, BUFF, cap=False)
    walls = [m.wall((X0, Y0), (X1, Y0)), m.wall((X0, Y2), (X0, Y0)), m.wall((X2, Y1), (X2, Y2))]
    for face, (w, bays) in enumerate(zip(walls, (4, 5, 2))):
        facade(m, w, bays, face)

    course(m, .03, 4.9, 5.3, PIER, inner=-.6)
    course(m, .16, 5.3, 5.6, TRIM, inner=-.5)
    if m.detail:
        course(m, .07, 20.2, 20.36, TRIM, inner=-.14)
    # Dark sheet-metal cornice. Its outer edge and top were measured.
    course(m, .16, 23.55, 23.95, INK, inner=-.6)
    course(m, .62, 24.25, 24.5, INK, inner=-.6)
    course(m, .85, 24.5, TOP, INK, inner=-.7)
    course(m, .2, 23.95, 24.25, "24211f", inner=-.6)
    if m.detail:
        for w in walls:
            n = round(w.length/.55)
            for i in range(n):
                s = (i+.5)*w.length/n
                bar(w, s-.14, s+.14, 23.97, 24.25, .2, .48, INK, under=True, top=False)

    mission, minna = walls[1], walls[2]
    pitch = (mission.length-1.9)/5
    escape(m, mission, .95+pitch*4.5, 2.3, 1.0, True)
    escape(m, minna, .95+(minna.length-1.9)/4, 1.9, .95, False)
    # Two blank sign boxes flank the street corner.
    walls[0].box(.95, 3.6, .8, .5, 1.2, INK, .3)
    mission.box(mission.length-.95, 3.6, .8, .5, 1.2, INK, .3)
    rooftop(m)
