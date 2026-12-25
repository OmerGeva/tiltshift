"""The Gibbon Building of Thomas Jefferson University Hospital, Philadelphia.

Local axes follow the block. +Y faces Chestnut Street, -X faces 11th Street.
"""
from art import brick, glass, lit, metal, rectangle, standing_seam, warm, washed

OUTLINE = [(-59.7, -34.3), (-45.5, -34.3), (-45.5, -33), (-22.2, -33), (-22.2, -37.3), (-13.7, -37.3),
           (-13.7, -33), (14.2, -33), (14.2, -35.3), (22.6, -35.3), (22.6, -33), (50.4, -33),
           (50.4, -34.2), (59.6, -34.2), (59.6, 33.4), (-59.7, 33.4)]

PLACE = dict(name="Jefferson Hospital, Gibbon Building", at=[-75.1579219, 39.9497307],
             group="attraction", angle=-9.25, view=[0, 0, 17, 17.35, 55, 232],
             detail=54, replace=[OUTLINE],
             lot=dict(ground=[-61.4, -38.8, 61.2, 34.9], surface="plaza"))

BRICK = brick("b99f85")
REVEAL = washed("a5866a")
COPING = washed("cdb89c")
PANE = glass("2f3b45")
FRAME = metal("3b3a38")
SHOP = glass("39434a")
LAMP = warm("b79d74")
DARK = metal("2c2d2e")
ROOF = washed("a9a49b")
GRAVEL = washed("b8b3a8")
STEEL = metal("b9bdc0")
SHED = standing_seam("d6d8d6")
SLATE = standing_seam("7c8084")
RACK = metal("77797a")
SKYLIGHT = glass("3f4a4e")
CONCRETE = washed("aaa59b")

BASE, TERRACE, TOP, SOUTH, DEPTH = -1.8, 35., 38.2, 39.4, .8
# Openings two storeys tall. The last row is an open screen above the terrace.
BAYS = [(10, 15.1), (17.3, 22.5), (24.6, 29.8), (31.9, 37.1)]
STRIPS = [(10.1, 11.6), (13.7, 15.2), (17.3, 18.9), (21, 22.6), (24.6, 26.2), (28.3, 29.9), (31.9, 33.5)]
PIERS = [(28.4, 23.1), (21, 15.7), (13.6, 8.3), (6.2, .9), (-1.2, -6.5)]
STREET = (-.9, 8.1)


def occupied(*key):
    """A steady scatter of lit rooms, identical in both versions."""
    h = 2166136261
    for k in key:
        h = ((h ^ (int(k)+97))*16777619) & 0xffffffff
        h ^= h >> 13
    return h % 100 < 15


def quad(m, f, s0, s1, z0, z1, tint, out=0.):
    m.quad(f.pt(s0, z0, out), f.pt(s1, z0, out), f.pt(s1, z1, out), f.pt(s0, z1, out), tint)


def reveal(m, f, s0, s1, z0, z1, d=DEPTH):
    p = f.pt
    m.quad(p(s0, z0), p(s1, z0), p(s1, z0, -d), p(s0, z0, -d), COPING)
    m.quad(p(s0, z1, -d), p(s1, z1, -d), p(s1, z1), p(s0, z1), REVEAL)
    m.quad(p(s0, z0, -d), p(s0, z1, -d), p(s0, z1), p(s0, z0), REVEAL)
    m.quad(p(s1, z0), p(s1, z1), p(s1, z1, -d), p(s1, z0, -d), REVEAL)


def opening(m, f, s0, s1, z0, z1, glaze=PANE):
    if m.detail:
        reveal(m, f, s0, s1, z0, z1)
    quad(m, f, s0, s1, z0, min(z1, TERRACE), glaze, -DEPTH if m.detail else .1)


def wall(m, f, s0, s1, z0, z1, holes):
    """One face per visible surface. `holes` holds equal-height rows of (s0, s1) spans."""
    if not m.detail:
        quad(m, f, s0, s1, z0, z1, BRICK)
        return
    z = z0
    for (lo, hi), spans in holes:
        if lo > z:
            quad(m, f, s0, s1, z, lo, BRICK)
        s = s0
        for a, b in spans:
            quad(m, f, s, a, lo, hi, BRICK)
            s = b
        quad(m, f, s, s1, lo, hi, BRICK)
        z = hi
    if z < z1:
        quad(m, f, s0, s1, z, z1, BRICK)


def coping(m, f, s0, s1, top, floor, thick):
    p = f.pt
    m.quad(p(s0, top), p(s1, top), p(s1, top, -thick), p(s0, top, -thick), COPING)
    m.quad(p(s1, floor, -thick), p(s0, floor, -thick), p(s0, top, -thick), p(s1, top, -thick), BRICK)


def rooms(m, f, key, s0, s1, z0, z1):
    """Mullions, the floor slab behind the glass, and lit panes of a square bay."""
    out = -DEPTH if m.detail else .1
    mid, w = z0+2.45, (s1-s0)/3
    if m.detail:
        quad(m, f, s0, s1, mid-.3, mid+.3, FRAME, out+.12)
        for t in (1, 2):
            quad(m, f, s0+t*w-.07, s0+t*w+.07, z0, min(z1, TERRACE), FRAME, out+.2)
    for floor, (lo, hi) in enumerate([(z0, mid-.3), (mid+.3, min(z1, TERRACE))]):
        for t in range(3):
            if hi-lo > .8 and occupied(*key, floor, t):
                quad(m, f, s0+t*w+.12, s0+(t+1)*w-.12, lo+.15, hi-.12, LAMP, out+.06)


def screen(m, f, s0, s1, spans):
    """The top row. Glass stops at the terrace and sky shows above it."""
    lo, hi = BAYS[-1]
    edges = [s0]+[s for span in spans for s in span]+[s1]
    for a, b in zip(edges[::2], edges[1::2]):
        quad(m, f, a, b, lo, hi, BRICK)
        m.quad(f.pt(b, TERRACE, -DEPTH), f.pt(a, TERRACE, -DEPTH), f.pt(a, hi, -DEPTH), f.pt(b, hi, -DEPTH), BRICK)
    quad(m, f, s0, s1, hi, TOP, BRICK)
    coping(m, f, s0, s1, TOP, hi, DEPTH)
    for a, b in spans:
        reveal(m, f, a, b, lo, hi)
        quad(m, f, a, b, lo, TERRACE, PANE, -DEPTH)


def bays(m, f, face, spans, rows=BAYS):
    for r, (lo, hi) in enumerate(rows):
        for i, (a, b) in enumerate(spans):
            if r < 3:
                opening(m, f, a, b, lo, hi)
                rooms(m, f, (face, r, i), a, b, lo, hi)
            elif occupied(face, r, i):
                quad(m, f, a+.15, (a+b)/2-.15, lo+.2, TERRACE-.35, LAMP, .06-DEPTH)


def street(m, f, face, spans):
    for i, (a, b) in enumerate(spans):
        opening(m, f, a, b, *STREET, SHOP)
        out = -DEPTH if m.detail else .1
        if occupied(face, 9, i, 3):
            quad(m, f, a+.3, b-.3, .7, 3.6, LAMP, out+.06)
        if m.detail:
            quad(m, f, a, b, 4.1, 5.3, DARK, out+.15)   # blank shop fascia
            for t in (1, 2):
                s = a+t*(b-a)/3
                quad(m, f, s-.08, s+.08, STREET[0], 4.1, FRAME, out+.18)


def ribbons(m, f, face, a, b, rows=STRIPS):
    n = round((b-a)/3.6)
    w = (b-a)/n
    out = -DEPTH if m.detail else .1
    for r, (lo, hi) in enumerate(rows):
        opening(m, f, a, b, lo, hi)
        for i in range(n):
            s = a+i*w
            if m.detail and i:
                quad(m, f, s-.07, s+.07, lo, hi, FRAME, out+.16)
            if occupied(face, r, i, 5):
                quad(m, f, s+.12, s+w-.12, lo+.1, hi-.1, LAMP, out+.06)


def chestnut(m, f):
    spans = [(59.6+u-2.66, 59.6+u+2.66) for u in [7.32*(i-7.5) for i in range(16)]]
    end = f.length
    wall(m, f, 0, end, BASE, 31.9, [(STREET, spans)]+[(z, spans) for z in BAYS[:3]])
    screen(m, f, 0, end, spans)
    bays(m, f, 0, spans)
    street(m, f, 0, spans)


def side(m, f, face, at):
    """11th and 10th Streets. Five square bays, then ribbon windows and a solid corner."""
    def span(a, b):
        return tuple(sorted((at(a), at(b))))
    square = [span(*p) for p in PIERS]
    strip = span(-8.7, -29.6)
    arcade = [span(-8.7, -14.3), span(-16.3, -21.9), span(-23.9, -29.6)]
    join, corner, far = at(-7.6), at(33.4), at(-34.3 if face == 1 else -34.2)
    n0, n1 = sorted((join, corner))
    s0, s1 = sorted((join, far))
    square.sort()
    wall(m, f, n0, n1, BASE, 31.9, [(STREET, square)]+[(z, square) for z in BAYS[:3]])
    screen(m, f, n0, n1, square)
    wall(m, f, s0, s1, BASE, TOP, [(STREET, sorted(arcade))]+[(z, [strip]) for z in STRIPS])
    coping(m, f, s0, s1, TOP, TERRACE, .5)
    bays(m, f, face, square)
    ribbons(m, f, face, *strip)
    street(m, f, face, sorted(square+arcade))


def sansom(m, faces):
    for k, a, b in ((2, .9, 22.4), (6, .9, 27), (10, .9, 26.9)):
        f = faces[k]
        rows = [(6.4, 7.8)]+STRIPS+[(35.4, 36.9)]
        docks = [(a+i*(b-a)/4+.5, a+(i+1)*(b-a)/4-.5) for i in range(4)]
        wall(m, f, 0, f.length, BASE, SOUTH, [((-.4, 5), docks)]+[(z, [(a, b)]) for z in rows])
        for i, (s, t) in enumerate(docks):
            opening(m, f, s, t, -.4, 5, DARK)
            if m.detail or i == 1:
                quad(m, f, s+.5, t-.5, 4.2, 4.6, lit("e9c58d"), (-DEPTH if m.detail else .1)+.06)
        ribbons(m, f, k+20, a, b, rows[:-1])
        opening(m, f, a, b, 35.4, 36.9)
        coping(m, f, 0, f.length, SOUTH, 38.7, .4)
    # Solid stair and lift shafts stand forward of the ribbon windows.
    for k in (0, 1, 3, 4, 5, 7, 8, 9, 11, 12):
        f = faces[k]
        quad(m, f, 0, f.length, BASE, TOP if k < 2 else 37.9, BRICK)
        if m.detail and k in (0, 4, 8, 12):
            for z in (9.05, 16.2, 23.55, 30.85):
                quad(m, f, 0, f.length, z-.07, z+.07, REVEAL, .05)
    coping(m, faces[0], 0, faces[0].length, TOP, TERRACE, .5)
    # A plain framed end where the high-level bridge leaves the block.
    f = faces[0]
    s = 11.6
    quad(m, f, s-2.1, s+2.1, 31.6, 34.9, REVEAL, .1)
    quad(m, f, s-1.8, s+1.8, 31.9, 34.6, PANE, .16)
    for x0, x1, y in ((-22.2, -13.7, -37.3), (14.2, 22.6, -35.3), (50.4, 59.6, -34.2)):
        m.cap([(x0, y), (x1, y), (x1, -33), (x0, -33)], 37.9, GRAVEL)
        rear = m.wall((x0, -33), (x1, -33))
        quad(m, rear, 0, rear.length, 37.9, SOUTH, BRICK)
        coping(m, rear, 0, rear.length, SOUTH, 38.7, .4)
    # The raised service drive behind the sidewalk.
    for x0, x1 in ((-43.5, -22.3), (-11.6, 8.6)):
        m.prism(rectangle((x0+x1)/2, -35.8, x1-x0, 5.4), BASE, 1.7, CONCRETE)
        if m.detail:
            m.box((x0+x1)/2, -38.35, 1.7, x1-x0, .25, .8, CONCRETE)


def atrium(m, x0, x1):
    """A sawtooth skylight over each of the two enclosed courts."""
    y0, y1 = .2, 18.4
    m.cap([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], 37.4, SKYLIGHT)
    ring = [(x0, y0), (x0, y1), (x1, y1), (x1, y0)]
    m.sides(ring, 37.4, ring, 39.9, ROOF)
    pitch = (x1-x0)/11
    for i in range(1, 11):
        x = x0+i*pitch
        m.quad((x-1.1, y0+.8, 37.45), (x+.2, y0+.8, 39.8), (x+.2, y1-1, 39.8), (x-1.1, y1-1, 37.45), SKYLIGHT)
        m.quad((x+.2, y0+.8, 39.8), (x+.5, y0+.8, 37.45), (x+.5, y1-1, 37.45), (x+.2, y1-1, 39.8), STEEL)
        if m.detail:
            m.tri((x-1.1, y0+.8, 37.45), (x+.5, y0+.8, 37.45), (x+.2, y0+.8, 39.8), RACK)
            m.tri((x+.5, y1-1, 37.45), (x-1.1, y1-1, 37.45), (x+.2, y1-1, 39.8), RACK)


def duct(m, path, r=.88, tint=STEEL):
    n = 8 if m.detail else 4
    last = len(path)-2
    for i, (a, b) in enumerate(zip(path, path[1:])):
        # Run past each bend so the sections close.
        d = [q-p for p, q in zip(a, b)]
        k = .42*r/sum(v*v for v in d)**.5
        start = tuple(p-k*v*(i > 0) for p, v in zip(a, d))
        end = tuple(q+k*v*(i < last) for q, v in zip(b, d))
        m.beam(start, end, r, tint, n)


def cover(m, x0, x1, y0, y1, top, tint, side=None, floor=38.7):
    m.box((x0+x1)/2, (y0+y1)/2, floor, x1-x0, y1-y0, top-floor, side or RACK, top=tint, bottom=False)


def fan(m, x, y, z, r=1.25):
    if m.detail:
        m.column(x, y, z, r, .35, STEEL, 12, cap=DARK)


def roofs(m):
    # Paved terrace behind the screen, then the set-back plant floor.
    m.cap([(-59.2, -33.8), (-44, -33.8), (-44, -7), (-59.2, -7)], TERRACE, GRAVEL)
    outer = [(-59, -7), (59, -7), (59, 32.7), (-59, 32.7)]
    deck = [(-56.6, -7), (56.6, -7), (56.6, 30.2), (-56.6, 30.2)]
    m.cap(outer, TERRACE, GRAVEL, holes=[deck])
    m.sides(deck, TERRACE, deck, 39.9, ROOF)
    courts = [[(x0, .2), (x1, .2), (x1, 18.4), (x0, 18.4)] for x0, x1 in ((-43.7, -6), (6, 43.7))]
    m.cap(deck, 39.9, GRAVEL, holes=courts)
    atrium(m, -43.7, -6)
    atrium(m, 6, 43.7)
    m.prism([(-44, -32.6), (59.05, -32.6), (59.05, -7.05), (-44, -7.05)], TERRACE, 38.7, ROOF, cap=GRAVEL)
    cover(m, -51.5, -43.9, -17.7, -13.5, 38.75, GRAVEL, BRICK, TERRACE)
    # Tie beams line up with the street piers.
    for i in range(1, 16):
        m.box(7.32*(i-8), 31.4, TERRACE, 1.9, 2.42, 3, BRICK, top=COPING, bottom=False)
    for y in (22.05, 14.65, 7.25, -.15):
        for x in (-57.75, 57.7):
            m.box(x, y, TERRACE, 2.3, 1.9, 3, BRICK, top=COPING, bottom=False)
    # Central plant rooms.
    cover(m, -48.3, 47, -7.1, .1, 42.3, GRAVEL, ROOF)
    cover(m, -6, 6.2, -12.2, 5.5, 45.6, SLATE, RACK)
    cover(m, 7, 19, -6.9, 0, 45.4, SLATE, RACK, 42.3)
    m.prism([(-6, -14.9), (6.2, -14.9), (6.2, -12.2), (-6, -12.2)], 38.7, 42.1, STEEL,
            roof=[(-6, -13.4), (6.2, -13.4), (6.2, -12.2), (-6, -12.2)])
    # Sheds and coolers on the south roof.
    cover(m, -35.8, -30, -14, -9.8, 41.8, STEEL)
    cover(m, -37, -28.8, -28.6, -21, 43.9, SHED)
    cover(m, -8.5, -.5, -28.5, -24.5, 42.7, SHED)
    cover(m, 0, 6.8, -29, -24.5, 43.9, STEEL)
    cover(m, 29.3, 44.3, -15, -9.7, 42.2, SHED)
    cover(m, 45.5, 54.5, -22.8, -14.2, 43.8, SHED)
    cover(m, 50.5, 54.5, -24.8, -22.8, 43, SHED)
    cover(m, 23.7, 32.5, -26.8, -19.8, 42.2, SHED)
    cover(m, 32.5, 37, -26.8, -21.6, 42.1, SHED)
    cover(m, 44.5, 58.5, -13.5, -11.4, 40.8, washed("9c765e"), washed("8b6a55"))
    for x, y, z in ((-34.3, -11.9, 41.8), (-31.5, -11.9, 41.8), (1.8, -26.8, 43.9), (5, -26.8, 43.9)):
        fan(m, x, y, z)
    for x in (-44.9, 44.9):
        for i in range(5):
            fan(m, x, 2.2+i*3.5, 39.9, .8)
    # Long exhaust ducts loop around the courts and drop to the plant rooms.
    z = 43.75
    duct(m, [(-49.5, 23.5, z), (-49.5, 27, z), (-48, 28.5, z), (-1.8, 28.5, z), (0, 26.4, z), (0, 5.2, z)])
    duct(m, [(0, 26.4, z), (1.8, 28.5, z), (47.5, 28.5, z), (49.3, 27, z), (49.3, 23.5, z)])
    duct(m, [(-50.2, 23.4, z), (-43.6, 23.4, z), (-41.4, 21.9, z), (3, 21.9, z), (4.5, 20.4, z), (4.5, 5.2, z)])
    duct(m, [(4.5, 20.4, z), (6, 21.9, z), (42, 21.9, z), (44.4, 23.4, z), (50.4, 23.4, z)])
    duct(m, [(-47.1, 22.8, 42), (-47.1, 4, 42)], .65)
    duct(m, [(47.1, 22.8, 42), (47.1, 4, 42)], .65)
    duct(m, [(-28.9, -24.6, 41.6), (-26, -24.6, 41.6), (-24.2, -26.6, 41.6), (-24.2, -34.4, 41.6)], .85)
    duct(m, [(49.5, -22.9, 40.9), (49.5, -29.7, 40.9), (24.2, -29.7, 40.9), (24.2, -34.7, 40.9)], .95)
    cover(m, -20, -18.4, -19.5, -7.1, 41.1, RACK)
    if m.detail:
        for x in (14.8, 16.6, 18.4, 20.2):
            m.box(x, -25.7, 38.7, .5, 9, 1.8, RACK, bottom=False)
        for x in (-42, -34, -26, -16, -8, 12, 20, 28, 36, 44):
            for y in (28.5, 21.9):
                m.box(x, y, 39.9, .3, 1.7, 3, RACK, top=False, bottom=False)
        for y in (17.2, 13.1, 8.6, 5.1):
            for x in (-51.3, 51.5):
                m.box(x, y, 39.9, 4, .5, .8, STEEL, bottom=False)
        for zz in (39.9, 40.4):
            m.wire((-43.5, -32.4, zz), (58.8, -32.4, zz), .035, RACK)
        for x in range(-43, 59, 6):
            m.wire((x, -32.4, 38.7), (x, -32.4, 40.4), .035, RACK)


def entrance(m, f):
    """A flat blank canopy marks the 11th Street door."""
    s = 33.4-3.55
    f.box(s, 4.2, 6.2, 1.5, .55, DARK, .78)
    out = -DEPTH if m.detail else .1
    quad(m, f, s-2.3, s+2.3, .1, 3.7, LAMP, out+.24)
    m.light(*f.xy(s, 1.1), 3.4, 7, "ffd39a")


def build(m):
    faces = m.walls(OUTLINE)
    chestnut(m, faces[14])
    side(m, faces[15], 1, lambda v: 33.4-v)
    side(m, faces[13], 2, lambda v: v+34.2)
    sansom(m, faces)
    roofs(m)
    entrance(m, faces[15])
    for u in range(-51, 60, 17):
        m.light(u, 34.3, 3.6, 5.5, "ffd6a3")
