"""Converted stable with a 1909 Craftsman front, 6 West 24th Street.

Local +Y faces West 24th Street and +X is the 200 Fifth Avenue side. Plan and
main roof height follow the city footprint. Everything else is estimated.
"""
from art import brick, glass, metal, shingle, window

W, D, ROOF = 7.42, 29.72, 10.12
F = D / 2
PLACE = dict(name="6 West 24th Street", at=[-73.99035085, 40.7424944],
             angle=-28.92, group="building", view=[0, F, 6.4, 20.7, 58, 263],
             detail=60, replace=[[0, 0, 4.4, 20]])

CREAM = brick("e9e2d2")
STONE = "f1ece0"
WOOD = "704234"
PANEL = "5b3429"
SASH = "49302a"
GRANITE = "8d8a86"
PIER = 1.3                     # width of each brick pier
BAY = (W - 2 * PIER) / 3
FACE = F - .3                  # plane of the timber and metal infill
EAVE, RIDGE = 10.62, 11.95
# (floor, bay, casement) with the lights on, the same at both detail levels
LIT = {(0, 0, 0), (0, 0, 1), (0, 1, 1), (1, 2, 0)}


def slab(m, x0, x1, profile, paint):
    """Extrude a counterclockwise (y, z) outline from x0 to x1."""
    at = lambda x, p: (x, p[0], p[1])
    for a, b in zip(profile, profile[1:] + profile[:1]):
        m.quad(at(x0, a), at(x0, b), at(x1, b), at(x1, a), paint)
    for i in range(1, len(profile) - 1):
        a, b, c = profile[0], profile[i], profile[i + 1]
        m.tri(at(x1, a), at(x1, b), at(x1, c), paint)
        m.tri(at(x0, a), at(x0, c), at(x0, b), paint)


def body(m):
    back = F - .75
    m.box(0, (back - F) / 2, 0, W, back + F, ROOF, brick("93604c"), top="77777a",
          bottom=False)
    # Low party walls and rear coping around the flat roof.
    for x in (-W / 2 + .14, W / 2 - .14):
        m.box(x, (back - F) / 2, ROOF, .28, back + F, .42, brick("93604c"), top="b9b4aa",
              bottom=False)
    m.box(0, -F + .14, ROOF, W - .56, .28, .3, brick("93604c"), top="b9b4aa", bottom=False)
    rear = m.wall((-W / 2, -F), (W / 2, -F))
    for z in (4.3, 7.5):
        for s in (1.7, W - 1.7):
            rear.panel(s, z, 1.15, 1.75, glass("58676d"))
            if m.detail:
                rear.box(s, z - .14, 1.4, .16, .14, "b3aa9c", .05)
    # Small rooftop curbs. Exact equipment is hidden by shade in the photos.
    m.box(1.45, -9.4, ROOF, 1.3, 1.7, .85, metal("a3a8a8"), bottom=False)
    m.box(-1.5, 4.5, ROOF, 1.15, 1.5, .5, "8b8a86", top=glass("71838a"), bottom=False)
    if m.detail:
        m.column(-2.2, -4.2, ROOF, .13, 1.0, metal("8b9090"), 8)
        m.column(2.3, 1.2, ROOF, .1, .8, metal("8b9090"), 8)


def pier(m, side):
    x = side * (W - PIER) / 2
    mid = F - .43
    m.box(x, mid, .95, PIER, .74, EAVE + .35 - .95, CREAM, top=False, bottom=False)
    m.box(x, mid + .03, 0, PIER, .8, .95, GRANITE, bottom=False)
    # Gabled pinnacle, rising through the back of the hood.
    y0, y1 = F - .82, F - .1
    m.box(x, (y0 + y1) / 2, EAVE + .35, 1.02, y1 - y0, 1.75, CREAM, top=False, bottom=False)
    top = EAVE + 2.1
    for s in (-1, 1):
        m.box(x + s * .47, (y0 + y1) / 2, top - .06, .24, y1 - y0 + .12, .17, STONE)
    ring = [(x + .55, top + .1), (x, top + .62), (x - .55, top + .1)]
    ya, yb = y0 - .06, y1 + .06
    m.tri(*[(u, yb, z) for u, z in ring[::-1]][::-1], STONE)
    m.tri(*[(u, ya, z) for u, z in ring[::-1]], STONE)
    (r, rz), (c, cz), (l, lz) = ring
    m.quad((r, ya, rz), (r, yb, rz), (c, yb, cz), (c, ya, cz), STONE)
    m.quad((c, ya, cz), (c, yb, cz), (l, yb, lz), (l, ya, lz), STONE)
    if not m.detail:
        return
    f = m.wall((x + PIER / 2, F - .06), (x - PIER / 2, F - .06))
    # Raised borders leave the tall recessed panel, with one stepped edge.
    inner = PIER - .13 if side > 0 else .13
    outer = PIER - inner
    f.box(outer, 1.2, .26, .1, 9.0, CREAM, .02)
    f.box(inner, 1.2, .26, .1, 9.0, CREAM, .02)
    f.box(inner + (-.19 if side > 0 else .19), 4.0, .12, .06, 5.8, CREAM, .01)
    f.box(PIER / 2, 3.42, PIER, .16, .3, CREAM, .04)
    f.box(PIER / 2, .95, PIER, .13, .25, CREAM, .03)
    # Plain boss where the first canopy was hung.
    m.ellipsoid(x, F + .06, 5.15, .17, .2, .19, "8c6a50", 8, 4)
    # Stepped recess on the pinnacle.
    p = m.wall((x + .51, y1), (x - .51, y1))
    p.panel(.51, top - .95, .56, .5, brick("cfc6b4"), .015)
    p.panel(.51, top - .45, .28, .2, brick("cfc6b4"), .015)


def casements(m, f, floor, z, h):
    leaf = (BAY - .3) / 2
    for bay in range(3):
        mid = PIER + BAY * (bay + .5)
        if m.detail:
            f.panel(mid, z, BAY - .16, h, SASH, .02)
        else:
            f.panel(mid, z, BAY - .16, h, glass("52636a"), .02)
        for i in range(2):
            s = mid + (i - .5) * (leaf + .04)
            on = (floor, bay, i) in LIT
            if on or m.detail:
                f.panel(s, z + .24, leaf - .1, h - .32,
                        window("8b8370") if on else glass("65777d"), .045)
            if m.detail:
                w, t = leaf - .1, h - .32
                for k in (1, 2):
                    f.panel(s + w * (k / 3 - .5), z + .24, .032, t, SASH, .065)
                for k in range(1, 6):
                    f.panel(s, z + .24 + t * k / 6 - .016, w, .032, SASH, .06)


def spandrel(m, f, z, h):
    f.box(W / 2, z, W - 2 * PIER, .16, h, WOOD, .02)
    if not m.detail:
        return
    f.box(W / 2, z + h - .1, W - 2 * PIER, .3, .1, WOOD, .06)
    f.box(W / 2, z, W - 2 * PIER, .24, .08, WOOD, .06)
    for bay in range(3):
        s = PIER + BAY * (bay + .5)
        # Recessed panel with square steps at each corner.
        low, tall = z + .15, h - .33
        f.panel(s, low, BAY - .62, tall, PANEL, .115)
        for e in (-1, 1):
            f.panel(s + e * (BAY / 2 - .25), low + tall * .22, .12, tall * .56, PANEL, .115)


def front(m):
    f = m.wall((W / 2, FACE), (-W / 2, FACE))
    m.box(0, FACE - .24, 0, W - 2 * PIER, .48, EAVE + .2, WOOD, top=False, bottom=False)
    # Glazed doors under small-pane transoms, and a solid door to the stairs.
    for bay in range(3):
        s = PIER + BAY * (bay + .5)
        if bay == 2:
            f.panel(s, .08, BAY - .4, 2.45, "50302a", .04)
            f.panel(s, 2.68, BAY - .4, .55, glass("65777d"), .04)
            continue
        for i in (-1, 1):
            u = s + i * (BAY / 4 - .03)
            f.panel(u, .5, BAY / 2 - .18, 2.05,
                    window("a58a62") if (bay, i) in ((0, 1), (1, -1)) else glass("5c6c70"), .04)
            f.panel(u, 2.68, BAY / 2 - .18, .55, glass("65777d"), .04)
            if m.detail:
                for k in (-1, 1):
                    f.panel(u + k * .1, 2.68, .03, .55, SASH, .06)
                f.panel(u, 2.94, BAY / 2 - .18, .03, SASH, .065)
    f.box(W / 2, 3.36, W - 2 * PIER, .62, .16, metal("55504d"), .2)
    spandrel(m, f, 3.52, .66)
    casements(m, f, 0, 4.18, 2.3)
    spandrel(m, f, 6.48, .78)
    casements(m, f, 1, 7.26, 2.25)
    spandrel(m, f, 9.51, 1.0)
    # Mullions tie both upper floors together and end in scrolled consoles.
    for i in range(4):
        s = PIER + BAY * i + (.07 if i == 0 else -.07 if i == 3 else 0)
        f.box(s, 3.52, .16, .24, 7.0, WOOD, .06)
        if m.detail:
            for z in (6.42, 7.18, 9.45):
                f.box(s, z, .23, .34, .1, WOOD, .08)
            f.box(s, 9.95, .19, .36, .3, WOOD, .1)
            f.box(s, 10.22, .21, .52, .32, WOOD, .14)


def hood(m):
    half = W / 2
    out, back = F + 1.0, F - .5
    slate = shingle("495660")
    # Sloping slate roof, timber soffit, and a plain wall behind the ridge.
    m.quad((half, out, EAVE), (-half, out, EAVE), (-half, back, RIDGE), (half, back, RIDGE), slate)
    m.quad((half, out, EAVE - .1), (-half, out, EAVE - .1), (-half, out, EAVE), (half, out, EAVE), "3f4a52")
    m.quad((-half, F - .8, EAVE - .1), (half, F - .8, EAVE - .1),
           (half, out, EAVE - .1), (-half, out, EAVE - .1), WOOD)
    m.quad((-half, F - .8, ROOF), (half, F - .8, ROOF),
           (half, F - .8, RIDGE), (-half, F - .8, RIDGE), brick("93604c"))
    m.quad((-half, F - .8, RIDGE), (half, F - .8, RIDGE),
           (half, back, RIDGE), (-half, back, RIDGE), "4c5358")
    for x, flip in ((half, False), (-half, True)):
        ring = [(x, F - .8, EAVE - .1), (x, out, EAVE - .1), (x, out, EAVE),
                (x, back, RIDGE), (x, F - .8, RIDGE)]
        if flip:
            ring = ring[::-1]
        for i in range(1, 4):
            m.tri(ring[0], ring[i], ring[i + 1], WOOD)
    # Fascia beam and the pair of open triangular brackets that carry it.
    m.box(0, F + .66, EAVE - .32, W - .1, .16, .22, WOOD)
    for side in (-1, 1):
        x = side * (half - .52)
        m.box(x, F + .08, 8.75, .2, .16, EAVE - .1 - 8.75, WOOD)
        slab(m, x - .1, x + .1, [(F + .1, 8.95), (F + .3, 8.95),
                                 (F + .84, EAVE - .32), (F + .6, EAVE - .32)], WOOD)
        if m.detail:
            m.box(x, F + .06, 8.6, .28, .2, .15, WOOD)
            m.box(x, F + .45, EAVE - .5, .24, .9, .18, WOOD)
    if m.detail:
        for i in range(17):
            m.box((i / 16 - .5) * (W - .3), F + .82, EAVE - .24, .13, .32, .13, WOOD)


def build(m):
    body(m)
    front(m)
    for side in (-1, 1):
        pier(m, side)
    hood(m)
