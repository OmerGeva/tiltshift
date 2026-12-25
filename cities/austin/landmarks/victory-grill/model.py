"""Historic Victory Grill · Austin, Texas."""
from math import cos, pi, sin

from art import glass, metal, shingle, warm

PLACE = {'name': 'Historic Victory Grill',
 'at': [-97.7285986, 30.26918087],
 'angle': -23.03,
 'group': 'attraction',
 'order': 38,
 'view': [-1.2, -5.2, 2.69, 20.25, 55, 41],
 'detail': 67,
 'replace': [[-1.11, -0.68, 3, 3]],
 'anchor': [-1.2, -10.1, 6.42],
 'clear': [[-2.04, -15, 14.4, 4]]}

# The lot falls to the north. WALK is the 11th Street sidewalk.
WALK, BASE = .86, -2.23
WEST, EAST, SOUTH, STEP = -8.38, 4.3, -14.5, -8.18
EAVE, CROWN = WALK+3.18, WALK+4.24

CREAM = "ecdcb4"
STUCCO = "cbb893"
RED = "94333a"
TRIM = "7d2830"
MEMBRANE = "b9b9b4"
FLASHING = "a3a6a6"


def mansard(m):
    """Mitred shingle skirt on the street side and both returns of the 1947 block."""
    tile = shingle("a03c37")
    lip = [(-8.92, STEP), (-8.92, -15.04), (4.84, -15.04), (4.84, STEP)]
    top = [(-8.2, STEP), (-8.2, -14.32), (4.12, -14.32), (4.12, STEP)]
    wall = [(WEST, STEP), (WEST, SOUTH), (EAST, SOUTH), (EAST, STEP)]
    for i in range(3):
        a, b, c, d = lip[i], lip[i+1], top[i+1], top[i]
        m.quad((*a, EAVE), (*b, EAVE), (*c, CROWN), (*d, CROWN), tile)
        m.quad((*a, EAVE-.13), (*b, EAVE-.13), (*b, EAVE), (*a, EAVE), TRIM)
        m.quad((*wall[i], EAVE-.13), (*wall[i+1], EAVE-.13),
               (*b, EAVE-.13), (*a, EAVE-.13), CREAM)
    # Close the two north ends, where the skirt stops above the lower roof.
    m.quad((-8.2, STEP, EAVE-.13), (-8.92, STEP, EAVE-.13),
           (-8.92, STEP, EAVE), (-8.2, STEP, CROWN), TRIM)
    m.quad((4.84, STEP, EAVE-.13), (4.12, STEP, EAVE-.13),
           (4.12, STEP, CROWN), (4.84, STEP, EAVE), TRIM)
    # Metal edge around a membrane roof that drains away from the street.
    for x in (-8.12, 4.04):
        m.box(x, (STEP-14.32)/2, 4.3, .16, STEP+14.32, CROWN+.07-4.3, FLASHING)
    m.box(-2.04, -14.24, 4.3, 12, .16, CROWN+.07-4.3, FLASHING)
    m.quad((-8.04, -14.16, 5), (3.96, -14.16, 5), (3.96, STEP, 4.55), (-8.04, STEP, 4.55), MEMBRANE)


def barrel(m, w, s, r, z, rise, depth):
    """Fabric canopy over the lounge entry, with a rounded street end."""
    n = 8 if m.detail else 4
    cloth, band = "e9dcbc", "a43a3a"
    arc = [(s-r*cos(pi*i/n), z+rise*sin(pi*i/n)) for i in range(n+1)]
    for (a, h), (b, k) in zip(arc, arc[1:]):
        m.quad(w.pt(b, k), w.pt(a, h), w.pt(a, h, depth), w.pt(b, k, depth), cloth)
        m.tri(w.pt(s, z, depth+.22), w.pt(b, k, depth), w.pt(a, h, depth), cloth)
    m.quad(w.pt(s-r, z-.24, depth), w.pt(s+r, z-.24, depth),
           w.pt(s+r, z, depth), w.pt(s-r, z, depth), band)
    m.quad(w.pt(s-r, z-.24), w.pt(s-r, z-.24, depth), w.pt(s-r, z, depth), w.pt(s-r, z), band)
    m.quad(w.pt(s+r, z-.24, depth), w.pt(s+r, z-.24), w.pt(s+r, z), w.pt(s+r, z, depth), band)


def build(m):
    front = [(WEST, SOUTH), (EAST, SOUTH), (EAST, STEP), (WEST, STEP)]
    rear = [(WEST, STEP), (4.64, STEP), (4.64, 15.04), (-6.49, 15.04), (-6.49, 2.43), (WEST, 2.43)]
    w, east, north, west = m.walls(front)
    for face, paint in ((w, CREAM), (east, CREAM), (west, STUCCO)):
        face.panel(face.length/2, BASE, face.length, EAVE-BASE, paint, 0)
    north.panel(north.length/2, 3.6, north.length, .95, STUCCO, 0)
    m.prism(rear, BASE, 3.86, STUCCO, MEMBRANE)
    m.box(6.68, -.6, BASE, 4.1, 5.3, 5.13, STUCCO, .05, top="8d8478")
    mansard(m)

    # Red upper wall and sill course on the street front.
    w.panel(w.length/2, WALK+2.3, w.length, EAVE-WALK-2.3, RED, .04)
    sill = WALK+.72
    for a, b in ((0, 4.72), (5.68, 10.42)):
        w.box((a+b)/2, sill-.13, b-a, .1, .13, TRIM, .05)
    # West to east: window, meters, door, two windows, door, lounge entry.
    for s, width, paint in ((1.55, 1.4, glass("39434a")), (7.02, 1.86, warm("4b3a33")),
                            (9.25, 1.66, warm("4b3a33"))):
        w.panel(s, sill, width+.2, 1.52, TRIM, .06)
        w.panel(s, sill+.1, width, 1.32, paint, .09)
    for s in (5.2, 10.86):
        w.panel(s, WALK-.1, .96, 2.3, TRIM, .06)
        w.panel(s, WALK-.1, .78, 2.18, "a9434a", .09)
    w.panel(11.95, WALK-.1, 1.14, 2.4, "40332f", .06)
    barrel(m, w, 11.95, .72, WALK+2.22, .66, 1.35)

    # Blank blade sign hung square to the street below the eave.
    x, y = w.xy(8.12, 1.0)
    m.box(x, y, WALK+2.22, .16, 1.5, .84, TRIM)
    for side in (-1, 1):
        px = x+side*.1
        q = [(px, y+.67, WALK+2.3), (px, y-.67, WALK+2.3), (px, y-.67, WALK+2.98), (px, y+.67, WALK+2.98)]
        m.quad(*(q if side < 0 else q[::-1]), "eadfba")

    # Three turbine ventilators stand behind the street parapet.
    for x in (-6.4, -3.1, .2):
        m.column(x, -12.7, 4.8, .16, .32, FLASHING, 8 if m.detail else 5, cap=False)
        if m.detail:
            m.ellipsoid(x, -12.7, 5.31, .3, .3, .24, metal("c9cdce"), 10, 4)
        else:
            m.column(x, -12.7, 5.1, .28, .4, metal("c9cdce"), 6)

    m.light(*w.xy(11.95, .7), WALK+1.95, 3.4, "ffbd72")
    m.light(*w.xy(8.1, .9), WALK+1.4, 3.2, "ffb761")
    m.light(*w.xy(10.86, .4), WALK+2.55, 2.4, "ffc987", True)
    if not m.detail:
        return

    # Lozenge light in the west door, meter boxes and conduit in the blank bay.
    for k in (-1, 1):
        m.tri(w.pt(5.2, WALK+1.1, .12), w.pt(5.2+k*.2, WALK+1.5, .12) if k > 0 else w.pt(5.2, WALK+1.9, .12),
              w.pt(5.2, WALK+1.9, .12) if k > 0 else w.pt(5.2-.2, WALK+1.5, .12), "e6dcc0")
    w.box(3.5, WALK+1.3, .34, .16, .5, FLASHING, .08)
    w.box(3.95, WALK+1.45, .22, .14, .3, FLASHING, .07)
    w.box(3.5, WALK+1.8, .07, .07, EAVE-WALK-1.93, FLASHING, .08)
    for s in (7.02, 9.25):
        w.panel(s, sill+.1, .07, 1.32, TRIM, .11)

    # Low metal edge around the rear roof, and through-wall cooling units.
    for face in m.walls(rear)[1:]:
        face.box(face.length/2, 3.8, face.length, .14, .2, FLASHING, -.04)
    m.box(-5.4, -3.6, 3.86, 1.1, 1.1, .5, "d3d4d0", top="c4c6c3")
    west.box(2.7, 2.75, .8, .4, .52, "a8a79e", .2)
    side = m.wall((-6.49, 15.04), (-6.49, 2.43))
    for s in (6.2, 10.6):
        side.box(s, 1.7, .8, .4, .52, "a8a79e", .2)
    side.panel(2.9, -.35, 1.7, 2.15, TRIM, .05)
    m.wall((WEST, 2.43), (WEST, STEP)).panel(2.2, .05, .95, 2.1, TRIM, .05)
    back = m.wall((4.64, 15.04), (-6.49, 15.04))
    back.box(3.4, .95, .8, .4, .52, "a8a79e", .2)
    back.panel(3.4, 2.1, .62, .62, "5b5f60", .05)

    # Two hoop racks on the sidewalk.
    for s in (1.4, 3.7):
        x, y = w.xy(s, 1.55)
        hoop = [(x, y-.35, WALK-.15), (x, y-.35, WALK+.62), (x, y, WALK+.86),
                (x, y+.35, WALK+.62), (x, y+.35, WALK-.15)]
        m.rail(hoop, .035, "8d9393", 4)
