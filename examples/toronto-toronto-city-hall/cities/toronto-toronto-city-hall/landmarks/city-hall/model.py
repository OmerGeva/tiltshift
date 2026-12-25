"""Toronto City Hall. Two curved towers around a saucer, on one broad podium.

The outlines and heights are City of Toronto survey shapes. Floors, facades,
roof equipment, green roof and the ceremonial ramp are original estimates.
"""
from math import atan2, cos, hypot, radians, sin, tau

from art import glass, metal, pavers, turf, warm
from shapely.geometry import LineString, Point, Polygon, box
from shapely.geometry.polygon import orient
from shapely.ops import unary_union

# Metres east and north of the origin, City of Toronto 3D Massing 2026, ID 3786.
PODIUM = [
    (-48.7, -46.3), (-3.15, -44.16), (33.02, -42.48), (30.41, -33), (32.52, -32.81), (34.63, -32.72),
    (36.74, -32.73), (38.85, -32.84), (40.95, -33.05), (43.04, -33.35), (45.11, -33.76), (47.17,
    -34.26), (48.44, -34.63), (50.46, -35.34), (52.45, -36.13), (54.4, -37.03), (56.31, -38.01), (58.16,
    -39.08), (59.97, -40.23), (61.73, -41.46), (63.42, -42.78), (65.05, -44.18), (66.61, -45.64), (68.1,
    -47.19), (69.52, -48.79), (70.86, -50.46), (71.27, -51), (65.45, -31.12), (64.74, -28.69), (57.72,
    -5.86), (59.79, -5.19), (54.66, 12.33), (33.99, 81.58), (-60.5, 53.81), (-67.53, 51.74), (-77.01,
    48.96), (-57.36, -16.78), (-57.08, -17.68), (-54.49, -26.54), (-53.59, -29.62),
]

WEST = [
    (-45.1, 0.31), (-44.25, -1.83), (-43.3, -3.93), (-42.26, -6), (-41.13, -8.02), (-39.92, -9.99),
    (-38.63, -11.9), (-31.58, -21.8), (-31.26, -22.07), (-30.89, -22.24), (-30.48, -22.33), (-30.06,
    -22.32), (-29.65, -22.21), (-29.29, -22.01), (-28.99, -21.72), (-26.16, -18.04), (-27.39, -15.73),
    (-24.8, -14.37), (-29.39, -6.48), (-29.74, -5.91), (-30.6, -4.43), (-31.37, -2.9), (-32.03, -1.32),
    (-32.62, 0.29), (-33.11, 1.93), (-33.49, 3.6), (-33.79, 5.29), (-33.98, 6.99), (-34.08, 8.7),
    (-34.07, 10.42), (-33.96, 12.12), (-33.84, 13.2), (-33.56, 14.97), (-33.17, 16.72), (-32.7, 18.45),
    (-32.12, 20.14), (-31.45, 21.81), (-30.69, 23.43), (-29.83, 25.01), (-28.9, 26.54), (-27.87, 28.02),
    (-26.77, 29.43), (-25.6, 30.79), (-22.31, 35.34), (-24.65, 37.23), (-23.23, 39.1), (-25.54, 42.56),
    (-25.56, 42.61), (-25.8, 43.02), (-26.11, 43.36), (-26.27, 43.5), (-26.61, 43.68), (-26.97, 43.76),
    (-27.35, 43.74), (-27.71, 43.63), (-28.03, 43.43), (-28.69, 42.8), (-30.44, 41.04), (-32.11, 39.21),
    (-32.49, 38.83), (-34.2, 37), (-35.84, 35.1), (-37.41, 33.14), (-38.88, 31.12), (-40.29, 29.04),
    (-41.61, 26.91), (-42.84, 24.73), (-43.99, 22.5), (-45.04, 20.23), (-45.31, 19.5), (-45.81, 17.88),
    (-46.22, 16.24), (-46.53, 14.59), (-46.74, 12.91), (-46.85, 11.22), (-46.87, 9.53), (-46.78, 7.84),
    (-46.6, 6.17), (-46.31, 4.51), (-45.93, 2.87), (-45.44, 1.24),
]

EAST = [
    (-5.91, 40.46), (-4.61, 40.22), (-2.57, 39.75), (-0.55, 39.19), (1.44, 38.52), (3.39, 37.76), (5.31,
    36.92), (7.18, 35.98), (9.01, 34.95), (10.79, 33.84), (12.5, 32.64), (12.99, 32.25), (14.31, 31.13),
    (15.56, 29.93), (16.74, 28.65), (17.84, 27.32), (18.87, 25.92), (19.81, 24.47), (20.68, 22.97),
    (21.44, 21.41), (22.12, 19.81), (22.71, 18.18), (23.2, 16.51), (23.47, 15.05), (23.84, 12.61),
    (24.1, 10.14), (24.27, 7.68), (24.34, 5.21), (24.31, 2.73), (24.18, 0.27), (23.94, -2.19), (23.37,
    -7.14), (26.52, -7.42), (26.2, -9.8), (30.47, -12.04), (30.66, -12.19), (30.95, -12.32), (31.26,
    -12.35), (31.57, -12.29), (31.84, -12.12), (31.97, -11.98), (32.45, -11.35), (32.85, -10.68),
    (33.17, -9.97), (33.51, -8.32), (34.34, -3.98), (35.07, 0.39), (35.7, 4.77), (36.23, 9.16), (36.33,
    10.91), (36.37, 13.17), (36.32, 15.42), (36.16, 17.68), (35.9, 19.92), (35.54, 22.15), (35.09,
    24.37), (34.54, 26.55), (34.5, 26.69), (33.94, 28.31), (33.29, 29.9), (32.53, 31.44), (31.7, 32.94),
    (30.78, 34.39), (29.78, 35.79), (28.69, 37.12), (27.53, 38.39), (26.31, 39.59), (25.98, 39.85),
    (24.43, 41.09), (22.81, 42.24), (21.14, 43.31), (19.42, 44.3), (17.64, 45.2), (15.84, 46), (13.98,
    46.72), (12.09, 47.33), (10.75, 47.78), (8.04, 48.6), (5.32, 49.32), (2.56, 49.94), (-0.22, 50.48),
    (-3.01, 50.9), (-5.82, 51.23), (-8.64, 51.46), (-13.21, 51.75), (-13.62, 51.66), (-13.99, 51.49),
    (-14.3, 51.22), (-14.55, 50.89), (-14.71, 50.5), (-14.78, 50.09), (-14.75, 49.68), (-13.82, 44.93),
    (-11.69, 44.42), (-12.34, 41.71),
]

DECK, WEST_TOP, EAST_TOP, DOME_TOP = 8.4, 80.4, 100.5, 17.8
HUB, SAUCER = (-5.09, 9.54), 23.72

# The podium's south-east curve is the ramp's outer edge. This circle fits it.
BEND, BEND_R = (35.34, -76.97), 44.0
FOOT_ANGLE, STRAIGHT = radians(16.5), 32


def ramp_line(n):
    """Pairs of outer and inner edge points with the deck height at each."""
    start = radians(96.2)
    curve = BEND_R * (start - FOOT_ANGLE)
    total, rows = curve + STRAIGHT, []
    for i in range(n + 1):
        s = total * i / n
        a = max(FOOT_ANGLE, start - s / BEND_R)
        past = max(0, s - curve)
        ox = BEND[0] + BEND_R * cos(a) + past * sin(FOOT_ANGLE)
        oy = BEND[1] + BEND_R * sin(a) - past * cos(FOOT_ANGLE)
        w = 9.1 - 2.6 * min(1, s / 45)
        rows.append(((ox, oy), (ox - w * cos(a), oy - w * sin(a)), DECK * (1 - i / n)))
    return rows


def outline():
    rows = ramp_line(24)
    ramp = Polygon([r[0] for r in rows] + [r[1] for r in rows[::-1]])
    shape = unary_union([Polygon(PODIUM).buffer(1.1, join_style=2), ramp.buffer(1.1, join_style=2)])
    shape = Polygon(shape.exterior).simplify(.15)
    return [[round(x, 2), round(y, 2)] for x, y in orient(shape).exterior.coords[:-1]]


PLACE = dict(name="Toronto City Hall", at=[-79.3839, 43.6534], angle=0, group="attraction",
             view=[2, 2, 38, 17.55, 62, 10], detail=60,
             replace=[[list(p) for p in PODIUM]],
             lot=dict(ground=outline(), surface="plaza"))

CONCRETE = "cbc2b1"
RIB = "ddd5c6"
PANEL = "bdb29f"
JOINT = "938a7b"
SPANDREL = "c6bcaa"
BRONZE = metal("5b5148")
FIN = metal("85786a")
GLASS = glass("50656f")
LOBBY = glass("3e4a50")
ROOF = "817c75"
RACK = metal("5f6263")
WHITE = "efede6"
STEEL = metal("6b6964")

STOREY = 3.62
SILL = 10.05
# Two dark plant levels interrupt the office floors, as on the building.
PLANT = (SILL + 9 * STOREY, SILL + 9 * STOREY + 5.3)


def solid(m, shape, z, top, side, cap=None):
    """Extrude a shapely polygon, with its holes. No underside."""
    for g in getattr(shape, "geoms", [shape]):
        if g.geom_type != "Polygon" or g.area < .5:
            continue
        g = orient(g)
        rings = [list(r.coords)[:-1] for r in (g.exterior, *g.interiors)]
        if side:
            for r in rings:
                m.sides(r, z, r, top, side)
        m.cap(rings[0], top, cap or side, rings[1:])


def between(ring, a, b):
    """Vertices from a to b, walking counterclockwise."""
    i, j = ring.index(a), ring.index(b)
    return ring[i:j + 1] if i <= j else ring[i:] + ring[:j + 1]


def pairs(path):
    return zip(path, path[1:])


def skin(m, path, z, top, tint):
    for a, b in pairs(path):
        m.quad((*a, z), (*b, z), (*b, top), (*a, top), tint)


def coarse(m, path, near, far):
    return list(LineString(path).simplify(near if m.detail else far).coords)


def office_floors(top):
    """Bottom elevation of every glazed row under the upper plant level."""
    rows = [SILL + i * STOREY for i in range(9)]
    z = PLANT[1]
    while z + STOREY < top - 4.4:
        rows.append(z)
        z += STOREY
    return rows, z


def tower(m, ring, height, arc, wrap, ends, slots, steps, seed):
    top = height - .9          # roof plate, below the plant and rails
    under = top - 1.05
    floors, plant = office_floors(under)
    bays = between(ring, *arc)
    glazed = bays if m.detail else bays[::2] + ([] if len(bays) % 2 else bays[-1:])

    # The glass face, with light floor bands and two dark plant levels.
    skin(m, glazed, DECK, under, GLASS)
    for a, b in pairs(glazed):
        w = m.wall(a, b)
        s = w.length / 2
        w.panel(s, DECK, w.length, SILL - DECK, SPANDREL, .12)
        for z in floors:
            w.panel(s, z + 2.52, w.length, STOREY - 2.52, SPANDREL, .12)
        for lo, hi in (PLANT, (plant, under)):
            w.panel(s, lo, w.length, hi - lo, BRONZE, .12)
    for i, (a, b) in enumerate(pairs(bays)):
        w = m.wall(a, b)
        s = w.length / 2
        for f, z in enumerate(floors):
            # Small groups of neighboring rooms. Both meshes light the same bays.
            group = (i // 2 * 37 + f * 53 + i // 2 * f * 11 + seed) % 29
            if group < 4 or (i * 41 + f * 17 + seed) % 43 == 0:
                w.panel(s, z + .16, w.length * .9, 2.2, warm("5f747d"), .2)
        if m.detail:
            for lo, hi in ((SILL, PLANT[0]), (PLANT[1], plant)):
                w.panel(0, lo, .13, hi - lo, FIN, .17)
                w.panel(s, lo, .08, hi - lo, FIN, .17)
            for lo, hi in (PLANT, (plant, under)):
                for t in (.25, .75):
                    w.panel(w.length * t, lo, .14, hi - lo, FIN, .2)

    # Plain concrete beside the glass, and a narrow stair window at each tip.
    for pair in ends:
        skin(m, between(ring, *pair), DECK, under, PANEL)
    for pair in steps:
        skin(m, between(ring, *pair), DECK, under, CONCRETE)
    for pair in slots:
        w = m.wall(*pair)
        s = w.length / 2
        skin(m, pair, DECK, under, GLASS)
        w.panel(w.length - .3 if pair is slots[0] else .3, DECK, .6, under - DECK, PANEL, .1)
        for z in floors:
            w.panel(s, z + 2.52, w.length, STOREY - 2.52, BRONZE, .07)

    # Windowless ribbed back in three tall lifts.
    shell = between(ring, *wrap)
    back = coarse(m, shell, .05, .45)
    skin(m, back, DECK, under, CONCRETE)
    joints = [DECK + (under - DECK) * k for k in (.28, .62)]
    for a, b in pairs(back):
        w = m.wall(a, b)
        for z in joints:
            w.panel(w.length / 2, z, w.length, .55, JOINT, .3 if m.detail else .1)
    if m.detail:
        line = LineString(shell)
        n = round(line.length / 1.62)
        for k in range(n):
            t = line.length * (k + .5) / n
            p, q = (line.interpolate(t + d).coords[0] for d in (-.36, .36))
            w = m.wall(p, q)
            u, v = w.xy(0, .24), w.xy(w.length, .24)
            skin(m, [p, u, v, q], DECK, under, RIB)

    # Roof plate, gravel, racks and vents.
    plan = Polygon(ring)
    lid = plan.buffer(.42, join_style=2).simplify(.04 if m.detail else .25)
    solid(m, lid, under, top, CONCRETE)
    r = list(orient(lid).exterior.coords)[:-1]
    m.cap(r[::-1], under, PANEL)
    solid(m, plan.buffer(-.75).simplify(.08 if m.detail else .3), top, top + .06, None, ROOF)
    return LineString(bays), LineString(shell), top


def roof_plant(m, roof, racks, vents, huts):
    inner, outer, top = roof
    back = LineString([p for p in outer.coords][::-1])

    def at(t, f):
        a = inner.interpolate(t, normalized=True)
        b = back.interpolate(.09 + t * .82, normalized=True)
        return a.x + (b.x - a.x) * f, a.y + (b.y - a.y) * f

    for t0, t1, f0, f1 in racks:
        n = 6 if m.detail else 3
        ts = [t0 + (t1 - t0) * i / n for i in range(n + 1)]
        ring = [at(t, f1) for t in ts] + [at(t, f0) for t in ts[::-1]]
        solid(m, Polygon(ring), top + .06, top + .6, RACK, RACK)
        if m.detail:
            bars = 9
            for i in range(bars + 1):
                t = t0 + (t1 - t0) * i / bars
                a, b = at(t, f0), at(t, f1)
                m.box((a[0] + b[0]) / 2, (a[1] + b[1]) / 2, top + .6, hypot(b[0] - a[0], b[1] - a[1]), .22, .28,
                      metal("a4a5a1"), atan2(b[1] - a[1], b[0] - a[0]), bottom=False)
    for t, f in vents if m.detail else ():
        m.box(*at(t, f), top + .06, .95, .95, .8, "b9b3a8", bottom=False)
    for t, f in huts:
        m.box(*at(t, f), top + .06, 2, 1.8, .84, "9a7567", .3, bottom=False)
    return at


def saucer(m):
    """Council chamber: bowl, window ring, 23 V struts and a shallow shell."""
    x, y = HUB
    n = 48 if m.detail else 24
    m.lathe(x, y, [(12.4, DECK), (15, 9.7), (20.4, 11.05), (20.55, 11.25), (19.5, 11.3)], STEEL, n)
    m.column(x, y, 11.3, 19.5, 1.3, GLASS, n, cap=False)
    m.lathe(x, y, [(19.5, 12.6), (23.1, 12.72)], BRONZE, n)
    m.lathe(x, y, [(23.1, 12.72), (SAUCER, 12.9), (SAUCER, 13.28)], CONCRETE, n)
    steps = 5 if m.detail else 3
    rise = DOME_TOP - 13.28
    m.lathe(x, y, [(SAUCER * (1 - i / steps), 13.28 + rise * (1 - (1 - i / steps) ** 2))
                   for i in range(steps + 1)], WHITE, n)
    for i in range(23):
        a = tau * i / 23
        foot = (x + 20.45 * cos(a), y + 20.45 * sin(a), 11.1)
        for d in (-.5, .5):
            b = a + d * tau / 23
            head = (x + 22.9 * cos(b), y + 22.9 * sin(b), 12.85)
            if m.detail:
                m.beam(foot, head, .19, CONCRETE, 4)
            else:
                dx, dy = -.2 * sin(a), .2 * cos(a)
                m.quad((foot[0] - dx, foot[1] - dy, 11.1), (foot[0] + dx, foot[1] + dy, 11.1),
                       (head[0] + dx, head[1] + dy, 12.85), (head[0] - dx, head[1] - dy, 12.85), CONCRETE)
    for i in range(46):
        if i % 9 in (0, 1, 4, 5):
            a, b = (tau * (i + k) / 46 for k in (.08, .92))
            w = m.wall((x + 19.5 * cos(a), y + 19.5 * sin(a)), (x + 19.5 * cos(b), y + 19.5 * sin(b)))
            w.panel(w.length / 2, 11.36, w.length, 1.15, warm("8a7a62"), .12)
    # Short bridges from each tower.
    m.box(-29.7, 7.7, 10.1, 9, 2, 1.7, PANEL)
    m.box(17.6, 21.3, 10.1, 9, 2, 1.7, PANEL, .55)


def garden(m, podium, towers):
    """Sedum beds, straight walks, a dark ring at the chamber and a terrace."""
    tilt = atan2(27.77, 94.49)      # the podium's north edge
    c, s = cos(tilt), sin(tilt)

    def strip(u0, v0, u1, v1):
        return Polygon([(u * c - v * s, u * s + v * c) for u, v in ((u0, v0), (u1, v0), (u1, v1), (u0, v1))])

    solid(m, podium.buffer(-.5, join_style=2), DECK - .1, DECK, None, pavers("cdc7bb"))
    arc = 14 if m.detail else 7
    behind = Point(HUB).buffer(31.3, arc).intersection(box(-40, 6, 40, 45))
    court = Point(-4.5, 3).buffer(29.2, arc).union(behind).difference(towers)
    solid(m, court, DECK, DECK + .06, None, "55575a")
    walks = [strip(-90, v, -20, v + 1.8) for v in (-15, 9, 33, 52)]
    walks += [strip(12, 57, 90, 58.8), strip(32, 26, 90, 27.8), strip(32, -8, 90, -6)]
    walks += [strip(-13, 40, 1, 67), strip(8, -70, 90, -19)]
    walks.append(LineString([(-29, -24), (-17, -39)]).buffer(1.1, cap_style=2))
    beds = podium.buffer(-5, join_style=2).difference(
        unary_union([court.buffer(.4), towers.buffer(.8), *walks])).simplify(.15 if m.detail else .5)
    for g in getattr(beds, "geoms", [beds]):
        if g.area < 14:
            continue
        dry = g.centroid.y < 0 and g.centroid.x < 10
        tint = turf("8a8a55" if dry else "728a4e")
        solid(m, g, DECK, DECK + .22, "b9b2a5" if m.detail else None, tint)
    # The planter and its tree on the south-east terrace.
    m.column(41, -21.5, DECK, 7, .7, "9b6a55", 20 if m.detail else 10, cap=turf("6c6a48"))
    m.tree(41, -21.5, DECK + .7, 8, "")
    if m.detail:
        for u, v, w in ((13, -24, 16), (18, -30, 22), (12, -36, 13), (38, -27, 11), (34, -36, 16)):
            bar = strip(u, v, u + w, v + 2.4).difference(Point(41, -21.5).buffer(7.4))
            solid(m, bar.intersection(podium.buffer(-1)), DECK, DECK + .05, None, pavers("e6e1d6"))
        for i in range(12):
            a, b = (radians(-116 + 4.8 * (i + k)) for k in (0, 1))
            p, q = ((-4.5 + 28.3 * cos(t), 3 + 28.3 * sin(t)) for t in (a, b))
            m.wall(p, q).box(1.19, DECK, 2.4, .7, .75, CONCRETE)
        for x in (-39, -31, -23, -5, 4, 13):
            m.box(x, -42.2 + (x + 39) * .044, DECK, 1.9, 1.7, .5, PANEL, .046, bottom=False)


def podium_block(m, podium):
    """Raised concrete band over a recessed, colonnaded glass storey."""
    podium = podium if m.detail else podium.simplify(.3)
    ring = list(orient(podium).exterior.coords)[:-1]
    m.sides(ring, 4.95, ring, DECK, CONCRETE)
    m.cap(ring[::-1], 4.95, PANEL)
    landing = LineString([PODIUM[2], PODIUM[3]]).buffer(1.2, cap_style=2)
    rim = podium.difference(podium.buffer(-.5, join_style=2)).difference(landing)
    solid(m, rim, DECK, DECK + .55, CONCRETE)
    if m.detail:
        for w in m.walls(ring):
            w.panel(w.length / 2, 4.95, w.length, .22, JOINT, .06)
    core = orient(podium.buffer(-3.6, join_style=2).simplify(.4 if m.detail else 1.4))
    glazing = list(core.exterior.coords)[:-1]
    m.sides(glazing, 0, glazing, 4.95, LOBBY)
    for j, w in enumerate(m.walls(glazing)):
        n = max(1, round(w.length / 4.5))
        for i in range(n):
            s = w.length * (i + .5) / n
            if (i * 7 + j * 5) % 11 < 3:
                w.panel(s, .5, w.length / n * .86, 3.6, warm("5a6365"), .1)
            if m.detail:
                w.panel(w.length * i / n, 0, .22, 4.95, BRONZE, .14)
        if m.detail:
            w.panel(w.length / 2, 4.2, w.length, .75, BRONZE, .12)
    line = podium.buffer(-1.5, join_style=2).simplify(.3).exterior
    n = round(line.length / 9)
    for i in range(n):
        p = line.interpolate(i / n, normalized=True)
        if m.detail:
            m.box(p.x, p.y, 0, .95, .95, 4.95, RIB, .05, top=False, bottom=False)
        else:
            m.column(p.x, p.y, 0, .62, 4.95, RIB, 3, cap=False)
    for x, y in ((-34, -44), (-14, -43), (6, -42), (25, -41)):
        m.light(x, y, 1.6, 5, "ffd6a0")


def ramp(m):
    """Curving ceremonial approach. It lands in the notch of the podium."""
    rows = ramp_line(26 if m.detail else 13)
    for (a, b, z), (c, d, y) in pairs(rows):
        low, low2 = max(0, z - 1.5), max(0, y - 1.5)
        m.quad((*b, z + .03), (*d, y + .03), (*c, y + .03), (*a, z + .03), pavers("c4beb2"))
        m.quad((*a, low), (*c, low2), (*d, low2), (*b, low), PANEL)
        for p, q, turn in ((a, c, 1), (d, b, -1)):
            zp, zq = (z, y) if turn > 0 else (y, z)
            lp, lq = (low, low2) if turn > 0 else (low2, low)
            up, uq = zp + .8, zq + .8
            # Outer edge winds clockwise in plan, so reverse it for an outward face.
            m.quad((*q, lq), (*p, lp), (*p, up), (*q, uq), CONCRETE)
            w = m.wall(q, p)
            i, j = w.xy(0, -.35), w.xy(w.length, -.35)
            m.quad((*j, zp), (*i, zq), (*i, uq), (*j, up), CONCRETE)
            m.quad((*q, uq), (*p, up), (*j, up), (*i, uq), RIB)
    for a, b, z in rows[3::5] if m.detail else rows[2::3]:
        if z > 3:
            x, y = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
            m.box(x, y, 0, 3.4, .9, z - 1.5, PANEL, atan2(a[1] - b[1], a[0] - b[0]), top=False, bottom=False)


def build(m):
    podium = Polygon(PODIUM)
    towers = unary_union([Polygon(WEST), Polygon(EAST)])
    podium_block(m, podium)
    garden(m, podium, towers)
    ramp(m)
    saucer(m)
    west = tower(m, WEST, WEST_TOP, ((-29.39, -6.48), (-25.6, 30.79)),
                 ((-23.23, 39.1), (-26.16, -18.04)),
                 [((-24.8, -14.37), (-29.39, -6.48)), ((-25.6, 30.79), (-22.31, 35.34))],
                 [((-27.39, -15.73), (-24.8, -14.37)), ((-22.31, 35.34), (-24.65, 37.23))],
                 [((-26.16, -18.04), (-27.39, -15.73)), ((-24.65, 37.23), (-23.23, 39.1))], 5)
    east = tower(m, EAST, EAST_TOP, ((-5.91, 40.46), (23.94, -2.19)),
                 ((26.2, -9.8), (-13.82, 44.93)),
                 [((-12.34, 41.71), (-5.91, 40.46)), ((23.94, -2.19), (23.37, -7.14))],
                 [((-11.69, 44.42), (-12.34, 41.71)), ((23.37, -7.14), (26.52, -7.42))],
                 [((26.52, -7.42), (26.2, -9.8)), ((-13.82, 44.93), (-11.69, 44.42))], 17)
    roof_plant(m, west, [(.02, .36, .3, .72), (.4, .62, .12, .3), (.66, .93, .3, .72)],
               [(.44, .55), (.48, .7), (.53, .5), (.58, .68)], [(0, .5), (1, .5)])
    at = roof_plant(m, east, [(.03, .37, .3, .75), (.4, .6, .1, .24), (.66, .97, .3, .75)],
                    [(.42 + i * .05, f) for i in range(5) for f in (.45, .68)], [(0, .9), (1, .5)])
    # Slim mast near the east tower's north tip.
    m.column(-8, 46.8, EAST_TOP - .9, .3, 14, metal("8a8a88"), 6, .1)
