"""Wells Fargo Center South Tower, 355 South Grand Avenue, Los Angeles.

A knife-edged granite prism. +X follows Grand Avenue to the northeast and the
street is on the negative Y side. Z = 0 is the sidewalk there.
"""
from math import hypot
from art import circle, edges, glass, metal, warm, washed

# South, east, north and west corners, fitted to the laser returns on each wall.
PLAN = [(-18.75, -31.86), (22.36, -31.86), (23.07, 9.64), (-17.67, 49.89)]


def inset(ring, d):
    """Move every wall of a counterclockwise ring inward by d metres."""
    lines = []
    for (a, b), (c, e) in edges(ring):
        n = hypot(c-a, e-b)
        nx, ny = (b-e)/n, (c-a)/n
        lines.append((nx, ny, nx*a+ny*b+d))
    out = []
    for (a, b, r), (c, e, s) in zip(lines[-1:]+lines[:-1], lines):
        k = a*e-b*c
        out.append(((r*e-b*s)/k, (a*s-r*c)/k))
    return out


PLACE = dict(name="Wells Fargo Center South Tower", at=[-118.25277842, 34.05215042],
             group="attraction", angle=52.73, view=[0, 0, 88, 17.05, 60, 100], detail=48,
             replace=[PLAN],
             lot=dict(ground=[[round(v, 2) for v in p] for p in inset(PLAN, -1.1)], surface="plaza"))

TOP = 185.6       # parapet
ROOF = 184.3
FLOORS, PITCH = 43, 3.965
FIRST = 8.4       # first office floor above the tall lobby
SILL, HEAD = .86, 3.3
BAY = 4.8
PIER = 1.26
DEEP = .3         # glass behind the granite

GRANITE = "c79986"
JOINT = "9d7263"
REVEAL = "a57a6a"
GLASS = glass("363f4c")
FRAME = metal("a79f97")
GRAVEL = "c4aa84"
GUTTER = "ddd3c2"
RIB = "f3efe6"
DECK = "dfe6e9"
STEEL = metal("7f8c94")

# Bays on each wall and the blank granite before the first one.
WALLS = [(8, 1.36), (8, 1.55), (11, 1.07), (16, 3.9)]
ROOMS = [warm(c) for c in ("8d775b", "9b8060", "7c6d58")]


def occupied(j, i, f):
    """A few rooms after hours, thinner toward the top. The same at both scales."""
    h = (i*73856093 ^ f*19349663 ^ (j+3)*83492791)
    h = (h ^ (h >> 13))*1274126177 & 0xffffffff
    return (h >> 9) % 100 < (11 if f < 28 else 7)


def facade(m, j, wall):
    bays, start = WALLS[j]
    length = wall.length
    end = start+bays*BAY
    flat = lambda a, b, z, top, tint, out=0: wall.panel((a+b)/2, z, b-a, top-z, tint, out)
    half = PIER/2

    # Broad granite: plinth, bands between the floors, and the blank crown.
    flat(0, length, 0, 1.05, GRANITE)
    flat(0, length, 7.35, FIRST+SILL, GRANITE)
    for f in range(FLOORS-1):
        z = FIRST+f*PITCH
        flat(0, length, z+HEAD, z+PITCH+SILL, GRANITE)
    crown = FIRST+(FLOORS-1)*PITCH+HEAD
    flat(0, length, crown, TOP, GRANITE)

    # Piers rise in one line from the plinth to the crown.
    solids = ([(0, start+half)] +
              [(start+i*BAY-half, start+i*BAY+half) for i in range(1, bays)] +
              [(end-half, length)])
    for a, b in solids:
        flat(a, b, 1.05, crown, GRANITE, 0 if a == 0 or b == length else .015)

    for f in range(FLOORS):
        for i in range(bays):
            if occupied(j, i, f):
                # One half of the divided window, sometimes the full pair.
                s = start+(i+.5)*BAY
                w = (BAY-PIER)/2-.1
                side = -1 if (i+f) % 2 else 1
                z = FIRST+f*PITCH+SILL+.56
                wall.panel(s+side*(w/2+.05), z, w, HEAD-SILL-.62, ROOMS[(i+2*f) % 3], -DEEP+.07)

    if not m.detail:
        return
    for i in range(bays):
        s = start+(i+.5)*BAY
        wall.panel(s, 1.05, .1, crown-1.05, FRAME, -DEEP+.13)
        for t in (s-BAY/2+half, s+BAY/2-half):
            a, b = wall.xy(t, -DEEP), wall.xy(t, .015)
            if t > s:
                a, b = b, a
            m.quad((*a, 1.05), (*b, 1.05), (*b, crown), (*a, crown), REVEAL)
    for i in range(bays+1):
        wall.panel(start+i*BAY, 1.05, .07, TOP-1.05, JOINT, .05)
    for z in (crown+1.7, crown+3.4, crown+5.1):
        flat(0, length, z, z+.07, JOINT, .05)
    flat(start, end, 3.32, 3.52, FRAME, -DEEP+.16)
    for f in range(FLOORS):
        z = FIRST+f*PITCH
        flat(start, end, z+SILL+.43, z+SILL+.53, FRAME, -DEEP+.16)
        m.quad(wall.pt(start, z+SILL, 0), wall.pt(end, z+SILL, 0),
               wall.pt(end, z+SILL, -DEEP), wall.pt(start, z+SILL, -DEEP), REVEAL)


def band(m, outer, inner, z, zi, tint):
    """A mitred strip between two matching rings."""
    for (a, b), (c, d) in zip(edges(outer), edges(inner)):
        m.quad((*a, z), (*b, z), (*d, zi), (*c, zi), tint)


def roof(m):
    lip, gutter = inset(PLAN, .5), inset(PLAN, 2.9)
    band(m, PLAN, lip, TOP, TOP, GRANITE)
    band(m, lip, lip, TOP, ROOF+.2, GUTTER)
    band(m, lip, gutter, ROOF+.2, ROOF, GUTTER)
    m.cap(gutter, ROOF, GRAVEL)

    # Helipad deck and its short flight of steps.
    m.box(.05, -11.42, ROOF, 20.1, 17.9, 1.3, DECK, bottom=False)
    m.box(12.43, -18.97, ROOF, 1.9, 5.3, 1.05, STEEL, bottom=False)
    # Louvred plant, stair head, and the triangular equipment frame.
    m.box(-5.3, 6.27, ROOF, 13.2, 4, 2.2, STEEL, bottom=False)
    m.box(.3, 11.4, ROOF, 4.7, 2.5, 1.3, GUTTER, bottom=False)
    frame = [(-5.5, 14), (3.1, 14), (-1.2, 22.9)]
    n = 12 if m.detail else 6
    for x, y in ((6.1, 7.2), (6, 1)):
        m.column(x, y, ROOF, 1.2, 1.3, RIB, n)
    if not m.detail:
        for a, b in edges(frame):
            m.beam((*a, ROOF+1.15), (*b, ROOF+1.15), .22, RIB, 3)
        return

    for a, b in edges(frame):
        for z in (.4, 1.15):
            m.beam((*a, ROOF+z), (*b, ROOF+z), .13, RIB, 4)
        for k in range(1, 4):
            p = tuple(u+(v-u)*k/4 for u, v in zip(a, b))
            m.beam((*p, ROOF+1.15), (*frame[(frame.index(b)+1) % 3], ROOF+1.15), .09, RIB, 3)
        m.beam((*a, ROOF), (*a, ROOF+1.25), .16, STEEL, 4)
    # Pale rib across the gutter at every bay.
    for j, wall in enumerate(m.walls(PLAN)):
        bays, start = WALLS[j]
        for i in range(bays+1):
            s = start+i*BAY
            if 3.4 < s < wall.length-3.4:
                m.quad(wall.pt(s-.4, ROOF+.27, -.52), wall.pt(s+.4, ROOF+.27, -.52),
                       wall.pt(s+.4, ROOF+.08, -2.85), wall.pt(s-.4, ROOF+.08, -2.85), RIB)
    # Fins on the plant, and a plain landing ring.
    for i in range(12):
        m.box(-11.3+i*1.09, 6.27, ROOF+2.2, .28, 3.7, .2, "b8c2c7", bottom=False)
    red = washed("c45d56")
    ring = circle(.05, -11.42, 4.1, 28)
    inner = circle(.05, -11.42, 3.72, 28)
    band(m, ring, inner, ROOF+1.36, ROOF+1.36, red)


def build(m):
    m.sides(inset(PLAN, DEEP), 0, inset(PLAN, DEEP), TOP-5, GLASS)
    for j, wall in enumerate(m.walls(PLAN)):
        facade(m, j, wall)
    roof(m)
    # Lobby light on the Grand Avenue and plaza sides.
    for wall, spots in zip(m.walls(PLAN)[:2], ((10, 31), (11, 31))):
        for s in spots:
            m.light(*wall.xy(s, .8), 3.2, 7, "ffd09a")
