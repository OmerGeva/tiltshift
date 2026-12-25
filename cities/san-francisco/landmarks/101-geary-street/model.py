"""101-111 Geary Street, listed by the city as the Paragon building.

Metres in the street grid. +X runs east along Geary Street, +Y north. Zero is
the mid-block pavement. Wall planes, bays, ledges and roof levels follow the
public laser survey in source.json. Finishes follow a street photo by eye.
"""
from art import brick, glass, metal, silvered, warm, window

W, E, S, N = -12.0, 12.05, -4.5, 3.65
RECESS = .32                      # glazing sits behind the piers
DECK, PARAPET, HEAD = 19.0, 20.3, 17.3
SPLIT = 14.75                     # tan brick below, mauve paint above

PLACE = dict(
    name="101 Geary Street", at=[-122.4052848, 37.7876084], angle=9.25,
    group="building", view=[2, 0, 9, 19.75, 56, 214], detail=54,
    replace=[[(-11.9, -4.1), (12.2, -4.1), (12.2, 3.9), (-11.9, 4.1)]])

TAN, MAUVE = brick("9a8373"), "b5a09c"
LEDGE, SHADE, COPING = "88705f", "8c7364", "7a6664"
FRAME, SASH, PANE, BLIND = "5a4a42", "6f5d52", glass("3f4a50"), "b9b3a6"
LIT = window("515a5c")
BLACK, SILVER, BEIGE = metal("2b2c2e"), silvered("b9bcbf"), "cfc3ae"
SHOP, IRON = glass("3a4347"), metal("4a403b")
BUFF, PLANT, PALE = "b8aa94", metal("b9bdbb"), "d6d3ca"

# Openings between the piers, as (low, high) along each front.
GEARY = [(-11.4, -7.8), (-6.7, -3.0), (-2.0, 1.75), (2.7, 6.6), (7.4, 11.2)]
GRANT = [(-4.1, -1.3), (-.3, 2.65)]
STOREYS = [(7.0, 9.8), (11.05, 13.6), (15.0, HEAD)]     # sill, head

# Rooms with a light on: (front, storey, bay, sash). Same at both scales.
ON = {(0, 0, 1, 0), (0, 0, 3, 1), (0, 1, 0, 1), (0, 1, 3, 0), (0, 2, 2, 1),
      (1, 0, 1, 1), (1, 2, 0, 0)}


def slab(m, x0, x1, y0, y1, z0, z1, paint, top=None, bottom=False):
    m.box((x0+x1)/2, (y0+y1)/2, z0, x1-x0, y1-y0, z1-z0, paint, top=top, bottom=bottom)


def upper(m, front):
    """Piers, spandrels, hoods and paired sashes for one street front."""
    north = front == 0
    bays = GEARY if north else GRANT
    plane = N if north else E
    wall = (m.wall((E, N-RECESS), (W, N-RECESS)) if north else
            m.wall((E-RECESS, S), (E-RECESS, N)))

    def place(q):
        return E-q if north else q-S

    def solid(a, b, z0, z1, out, paint, back=RECESS+.05, **kw):
        lo, hi = plane-back, plane+out
        box = (a, b, lo, hi) if north else (lo, hi, a, b)
        slab(m, *box, z0, z1, paint, **kw)

    edges = [W if north else S] + [q for bay in bays for q in bay]
    for a, b in zip(edges[::2], edges[1::2]):
        solid(a, b, 6.4, SPLIT, 0, TAN, top=False)
        solid(a, b, SPLIT, HEAD, 0, MAUVE, top=False)

    for k, (a, b) in enumerate(bays):
        mid, wide = (a+b)/2, b-a
        for low, high in ((9.8, 11.0), (13.6, SPLIT)):
            solid(a, b, low, high, -.1, SHADE, bottom=True)
        for j, (sill, head) in enumerate(STOREYS):
            high = head-sill
            if j:
                solid(a, b, sill-.25, sill, .1, LEDGE, bottom=True)
            if j < 2:
                solid(a, b, head-.02, head+.2, .12, LEDGE, bottom=True)
            wall.panel(place(mid), sill, wide, high, FRAME if m.detail else PANE, .03)
            half = wide/2-.17
            for side in (0, 1):
                q = mid+(side-.5)*(wide/2+.01)
                on = (front, j, k, side) in ON
                if not m.detail:
                    if on:
                        wall.panel(place(q), sill+.1, half, high-.2, LIT, .1)
                    continue
                # Second storey has transoms over tall panes, sashes above.
                bar = sill+high*(.66 if j == 0 else .5)
                paint = LIT if on else PANE
                shade = not on and (j*5+k*3+side*2+front) % 5 == 0
                wall.panel(place(q), sill+.1, half, bar-sill-.14,
                           BLIND if shade and j == 0 else paint, .1)
                wall.panel(place(q), bar+.04, half, head-bar-.14,
                           BLIND if shade and j else paint, .1)
            if m.detail:
                wall.box(place(mid), sill, .16, .16, high, SASH, .08, top=False)


def crown(m):
    """Broad plain parapet band with a thin coping, dark from the street and pale from above."""
    t = .45
    slab(m, W, E, N-t, N, HEAD, PARAPET-.12, MAUVE, top=False, bottom=True)
    slab(m, E-t, E, S, N-t, HEAD, PARAPET-.12, MAUVE, top=False, bottom=True)
    slab(m, W, E-t, S, S+.35, DECK, PARAPET-.12, MAUVE, top=False)
    slab(m, W, W+.3, S+.35, N-t, DECK, PARAPET-.12, MAUVE, top=False)
    slab(m, W, E+.07, N-t-.03, N+.07, PARAPET-.12, PARAPET, COPING, PALE, True)
    slab(m, E-t-.03, E+.07, S, N-t-.03, PARAPET-.12, PARAPET, COPING, PALE, True)
    slab(m, W, E-t-.03, S, S+.38, PARAPET-.12, PARAPET, PALE)
    slab(m, W, W+.33, S+.38, N-t-.03, PARAPET-.12, PARAPET, PALE)


def street(m):
    """Shopfronts, blank sign fascias and the cornice above them."""
    # Frieze and the two-step cornice, which turn the corner together.
    back = RECESS+.05
    slab(m, W, E, N-back, N, 5.15, 6.45, TAN, top=False, bottom=True)
    slab(m, E-back, E, S, N-back, 5.15, 6.45, TAN, top=False, bottom=True)
    for z0, z1, out in ((6.45, 6.65, .3), (6.65, 6.88, .62)):
        slab(m, W, E+out, N-back, N+out, z0, z1, LEDGE, bottom=True)
        slab(m, E-back, E+out, S, N-back, z0, z1, LEDGE, bottom=True)

    geary = m.wall((E, N-RECESS), (W, N-RECESS))
    grant = m.wall((E-RECESS, S), (E-RECESS, N))
    # Black shop at the west end, with its thin canopy.
    slab(m, W, -7.15, N-back, N+.02, 3.65, 5.15, BLACK, bottom=True)
    slab(m, W+.15, -7.3, N-.1, N+.75, 3.4, 3.62, BLACK, bottom=True)
    # Continuous pale metal fascia over the other shops. No lettering.
    slab(m, -7.15, E+.05, N-back, N+.05, 4.0, 5.15, SILVER, bottom=True)
    slab(m, E-back, E+.05, S, N-back, 4.0, 5.15, SILVER, bottom=True)

    # Ground piers run below the pavement so that the slope never shows a gap.
    for a, b, top, paint in ((W, W+.45, 3.65, BLACK), (-7.6, -7.15, 3.65, BLACK),
                             (-7.15, -6.6, 4.0, BEIGE), (-2.95, -1.85, 4.0, BEIGE),
                             (2.0, 2.5, 4.0, BLACK), (6.75, 7.2, 4.0, BLACK)):
        slab(m, a, b, N-back, N, -1.6, top, paint, top=False)
    slab(m, E-.75, E, N-.75, N, -1.6, 4.0, BLACK, top=False)
    for a, b in ((S, S+.5), (-1.15, -.7)):
        slab(m, E-back, E, a, b, -1.6, 4.0, BLACK, top=False)

    fronts = [(geary, E-a, E-b, top, n, glow) for a, b, top, n, glow in (
        (W+.45, -7.6, 3.65, 3, 1), (-6.6, -2.95, 4.0, 3, 0), (-1.85, 2.0, 4.0, 3, 1),
        (2.5, 6.75, 4.0, 3, None), (7.2, E-.75, 4.0, 3, 1))]
    fronts += [(grant, a-S, b-S, 4.0, 2, glow) for a, b, glow in
               ((S+.5, -1.15, None), (-.7, N-.75, 0))]
    for wall, p, q, top, n, glow in fronts:
        p, q = min(p, q), max(p, q)
        wall.panel((p+q)/2, -1.6, q-p, top+1.6, SHOP, .03)
        step = (q-p)/n
        if glow is not None:
            wall.panel(p+step*(glow+.5), .55, step-.14, 2.2, warm("5f625f"), .07)
        if m.detail:
            wall.panel((p+q)/2, -1.6, q-p, 1.95, BLACK, .05)
            wall.box((p+q)/2, 2.95, q-p, .1, .1, BLACK, .08)
            for i in range(1, n):
                wall.box(p+step*i, .3, .08, .1, top-.3, BLACK, .08, top=False)


def fire_escape(m):
    """Three iron landings over the southern Grant Avenue bay."""
    y0, y1, out = -4.2, -.95, E+1.1
    for z in (7.0, 11.0, 15.0):
        slab(m, E, out, y0, y1, z, z+.09, IRON, bottom=True)
        if not m.detail:
            continue
        for h in (.5, .98):
            m.rail([(E, y0, z+h), (out, y0, z+h), (out, y1, z+h), (E, y1, z+h)], .026, IRON, 3)
        for i in range(9):
            y = y0+(y1-y0)*i/8
            m.beam((out, y, z+.05), (out, y, z+.98), .018, IRON, 3)
        if z < 15:
            # A steep stair between landings.
            for x in (E+.45, E+.9):
                m.beam((x, y0+.5, z+.09), (x, y1-.6, z+4.0), .035, IRON, 3)
            for i in range(1, 11):
                t = i/11
                y = y0+.5+(y1-y0-1.1)*t
                m.beam((E+.45, y, z+.09+3.91*t), (E+.9, y, z+.09+3.91*t), .025, IRON, 3)


def roof(m):
    # Stair and lift bulkhead against the taller western neighbour.
    slab(m, W+.45, -7.35, -1.75, 1.15, DECK, 20.65, PALE)
    slab(m, -11.1, -9.75, -1.0, .25, 20.65, 21.35, PLANT)
    # Three mechanical units and the plain antenna screen at the corner.
    slab(m, -5.2, -4.0, -3.5, -2.3, DECK, 20.4, PLANT)
    slab(m, -1.05, 1.1, -3.6, -1.75, DECK, 19.6, PLANT)
    slab(m, 3.75, 5.75, -3.75, -1.7, DECK, 19.75, PLANT)
    slab(m, 9.85, 11.0, .95, 2.15, DECK, 22.45, PALE)
    if not m.detail:
        return
    wall = m.wall((-7.35, -1.75), (-7.35, 1.15))
    wall.panel(.8, DECK+.05, .85, 1.45, metal("6d7371"), .03)
    for x, y, z, r in ((0, -2.7, 19.6, .6), (4.25, -2.7, 19.75, .42), (5.25, -2.7, 19.75, .42)):
        m.column(x, y, z, r, .14, metal("8b908f"), 12, cap=metal("5f6566"))
    # A conduit run follows the inside of the Geary Street parapet.
    m.beam((-7.0, 2.55, 19.3), (9.6, 2.55, 19.3), .06, PLANT, 4)
    for x in (-6.5, -2.5, 1.5, 5.5, 9.4):
        slab(m, x-.07, x+.07, 2.48, 2.62, DECK, 19.3, PLANT)
    for x, y in ((-6.3, .4), (2.3, .6), (7.4, -.6)):
        m.column(x, y, DECK, .13, .75, PLANT, 8)


def build(m):
    core = [(W, S), (E-RECESS, S), (E-RECESS, N-RECESS), (W, N-RECESS)]
    m.prism(core, -1.6, DECK, MAUVE, cap=BUFF)
    upper(m, 0)
    upper(m, 1)
    # One solid pier turns the corner between the two fronts.
    slab(m, GEARY[-1][1], E, GRANT[-1][1], N, 6.4, SPLIT, TAN, top=False)
    slab(m, GEARY[-1][1], E, GRANT[-1][1], N, SPLIT, HEAD, MAUVE, top=False)
    crown(m)
    street(m)
    fire_escape(m)
    roof(m)
