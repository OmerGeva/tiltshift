"""Copley Hall, the L-shaped Collegiate Gothic dormitory west of Copley Lawn.

Local axes follow the surveyed long wall, 1.84 degrees off north. The lawn front
faces +X. Plan steps come from the District footprint. Storey heights, roof
pitches and ornament are estimates scaled to the District height statistics.
"""
from zlib import crc32
from art import ashlar, glass, metal, pavers, shingle, window

PLACE = dict(
    name="Georgetown University · Copley Hall",
    at=[-77.07276, 38.9082],
    angle=1.84,
    group="landmark",
    order=54,
    detail=62,
    replace=[[-0.1, 6.75, 4, 4]],
    view=[1, 1, 10, 18.35, 52, -62],
)

BASE = -5
EAVE = 15.6
FLAT = 19.9
FLOORS = (1.5, 5.0, 8.5, 12.0)
LOWER = (-2.2,)+FLOORS  # the ground drops about four metres to the west

stone = ashlar("979083")
lime = "d3c8b0"
slate = shingle("748079")
gravel = "b9a88d"
copper = metal("6f9c8c")
lead = "98a29d"
red = "94504a"
dark = "343d45"
rooms = [window(c) for c in ("d9a765", "c99a62", "dfb67c")]


def pane(*key):
    """Same occupied rooms at both scales. About one in five is lit."""
    n = crc32(repr(key).encode())
    return rooms[n//7 % 3] if n % 100 < 19 else glass(dark)


def light(w, key, s, z, width=2.05, h=2.15, out=.05, lights=2):
    """Limestone surround with mullioned casements. One side may glow."""
    m = w.model
    if not m.detail:
        w.panel(s, z-.15, width+.4, h+.35, lime, out)
        w.panel(s, z, width, h, pane(*key), out+.05)
        return
    w.panel(s, z-.2, width+.44, h+.42, lime, out)
    w.panel(s, z, width, h, pane(*key), out+.05)
    for i in range(1, lights):
        w.panel(s-width/2+width*i/lights, z, .15, h, lime, out+.09)
    w.panel(s, z+h*.52, width, .07, "4a4743", out+.075)


def bay_row(w, key, spots, floors=FLOORS, **kw):
    for j, z in enumerate(floors):
        for i, s in enumerate(spots):
            light(w, (key, j, i), s, z+.75, **kw)


def spread(a, b, n):
    return [a+(b-a)*(i+.5)/n for i in range(n)]


def poly(m, points, tint):
    """A flat convex polygon in any plane."""
    for i in range(1, len(points)-1):
        m.tri(points[0], points[i], points[i+1], tint)


def cross(m, x0, x1, y0, y1, top, peak, ends=(True, True), body=stone):
    """An upper block with a slate ridge along X and coped stone gables."""
    mid = (y0+y1)/2
    m.prism([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], EAVE, top, body, cap=False)
    m.quad((x0, y0, top), (x1, y0, top), (x1, mid, peak), (x0, mid, peak), slate)
    m.quad((x1, y1, top), (x0, y1, top), (x0, mid, peak), (x1, mid, peak), slate)
    m.tri((x1, y0, top), (x1, y1, top), (x1, mid, peak), body)
    m.tri((x0, y1, top), (x0, y0, top), (x0, mid, peak), body)
    for on, x in zip(ends, (x0, x1)):
        if on:
            for y in (y0, y1):
                m.beam((x, y, top+.1), (x, mid, peak+.2), .24, lime, 4)
            if m.detail:
                m.column(x, mid, peak, .16, 1.05, lime, 5, .05)


def dormer(m, y, key, x=12.35, width=2.3):
    z, h = 16.2, 2.2
    m.box(x-1.5, y, z, 3, width, h, slate, bottom=False, top=lead)
    if m.detail:
        m.box(x-1.4, y, z+h, 3.4, width+.3, .14, copper, top=lead)
    w = m.wall((x, y-width/2), (x, y+width/2))
    w.panel(width/2, z+.2, width-.1, h-.25, copper, .03)
    w.panel(width/2, z+.35, width-.5, h-.6, pane("dormer", key), .06)
    if m.detail:
        for s in (-.36, .36):
            w.panel(width/2+s, z+.35, .11, h-.6, copper, .09)


def pinnacle(m, x, y, z, h, r=.3):
    """A stepped buttress ending in a small limestone spire."""
    m.box(x, y, z, r*2.2, r*2.4, h*.72, lime, top=False, bottom=False)
    m.column(x, y, z+h*.72, r*1.25, h*.28, lime, 4, .04)


def main_body(m):
    ring = [(-1.7, -34.25), (1.3, -34.25), (1.3, -37.78), (14.26, -37.78),
            (14.26, -33.34), (13.26, -33.34), (13.26, -5.45), (14.73, -5.45),
            (14.73, 6.66), (13.0, 6.66), (13.0, 23.68), (13.48, 23.68),
            (13.48, 28.86), (13.07, 28.86), (13.07, 35.94), (7.48, 35.94),
            (7.48, 38.97), (-14.7, 38.97), (-14.7, 39.38), (-22.7, 39.38),
            (-23.7, 39.38), (-23.7, 23.48), (-14.7, 23.48), (-14.7, 23.95),
            (-1.94, 23.95), (-1.94, 6.03), (-2.36, 6.03), (-2.36, -4.73),
            (-1.75, -4.73), (-1.75, -22.17), (-2.43, -22.17), (-2.43, -27),
            (-1.7, -27)]
    m.sides(ring, BASE, ring, EAVE, stone)
    for w in m.walls(ring):
        if w.length > 1.2:
            for z, h in ((1.15, .3), (12.1, .26)):
                w.panel(w.length/2, z, w.length, h, lime, .035)
    # Long roof: steep to the rear, broad to the lawn, with a gravel deck.
    a, b, c, d = -1.75, -.2, 7.8, 13.0
    m.quad((a, 23.95, EAVE), (a, -34.25, EAVE), (b, -34.25, FLAT), (b, 26, FLAT), slate)
    m.quad((d, -37.78, EAVE), (d, 35.94, EAVE), (c, 35.94, FLAT), (c, -37.78, FLAT), slate)
    m.quad((b, -34.25, FLAT), (1.3, -34.25, FLAT), (1.3, 26, FLAT), (b, 26, FLAT), gravel)
    m.quad((1.3, -37.78, FLAT), (c, -37.78, FLAT), (c, 26, FLAT), (1.3, 26, FLAT), gravel)
    # North wing.
    e, v = -14.7, -17.68  # the deck runs back to meet the west gable's slope
    m.quad((e, 23.95, EAVE), (a, 23.95, EAVE), (b, 26, FLAT), (v, 26, FLAT), slate)
    m.quad((c, 38.97, EAVE), (e, 38.97, EAVE), (v, 34.7, FLAT), (c, 34.7, FLAT), slate)
    m.quad((v, 26, FLAT), (c, 26, FLAT), (c, 34.7, FLAT), (v, 34.7, FLAT), gravel)
    # Stone end walls where a roof slope is cut off.
    poly(m, [(1.3, -37.78, EAVE), (d, -37.78, EAVE), (c, -37.78, FLAT), (1.3, -37.78, FLAT)], stone)
    poly(m, [(1.3, -37.78, EAVE), (1.3, -37.78, FLAT), (1.3, -34.25, FLAT), (1.3, -34.25, EAVE)], stone)
    poly(m, [(a, -34.25, EAVE), (1.3, -34.25, EAVE), (1.3, -34.25, FLAT), (b, -34.25, FLAT)], stone)
    poly(m, [(d, 35.94, EAVE), (c, 35.94, EAVE), (c, 35.94, FLAT)], stone)
    poly(m, [(c, 34.7, EAVE), (c, 38.97, EAVE), (c, 34.7, FLAT)], stone)
    m.beam((d, -37.78, EAVE+.1), (c, -37.78, FLAT+.15), .24, lime, 4)
    m.beam((d, 35.94, EAVE+.1), (c, 35.94, FLAT+.15), .24, lime, 4)
    if m.detail:
        for y0, y1 in ((-33.3, -27.1), (-22, -5.5), (6.7, 23.6), (28.9, 35.9)):
            m.beam((13.12, y0, EAVE), (13.12, y1, EAVE), .13, copper, 4)
        for x, y, w, d1, h in ((3.6, -29.5, 1, 1.2, 1.1), (3.2, -17.2, .9, .9, .7),
                (3.1, -10.6, 1.1, .8, .8), (.8, 8.6, 1.4, 1.5, .5), (6.3, 9, 1.4, 1.5, .5),
                (3.6, 18.6, 1.2, 1, .9), (-8.4, 31, 1.6, 1, .9), (1.1, 28.8, 1.1, 1.6, .9)):
            m.box(x, y, FLAT, w, d1, h, "a29a8c", bottom=False)
        m.box(.7, 23, FLAT, 1.9, 3.2, .8, glass("71898c"), bottom=False)
    m.box(5.6, -4.9, FLAT, 1.5, 2.2, 2.2, copper, bottom=False)


def west_block(m):
    """Transverse gable closing the north wing."""
    x0, x1, y0, y1, r = -23.7, -14.7, 23.48, 39.38, -19.2
    top, peak = 16.2, 21.8
    m.prism([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], EAVE, top, stone, cap=False)
    m.quad((x1, y0, top), (x1, y1, top), (r, y1, peak), (r, y0, peak), slate)
    m.quad((x0, y1, top), (x0, y0, top), (r, y0, peak), (r, y1, peak), slate)
    m.tri((x0, y0, top), (x1, y0, top), (r, y0, peak), stone)
    m.tri((x1, y1, top), (x0, y1, top), (r, y1, peak), stone)
    for y in (y0, y1):
        for x in (x0, x1):
            m.beam((x, y, top+.1), (r, y, peak+.2), .24, lime, 4)
    # Low slate-roofed projection and the chimney beside it.
    m.prism([(-28.03, 27.79), (x0, 27.79), (x0, 35.04), (-28.03, 35.04)], BASE, 4.2, stone, cap=False)
    m.quad((-28.03, 35.04, 4.2), (-28.03, 27.79, 4.2), (x0, 27.79, 6.6), (x0, 35.04, 6.6), slate)
    for y in (27.79, 35.04):
        tri = [(-28.03, y, 4.2), (x0, y, 4.2), (x0, y, 6.6)]
        poly(m, tri if y < 30 else tri[::-1], stone)
    m.box(-24.4, 31.3, 4.8, 1.4, 2.9, 17.6, stone, bottom=False)
    m.box(-24.4, 31.3, 22.4, 1.65, 3.15, .35, lime)


def centre(m):
    """The tall lawn gable with its oriel, porch and open octagonal lantern."""
    cross(m, -2.36, 14.73, -5.0, 6.35, 18.2, 24.4)
    front = m.wall((14.73, -5.45), (14.73, 6.66))
    front.panel(front.length/2, 18.1, 10.9, .55, lime, .06)       # blank frieze
    bay_row(front, "centre", (1.72, 10.45), width=1.85)
    for i, s in enumerate((2.6, 9.5)):
        light(front, ("centre", 4, i), s, 16.05, width=1.05, h=1.7, lights=1)
    light(front, ("centre", 4, 9), 6.05, 16.3, width=3.0, h=1.4, lights=3)
    if m.detail:
        front.box(6.05, 20.6, 1.0, .12, 1.0, lime, .06)
    # Limestone oriel, set on the surveyed projection.
    oriel = [(14.73, -1.46), (15.74, -.21), (15.74, 1.97), (14.73, 3.0)]
    m.prism(oriel, BASE, 15.3, lime, cap=lime)
    faces = [m.wall(p, q) for p, q in zip(oriel, oriel[1:])]
    for j, z in enumerate((5.6, 9.0, 12.3)):
        for k, w in enumerate(faces):
            for i, s in enumerate((.6, 1.58) if k == 1 else (w.length/2,)):
                w.panel(s, z, .72, 2.1, pane("oriel", j, k, i), .05)
                if m.detail:
                    w.panel(s, z+1.55, .72, .1, lime, .08)
                    w.panel(s, z-.75, .6, .5, "b9ad95", .04)
    faces[1].arch(1.09, .25, 1.75, 3.5, "4c4036", .07, 8 if m.detail else 4)
    if m.detail:
        faces[1].panel(1.09, .25, .1, 3.2, lime, .1)
    pinnacle(m, 15.0, -1.95, BASE, 18.6, .28)
    pinnacle(m, 15.0, 3.5, BASE, 18.6, .28)
    if m.detail:
        m.column(15.8, .88, 14.2, .17, 2.6, lime, 5, .05)
    # Lantern. Dark openings read as an open belfry behind eight mullions.
    x, y, r = 13.1, 5.45, 1.5
    m.column(x, y, EAVE, r, 6.5, stone, 8, cap=False, phase=.3927)
    m.column(x, y, 22.1, r*1.1, .45, lime, 8, phase=.3927)
    m.column(x, y, 22.55, r*.86, 3.2, "4b4740", 8, cap=False, phase=.3927)
    m.column(x, y, 25.75, r*1.05, 1.5, lime, 8, r*.92, phase=.3927)
    if m.detail:
        from art import circle
        for u, v in circle(x, y, r*.95, 8, .3927):
            m.column(u, v, 22.55, .17, 3.2, lime, 4, cap=False)


def gable_bay(m, y0, y1, face, top, peak, key):
    cross(m, 7.8, face, y0, y1, top, peak, (False, True))
    w = m.wall((face, y0), (face, y1))
    light(w, (key, 5, 0), w.length/2, 16.0, width=1.9, h=1.75)


def front(m):
    gable_bay(m, -11.3, -7.3, 13.26, 18.2, 21.3, "g1")
    gable_bay(m, 9.0, 13.0, 13.0, 18.2, 21.3, "g2")
    gable_bay(m, -37.78, -33.34, 14.26, 18.5, 21.6, "g3")
    # Two broader gables run through to the rear roof.
    cross(m, -2.43, 13.26, -27, -22.17, 18.1, 21.9)
    cross(m, 4.0, 13.48, 23.68, 28.86, 18.1, 22.1, (False, True))
    for y0, y1, x, key in ((-27, -22.17, 13.26, "s"), (23.68, 28.86, 13.48, "n")):
        w = m.wall((x, y0), (x, y1))
        light(w, ("cross", key), w.length/2, 16.1, width=2.7, h=1.9, lights=3)
    for i, y in enumerate((-30.4, -19.4, -14.5, 15.5, 20.2, 32.5)):
        dormer(m, y, i)
    # Regular paired casements, held clear of the plan steps.
    south = m.wall((13.26, -33.34), (13.26, -5.45))
    bay_row(south, "south", [1.6, 4.6, 7.55, 9.95, 13.0, 15.6, 18.4, 21.0, 24.0, 26.5], width=1.75)
    north = m.wall((13.0, 6.66), (13.0, 23.68))
    bay_row(north, "north", spread(.3, 16.8, 6), width=1.75)
    w = m.wall((13.48, 23.68), (13.48, 28.86))
    bay_row(w, "ncross", (1.4, 3.8), width=1.75)
    w = m.wall((13.07, 28.86), (13.07, 35.94))
    bay_row(w, "nend", (1.9, 5.2), width=1.75)
    # Southeast door bay.
    w = m.wall((14.26, -37.78), (14.26, -33.34))
    bay_row(w, "sdoor", (2.22,), FLOORS[1:], width=1.9)
    w.panel(2.22, 0, 2.6, 4.4, lime, .05)
    w.arch(2.22, 0, 1.75, 3.5, "3b3835", .11, 8 if m.detail else 4)
    for y in (-37.5, -33.6):
        pinnacle(m, 14.4, y, BASE, 19.5, .28)
    # Limestone two-storey window bays north of the porch.
    for i, y in enumerate((13.83, 19.36)):
        m.box(13.25, y, BASE, .6, 2.3, 14.3, lime, bottom=False)
        w = m.wall((13.55, y-1.15), (13.55, y+1.15))
        for j, z in enumerate((2.0, 5.6)):
            light(w, ("bay", i, j), 1.15, z, width=1.8, h=2.5, lights=3)
        if m.detail:
            pinnacle(m, 13.3, y+1.38, BASE, 18.2, .2)


def rear(m):
    """South and court elevations, tower, chimneys and the chapel terrace."""
    w = m.wall((-1.75, -4.73), (-1.75, -22.17))
    bay_row(w, "court1", spread(.4, 17, 6), width=1.75)
    w = m.wall((-1.94, 23.95), (-1.94, 6.03))
    bay_row(w, "court2", spread(.4, 17.5, 6), width=1.75)
    w = m.wall((-2.43, -22.17), (-2.43, -27))
    bay_row(w, "court3", (2.4,))
    light(w, ("court3", 5, 0), 2.4, 16.1, width=1.9, h=1.8)
    w = m.wall((-1.7, -27), (-1.7, -34.25))
    bay_row(w, "court4", (2, 5.2), width=1.75)
    w = m.wall((-2.36, 6.03), (-2.36, -4.73))
    bay_row(w, "chapel", (2, 5.4, 8.8), FLOORS[1:]+(15.5,))
    w = m.wall((-14.7, 23.95), (-1.94, 23.95))
    bay_row(w, "wing-s", spread(.3, 12.4, 4), width=1.75)
    w = m.wall((7.48, 38.97), (-14.7, 38.97))
    bay_row(w, "wing-n", spread(4.2, 22, 6), width=1.75)
    w = m.wall((-23.7, 23.48), (-14.7, 23.48))
    bay_row(w, "west-s", (2.6, 6.4), LOWER)
    light(w, ("west-s", 5, 0), 4.5, 16.6, width=1.9, h=1.9)
    w = m.wall((-14.7, 39.38), (-23.7, 39.38))
    bay_row(w, "west-n", (2.6, 6.4), LOWER)
    light(w, ("west-n", 5, 0), 4.5, 16.6, width=1.9, h=1.9)
    w = m.wall((-23.7, 39.38), (-23.7, 23.48))
    bay_row(w, "west", (2.4, 13.9), LOWER)
    w = m.wall((4.6, -37.78), (14.26, -37.78))
    bay_row(w, "south-end", (6.8,), width=2.4, lights=3)
    # Crenellated stair tower and the broad south chimney.
    m.box(2.85, -36.5, BASE, 3.2, 4.75, 22.3-BASE, stone, top=gravel, bottom=False)
    tower = [(1.25, -38.88), (4.45, -38.88), (4.45, -34.12), (1.25, -34.12)]
    for w in m.walls(tower):
        w.box(w.length/2, 22.3, w.length+.1, .4, .9, lime, -.15)
    w = m.wall(tower[0], tower[1])
    for j, z in enumerate((4, 8, 12, 16)):
        light(w, ("tower", j), 1.6, z, width=.75, h=1.7, lights=1)
    m.box(7.2, -38.2, BASE, 2.9, .95, 16.5-BASE, stone, bottom=False, top=lime)
    m.box(7.2, -38.0, 16.5, 1.9, 1.3, 7.3, stone, bottom=False, top=lime)
    m.box(5.4, -24.6, 21, 1, 2, 2.6, stone, bottom=False, top=lime)
    # Rear attic lights under russet sheet roofs, and north dormers.
    for i, (y, h) in enumerate(((8.6, 3.2), (17.2, 3.2), (-9.2, 3.4), (-17.8, 3.4))):
        m.box(-.55, y, 16.4, 1.7, h, 2.1, slate, bottom=False, top=red if i != 1 else lead)
        w = m.wall((-1.4, y+h/2), (-1.4, y-h/2))
        w.panel(h/2, 16.7, h-.5, 1.4, pane("attic", i), .05)
    for i, x in enumerate((-12.2, -7.8, -3.4, .9)):
        m.box(x, 36.7, 16.4, 2.2, 3.1, 2.1, slate, bottom=False, top=lead)
        w = m.wall((x+1.1, 38.25), (x-1.1, 38.25))
        w.panel(1.1, 16.7, 1.8, 1.5, pane("north-attic", i), .05)
    m.box(-6.6, 25.3, 16.4, 3.8, 2, 2.1, slate, bottom=False, top=red)
    # Chapel under a paved terrace, with its shallow west apse.
    m.prism([(-17.15, -4.74), (-2.36, -4.74), (-2.36, 6.03), (-17.15, 6.03)], BASE, 4.6, stone, cap=pavers("a5a49d"))
    m.prism([(-17.15, 3.1), (-19.3, 2.2), (-20.9, .1), (-20.6, -1.3), (-19.3, -2.2),
             (-17.15, -2.6)], BASE, 3.6, stone, cap="a78d76")
    for a, b in (((-17.15, -4.74), (-2.6, -4.74)), ((-17.15, 6.03), (-17.15, -4.74)),
                 ((-2.6, 6.03), (-17.15, 6.03))):
        w = m.wall(a, b)
        w.box(w.length/2, 4.6, w.length, .35, .9, lime, -.18)
    for key, a, b in (("ch-s", (-17.15, -4.74), (-2.36, -4.74)), ("ch-n", (-2.36, 6.03), (-17.15, 6.03))):
        w = m.wall(a, b)
        for i, s in enumerate(spread(.5, w.length-.5, 5)):
            w.arch(s, .2, 1.2, 3.3, pane(key, i), .05, 6 if m.detail else 3)


def build(m):
    main_body(m)
    west_block(m)
    centre(m)
    front(m)
    rear(m)
