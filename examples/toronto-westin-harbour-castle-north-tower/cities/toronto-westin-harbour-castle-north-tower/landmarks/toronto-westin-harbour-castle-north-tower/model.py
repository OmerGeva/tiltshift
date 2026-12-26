"""Westin Harbour Castle, north tower. Queens Quay West is on the positive Y side.

Plan metres follow City of Toronto 3D Massing shape 2587. The shared podium, the
south tower and the bridge to the conference centre belong to other buildings.
"""
from math import hypot
from art import glass, metal, warm

PLACE = dict(
    name="Westin Harbour Castle North Tower",
    at=[-79.37620869, 43.64104701],
    angle=25.9,
    group="attraction",
    view=[0, 0, 52, 18.05, 60, -18],
    detail=64,
    replace=[[(-17.86, -2.64), (-0.57, -19.95), (12.88, -19.95), (12.88, 13.22),
              (1.98, 13.22), (1.98, 16.19), (-6.92, 16.19), (-6.92, 13.22), (-17.86, 13.22)]],
    lot=dict(ground=[(-18.9, -3.1), (-1, -21), (13.9, -21), (13.9, 14.3), (3, 14.3),
                     (3, 17.2), (-7.9, 17.2), (-7.9, 14.3), (-18.9, 14.3)], surface="plaza"),
)

RING = PLACE["replace"][0]
PENTHOUSE = [(-11.38, 0.54), (2.58, -13.45), (6.4, -13.45), (6.4, 6.88), (1.98, 6.88),
             (1.98, 16.19), (-6.92, 16.19), (-6.92, 6.88), (-11.38, 6.88)]

# Elevations. The top is the survey height, the rest are proportioned estimates.
SOFFIT, SLIT, LEDGE, SHAFT, FLOOR, ROWS = 8.4, 19.5, 20.7, 23.2, 2.95, 27
HEAD = SHAFT + FLOOR * ROWS
ROOF, TOP = 104.0, 111.2
SPANDREL = 1.38

CONCRETE = "c6bcaa"
PANEL = "d3cab8"
FIN = "b8ae9d"
JOINT = "a29a8a"
COPING = metal("5c5a56")
MEMBRANE = "77756f"
PANE = glass("34454f")
BLIND = glass("aab6b8")
SHADE = glass("76878d")
FRAME = metal("3d4245")
ROOM = (warm("8296a0"), warm("73868f"), warm("8d9ea5"))
DARK = "3f3d3a"
UNIT = "d5cfc0"
MAST = metal("d9dad6")

# Wall start, wall end, then window bays as distances along the wall.
# Bay breaks come from the survey shape. Walls run counterclockwise.
WEST = ((-17.86, 13.22), (-17.86, -2.64),
        [(.3, 3.8), (4.1, 7.7), (8, 11.6), (11.9, 15.5)])
HARBOUR = ((-17.86, -2.64), (-.57, -19.95),
           [(.66, 4.26), (4.56, 8.16), (8.46, 12.06), (12.36, 15.96), (16.26, 19.86), (20.16, 23.76)])
SOUTH = ((-.57, -19.95), (12.88, -19.95), [(1.05, 4.65), (4.95, 8.55), (8.85, 12.35)])
EAST = ((12.88, -19.95), (12.88, 13.22),
        [(8.2, 11.7), (12, 16.46), (16.76, 21.2), (21.55, 25.06), (25.36, 28.96), (29.26, 32.86)])
# On the street side, narrow slots separate tall blank slabs.
NORTHEAST = ((12.88, 13.22), (1.98, 13.22), [(.25, 1.15), (4.4, 5.3), (9.2, 10.9)])
NORTHWEST = ((-6.92, 13.22), (-17.86, 13.22), [(0, 1.7), (5.6, 6.5), (9.75, 10.65)])


def scatter(wall, floor, bay):
    n = (wall + 1) * 0x9e3779b1 ^ (floor + 1) * 0x85ebca6b ^ (bay + 1) * 0xc2b2ae35
    for k in (15, 13, 16):
        n = (n ^ ((n & 0xffffffff) >> k)) * 0x2c1b3c6d & 0xffffffff
    return (n >> 9) % 100


def occupancy(wall, floor, bay):
    """A fixed scatter: 0 dark, 1 blinds, 2 half drawn, 3 and up occupied."""
    n = scatter(wall, floor, bay)
    if n < 17 and (bay == 0 or scatter(wall, floor, bay - 1) >= 17):
        return 3 + n % 3
    return 1 if n < 52 else 2 if n < 74 else 0


def soffit(m, ring, z, tint):
    m.cap(ring, z, tint)
    m.faces[-(len(ring) - 2):] = [(a, c, b, t) for a, b, c, t in m.faces[-(len(ring) - 2):]]


def strip(wall, s, t, z, top, tint, out=0.):
    wall.panel((s + t) / 2, z, t - s, top - z, tint, out)


def recess(m, wall, s, t, depth):
    """Side reveals and the lintel of a full-height window recess."""
    for p, q, u in ((-depth, 0, s), (0, -depth, t)):
        m.quad(wall.pt(u, SHAFT, p), wall.pt(u, SHAFT, q),
               wall.pt(u, HEAD, q), wall.pt(u, HEAD, p), CONCRETE)
    m.quad(wall.pt(s, HEAD, -depth), wall.pt(t, HEAD, -depth),
           wall.pt(t, HEAD, 0), wall.pt(s, HEAD, 0), DARK)


def spandrel(m, wall, s, t, z, depth, out=0.):
    top = z + SPANDREL
    strip(wall, s, t, z, top, PANEL, out)
    m.quad(wall.pt(s, top, out), wall.pt(t, top, out),
           wall.pt(t, top, -depth), wall.pt(s, top, -depth), CONCRETE)
    if m.detail:
        m.quad(wall.pt(s, z, -depth), wall.pt(t, z, -depth),
               wall.pt(t, z, out), wall.pt(s, z, out), DARK)


def rooms(m, index, wall, bays):
    """The hotel room grid: recessed ribbon glass, spandrels and slim piers."""
    first, last, depth = bays[0][0], bays[-1][1], .5
    strip(wall, 0, first, SHAFT, HEAD, CONCRETE)
    strip(wall, last, wall.length, SHAFT, HEAD, CONCRETE)
    recess(m, wall, first, last, depth)
    strip(wall, first, last, SHAFT, HEAD, PANE, -depth)
    for (_, a), (b, _) in zip(bays, bays[1:]):
        wall.box((a + b) / 2, SHAFT, b - a, .5, HEAD - SHAFT, FIN, -.29, False)
    for bay, (s, t) in enumerate(bays):
        w = (t - s) / 3
        if m.detail:
            for k in (1, 2):
                strip(wall, s + k * w - .045, s + k * w + .045, SHAFT, HEAD, FRAME, -.3)
        for floor in range(ROWS):
            z = SHAFT + floor * FLOOR
            state = occupancy(index, floor, bay)
            low, high = z + SPANDREL, z + FLOOR
            if state >= 3:
                strip(wall, s, t - (w if state == 4 else 0), low, high, ROOM[state - 3], -.4)
            elif state == 1:
                strip(wall, s, t, low, high, BLIND, -.4)
            elif state == 2:
                strip(wall, s, s + w, low, high, SHADE, -.4)
                if m.detail:
                    strip(wall, t - w, t, low, high, SHADE, -.4)
    for floor in range(ROWS):
        z = SHAFT + floor * FLOOR
        if m.detail:
            for s, t in bays:
                spandrel(m, wall, s, t, z, depth)
        else:
            spandrel(m, wall, first, last, z, depth)


def slabs(m, index, wall, slots):
    """Blank precast slabs with stacked windows in the slots between them."""
    edge = 0
    for i, (s, t) in enumerate(slots):
        depth = .5 if t - s < 1.2 else 1.3
        strip(wall, edge, s, SHAFT, HEAD, CONCRETE)
        recess(m, wall, s, t, depth)
        strip(wall, s, t, SHAFT, HEAD, PANE, -depth)
        for floor in range(ROWS):
            z = SHAFT + floor * FLOOR
            if m.detail or i != 1:
                spandrel(m, wall, s, t, z, depth, -depth + .3)
            state = occupancy(index, floor, i)
            if state >= 3 and floor % 2:
                strip(wall, s, t, z + SPANDREL, z + FLOOR, ROOM[state - 3], -depth + .1)
        edge = t
    strip(wall, edge, wall.length, SHAFT, HEAD, CONCRETE)


def joints(m, wall, spans, z, top, step):
    """Dark sealant lines of the precast panels, close views only."""
    for s, t, n in spans:
        for i in range(1, n):
            u = s + (t - s) * i / n
            strip(wall, u - .035, u + .035, z, top, JOINT, .04)
        level = z + step
        while level < top - .5:
            strip(wall, s, t, level - .035, level + .035, JOINT, .04)
            level += step


def shaft(m):
    for index, (a, b, bays) in enumerate((WEST, HARBOUR, SOUTH, EAST)):
        rooms(m, index, m.wall(a, b), bays)
    for index, (a, b, slots) in enumerate((NORTHEAST, NORTHWEST), 4):
        slabs(m, index, m.wall(a, b), slots)
    # The central slab steps forward and rises through the roof.
    bay = [(1.98, 13.22), (1.98, 16.19), (-6.92, 16.19), (-6.92, 13.22)]
    for a, b in zip(bay, bay[1:]):
        strip(m.wall(a, b), 0, hypot(b[0] - a[0], b[1] - a[1]), SHAFT, ROOF, CONCRETE)
    # Parapet band above the last windows.
    for a, b in ((w[0], w[1]) for w in (WEST, HARBOUR, SOUTH, EAST, NORTHEAST, NORTHWEST)):
        wall = m.wall(a, b)
        strip(wall, 0, wall.length, HEAD, ROOF, PANEL)
    if m.detail:
        joints(m, m.wall(*EAST[:2]), [(0, 8.2, 3)], SHAFT, HEAD, 2 * FLOOR)
        joints(m, m.wall(*NORTHEAST[:2]), [(1.15, 4.4, 2), (5.3, 9.2, 2)], SHAFT, HEAD, 2 * FLOOR)
        joints(m, m.wall(*NORTHWEST[:2]), [(1.7, 5.6, 2), (6.5, 9.75, 2)], SHAFT, HEAD, 2 * FLOOR)
        joints(m, m.wall(bay[1], bay[2]), [(0, 8.9, 4)], SHAFT, TOP - .5, 2 * FLOOR)


def inset(ring, d):
    """Move every wall inward by d."""
    lines = []
    for (x, y), (u, v) in zip(ring, ring[1:] + ring[:1]):
        k = hypot(u - x, v - y)
        nx, ny = -(v - y) / k, (u - x) / k
        lines.append((nx, ny, nx * x + ny * y + d))
    out = []
    for (a, b, c), (p, q, r) in zip(lines[-1:] + lines[:-1], lines):
        det = a * q - b * p
        out.append(((c * q - b * r) / det, (a * r - c * p) / det))
    return out


def base(m):
    """A sheltered street level under a deep concrete band."""
    # Street walls sit back on the west and north. The podium meets the rest.
    core = [(-15, -4.9), (-.2, -19.6), (12.5, -19.6), (12.5, 10.6), (-15, 10.6)]
    m.prism(core, 0, SOFFIT, "b5ab9a", cap=False)
    soffit(m, RING, SOFFIT, "4b413a")
    north, west = m.wall(core[3], core[4]), m.wall(core[4], core[0])
    for i in range(7):
        s = 2.2 + i * 3.85
        north.panel(s, .5, 3.3, 4.1, warm("71828a") if i in (1, 2, 5) else PANE, .08)
        if m.detail:
            north.box(s + 1.92, 0, .3, .3, 4.9, FRAME, .1)
            north.panel(s, 3.3, 3.3, .12, FRAME, .16)
    if m.detail:
        north.box(13.7, 4.75, 26.5, .4, .5, FRAME, .15)
        for i in range(1, 7):
            west.panel(i * 15.5 / 7, .2, .08, SOFFIT - .3, JOINT, .05)
    # Blade columns carry the overhang along the two streets.
    for y in (11.9, 7.5, 3.1, -1.3):
        m.box(-17, y, 0, 1.5, .7, SOFFIT, CONCRETE, top=False, bottom=False)
    for x in (-12.4, -6.5, 1.5, 7, 12.3):
        m.box(x, 12.4 if abs(x + 2.5) > 4.1 else 15.3, 0, .8, 1.4, SOFFIT, CONCRETE,
              top=False, bottom=False)
    # Solid band, continuous glazed slit, then the ledge under the guest rooms.
    m.prism(RING, SOFFIT, SLIT, CONCRETE)
    m.prism(inset(RING, .6), SLIT, LEDGE, PANE, cap=False)
    soffit(m, RING, LEDGE, DARK)
    m.prism(RING, LEDGE, SHAFT, PANEL, cap=False)
    for wall, spots in ((m.wall(*WEST[:2]), (4, 10.6)), (m.wall(*HARBOUR[:2]), (6.3, 18))):
        for s in spots:
            wall.panel(s, SLIT + .1, 2.2, LEDGE - SLIT - .2, ROOM[0], -.5)
    if m.detail:
        for a, b, n in ((WEST[0], WEST[1], 4), (NORTHWEST[0], NORTHWEST[1], 3),
                        ((1.98, 16.19), (-6.92, 16.19), 3), (NORTHEAST[0], NORTHEAST[1], 3),
                        (HARBOUR[0], HARBOUR[1], 6), (SOUTH[0], SOUTH[1], 4), (EAST[0], EAST[1], 9)):
            wall = m.wall(a, b)
            for i in range(1, n):
                s = wall.length * i / n
                wall.panel(s, SOFFIT + .1, .07, SLIT - SOFFIT - .2, JOINT, .04)
                wall.panel(s, LEDGE + .1, .07, SHAFT - LEDGE - .2, JOINT, .04)
                wall.box(s, SLIT, .3, .35, LEDGE - SLIT, CONCRETE, -.35, False)


def curb(m, ring, z, rise, width=.35):
    inner = inset(ring, width)
    m.sides(ring, z, ring, z + rise, COPING)
    m.sides(inner[::-1], z, inner[::-1], z + rise, COPING)
    m.sides(ring, z + rise, inner, z + rise, COPING)


def roof(m):
    m.cap(RING, ROOF, MEMBRANE)
    curb(m, RING, ROOF, .35)
    m.prism(PENTHOUSE, ROOF, TOP - .4, CONCRETE, cap=MEMBRANE)
    curb(m, PENTHOUSE, TOP - .4, .4)
    z = TOP - .4
    # Two pale cooling units, the L-shaped cable tray and a dark exhaust frame.
    for x, y, w, d in ((-7.6, 4.2, 2.6, 3.1), (2.3, -2.2, 3.4, 2.6)):
        m.box(x, y, z + .25, w, d, 1.75, UNIT, bottom=False)
        if m.detail:
            for k in (-.25, .25):
                m.column(x + k * w, y, z + 2, .55, .14, FRAME, 10)
    m.box(3.7, .5, z, 1.5, 1.5, 1.5, UNIT, bottom=False)
    m.box(4.3, 5.2, z, 1.5, 2.2, 1.3, FRAME, bottom=False)
    m.box(7.8, -15.7, ROOF, 1.7, 1.9, 1.7, UNIT, bottom=False)
    m.box(3.5, -15.4, ROOF, 1.6, 1, 1, UNIT, bottom=False)
    # Antenna panels gather at the corners of the projecting slab.
    masts = ((-6.3, 15.6, 3.1), (1.4, 15.6, 3.4), (-6.3, 12.4, 2.3), (1.4, 12.2, 2.6),
             (-2.5, 15.6, 2.2))
    for x, y, h in masts:
        m.box(x, y, z, .16, .16, h, MAST, bottom=False)
        m.box(x, y, z + h - 1.7, .4, .3, 1.7, MAST)
    if m.detail:
        m.box(-2.45, 15.2, z + .1, 7.6, .3, .3, UNIT)
        m.box(4.1, 6.3, z + .1, 3.6, .35, .3, UNIT)
        for x, y in ((-14.5, 9), (-14.8, 2.5), (-9.6, -6.5), (-3.8, -12.4), (10.2, -9),
                     (9.6, 2), (10.4, 9.5), (.5, -17.2)):
            m.column(x, y, ROOF, .2, .8, UNIT, 6)
        for x, y in ((-3, 1), (-5, -3), (2, -9)):
            m.column(x, y, z, .18, .7, UNIT, 6)
        for a, b in (((-9.6, .2), (-6.7, -2.7)), ((-1, -8.4), (1.9, -11.3))):
            m.wall(a, b).box(2, TOP - 2.6, .4, .3, 2.4, MAST, 1.15)
        # Dark plant room vent.
        m.wall(PENTHOUSE[2], PENTHOUSE[3]).panel(3.2, TOP - 3.2, 1.2, 1.4, DARK, .05)
        # Raised brackets at every pier along the parapet.
        for a, b, bays in (WEST, HARBOUR, SOUTH, EAST):
            wall = m.wall(a, b)
            for (_, s), (t, _) in zip(bays, bays[1:]):
                wall.box((s + t) / 2, ROOF + .02, .32, .7, .5, PANEL, -.36)


def build(m):
    base(m)
    shaft(m)
    roof(m)
