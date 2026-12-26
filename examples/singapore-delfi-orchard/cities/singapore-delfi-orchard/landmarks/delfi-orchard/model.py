"""Delfi Orchard, a white tiled retail podium below two stepped terrace blocks."""
from math import cos, sin, pi
from art import glass, leaf, metal, pavers, standing_seam, warm

# +X follows Orchard Road toward Claymore Road. The street front faces -Y.
W, E, S, N = -35, 35, -12.5, 12.5
RECESS_W, RECESS_E, RECESS_Y = -8, 6, -5.2

PLACE = dict(name="Delfi Orchard", at=[103.828469, 1.307147], angle=-28.8,
             group="attraction", view=[0, -2, 19, 19, 57, -4], detail=54,
             replace=[[(W, S), (E, S), (E, N), (W, N)]],
             lot=dict(ground=[W-1.2, S-1.2, E+1.2, N+1.2], surface="plaza"))

TILE = "eceeec"
JOINT = "959da5"
STUCCO = "f1eee6"
SHADE = "d9d7d0"
ROOF = "c9c7c0"
SOFFIT = "aeb0ae"
PANE = glass("35434b")
SHOP = glass("3e4c50")
RIBBON = glass("3c7fa6")
TEAL = glass("6fa9a5")
FRAME = metal("8d9694")
SCREEN = standing_seam("bd9c7f")
GREEN = leaf("5f8a4b")
PAVING = pavers("c8c2b8")

SHOP_TOP, BAND, PODIUM = 5.0, 20.8, 25.2    # estimated levels
FLOOR, FLOORS = 3.1, 5
BAY = 3.4


def arc(x, y, r, a, b, n):
    """Points around a corner, with angles in quarter turns."""
    return [(x+r*cos(pi/2*(a+(b-a)*i/n)), y+r*sin(pi/2*(a+(b-a)*i/n))) for i in range(n+1)]


def podium_ring(m, inset=0):
    """Curved tile walls around the recessed entrance and Claymore Road corner."""
    k, n = inset, 5 if m.detail else 3
    return (arc(W+3, S+3, 3-k, 2, 3, n)
            + arc(RECESS_W-2.6, S+2.6, 2.6-k, 3, 4, n)
            + [(RECESS_W-k, RECESS_Y+k), (RECESS_E+k, RECESS_Y+k), (RECESS_E+k, S+k)]
            + arc(E-8, S+8, 8-k, 3, 4, 9 if m.detail else 5)
            + arc(E-2, N-2, 2-k, 0, 1, 3 if m.detail else 2)
            + [(W+k, N-k)])


def band_ring():
    """The top storey turns the rounded corner with one flat facet."""
    return (arc(W+3, S+3, 3, 2, 3, 3) + arc(RECESS_W-2.6, S+2.6, 2.6, 3, 4, 3)
            + [(RECESS_W, RECESS_Y), (RECESS_E, RECESS_Y), (RECESS_E, S),
               (E-7.2, S), (E, S+7.2), (E, N), (W, N)])


def tile_joints(m):
    """Fine lines give the smooth cladding its large square panels."""
    for ring, levels, lo, hi in (
            (podium_ring(m), [SHOP_TOP+1.58*i for i in range(1, 10)], SHOP_TOP, BAND),
            (band_ring(), [BAND+1.35, BAND+2.8], BAND, PODIUM)):
        for a, b in zip(ring, ring[1:]+ring[:1]):
            if a[1] > N-.1 and b[1] > N-.1 or a[1] == b[1] == RECESS_Y:
                continue
            wall = m.wall(a, b)
            if wall.length < .02:
                continue
            for z in levels:
                m.wire(wall.pt(0, z, .03), wall.pt(wall.length, z, .03), .018, JOINT)
            n = max(1, round(wall.length/1.6))
            for i in range(n):
                m.wire(wall.pt(wall.length*i/n, lo, .03), wall.pt(wall.length*i/n, hi, .03), .018, JOINT)


def podium(m):
    m.prism(rectangle_ring(W-1, S-1, E+1, N+1), .02, .08, PAVING)
    m.prism(podium_ring(m), .08, .95, TILE, PAVING)
    m.prism(podium_ring(m, 1.7), .95, SHOP_TOP, SHOP, cap=False)
    m.prism(podium_ring(m), SHOP_TOP, BAND, TILE, cap=False, bottom=True)
    m.prism(band_ring(), BAND, PODIUM-.7, TILE, ROOF, bottom=True)
    # A parapet with a real inner face around the planted terrace.
    outer = band_ring()
    inner = [(x*.988, y*.965) for x, y in outer]
    m.sides(outer, PODIUM-.7, outer, PODIUM, TILE)
    m.sides(inner[::-1], PODIUM-.7, inner[::-1], PODIUM, STUCCO)
    for i in range(len(outer)):
        j = (i+1) % len(outer)
        m.quad((*outer[i], PODIUM), (*outer[j], PODIUM), (*inner[j], PODIUM), (*inner[i], PODIUM), STUCCO)

    if m.detail:
        tile_joints(m)

    # Ribbon windows wrap the east wing and its corner facet.
    for a, b, lo, hi in (((RECESS_E, S), (E-7.2, S), 1.2, .15),
                         ((E-7.2, S), (E, S+7.2), .15, .15),
                         ((E, S+7.2), (E, N), .15, 9)):
        wall = m.wall(a, b)
        wide = wall.length-lo-hi
        wall.panel(lo+wide/2, BAND+1.45, wide, 1.25, RIBBON, .06)

    # White round columns carry the tile wall over the shopfronts.
    for x in (-31.5, -25.5, -19.5, -11.4, 8.2, 14.6, 21, 27.2):
        m.column(x, S+1.15, .95, .52, SHOP_TOP-.95, STUCCO, 10 if m.detail else 5, cap=False)
    for x, y in ((32.2, -8.2), (33.8, -2), (33.8, 4.8)):
        m.column(x, y, .95, .52, SHOP_TOP-.95, STUCCO, 10 if m.detail else 5, cap=False)

    front = m.wall((W, S+1.7), (E, S+1.7))
    # Individual occupied shops, separated by dark units.
    for x, w in ((-28.5, 4.2), (-15.6, 3.7), (11.4, 4.5), (24.1, 4.1)):
        front.panel(x-W, 1.4, w, 2.65, warm("a99c84"), .08)
    side = m.wall((E-1.7, -4), (E-1.7, N-2))
    side.panel(4.2, 1.4, 3.8, 2.65, warm("a99c84"), .08)
    if m.detail:
        for x in range(-30, 30, 3):
            if not RECESS_W-2 < x < RECESS_E+1:
                front.panel(x-W, .95, .09, SHOP_TOP-.95, FRAME, .12)

    # Projecting first-floor shop windows on the west wing.
    for x in (-29, -21.5, -14):
        m.box(x, S-.1, SHOP_TOP+.25, 6.2, 1.1, .95, SHADE)
        m.box(x, S-.05, SHOP_TOP+1.2, 6.2, .9, 2.35, SHOP, top=STUCCO)
        if m.detail:
            for t in (-3.05, -1, 1, 3.05):
                m.box(x+t, S-.53, SHOP_TOP+1.2, .1, .1, 2.35, FRAME, top=False, bottom=False)
            m.box(x, S-.1, SHOP_TOP+3.55, 6.3, 1.05, .14, FRAME)

    # The entrance recess has teal spandrels and a projecting glass bay.
    back = m.wall((RECESS_W, RECESS_Y), (RECESS_E, RECESS_Y))
    s = back.length/2
    back.panel(s, SHOP_TOP+.1, 13.2, BAND-SHOP_TOP+1.4, glass("4b6467"), .08)
    for f in range(4):
        z = SHOP_TOP+.1+f*4
        back.panel(s, z, 13.2, .85, TEAL, .14)
        # Two separate occupied panes, never a whole floor.
        for i in ((f*3+1) % 7, (f*5+4) % 7):
            back.panel(.4+(i+.5)*13.2/7, z+1.1, 1.65, 2.5, warm("8f8a76"), .13)
        if m.detail:
            back.panel(s, z+.85, 13.2, .09, FRAME, .18)
    if m.detail:
        for i in range(8):
            back.panel(.4+i*13.2/7, SHOP_TOP+.1, .1, BAND-SHOP_TOP+1.4, FRAME, .2)
    m.box(4.2, -9.2, SHOP_TOP, 9, 7.4, 1.05, TEAL)
    m.box(4.2, -9.2, SHOP_TOP+1.05, 9, 7.4, 2.5, SHOP, top=False, bottom=False)
    m.box(4.2, -9.2, SHOP_TOP+3.55, 9, 7.4, 1.0, TEAL, top=STUCCO)
    bay = m.wall((-.3, -12.9), (8.7, -12.9))
    bay.panel(3.1, SHOP_TOP+1.15, 1.9, 2.3, warm("a8977b"), .05)
    if m.detail:
        for i in range(6):
            bay.panel(.05+i*8.9/5, SHOP_TOP, .1, 4.55, FRAME, .07)
    for x in (.4, 8):
        m.column(x, -12, .95, .48, SHOP_TOP-.95, STUCCO, 10 if m.detail else 5, cap=False)
    # Broad steps stay inside the building outline.
    for i in range(4 if m.detail else 2):
        n = 4 if m.detail else 2
        m.box(-3.9, S+.3+i*1.7/n, .08, 7.2, 1.7/n, .87*(i+1)/n, SHADE, bottom=False)
    m.light(-2, S+1.4, 3.7, 8, "ffd9a2")
    m.light(18, S+.4, 3.6, 8, "ffdfae")
    m.light(-22, S+.4, 3.6, 8, "ffdfae")

    # Blank sign mount. The lettering is intentionally absent.
    m.wall((RECESS_E, S), (E-8, S)).panel(9.7, 7.2, 5.6, 1.9, SHADE, .07)


def rectangle_ring(w, s, e, n):
    return [(w, s), (e, s), (e, n), (w, n)]


def terrace_front(f):
    return -9.9+f*.72


def arched_bay(m, x, y, z, lit):
    """One recessed room behind a planter wall and a shallow arched hood."""
    half = BAY/2
    pane = warm("a08c70") if lit else PANE
    if not m.detail:
        wall = m.wall((x-half, y), (x+half, y))
        wall.panel(half, z+.75, 2.65, 1.5, pane, .05)
        return
    deep = y+1.05
    m.quad((x-half, deep, z), (x+half, deep, z), (x+half, deep, z+FLOOR), (x-half, deep, z+FLOOR), STUCCO)
    room = m.wall((x-half, deep), (x+half, deep))
    room.panel(half, z+.25, 2.75, 2.2, pane, .04)
    for t in (-.68, 0, .68):
        room.panel(half+t, z+.25, .07, 2.2, FRAME, .08)
    # The parapet and its flat top.
    m.box(x, y+.09, z, BAY, .18, .72, STUCCO, bottom=False)
    room.model.box(x, y+.08, z+1.02, 2.8, .05, .05, FRAME, bottom=False)
    # The hood is a continuous front with a curved underside.
    n = 7
    curve = [(x-1.42+2.84*i/n, z+1.95+.55*sin(pi*i/n)**.7) for i in range(n+1)]
    for (a, za), (b, zb) in zip(curve, curve[1:]):
        m.quad((a, y, za), (b, y, zb), (b, y, z+FLOOR), (a, y, z+FLOOR), STUCCO)
        m.quad((a, deep, za), (b, deep, zb), (b, y, zb), (a, y, za), SHADE)
    # Projecting dividers make the scalloped street rhythm.
    for t in (-1, 1):
        m.box(x+t*(half-.14), y+.48, z, .28, 1.14, FLOOR, STUCCO, top=False, bottom=False)


def block(m, west, bays, starts, seed):
    """Successive terraces recede above the podium and step along the street."""
    east = west+bays*BAY
    for f in range(FLOORS):
        z = PODIUM-.7+f*FLOOR
        y = terrace_front(f)
        first = starts[f]
        x0 = west+first*BAY
        near = y+1.05 if m.detail else y
        m.prism(rectangle_ring(x0, near, east, 10.2), z, z+FLOOR, STUCCO, ROOF)
        if m.detail:
            m.box((x0+east)/2, y+.525, z+FLOOR-.12, east-x0, 1.05, .12, STUCCO, top=ROOF)
        for i in range(first, bays):
            lit = (i*7+f*11+seed+i*f*3) % 13 in (0, 4)
            arched_bay(m, west+(i+.5)*BAY, y, z, lit)
        # Plain rear rooms. This side is an estimate.
        rear = m.wall((east, 10.2), (x0, 10.2))
        for i in range(bays-first):
            lit = (i*5+f*7+seed) % 11 == 0
            if m.detail or lit:
                rear.panel((i+.5)*BAY, z+.95, 1.7, 1.25, warm("a08c70") if lit else PANE, .05)
        # Planters soften exposed terrace steps.
        if f and starts[f] > starts[f-1]:
            wide = (starts[f]-starts[f-1])*BAY
            m.box(x0-wide/2, y+.4, z, wide-.4, .5, .55, GREEN, bottom=False)
    # Low roof parapet.
    top, x0, y = PODIUM-.7+FLOORS*FLOOR, west+starts[-1]*BAY, terrace_front(FLOORS-1)
    for x, yy, w, d in (((x0+east)/2, y+.15, east-x0, .3), ((x0+east)/2, 10.05, east-x0, .3),
                        (x0+.15, (y+10.2)/2, .3, 9.6-y), (east-.15, (y+10.2)/2, .3, 9.6-y)):
        m.box(x, yy, top, w, d, .75, STUCCO, bottom=False)
    return x0, east, top


def homes(m):
    # West block, link and east block share no walls or roof planes.
    x0, east, top = block(m, -33.4, 8, (0, 0, 1, 2, 4), 2)
    m.box((x0+east)/2+.5, 1.5, top, east-x0-3, 9, 2.5, SCREEN, top=ROOF, bottom=False)
    m.box(east-3.2, 7.4, top+2.5, 4, 3.2, .6, STUCCO, top=ROOF, bottom=False)
    x0, east, top = block(m, 3.2, 7, (0, 0, 0, 1, 1), 5)
    m.box(x0+8.5, 3, top, 9.5, 7.5, 2.5, SCREEN, top=ROOF, bottom=False)
    m.box(east-3.6, 5.5, top, 4.6, 5.4, 3.1, STUCCO, top=ROOF, bottom=False)
    if m.detail:
        for x, y in ((-10.2, -3.9), (-14.5, -4.1), (10, -4.1), (20.5, -3.7)):
            m.box(x, y, top, 1.5, 1.2, .9, FRAME, bottom=False)

    # Portholes on the otherwise blank Claymore Road end wall.
    for f in range(FLOORS):
        z = PODIUM-.7+f*FLOOR+1.75
        for y in (-3.8, -1.4):
            disc = [(27.06, y+.48*cos(2*pi*i/10), z+.48*sin(2*pi*i/10)) for i in range(10)]
            if m.detail or f % 2 == 0:
                step = 1 if m.detail else 2
                ring = disc[::step]
                for a, b in zip(ring[1:], ring[2:]):
                    m.tri(ring[0], a, b, PANE)

    # Open balconies connect the blocks behind the central gap.
    for f in range(4):
        z = PODIUM-.7+f*FLOOR
        m.box(-1.5, 6.6, z, 9.34, 6.4, FLOOR-.35, SHADE, top=False, bottom=False)
        m.box(-1.5, 5.4, z+FLOOR-.35, 9.34, 8.8, .35, STUCCO, top=ROOF)
        wall = m.wall((-6.1, 3.4), (3.1, 3.4))
        for i in range(3):
            if m.detail or (i+f) % 4 == 0:
                wall.panel(1.6+i*3, z+.2, 1.7, 2.1, warm("a08c70") if (i+f) % 4 == 0 else PANE, .05)
        m.box(-1.5, 1.15, z+FLOOR, 9.2, .22, .8, STUCCO, bottom=False)

    # Planting along the podium edge.
    spots = [(-28, 6), (-19, 7), (-12.4, 3), (10, 5), (17, 5), (24, 5)]
    for x, w in spots:
        m.box(x, S+1.0, PODIUM-.7, w, .7, 1.15, GREEN, bottom=False)
    m.box(E-1.5, 2, PODIUM-.7, .8, 7, 1.15, GREEN, bottom=False)


def build(m):
    podium(m)
    homes(m)
