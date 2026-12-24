"""400 Post Street, the 1909 store on the Powell corner of Union Square.

Local metres, turned so +X runs east along Post and +Y north up Powell.
Heights are USGS laser elevations minus the map's ground at PLACE (28.19 m).
See source.json for what is measured and what is estimated.
"""
from art import ashlar, brick, glass, metal, window

PLACE = dict(
    name="400 Post Street", at=[-122.4088397, 37.7884975], angle=9.04,
    group="building", order=99, view=[5, -4, 7, 19.55, 55, -58], detail=54,
    # The city footprint. It stops at the party walls of both hotels.
    replace=[[[-19.54, -16.94], [-19.35, -6.67], [-19.13, 1.62], [-19.23, 24.8],
              [-2.56, 24.77], [-2.59, 10.95], [8.3, 11.23], [24.03, 11.43],
              [24.03, 9.03], [23.12, 9.03], [23.26, -17.75], [-19.36, -17.73]]])

W, E, S, N = -19.3, 22.4, -17.55, 11.0      # walls of the four storey block
BX, BY = 8.2, 1.8                          # inner corner over the low wing
BASE, SHOP, BELT = -3.5, 2.3, 4.1
SILL3, CORNICE, EAVE, ROOF = 8.75, 13.0, 16.2, 16.85

BRICK = brick("b7a48d")
CREAM = ashlar("dbd1be")
TRIM = metal("e0d8c7")
SHADE = metal("9d9382")
MAROON = metal("642d30")
PIER = metal("4b483d")
DARK = glass("2c3a43")
SHOPGLASS = glass("43636a")
ROOM = window("5b5850")
SHOPLIT = window("6d7c74")
TOP = "85847d"
STEEL = metal("555b5c")
PLANT = "a9a69b"


def build(m):
    shell(m)
    wing(m)
    post = m.wall((W, S), (E, S))
    powell = m.wall((E, S), (E, N))
    # Bay positions run away from the corner on both streets.
    front(m, post, 13, True, (0, 3, 4, 9), (1, 7, 8), (2, 6, 11, 12))
    front(m, powell, 9, False, (2, 6), (3, 9), (1, 5, 6))
    storefront(m, post, 7, True, (1, 2, 5))
    storefront(m, powell, 4, False, (1, 3))
    corner_trim(m)
    rooftop(m)
    billboard(m)


def shell(m):
    def face(a, b, z, top, paint):
        m.quad((*a, z), (*b, z), (*b, top), (*a, top), paint)
    a, b, c = (W, S), (E, S), (E, N)
    for p, q in ((a, b), (b, c)):
        face(p, q, BASE, BELT, CREAM)
        face(p, q, BELT, CORNICE, BRICK)
        face(p, q, CORNICE, EAVE, CREAM)
    # Rear and party walls rise to the inner edge of the sloped coping.
    ia, ib, ic = (W, S+1.8), (E-1.8, S+1.8), (E-1.8, N)
    for p, q in ((ic, (BX, N)), ((BX, N), (BX, BY)), ((BX, BY), (W, BY)), ((W, BY), ia)):
        face(p, q, BASE, ROOF, BRICK)
    for p, q in ((c, ic), (ia, a)):
        zp, zq = (EAVE, ROOF) if p == c else (ROOF, EAVE)
        m.quad((*p, BASE), (*q, BASE), (*q, zq), (*p, zp), BRICK)
    m.quad((*a, EAVE), (*b, EAVE), (*ib, ROOF), (*ia, ROOF), PLANT)
    m.quad((*b, EAVE), (*c, EAVE), (*ic, ROOF), (*ib, ROOF), PLANT)
    m.cap([ia, ib, ic, (BX, N), (BX, BY), (W, BY)], ROOF, TOP)


def wing(m):
    """Low rear wing, its ducts and the glazed roof beside the main block."""
    ring = [(W, BY), (-2.6, BY), (-2.6, 24.75), (W, 24.75)]
    m.prism(ring, BASE, 9.0, BRICK, cap=TOP)
    m.box((BX-2.6)/2, (BY+N)/2, BASE, BX+2.6, N-BY, 9.0-BASE, BRICK, top=TOP, bottom=False)
    # Raised spine and parapet.
    m.box(-4.7, 9.6, 9.0, 3.8, 15.2, 4.2, CREAM, top=PLANT, bottom=False)
    m.box(W+.25, 13.3, 9.0, .5, 22.9, 2.2, BRICK, top=TRIM, bottom=False)
    m.box((W-2.6)/2, 24.5, 9.0, 16.2, .5, 1.1, BRICK, top=TRIM, bottom=False)
    # Two duct runs joined across the roof.
    m.box(-9.2, 10.2, 9.7, 2.2, 10.8, 2.4, PLANT)
    m.box(-13.2, 10.2, 9.7, 2.5, 11.6, 2.4, PLANT)
    m.box(-11.9, 12.8, 12.15, 9.6, 1.7, .75, PLANT)
    m.box(-13.2, 17.6, 9.7, 8.4, 1.6, 1.4, SHADE)
    # Glass roof with raised ribs, seen from above.
    m.box(2.8, 3.9, 9.0, 10.2, 3.7, .45, STEEL, top=DARK, bottom=False)
    if m.detail:
        for i in range(7):
            m.box(-1.9+i*1.57, 3.9, 9.45, .4, 3.7, .32, PLANT, bottom=False)
        for x, y in ((-16.8, 5), (-16.9, 9), (-16.7, 20.8), (-8, 20.6), (-11.6, 22.4), (4.8, 8.2)):
            m.box(x, y, 9.0, 1.4, 1.2, 1.0, SHADE, bottom=False)
        back = m.wall((BX, BY), (W, BY))
        for i in range(5):
            back.panel(6+i*4.2, 13.4, 1.25, 1.75, DARK)


def front(m, w, n, flip, arches, thirds, attics):
    """Arches, square windows, cornice, railing and attic along one street."""
    L = w.length
    pitch = L/n

    def at(d):
        return L-d if flip else d

    if m.detail:
        w.panel(L/2, BELT+.02, L, .32, TRIM, .09)
        w.box(L/2, SILL3-.42, L, .3, .36, TRIM, .1)
        w.box(L/2, 11.85, L, .16, .2, TRIM, .06)
    for i in range(n):
        s = at((i+.5)*pitch)
        pane = ROOM if i in arches else DARK
        if m.detail:
            w.arch(s, 4.4, 2.2, 3.25, TRIM, .04, 8)
            w.arch(s, 4.4, 1.86, 3.06, MAROON, .07, 8)
            w.arch(s, 4.5, 1.6, 2.83, pane, .1, 8)
            w.panel(s, 4.5, .09, 2.8, MAROON, .13)
            w.panel(s, 6.42, 1.6, .11, MAROON, .13)
            w.panel(s, 7.42, .42, .72, TRIM, .12)
            w.box(s, 4.2, 2.3, .28, .2, TRIM, .1)
            if i:
                # Round boss and a bracket lamp on each pier.
                e = at(i*pitch)
                r = .22
                w.model.quad(w.pt(e-r, 7.75, .06), w.pt(e, 7.75-r, .06),
                             w.pt(e+r, 7.75, .06), w.pt(e, 7.75+r, .06), TRIM)
                w.box(e, 5.25, .22, .36, .42, PIER, .2)
        else:
            w.arch(s, 4.5, 1.7, 2.9, pane, .06, 4)
    # Third floor. Wide display windows sit near the corner.
    if flip:
        rooms = [(1.5*pitch, 3.5), (3.25*pitch, 3.5)]
        rest, count = 4.62*pitch, 10
    else:
        rooms = [(.55*pitch, 1.15), (1.82*pitch, 3.1)]
        rest, count = 3.02*pitch, 8
    gap = (L-1.55-rest)/(count-1)
    rooms += [(rest+i*gap, 1.15) for i in range(count)]
    for i, (d, width) in enumerate(rooms):
        s = at(d)
        pane = ROOM if i in thirds else DARK
        if m.detail:
            w.panel(s, SILL3-.02, width+.24, 2.42, MAROON, .05)
            w.panel(s, SILL3+.08, width, 2.2, pane, .08)
            w.panel(s, SILL3+1.4, width, .09, MAROON, .11)
            if width > 2:
                for k in (-1, 1):
                    w.panel(s+k*width/4, SILL3+.08, .1, 2.2, MAROON, .11)
            if i:
                # Sunk brick panel between openings.
                d0, w0 = rooms[i-1]
                clear = d-width/2-d0-w0/2
                if clear > 1:
                    w.panel(at((d-width/2+d0+w0/2)/2), SILL3+.25, min(.75, clear-.6), 1.9, SHADE, .035)
        else:
            w.panel(s, SILL3+.05, width, 2.25, pane, .06)
    # Attic behind the red railing.
    count = round(L/2.62)
    for i in range(count):
        s = at((i+.5)*L/count)
        pane = ROOM if i in attics else DARK
        w.panel(s, 13.25, 1.0, 1.85, pane, .07)
        if m.detail:
            w.panel(s, 13.2, 1.24, 2.02, MAROON, .04)
            if i < count-1:
                w.panel(at((i+1)*L/count), 13.5, .9, 1.35, SHADE, .02)
    # Railing stands at the front edge of the cornice.
    out = .72
    if m.detail:
        w.box(L/2, 13.98, L+1.4, .09, .1, MAROON, out)
        w.box(L/2, 13.12, L+1.4, .07, .08, MAROON, out)
        posts = round(L/1.62)
        for i in range(posts+1):
            w.box(i*L/posts, 13.0, .13, .13, 1.1, MAROON, out)
        for i in range(posts):
            a, b = (i+.08)*L/posts, (i+.92)*L/posts
            for k in range(3):
                p, q = a+(b-a)*k/3, a+(b-a)*(k+1)/3
                for u, v in ((p, q), (q, p)):
                    lo, hi = (min(u, v), max(u, v))
                    za, zb = (13.2, 13.95) if u < v else (13.95, 13.2)
                    t = .07
                    m.quad(w.pt(lo, za, out), w.pt(lo+t, za, out),
                           w.pt(hi, zb, out), w.pt(hi-t, zb, out), MAROON)
        blocks = round(L/.78)
        for i in range(blocks):
            w.box((i+.5)*L/blocks, 12.28, .3, .62, .34, TRIM, .31)
        dent = round(L/.62)
        for i in range(dent):
            w.panel((i+.5)*L/dent, 3.28, .32, .2, SHADE, .33)


def corner_trim(m):
    """Continuous mouldings share a mitre where the two streets meet."""
    def band(z, h, out, paint, top=None):
        path = [(W, S-out), (E+out, S-out), (E+out, N)]
        inner = [(W, S), (E, S), (E, N)]
        for i in (0, 1):
            p, q, r, t = path[i], path[i+1], inner[i+1], inner[i]
            m.quad((*p, z), (*q, z), (*q, z+h), (*p, z+h), paint)
            m.quad((*p, z+h), (*q, z+h), (*r, z+h), (*t, z+h), top or paint)
            m.quad((*t, z), (*r, z), (*q, z), (*p, z), SHADE)
        # Close the two free ends.
        m.quad((W, S, z), (W, S-out, z), (W, S-out, z+h), (W, S, z+h), paint)
        m.quad((E+out, N, z), (E, N, z), (E, N, z+h), (E+out, N, z+h), paint)
    band(12.62, .38, .85, TRIM)
    band(3.5, .3, .5, TRIM)
    band(EAVE-.42, .34, .28, TRIM)
    if m.detail:
        band(12.05, .23, .28, TRIM)
        band(SHOP+.05, .22, .2, TRIM)
        band(3.12, .1, .3, TRIM)
    else:
        # The railing reads as one thin red line from far away.
        for a, b in (((W, S-.72), (E+.72, S-.72)), ((E+.72, S-.72), (E+.72, N))):
            m.quad((*a, 13.75), (*b, 13.75), (*b, 14.05), (*a, 14.05), MAROON)


def storefront(m, w, n, flip, open_bays):
    L = w.length
    bay = L/n
    w.panel(L/2, BASE, L, SHOP-BASE, PIER, .04)
    for i in range(n):
        s = L-(i+.5)*bay if flip else (i+.5)*bay
        width = bay-.75
        pane = SHOPLIT if i in open_bays else SHOPGLASS
        if i == n-1 and not flip:
            # Upper Powell entrance beneath a dark awning.
            w.panel(s, BASE, width, SHOP-BASE-.55, DARK, .08)
            w.box(s, 1.45, width, 1.5, .5, STEEL, .75)
            continue
        if not m.detail:
            w.panel(s, -.75, width, 2.75, SHOPGLASS, .08)
            if i in open_bays:
                w.panel(s-width/4, -.75, width/2-.2, 2.1, pane, .11)
            continue
        w.panel(s, -.75, width, 2.75, SHOPGLASS, .08)
        if i in open_bays:
            w.panel(s-width/4, -.75, width/2-.2, 2.1, pane, .11)
        for k in range(1, 4):
            w.panel(s-width/2+k*width/4, -.75, .08, 2.75, PIER, .14)
        w.panel(s, 1.35, width, .09, PIER, .14)
    if m.detail:
        for i in range(n+1):
            s = min(L-.25, max(.25, i*bay))
            w.box(s, BASE, .5, .32, SHOP-BASE, PIER, .1)
            w.box(s, SHOP-.35, .62, .4, .22, SHADE, .12)


def rooftop(m):
    # Main equipment groups from the laser returns.
    m.box(-4.9, .1, ROOF, 4.1, 3.5, 1.1, PLANT, bottom=False)
    m.box(2.7, -1.6, ROOF+.3, 7.0, 3.0, .7, PLANT)
    m.box(-3.6, -7.6, ROOF+.3, 4.4, 1.2, 1.2, PLANT)
    m.box(-2.2, -10.4, ROOF+.3, 5.8, 1.2, 1.2, PLANT)
    m.box(12.2, 8.4, ROOF, 3.5, 3.4, 1.0, PLANT, bottom=False)
    if not m.detail:
        return
    m.box(-2.9, -9.0, ROOF+.12, 7.4, 4.4, .14, STEEL)
    for x in (.9, 4.4):
        m.column(x, -1.6, ROOF+1, .95, .3, STEEL, 12)
    m.box(12.2, 8.4, ROOF+1, 2.3, 2.2, .08, STEEL, bottom=False)
    for a, b in (((-17.5, .2), (-9.2, -2.2)), ((-18.1, -3.1), (-13.6, -3.5)),
                 ((-4.4, -11), (-6.6, -14.6)), ((3.2, -8.2), (13.2, -7.3)),
                 ((14.6, 6.4), (15.6, -5.2))):
        m.beam((*a, ROOF+.3), (*b, ROOF+.3), .13, SHADE, 4)
    for x, y in ((-17.8, -1.6), (-10.4, -3.0), (6.5, -5.2), (16.5, .5), (-15.5, -12), (17.8, 7.5)):
        m.column(x, y, ROOF, .28, .85, SHADE, 8)


def billboard(m):
    """A blank sign over the corner. No advertisement or lettering is copied."""
    a, b = (15.3, -16.0), (21.0, -9.8)
    w = m.wall(a, b)
    L = w.length
    w.box(L/2, 20.2, L, .36, 6.45, STEEL)
    w.panel(L/2, 20.42, L-.4, 6.0, "6f857b", .22)
    for k in range(5):
        s = .8+k*(L-1.6)/4
        # Uprights and raking back stays land on the flat roof.
        m.beam(w.pt(s, ROOF-.25, -.3), w.pt(s, 26.3, -.3), .11, STEEL, 4)
        m.beam(w.pt(s, ROOF-.1, -4.2), w.pt(s, 24.6, -.35), .09, STEEL, 4)
    if m.detail:
        for z in (18.2, 20.1):
            m.beam(w.pt(.3, z, -.3), w.pt(L-.3, z, -.3), .08, STEEL, 4)
        for k in range(4):
            s, t = .8+k*(L-1.6)/4, .8+(k+1)*(L-1.6)/4
            m.beam(w.pt(s, 17, -.3), w.pt(t, 20.1, -.3), .06, STEEL, 4)
        w.box(L/2, 19.95, L, .75, .1, STEEL, .5)
        for k in range(4):
            s = L*(k+.5)/4
            m.beam(w.pt(s, 26.6, 0), w.pt(s, 27.0, 1.2), .05, STEEL, 4)
            w.box(s, 26.9, .6, .25, .16, STEEL, 1.25)
        # Antenna panels stand below the sign.
        for s in (1.2, 2.4, L-2.2, L-1.0):
            w.box(s, 17.9, .35, .22, 1.7, PLANT, -.75)
