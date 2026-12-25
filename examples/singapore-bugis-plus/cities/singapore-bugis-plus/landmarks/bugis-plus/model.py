"""Bugis+ (opened as Iluma), 201 Victoria Street, Singapore.

+X runs northeast along Victoria Street, +Y toward Queen Street. The origin is
the middle of the seam between the red box and the curved, crystal-clad mall.
"""
from math import cos, hypot, pi, sin, tau
from art import (along, ceramic, edges, glass, leaf, metal, pavers,
                 rectangle, warm, washed)

# Rounded from the inferred plan. The stair corner projects beyond the north end.
BOX = [(-42.5, 0), (42.5, 0), (42.5, 38), (38, 38), (38, 46.4), (-42.5, 46.4)]
DRUM = [(38, 35.5), (47.5, 35.5), (50.6, 37.6), (51.3, 40.4), (49.2, 43.6), (45, 45.4), (38, 45.4)]
TOP = 48.2

CHAR = metal("30343a")
WHITE = ceramic("e9eae6")
SOFFIT = ceramic("d5d6d3")
CRYSTAL = ceramic("dddfdc")
GLOW = washed("e9ebe9")
SHARD = ceramic("a9b0b7")
PANE = glass("34434d")
ROOF = metal("74787a")
PLANT = metal("8d9293")
GREEN = leaf("55713b")
DECK = pavers("aaa9a2")
GREY = metal("4c4b52")
REDS = [metal(c) for c in ("a8352b", "8a2b2b", "c4542f", "732a30", "b8432c", "55505a", "96382f", "d06a3c")]


def curve(points, n):
    """A closed, smooth outline through a few control points."""
    ring = []
    for i, b in enumerate(points):
        a, c, d = points[i-1], points[(i+1) % len(points)], points[(i+2) % len(points)]
        for k in range(n):
            t = k/n
            ring.append(tuple(.5*(2*q+(r-p)*t+(2*p-5*q+4*r-s)*t*t+(3*q-p-3*r+s)*t**3)
                              for p, q, r, s in zip(a, b, c, d)))
    return ring


# outline, underside, top. Counterclockwise from the southwest corner.
TIERS = [
    # Southwest shoulder and its tower
    ([(-42, 0), (-43, -14), (-38, -27), (-28, -30), (-21, -23), (-18, -11), (-18, 0)], 8.2, 26.4),
    ([(-40, 0), (-40, -13), (-34, -21), (-26, -20), (-22, -11), (-22, 0)], 26.4, 43.1),
    # Recess behind the bridge
    ([(-24, 0), (-23, -12), (-15, -19), (-5, -19), (3, -12), (3, 0)], 8.2, 33.2),
    # Central tower and the great bulge over the entrance
    ([(-9, 0), (-10, -15), (-5, -28), (5, -31), (13, -25), (15, -11), (15, 0)], 9.8, 44.6),
    ([(0, -8), (1, -27), (9, -34), (20, -35), (28, -28), (30, -15), (28, -6)], 11.4, 29.3),
    # Northeast terraces and the last tower
    ([(9, 0), (11, -19), (20, -25), (30, -22), (35, -11), (35, 0)], 9.8, 36.1),
    ([(20, 0), (20, -10), (25, -16), (31, -14), (33.5, -7), (33, 0)], 36.1, 43.4),
    ([(24, 0), (25, -20), (33, -27), (40, -23), (42, -12), (42, 0)], 4.6, 20.7),
]


# Photographs show a planted forecourt between the slip lane and the columns.
DEEP = .88
TIERS = [([(x, y*DEEP) for x, y in ring], z, top) for ring, z, top in TIERS]
TOWERS = (1, 3, 6)


def inside(ring, x, y):
    hit = False
    for (a, b), (c, d) in edges(ring):
        if (b > y) != (d > y) and x < (c-a)*(y-b)/(d-b)+a:
            hit = not hit
    return hit


def tiers(m):
    n = 4 if m.detail else 2
    rings = [(curve(p, n), z, top) for p, z, top in TIERS]
    # Crystals follow the same fine outline at both distances.
    paths = [(curve(p, 6), z, top) for p, z, top in TIERS]

    def buried(k, x, y, z):
        return y > -.6 or any(j != k and b-.8 < z < t+.7 and inside(r, x, y)
                              for j, (r, b, t) in enumerate(paths))

    for k, (ring, z, top) in enumerate(rings):
        for a, b in edges(ring):
            if a[1] > -.3 and b[1] > -.3:
                continue
            x, y = along(a, b, .5)
            # Start above a neighbour that hides the lower part.
            base = max([z]+[t for j, (r, u, t) in enumerate(paths)
                            if j != k and u <= z+.1 and t < top and inside(r, x, y)])
            if any(j != k and u <= base+.1 and t >= top and inside(r, x, y)
                   and inside(r, *a) and inside(r, *b) for j, (r, u, t) in enumerate(paths)):
                continue
            m.quad((*a, base), (*b, base), (*b, top-1.1), (*a, top-1.1), CHAR)
            out = [(p+(p-x0)*.018, q+(q-y0)*.018) for (p, q), (x0, y0) in
                   ((a, centre(ring)), (b, centre(ring)))]
            # The white ledges swell and thin as they wind around the terraces.
            u, v = (top+.4+(0 if k in TOWERS else .95*(1+sin(p[0]*.21+k*1.7))) for p in (a, b))
            m.quad((*out[0], top-1.3), (*out[1], top-1.3), (*out[1], v), (*out[0], u), WHITE)
            m.quad((*out[1], v), (*b, top-.1), (*a, top-.1), (*out[0], u), WHITE)
        m.cap(ring, top-.1, DECK if k in TOWERS else GREEN)
        if z < 12:
            m.cap(ring[::-1], z, SOFFIT)

    crystals(m, paths, buried)


def centre(ring):
    return tuple(sum(p[i] for p in ring)/len(ring) for i in (0, 1))


def crystals(m, paths, buried):
    pitch, rise = (2.6, 2.03) if m.detail else (4.4, 3.3)
    size = 1.08 if m.detail else 1.86
    for k, (ring, z, top) in enumerate(paths):
        lengths = [hypot(c-a, d-b) for (a, b), (c, d) in edges(ring)]
        total = sum(lengths)
        count = round(total/pitch)
        for i in range(2*count):
            s, j = total*i/(2*count), 0
            while s > lengths[j]:
                s -= lengths[j]
                j += 1
            wall = m.wall(ring[j], ring[(j+1) % len(ring)])
            x, y = wall.xy(s, .5)
            row = i % 2
            while z+.95+row*rise+size*.8 < top-1.1:
                v = z+1.15+row*rise
                if not buried(k, x, y, v):
                    crystal(m, wall, s, v, size, x, k)
                    if m.detail and row % 4 < 2 and v+rise < top-1.5:
                        # Small connecting pieces between the hexagons
                        t = s+pitch*.25*(1 if row % 4 else -1)
                        m.tri(wall.pt(t-.5, v+rise*.42, .2), wall.pt(t+.5, v+rise*.42, .2),
                              wall.pt(t, v+rise*.98, .2), SHARD)
                row += 2


def crystal(m, wall, s, z, r, x, k):
    # Slow grey waves cross the screen. About three in five are bright at night.
    wave = sin(x*.34+z*.13+k*.4)+sin(x*.19-z*.24)
    tint = GLOW if wave > -.35 else CRYSTAL
    pts = [wall.pt(s+r*cos(tau*i/6+pi/6), z+r*sin(tau*i/6+pi/6), .36) for i in range(6)]
    if m.detail:
        # Three raised facets catch the sun separately.
        peak = wall.pt(s, z, .82)
        for i in (0, 2, 4):
            m.quad(peak, pts[i], pts[i+1], pts[(i+2) % 6], tint)
    else:
        m.quad(pts[0], pts[1], pts[3], pts[4], tint)


def red_box(m):
    m.prism(BOX, 4.6, TOP-.35, metal("7d2d2b"), ROOF)
    m.prism([(-41.5, .5), (41, .5), (41, 37), (37, 37), (37, 45.2), (-41.5, 45.2)], 0, 4.6, GREY, cap=False)
    step = 2.2 if m.detail else 4.4
    for f, wall in enumerate(m.walls(BOX)):
        if f in (2, 3):
            # The deep stair corner is plain charcoal above curved landings.
            wall.panel(wall.length/2, 4.6, wall.length, TOP-4.6, GREY, .08)
            continue
        n = max(1, round(wall.length/step))
        w = wall.length/n
        for i in range(n):
            z, j = 4.6, 0
            if f == 0:
                z = 20.4
            while z < TOP-.01:
                h = (3.1, 5.4, 4.2, 6.6, 3.7)[(i*3+j*2+f) % 5]*(1 if m.detail else 1.55)
                if j == 0:
                    h = 1.7+(i*3 % 7)*.62  # stagger the joints between columns
                h = min(h, TOP-z)
                if TOP-z-h < 1.5:
                    h = TOP-z
                q = (i*i*5+j*7+i*3+f*2+i*j) % 11
                if m.detail and q == 9:
                    # Open slot between perforated panels, a few with parking light
                    wall.panel(w*(i+.5), z, w*.5, h, warm("7a5a40") if (i*7+j) % 5 == 0 else PANE, .1)
                elif q < 8:
                    wall.panel(w*(i+.5), z, w*.94, h-.1, REDS[q], .13 if q % 2 else .22)
                z += h
                j += 1
    # Queen Street and lane frontages. Openings between piers under the panels.
    base = [(-41.5, 45.2), (-41.5, .5)], [(37, 45.2), (-41.5, 45.2)], [(41, .5), (41, 37)]
    for f, (a, b) in enumerate(base):
        w = m.wall(a, b)
        n = round(w.length/4.9)
        for i in range(n):
            bright = (i*5+f*3) % 7 in (1, 4)
            w.panel(w.length*(i+.5)/n, .3, 3.7, 3.4, warm("dcb079") if bright else PANE, .06)
    # Coping, blank sign panels and roof plant
    for a, b in edges(BOX):
        w = m.wall(a, b)
        w.panel(w.length/2, TOP-.4, w.length, .55, GREY, .3)
        m.quad(w.pt(0, TOP+.15, .3), w.pt(w.length, TOP+.15, .3),
               w.pt(w.length, TOP-.3, -.5), w.pt(0, TOP-.3, -.5), GREY)
    m.wall((42.5, 0), (42.5, 38)).panel(31, 40.2, 8.6, 5.2, ceramic("dcdcd8"), .42)
    m.box(-2, 27, TOP-.35, 66, 15, .62, PLANT, bottom=False)
    for x, y, w, d, h in ((-33, 8, 9, 6, 1.1), (-17, 9, 12, 5, .9), (24, 8.5, 10, 5, 1.1)):
        m.box(x, y, TOP-.35, w, d, h, PLANT, bottom=False)
        if m.detail:
            for i in range(3):
                m.column(x+(i-1)*w*.3, y, TOP-.35+h, .95, .25, GREY, 8)


def stair(m):
    """Curved landings at the Queen Street corner over the crystal canopy."""
    for i in range(7):
        z = 11.7+i*3.06
        arc = [(42.5, 38)]+[(38+4.5*cos(t*pi/8), 38+8.4*sin(t*pi/8)) for t in range(1, 4)]+[(38, 46.4)]
        for a, b in zip(arc, arc[1:]):
            m.quad((*a, z), (*b, z), (*b, z+1.25), (*a, z+1.25), GREY)
            if m.detail:
                m.quad((*a, z+1.3), (*b, z+1.3), (*b, z+3.0), (*a, z+3.0), warm("b88f5c") if i in (1, 4) else PANE)
    m.prism(DRUM, 4.6, 9.8, CHAR, GREEN, bottom=True)
    m.prism([(38, 38), (42.5, 38), (43.4, 40), (42.3, 43), (38, 43.4)], 0, 4.6, PANE, cap=False)
    for w in m.walls(DRUM)[:-1]:
        w.panel(w.length/2, 9.2, w.length, .9, WHITE, .1)
        for i in range(max(1, round(w.length/2.6))):
            crystal(m, w, 1.3+i*2.6 if w.length > 2.7 else w.length/2, 6.1+(i % 2)*1.6, 1, w.a[0], 9)


def street_level(m):
    """Set-back shops and tall white columns below the bulging screens."""
    front = [(-39, 0), (-39, -18), (-26, -20), (-8, -14), (4, -17), (22, -17), (31, -20), (39, -18), (39, 0)]
    front = [(x, y*DEEP) for x, y in front]
    m.prism(front, 0, 11.6, PANE, cap=False)
    for j, wall in enumerate(m.walls(front)[:-1]):
        n = max(1, round(wall.length/3))
        w = wall.length/n
        for i in range(n):
            for z in (.35, 5.5):
                if (i*5+j*3+int(z)) % 7 < 3:
                    wall.panel(w*(i+.5), z+.3, w*.72, 3, warm("e4bd83"), .08)
            if m.detail:
                wall.panel(w*i, 0, .16, 9.8, SHARD, .12)
        if m.detail:
            wall.panel(wall.length/2, 4.7, wall.length, .55, WHITE, .16)
    for x, y, top in ((-37, -23.4, 8.4), (-28.5, -26, 8.4), (-12, -16.4, 8.4), (-3.5, -25, 10), (3.6, -28, 11.6),
                      (11, -31, 11.6), (19.5, -31.6, 11.6), (26, -26.5, 11.6)):
        m.column(x, y*DEEP, 0, .5, top, WHITE, 8 if m.detail else 5, cap=False)
    for x, y in ((-33, -24), (3, -23), (16, -25)):
        m.light(x, y*DEEP, 3.2, 7, "ffd49a")


def bridge(m):
    """Only the root of the Victoria Street link, inside this lot."""
    x, w, y0, y1 = -14, 9, -14.5, -32.2
    y, d = (y0+y1)/2, y0-y1
    m.box(x, y, 6.6, w, d, .7, SOFFIT)
    m.box(x, y, 7.3, w-.7, d-.1, 4.1, CHAR, top=False, bottom=False)
    m.box(x, y, 11.4, w+.4, d, .9, WHITE)
    for s in (-1, 1):
        wall = m.wall((x-w/2+.35, y0), (x-w/2+.35, y1)) if s < 0 else m.wall((x+w/2-.35, y1), (x+w/2-.35, y0))
        for i in range(5):
            crystal(m, wall, 2+i*3.1, 8.6+(i % 2)*1.5, .9, x+i, 7)
        if m.detail:
            for i in range(12):
                wall.panel(.7+i*1.4, 7.3, .2, 4.1, metal(("c98a3c", "7f9c4a", "4c93b5")[i//2 % 3]), .3)
    for s in (-1, 1):
        m.column(x+s*2.6, -29.5, 0, .48, 6.6, WHITE, 8 if m.detail else 5, cap=False)


def terraces(m):
    # White oval canopies and one long skylight between the towers
    for ring, z in ((curve([(-36, -5), (-35, -12), (-29, -14), (-27, -5)], 3), 43.2),
                    (curve([(-4, -8), (-3, -18), (6, -21), (9, -9)], 3), 44.7),
                    (curve([(23, -3.5), (24.5, -10), (29, -10), (30.5, -3.5)], 3), 43.5)):
        m.prism([(x, y*DEEP) for x, y in ring], z, z+.75, WHITE)
    m.prism(rectangle(-10, -5, 17, 5.4), 33.1, 34.5, WHITE, glass("8fb0bb"))
    if m.detail:
        for i in range(5):
            m.box(-16+i*3, -5, 34.52, .16, 5.4, .1, WHITE, bottom=False)
    # Set-back glazing visible above the planted ledges
    for a, b, z in (((29, -7.9), (17, -20.7), 29.4),):
        wall = m.wall(b, a)
        wall.panel(wall.length*.45, z, wall.length*.5, 3, PANE, .7)
    for x, y, z, h, kind in (
            (4, -29.5, 29.2, 3.6, ""), (9, -31, 29.2, 4.2, ""), (15, -32, 29.2, 3.2, ""), (21, -31, 29.2, 4.4, ""),
            (26, -25, 29.2, 3.8, ""), (18, -20, 36, 4.6, "palm"), (24, -21, 36, 4, ""), (31, -18, 36, 3.6, ""),
            (13, -13, 36, 5.6, "palm"), (17, -5, 36, 5.2, "palm"), (38, -8, 20.6, 4.2, ""), (38, -17, 20.6, 4.4, ""),
            (32, -24, 20.6, 3.4, ""), (39, -3, 20.6, 5, "palm"), (-14, -15, 33.1, 3.8, ""), (-7, -16, 33.1, 3.6, ""),
            (-20, -9, 33.1, 5.6, "palm"), (-20, -4, 33.1, 6, "palm"), (-13, -10, 33.1, 3.6, ""),
            (-40, -20, 26.3, 3.8, ""), (-34, -26, 26.3, 4.2, ""), (-27, -26, 26.3, 3.6, ""), (-22, -19, 26.3, 4, ""),
            (-41, -11, 26.3, 4.6, "palm")):
        m.tree(x, y*DEEP, z, h*1.2, kind)


def build(m):
    street_level(m)
    red_box(m)
    stair(m)
    tiers(m)
    terraces(m)
    bridge(m)


OUTLINE = [(-42.6, 46.5), (-43, -14), (-38, -24.2), (-28, -26.8), (-18.5, -32.3), (-9.5, -32.3), (1, -27.8),
           (9, -30.4), (20, -31.3), (29, -25.2), (40.5, -21), (42.5, -11), (42.6, 38), (38.1, 46.5)]
PLACE = dict(name="Bugis+", at=[103.85425166, 1.29971755], angle=49.12, group="attraction",
             view=[0, 2, 20, 18.4, 57, -66], detail=60, replace=[OUTLINE],
             lot=dict(ground=[(-43.6, 47.5), (-44, -33.3), (43.3, -33.3), (43.3, 47.5)], surface="plaza"))
