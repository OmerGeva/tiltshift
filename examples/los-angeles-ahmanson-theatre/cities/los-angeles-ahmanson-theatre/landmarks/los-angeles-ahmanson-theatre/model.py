"""The Ahmanson Theatre at the Los Angeles Music Center.

Local frame: Grand Avenue on -Y, Temple Street on +X, the plaza and lobby on -X.
Z is measured from the Grand Avenue sidewalk. The raised plaza is 3.8 m above it.
"""
from art import ceramic, clear_glass, edges, glass, metal, pavers, rectangle, warm


# The block and its bay of the colonnade, without the Mark Taper Forum.
PODIUM = [(-36.2, -47.3), (-20, -49), (0, -50.9), (15, -52.2), (28.5, -53),
          (28.5, -35.5), (35.6, -35.5), (35.6, 35.5), (27, 35.5), (27, 42.9),
          (0, 42.9), (0, 40.2), (-36.2, 40.2)]
PLACE = dict(name="Ahmanson Theatre", at=[-118.2473663, 34.0582389], angle=52.25,
             group="attraction", view=[-3, -8, 11, 18.2, 60, -12], detail=52,
             replace=[[-35.4, -34.75, 34.8, 34.75]],
             lot=dict(surface="plaza", ground=[
                 (-37, -48.2), (-20, -50), (0, -51.9), (15, -53.2), (29.5, -54),
                 (29.5, -36.5), (36.6, -36.5), (36.6, 36.5), (28, 36.5), (28, 43.9),
                 (-1, 43.9), (-1, 41.2), (-37, 41.2)]))

PANEL = "e6dccb"
COPING = "f1ebdf"
JOINT = "b5a997"
CONCRETE = "dccfba"
SOFFIT = "a89c8a"
RIB = "958a7a"
ROOF = "dfddd6"
RING_ROOF = "cfc8ba"
DUCT = "c9cbc9"
UNIT = "a9adad"
GRANITE = "4b4a4c"
PANE = glass("5f8a88")
SPANDREL = ceramic("93afa9")
DEEP = glass("2f4950")
MULLION = metal("b9c8c8")
ROOM = warm("9c9a80")
BOX = metal("8f9495")

DECK, SOFF, RING, WALL, ROOFLINE, TOP = 3.8, 17.2, 18.6, 26.0, 26.0, 27.3
# Column centres. Ten along Temple Street and along each arm.
BAY = 7.66
GRID = [34.4-BAY*k for k in range(10)]


def slab(m, x0, y0, x1, y1, z0, z1, side, top=None, bottom=False):
    m.box((x0+x1)/2, (y0+y1)/2, z0, x1-x0, y1-y0, z1-z0, side, top=top, bottom=bottom)


def podium(m):
    well = [(-25.4, -44.6), (-14.4, -44.6), (-14.4, -40.2), (-25.4, -40.2)]
    m.sides(PODIUM, 2.15, PODIUM, DECK, CONCRETE)
    m.cap(PODIUM, DECK, pavers("cfc6b8"), [well])
    for a, b in edges(well[::-1]):
        m.quad((*a, .1), (*b, .1), (*b, DECK), (*a, DECK), GRANITE)
    m.quad(*[(*p, .1) for p in well], "77736d")
    # Shaded street level under the Grand Avenue overhang. Plain walls elsewhere.
    base = [(x, y+(2.6 if y < -45 else 0)) for x, y in PODIUM]
    for i, (a, b) in enumerate(edges(base)):
        m.quad((*a, -.6), (*b, -.6), (*b, 2.15), (*a, 2.15), GRANITE if i < 5 else CONCRETE)
    front = list(zip(PODIUM[:5], base[:5]))
    for (a, c), (b, d) in zip(front, front[1:]):
        m.quad((*c, 2.15), (*d, 2.15), (*b, 2.15), (*a, 2.15), RIB)
    # Solid parapet around the terrace. The side toward the forum stays open.
    for i, (a, b) in enumerate(list(edges(PODIUM))[:-1]):
        w = m.wall(a, b)
        w.box(w.length/2, DECK, w.length, .3, .95, COPING, -.15)
        if m.detail and i < 4:
            for k in range(1, int(w.length/2.6)):
                w.panel(k*w.length/int(w.length/2.6), 2.2, .07, 2.5, JOINT, .03)
    if m.detail:
        # Stair in the light well, from the sidewalk to the terrace.
        for i in range(12):
            slab(m, -24.6+i*.8, -43.6, -23.8+i*.8, -41.2, .1, .1+(i+1)*.308, "c6beb1")
        for y in (-44.6, -40.2):
            m.beam((-25.4, y, 4.8), (-14.4, y, 4.8), .05, UNIT, 4)


def colonnade(m):
    """The measured flat ring roof, cut at the first columns south of the lobby."""
    end = -35.4
    ring = [(end, -34.75), (34.8, -34.75), (34.8, 34.75), (end, 34.75),
            (end, 26.2), (27.05, 26.2), (27.05, -26.2), (end, -26.2)]
    m.sides(ring, SOFF, ring, RING-.22, CONCRETE)
    m.sides(ring, RING-.22, ring, RING, COPING)
    m.cap(ring, RING, RING_ROOF)
    for x0, y0, x1, y1 in ((end, -34.75, 34.8, -26.2), (end, 26.2, 34.8, 34.75),
                           (27.05, -26.2, 34.8, 26.2)):
        m.quad((x0, y1, SOFF), (x1, y1, SOFF), (x1, y0, SOFF), (x0, y0, SOFF), SOFFIT)
    for x in GRID:
        for s in (-1, 1):
            column(m, x, s*34.4)
            column(m, x, s*26.55)
    for y in GRID[1:-1]:
        column(m, 34.4, y)
    if not m.detail:
        return
    for x in GRID:
        for s in (-1, 1):
            slab(m, x-.2, s*30.5-3.5, x+.2, s*30.5+3.5, SOFF-.34, SOFF, RIB, False, True)
    for y in GRID[1:-1]:
        slab(m, 27.1, y-.2, 34, y+.2, SOFF-.34, SOFF, RIB, False, True)
    # Shallow joints in the edge panels, four to a bay.
    for a, b in ((ring[0], ring[1]), (ring[1], ring[2]), (ring[2], ring[3])):
        w = m.wall(a, b)
        n = round(w.length/(BAY/4))
        for i in range(1, n):
            w.panel(i*w.length/n, SOFF, .09, RING-SOFF-.22, JOINT, .025)


def column(m, x, y):
    lower, upper = rectangle(x, y, .86, .86), rectangle(x, y, .72, .72)
    m.prism(lower, DECK, SOFF, CONCRETE, cap=False, roof=upper)


def block(m):
    x0, x1, y = -27, 27, 24.15
    # Street front, stage end and Hope Street side in pale aggregate panels.
    for a, b in (((x0, -y), (x1, -y)), ((x1, -y), (x1, y)), ((x1, y), (x0, y))):
        w = m.wall(a, b)
        w.panel(w.length/2, DECK, w.length, TOP-DECK, PANEL, 0)
        w.panel(w.length/2, TOP-.62, w.length, .62, COPING, .06)
        n = 28 if w.length > 50 else 25
        for i in range(1, n):
            s = i*w.length/n
            if m.detail:
                w.panel(s, DECK, .08, TOP-.62-DECK, JOINT, .03)
            # Dark notches below the coping give the attic its fine rhythm.
            w.panel(s, TOP-.98, .17 if m.detail else .3, .36, RIB, .05)
        if m.detail:
            w.panel(w.length/2, 22.3, w.length, .08, JOINT, .035)
            w.panel(w.length/2, DECK, w.length, .5, GRANITE, .045)
    # Service doors at the stage end.
    if m.detail:
        w = m.wall((x1, -y), (x1, y))
        for s in (9.2, 38.4):
            w.panel(s, DECK, 2.4, 2.7, UNIT, .06)
    lobby(m, x0, y)
    # Parapet and very slightly crowned roof.
    outer = [(x0, -y), (x1, -y), (x1, y), (x0, y)]
    inner = [(x0+.45, -y+.45), (x1-.45, -y+.45), (x1-.45, y-.45), (x0+.45, y-.45)]
    m.cap(outer, TOP, COPING, [inner])
    for a, b in edges(inner[::-1]):
        m.quad((*a, ROOFLINE), (*b, ROOFLINE), (*b, TOP), (*a, TOP), CONCRETE)
    m.prism(inner, ROOFLINE, 26.45, ROOF, roof=[(-9, -4), (9, -4), (9, 4), (-9, 4)])


def lobby(m, x0, y):
    """Four lobby storeys of glass above the marquee, turning onto Grand Avenue."""
    face = m.wall((x0, y), (x0, -y))
    n = face.length
    face.panel(n/2, 24.3, n, TOP-24.3, PANEL, 0)
    face.panel(n/2, TOP-.62, n, .62, COPING, .06)
    face.panel(n/2, 8.4, n, 15.9, PANE, 0)
    if m.detail:
        for i in range(1, 12):
            face.panel(i*n/12, 24.3, .08, TOP-.62-24.3, JOINT, .03)
    glazing(m, face, 12, 0)

    # Corner bay in front of the stone, measured 3.9 m above the ring roof.
    bay = [(-27.5, -25.95), (-19.1, -25.95), (-19.1, -24.1), (-27.5, -24.1)]
    m.prism(bay, DECK, 22.75, PANE, cap=ROOF)
    side = m.wall(bay[0], bay[1])
    side.panel(side.length/2, 22.35, side.length, .4, MULLION, .08)
    glazing(m, side, 2, 5)

    # Recessed entrance storey below the glass.
    m.quad((x0, y, 8.4), (x0, -y, 8.4), (-24.4, -y, 8.4), (-24.4, y, 8.4), SOFFIT)
    entry = m.wall((-24.4, y), (-24.4, -24.1))
    entry.panel(entry.length/2, DECK, entry.length, 4.6, DEEP, 0)
    for i in range(16):
        s = 10+i*2.36
        if i in (2, 3, 7, 11, 12):
            entry.panel(s, DECK+.12, 1.9, 2.6, ROOM, .05)
        if m.detail:
            entry.panel(s+1.18, DECK, .11, 4.6, MULLION, .08)
    if m.detail:
        entry.panel(entry.length/2, DECK+2.8, entry.length, .13, MULLION, .09)
        # Raking struts carry the glass across the entrance.
        for i in range(6):
            t = 8-i*5.6
            m.beam((-26.6, t, DECK), (-26.6, t+.9, 8.4), .11, MULLION, 5)

    # Marquee, and the lower box office wing along the Hope Street end.
    slab(m, -32.6, -25.9, x0, 26.1, 8.3, 8.9, BOX, "c2c4c2", True)
    slab(m, -35.5, 10.8, -32.6, 26.1, 7.1, 7.6, BOX, "c2c4c2", True)
    slab(m, -29.4, 11, -24.4, 26.1, DECK, 8.3, "b9b5ac", False)
    slab(m, -24.4, 24.1, -18.8, 26.1, DECK, 7.2, "b9b5ac", "c2c4c2")
    office = m.wall((-29.4, 26.1), (-29.4, 11))
    for i in range(5):
        lit = i in (1, 3)
        if m.detail or lit:
            office.panel(1.9+i*2.85, DECK+1.05, 1.6, 1.35, ROOM if lit else DEEP, .05)
    if m.detail:
        office.panel(office.length/2, DECK+.75, office.length, .14, UNIT, .16)
    # Blank glass sign band above the box office.
    slab(m, -32.55, 9.2, -32.35, 25.7, 8.9, 10.1, clear_glass("b5ced0"))
    for t in (9.2, 25.7):
        m.box(-32.45, t, 8.9, .16, .16, 1.25, MULLION)


def glazing(m, w, bays, seed):
    """Broad and narrow panes with opaque floor bands and a few occupied rooms."""
    width = w.length/bays
    rows = 4
    rise = 13.45/rows if bays == 2 else 15.9/rows
    for r in range(rows):
        z = 8.4+r*rise
        w.panel(w.length/2, z, w.length, .72, SPANDREL, .035)
        for b in range(bays):
            if (b*7+r*5+seed) % 11 in (0, 4):
                w.panel((b+.36)*width, z+.86, width*.58, rise-1.12, ROOM, .045)
        if m.detail:
            w.panel(w.length/2, z+.72, w.length, .09, MULLION, .07)
            w.panel(w.length/2, z-.04, w.length, .09, MULLION, .07)
    for b in range(bays+1):
        s = min(max(b*width, .1), w.length-.1)
        w.panel(s, 8.4, .16 if m.detail else .24, rows*rise, MULLION, .09)
        if m.detail and b < bays:
            for f in (.24, .48, .72):
                w.panel((b+f)*width, 8.4, .075, rows*rise, MULLION, .075)
    if bays == 2:
        w.panel(w.length/2, DECK, w.length, 4.2, DEEP, .03)


def equipment(m):
    """Air handlers and ducts at their surveyed positions near the lobby end."""
    z = 26.05
    for x, y, w, d, h in ((-10.3, 3.9, 2.4, 3.1, 28.5), (-10.3, -3.5, 2.4, 3.3, 28.5),
                          (-10.4, -7.8, 3.1, 3.2, 28.0), (-18.6, -.4, 2.4, 2.3, 28.1),
                          (-18.9, 14.4, 2.2, 2.2, 28.0), (-18.9, -14.3, 2.2, 2.2, 28.0),
                          (-8.6, 11.5, 2.2, 2.1, 27.9), (-9.8, -13.5, 2.2, 2.3, 27.8)):
        m.box(x, y, z, w, d, h-z, UNIT, top="d3d5d2", bottom=False)
    for y in (18.4, -18.2):
        m.box(24.7, y, z, 1.7, 5.7, 1.15, CONCRETE, bottom=False)
    # The long smoke vent over the stage.
    m.box(8.8, -.2, z, 1.6, 22.6, .85, "a5a9a8", bottom=False)
    if not m.detail:
        return
    for path in ([(-24, 10.8), (-20, 10.8), (-15, 4.8), (-11.5, 4.6)],
                 [(-24, 5.4), (-20, 5.4), (-17, 2.8), (-11.5, 2.8)],
                 [(-24, -4.4), (-11.5, -4.6)], [(-16, 2.4), (-16, -4.4)],
                 [(-24, -11), (-21, -10.4), (-16.2, -5)],
                 [(-19.3, -22), (-19.3, -18), (-11, -10.5)],
                 [(-17, -22), (-17, -17)], [(-16.5, -11.4), (-10, -13.5), (-6, -14), (-6.2, -17)],
                 [(-8, 11.7), (-5, 11.7), (-5, 16.8)],
                 [(-24, 14.4), (-20, 14.4)], [(-24, -14.3), (-20, -14.3)]):
        for (a, b), (c, d) in zip(path, path[1:]):
            m.beam((a, b, 26.85), (c, d, 26.85), .5, DUCT, 6)
    for x, y in ((-11.6, 18.7), (-11.6, -18.7), (-.5, 18.7), (-.5, -18.7)):
        m.box(x, y, z, 2, 4.2, .28, "c9cbc7", top="b4b8b7", bottom=False)


def terrace(m):
    """Cafe pavilion, umbrellas and planting on the Grand Avenue terrace."""
    slab(m, 3.6, -46.8, 12.4, -41.4, 6.35, 7.05, "884a43", "93524a", True)
    slab(m, 5, -45.7, 11, -42.5, DECK, 6.35, DEEP, False)
    for x, y in ((-6, -46), (-2, -42.8), (0, -47.3), (15.5, -42.4), (17, -47.6),
                 (20, -44.6), (21.2, -49.6), (24, -42), (25.4, -47)):
        m.column(x, y, 6.05, 1.45, .6, "bd3b35", 6, .08, cap=False)
        if m.detail:
            m.box(x, y, DECK, .08, .08, 2.6, UNIT, top=False, bottom=False)
            m.column(x, y, DECK, .5, .74, "c44a43", 6)
    for x, y, h in ((-28.6, -42.6, 6.8), (-31.6, -44.7, 5.2), (-9.4, -40, 4.6)):
        m.box(x, y, DECK, 2, 2, .55, COPING, top="68764f", bottom=False)
        m.tree(x, y, DECK+.55, h)


def build(m):
    podium(m)
    colonnade(m)
    block(m)
    equipment(m)
    terrace(m)
    # Soft pools along the ring and beneath the marquee.
    for x in GRID[1::2]:
        m.light(x, -30.5, DECK+.2, 5, "ffd3a0")
        m.light(x, 30.5, DECK+.2, 5, "ffd3a0")
    for y in (-19, -4, 11, 22):
        m.light(-29.8, y, DECK+.2, 5.5, "ffc98c")
    for y in (-19, 0, 19):
        m.light(30.8, y, DECK+.2, 5, "ffd3a0")
