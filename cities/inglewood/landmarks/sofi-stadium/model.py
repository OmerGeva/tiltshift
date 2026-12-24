"""SoFi Stadium · Inglewood, California.

Coordinates follow the stadium's own axes: u across the field, v along it,
z above the 44.5 m plateau beneath the northeast half of the bowl. shift()
moves the finished parts to the surveyed anchor on that level plateau.
"""
from math import cos, hypot, pi, sin, tau
from art import (
    clear_glass, display, edges, glass, lit, metal, pavers, rectangle, seats, turf, warm, washed, window,
)

HOME = (63.84, -9.61)
PLACE = dict(name="SoFi Stadium", at=[-118.33835092, 33.95360616], angle=24.75,
             group="attraction", order=1, detail=150, replace=[],
             view=[-40, -70, 12, 16.42, 57, 14], anchor=[-63.84, 9.61, 46],
             # The Census centerline predates the building and runs under its bowl.
             roadCut=[[(u-63.84, v+9.61) for u, v in (
                 (-113, 40), (-114, 0), (-108, -60), (114, -60), (121, 0), (125, 60),
                 (128, 110), (60, 138), (-40, 134), (-90, 100))]])

# Sixth-degree least-squares surface through the lidar canopy returns.
FIT = [42.37, -1.61, -5.91, -0.91, 1.19, 0.95, -0.0, -0.14, -2.64, -1.6,
       -2.16, -1.54, -0.69, -20.0, -4.93, 6.05, 3.78, 0.42, 9.27, 3.88,
       -3.35, -3.9, 10.88, 7.12, -10.87, -12.96, -13.3, 1.48]
RIM = [
    (153.5, -369.2, 123, -323.2, -3.3, 0.4, 2, 4.9, 8.9), (152.6, -347.6, 130.2, -318.3, -1, 2.2, 3.3, 5.9, 9.7),
    (150.7, -328.8, 130.2, -318.3, 3.5, 5.5, 6.3, 8.4, 11.2), (148.8, -310, 131.1, -308.5, 6.7, 8.7, 9.3, 10.9, 13.3),
    (147, -291.2, 130.1, -293.1, 9.9, 11.9, 12.4, 13.7, 15.9), (145.1, -272.4, 128, -274.1, 13, 15, 15.5, 16.8, 18.9),
    (143.1, -253.7, 126.2, -255.3, 16.2, 18.2, 18.5, 19.8, 21.7), (141.5, -234.8, 124.5, -236, 19, 21, 21.5, 22.7, 24.5),
    (139.6, -216, 123.2, -217.2, 21.9, 23.9, 24.2, 25.3, 26.9), (137.9, -197.2, 122.2, -197.6, 24.4, 26.4, 26.7, 27.7, 29.1),
    (136.5, -178.2, 121.7, -178.6, 26.7, 28.7, 28.8, 29.6, 30.9), (135, -159.3, 121.2, -159.7, 28.6, 30.6, 30.8, 31.5, 32.4),
    (133.9, -140.2, 120.6, -140.6, 30.4, 32.4, 32.5, 32.9, 33.7), (132.9, -121.1, 119.4, -122, 31.8, 33.8, 33.9, 34.2, 34.8),
    (132.2, -101.8, 118.2, -102.3, 32.8, 34.8, 34.9, 35.2, 35.7), (132, -82.4, 117.6, -82.9, 33.4, 35.4, 35.5, 35.7, 36.1),
    (132, -63, 117.7, -62.4, 33.4, 35.4, 35.5, 35.8, 36.2), (132.5, -43.3, 118.4, -42.8, 33, 35, 35.1, 35.4, 35.8),
    (133.6, -23.4, 118.6, -23.3, 32, 34, 34.1, 34.6, 35.2), (135.2, -3.3, 118.8, -3.1, 30.4, 32.4, 32.6, 33.3, 34.2),
    (136.9, 16.8, 119.5, 18.8, 28.5, 30.5, 30.7, 31.6, 32.8), (140, 37.4, 121.9, 39.5, 25.7, 27.7, 28, 29, 30.5),
    (143.9, 58.3, 126.9, 62.4, 21.9, 23.9, 24.3, 25.4, 27.1), (148.6, 79.5, 134.6, 84.6, 17.2, 19.2, 19.5, 20.6, 22.2),
    (154.3, 101.1, 141.6, 105.2, 11.2, 13.2, 13.5, 14.7, 16.3), (161, 123.1, 143.2, 121.2, 4.2, 6.2, 6.9, 8.8, 11.8),
    (168.6, 143.6, 142.8, 125.8, -2.9, -0.9, 0.4, 3.4, 8.4), (148, 148.1, 134.8, 132.5, 5.7, 7.7, 8.5, 10.2, 13),
    (128.9, 152.5, 125, 136.1, 12.3, 14.3, 14.7, 15.6, 17.2), (108.9, 156.3, 107.1, 139.9, 18.2, 20.2, 20.5, 21.1, 22.2),
    (89, 159.5, 87.1, 142.1, 23.2, 25.2, 25.3, 25.8, 26.6), (69.5, 161.5, 68, 143.9, 26.9, 28.9, 29.1, 29.4, 30),
    (50.1, 163.1, 48.7, 145.5, 29.8, 31.8, 31.9, 32.2, 32.6), (31.1, 163.8, 30.2, 146.5, 31.8, 33.8, 33.9, 34.2, 34.6),
    (12.3, 163.6, 12.2, 147, 33.2, 35.2, 35.3, 35.5, 35.8), (-5.9, 162.2, -2.6, 146.9, 34, 36, 36, 36.3, 36.6),
    (-24, 160.3, -20.3, 143.1, 34.2, 36.2, 36.3, 36.6, 37.1), (-42, 158.2, -38, 139.3, 33.5, 35.5, 35.7, 36.2, 36.8),
    (-60.2, 156.6, -47.1, 134.1, 31.4, 33.4, 33.9, 34.9, 36.3), (-79.3, 159.9, -59.9, 126.6, 23.5, 25.5, 27.5, 31, 34.6),
    (-86.7, 163, -64, 124.2, -2, 16.3, 21.2, 27.9, 33.4), (-95.2, 146.2, -67.1, 121.1, -1.6, 18.7, 23.2, 28.6, 33.6),
    (-102.2, 128.4, -79.1, 107.7, 4, 19.8, 23.7, 28.4, 32.8), (-108.1, 111, -87.2, 98.6, 11, 21.3, 24.3, 28.3, 32.2),
    (-112.7, 94.1, -93.4, 85.2, 14, 23.3, 25.7, 29.1, 32.4), (-116.4, 77.5, -100.4, 70.1, 17.1, 25.4, 26.9, 29.7, 32.6),
    (-119.5, 61.2, -103.5, 58.1, 19.4, 27.1, 28.2, 30.6, 33.1), (-122.2, 45, -106.6, 42, 20.9, 28.1, 29.1, 31.3, 33.4),
    (-124.2, 29, -109.6, 26.3, 21.6, 28.3, 29.2, 31.6, 33.5), (-125.7, 13.2, -110.1, 12.6, 21.8, 28, 29.4, 31.8, 33.9),
    (-126.3, -2.2, -110.8, -2.9, 21.5, 28.1, 29.5, 31.7, 33.8), (-126.5, -17.5, -111.4, -18.1, 20.2, 27.6, 28.8, 31.2, 33.1),
    (-126.3, -32.7, -109.6, -29.5, 18.5, 26.9, 28.3, 31, 33.4), (-125.5, -47.6, -106.8, -44, 17, 26.1, 27.8, 30.6, 33.1),
    (-124.3, -62.4, -104.1, -58.5, 14.9, 24.2, 26.5, 29.7, 32.7), (-122.4, -76.9, -100.8, -68.9, 11.1, 22.4, 25.5, 28.9, 32.4),
    (-119.8, -91.1, -95.9, -82.3, 8, 20.3, 23.9, 28.2, 32.3), (-116.8, -105.2, -90.9, -95.7, 2, 18.3, 22.7, 27.6, 32.1),
    (-112.7, -118.9, -86, -109.1, -7.4, 17.5, 21.9, 27.2, 32), (-107.6, -132.3, -81.4, -121.6, -7.8, 17.2, 22.1, 27.1, 31.7),
    (-101.9, -145.4, -75.9, -133.7, 4, 18.3, 22.4, 27.3, 31.7), (-94.5, -157.9, -70, -146.8, 17.5, 22.1, 24.4, 28.2, 32),
    (-85.1, -169.6, -65, -157.8, 23.8, 25.8, 27, 29.4, 32.2), (-74.6, -181, -57.3, -168.2, 26.5, 28.5, 29.2, 30.8, 32.9),
    (-63.6, -192.2, -48.1, -180.7, 28.5, 30.5, 30.9, 32, 33.5), (-52, -203.1, -39.3, -191, 29.9, 31.9, 32.2, 32.9, 33.9),
    (-40.5, -214.1, -28.4, -202.6, 30.5, 32.5, 32.7, 33.2, 34), (-28.8, -225, -18.4, -213, 30.5, 32.5, 32.7, 33.1, 33.7),
    (-16.9, -235.8, -6.2, -223.5, 30.1, 32.1, 32.2, 32.6, 33.2), (-4.5, -246.4, 6.1, -234.2, 29.2, 31.2, 31.3, 31.8, 32.4),
    (8, -257.1, 18.4, -244.5, 27.9, 29.9, 30, 30.6, 31.4), (20.6, -267.6, 31, -255, 26.2, 28.2, 28.4, 29, 30.1),
    (33.5, -278.1, 43.8, -265.7, 24.2, 26.2, 26.5, 27.3, 28.4), (46.3, -288.6, 56.5, -276.3, 21.9, 23.9, 24.2, 25, 26.3),
    (59.4, -299, 69.3, -287, 19.3, 21.3, 21.5, 22.3, 23.8), (72.5, -309.3, 82, -296.6, 16.4, 18.4, 18.7, 19.6, 21.2),
    (85.9, -319.6, 95.5, -306.7, 13.3, 15.3, 15.7, 16.8, 18.4), (99.2, -330, 107.1, -314.8, 10.1, 12.1, 12.5, 13.8, 15.6),
    (112.8, -340.1, 122, -322.6, -1, 8.8, 9.4, 10.8, 12.8), (126.1, -350.4, 123, -323.2, -1, 5.4, 6.3, 8.2, 11.1),
    (140, -359.8, 123, -323.2, -1, 2.3, 3.4, 5.7, 9.6),
]

SHELL = metal("dfe3e4")
SOFFIT = metal("c9cecf")
SEAM = metal("f1f4f4")
FILM = ("8fa6b9", "849db3", "9aafc0")
CONCRETE = "b7b4ad"
PODIUM = "a7a49d"
STEEL = metal("6d6a66")
DARK = metal("33383d")
WHITE = "f2f4ec"
CHAIR = seats("414a57")
LAYERS = (1.8, 1.5, 1.2, .9, .6, .3, 0)  # build up a milky film from clear sheets, lowest first
PITCH = 18.2                        # cable net and vent spacing, from lidar
VENTS = {(s*a, t*b) for a, b in ((2, 6), (4, 5), (5, 3), (5, 1)) for s in (1, -1) for t in (1, -1)}


def roof(u, v):
    x, y = u/150, v/150
    c = iter(FIT)
    return sum(next(c)*x**i*y**j for i in range(7) for j in range(7-i))


def distinct(ring):
    """Drop repeated corners where the rim turns around a point."""
    return [p for i, p in enumerate(ring) if hypot(p[0]-ring[i-1][0], p[1]-ring[i-1][1]) > .3]


def clip(ring, lo, hi, axis):
    """Keep the part of a panel field between two parallel cables."""
    for limit, sign in ((lo, 1), (hi, -1)):
        out = []
        for a, b in edges(ring):
            p, q = sign*(a[axis]-limit), sign*(b[axis]-limit)
            if p >= 0:
                out.append(a)
            if p*q < 0:
                t = p/(p-q)
                out.append(tuple(i+(j-i)*t for i, j in zip(a, b)))
        ring = out
        if len(ring) < 3:
            return []
    return ring


def oval(a, b, p=2.6, n=48, cu=0, cv=-1):
    ring = []
    for i in range(n):
        c, s = cos(tau*i/n), sin(tau*i/n)
        k = (abs(c)**p+abs(s)**p)**(-1/p)
        ring.append((cu+a*c*k, cv+b*s*k))
    return ring


def shell(m):
    """The aluminum rim folds down to the ground along the west side."""
    rows = []
    for u, v, a, b, low, *z in RIM:
        line = [(u+(a-u)*t, v+(b-v)*t, h) for t, h in zip((0, .12, .3, .6), z)]
        line.append((a, b, roof(a, b)))
        d = hypot(a-u, b-v)
        tuck = min(3, .16*(z[0]-low))
        foot = (u+(a-u)*tuck/d, v+(b-v)*tuck/d, low)
        rows.append((line, foot, (a, b, roof(a, b)-2.4)))
    for (p, f, i), (q, g, j) in edges(rows):
        for k in range(4):
            m.quad(p[k], q[k], q[k+1], p[k+1], SHELL)
        m.quad(f, g, q[0], p[0], SHELL)
        m.quad(f, i, j, g, SOFFIT)
        m.quad(p[4], q[4], j, i, SOFFIT)
        m.wire((*p[4][:2], p[4][2]+.15), (*q[4][:2], q[4][2]+.15), .22, "98a3a9")
        if m.detail:
            for k in (1, 2, 3):
                m.wire((*p[k][:2], p[k][2]+.07), (*q[k][:2], q[k][2]+.07), .05, "bcc4c7")
    # The thin northwest toe, where the leading edge meets the ground.
    corner, west, toe = (-79.3, 159.9, 25.5), (-86.7, 163, 16.3), (-77.3, 178.8, -.5)
    m.tri(west, toe, corner, SHELL)
    m.quad((*west[:2], -2.2), west, toe, (*toe[:2], -2.2), SHELL)
    m.quad((*toe[:2], -2.2), toe, corner, (-79.9, 160.4, -2.2), SOFFIT)


def canopy(m):
    """Translucent panels hung on a square cable net, with raised vents."""
    ring = [(r[2], r[3]) for r in RIM]
    first = next(i for i, p in enumerate(ring) if p == (123.2, -217.2))
    last = next(i for i, p in enumerate(ring) if p == (43.8, -265.7))
    arc = [(58.4, -260.3), (80.5, -254.1), (99.2, -243.4), (114.5, -225.7)]
    film = distinct(ring[first:last+1]+arc)
    tail = distinct(ring[last:]+ring[:first+1]+arc[::-1])
    for a, b, c in triangles(tail):
        m.tri(*[(*p, roof(*p)) for p in (a, b, c)], SHELL)
    m.rail([(*p, roof(*p)+.1) for p in [ring[last]]+arc+[ring[first]]], .3, SEAM, 4)

    seams = set()
    for i in range(-8, 10):
        strip = clip(film, i*PITCH, (i+1)*PITCH, 0)
        for j in range(-16, 10):
            v = (j-.5)*PITCH
            sheet = cell = clip(strip, v, v+PITCH, 1) if strip else []
            if not m.detail:            # four bays share each distant sheet
                sheet = [] if (i % 2 or j % 2) else clip(clip(film, i*PITCH, (i+2)*PITCH, 0), v, v+2*PITCH, 1)
            if not cell and not sheet:
                continue
            centre = (i+1 if i >= 0 else i, j)
            tint = clear_glass(FILM[(i*5+j*3) % 3])
            vent = bool(cell) and centre in VENTS
            arch = m.detail and -2 <= i < 2 and -5 <= j <= 4
            lift = .9 if vent and m.detail else 0
            pieces = [(sheet, 0, 0)] if sheet else []
            if arch:
                crest = v+.42*PITCH
                pieces = [(clip(cell, v, crest, 1), -.5, .65), (clip(cell, crest, v+PITCH, 1), .65, -.5)]
            for piece, near, far in pieces:
                lo, hi = min(p[1] for p in piece), max(p[1] for p in piece)
                for depth in LAYERS:
                    top = [(*p, roof(*p)+lift-depth+near+(far-near)*(p[1]-lo)/(hi-lo)) for p in piece]
                    for k in range(1, len(top)-1):
                        m.tri(top[0], top[k], top[k+1], tint)
            if vent:
                rim = [(*p, roof(*p)+1.05) for p in cell]
                for k in range(4):      # opening louvers
                    y = v+PITCH*(k+.2)/4
                    m.quad(*[(x, q, roof(x, q)+1.02) for x, q in (
                        (i*PITCH, y), ((i+1)*PITCH, y), ((i+1)*PITCH, y+2.5), (i*PITCH, y+2.5))], "ccd7de")
                for a, b in edges(rim):
                    m.wire(a, b, .4, WHITE)
                if m.detail:
                    for side in (-1, 1):
                        for k in range(4):
                            u0 = (i+.5)*PITCH+side*PITCH/2
                            y = v+PITCH*(k+.5)/4
                            m.wire((u0, y, roof(u0, y)+.55), (u0+side*3.6, y, roof(u0+side*3.6, y)+.25), .16, WHITE)
            for a, b in edges(cell):
                on = abs(a[0]-b[0]) < .01 or abs(a[1]-b[1]) < .01
                key = tuple(sorted((tuple(round(q, 1) for q in a), tuple(round(q, 1) for q in b))))
                if not on or key in seams:
                    continue
                seams.add(key)
                low = -.5 if arch and abs(a[1]-b[1]) < .01 else 0
                m.wire((*a, roof(*a)+.14+low), (*b, roof(*b)+.12+low), .3, WHITE)
    # The oval seam and its deep truss.
    loop = oval(116.6, 155, 2, 60, 2.6, -6.3)
    keep = [(*p, roof(*p)) for p in loop]
    for a, b in edges(keep):
        m.wire((*a[:2], a[2]+.35), (*b[:2], b[2]+.35), .42, WHITE)
        m.wire((*a[:2], a[2]-3.4), (*b[:2], b[2]-3.4), .26, "a4afb5")
        if m.detail:
            m.wire((*a[:2], a[2]-3.4), (*b[:2], b[2]), .14, "a4afb5")
    # A sparse trace of the light points at cable crossings.
    for i in range(-5, 6):
        for j in range(-7, 8):
            u, v = i*PITCH, (j-.5)*PITCH
            if (u/112)**2+((v+6)/150)**2 < .86 and (m.detail or (i+j) % 2 == 0):
                m.cap(rectangle(u, v, .8, .8), roof(u, v)+(1.15 if m.detail else .5), lit("d9ebff"))


def triangles(ring):
    import mapbox_earcut as earcut
    import numpy as np
    cells = earcut.triangulate_float64(np.array(ring), np.array([len(ring)], dtype=np.uint32))
    return [[ring[i] for i in cell] for cell in cells.reshape(-1, 3)]


def tier(m, inner, outer, low, high, rows, aisles=2):
    """One continuous seating tier, stepped only in the near version."""
    count = rows if m.detail else 1
    n = len(inner)
    at = lambda i, t: tuple(a+(b-a)*t for a, b in zip(inner[i % n], outer[i % n]))
    for k in range(count):
        s, t = k/count, (k+1)/count
        z, h = low+(high-low)*s, low+(high-low)*t
        for i in range(n):
            if m.detail:
                m.quad((*at(i, s), z), (*at(i+1, s), z), (*at(i+1, s), h), (*at(i, s), h), CHAIR)
            m.quad((*at(i, s), h if m.detail else z), (*at(i+1, s), h if m.detail else z),
                   (*at(i+1, t), h), (*at(i, t), h), CHAIR)
    if m.detail:
        rise = (high-low)/count
        for i in range(0, n, aisles):
            a, b = at(i, 0), at(i, 1)
            d = hypot(b[0]-a[0], b[1]-a[1])
            x, y = -(b[1]-a[1])/d*.6, (b[0]-a[0])/d*.6
            m.quad((a[0]-x, a[1]-y, low+rise+.08), (a[0]+x, a[1]+y, low+rise+.08),
                   (b[0]+x, b[1]+y, high+rise*.1+.08), (b[0]-x, b[1]-y, high+rise*.1+.08), "b9b8b2")


def band(m, ring, z, h, tint):
    """An inward-facing fascia around the bowl."""
    for a, b in edges(ring):
        m.quad((*b, z), (*a, z), (*a, h), (*b, h), tint)


def ledge(m, inner, outer, z, tint):
    for (a, b), (c, d) in zip(edges(inner), edges(outer)):
        m.quad((*a, z), (*c, z), (*d, z), (*b, z), tint)


def field(m, z):
    m.cap(oval(40, 68, 5), z-.06, turf("4f7f45"))
    for j in range(10):
        m.cap(rectangle(0, (j-4.5)*9.144, 48.8, 9.144), z, turf("5d9250" if j % 2 else "528748"))
    for s in (-1, 1):
        m.cap(rectangle(0, s*50.29, 48.8, 9.144), z, turf("356899"))
        m.cap(rectangle(s*25.2, 0, 1.6, 112.9), z+.05, WHITE)
        m.cap(rectangle(0, s*55.65, 48.8, 1.6), z+.05, WHITE)
        m.wire((0, s*56.6, z), (0, s*56.6, z+3.05), .16, "e8c84c")
        m.wire((-2.82, s*56.6, z+3.05), (2.82, s*56.6, z+3.05), .12, "e8c84c")
        for x in (-2.82, 2.82):
            m.wire((x, s*56.6, z+3.05), (x, s*56.6, z+12), .1, "e8c84c")
    for j in range(21) if m.detail else range(0, 21, 2):
        m.cap(rectangle(0, (j-10)*4.572, 48.8, .3), z+.04, WHITE)


def bowl(m):
    n = 48 if m.detail else 24
    slab = oval(112, 141, 2.5, n)
    with m.drape():                     # paved ground beneath the open canopy
        floor = distinct([(a+(u-a)*.45, b+(v-b)*.45) for u, v, a, b, *_ in RIM])
        for a, b, c in triangles(floor):
            m.tri((*a, .12), (*b, .12), (*c, .12), pavers("d3ccbf"))
    m.prism(slab, -14.6, .42, PODIUM, cap="c4bfb5")
    for i in (22, 23, 24, 25, 26) if m.detail else (11, 12):
        wall = m.wall(slab[i], slab[(i+1) % n])     # service doors facing the sunken west court
        wall.panel(wall.length/2, -14.2, wall.length*.6, 5.4, DARK, .15)
        wall.panel(wall.length/2, -8.6, wall.length*.8, .5, "d0cdc6", .3)
    field(m, .66)
    r = [oval(*q, n=n) for q in ((39.5, 67.5, 4.4), (57, 86, 3.6), (59, 88, 3.6), (75, 104, 3.2),
                                 (77, 106, 3.2), (89, 126, 2.9), (93, 130, 2.9))]
    band(m, r[0], .5, 1.7, "35618f")
    tier(m, r[0], r[1], 1.7, 5.9, 7)
    ledge(m, r[1], r[2], 5.9, CONCRETE)
    band(m, r[2], 5.9, 7.4, display("315d92"))
    tier(m, r[2], r[3], 7.4, 11.6, 6)
    band(m, r[3], 11.6, 13.2, glass("3b4852"))
    ledge(m, r[3], r[4], 13.2, CONCRETE)
    band(m, r[4], 13.2, 14.1, display("315d92"))
    tier(m, r[4], r[5], 11.9, 15.6, 5)
    ledge(m, r[5], r[6], 15.6, "c9c6bf")
    # Glazed concourses below the public deck. Lit rooms are sparse.
    for i, wall in enumerate(m.walls(r[6])):
        L = wall.length
        wall.panel(L/2, .42, L, 5.4, glass("4c5b63"), 0)
        wall.panel(L/2, 5.82, L, 1.5, CONCRETE, 0)
        wall.panel(L/2, 7.32, L, 5.5, glass("56656d"), 0)
        wall.panel(L/2, 12.82, L, 2.78, CONCRETE, 0)
        k = i if m.detail else 2*i
        if k % 5 in (1, 3):
            wall.panel(L*.35, 1, L*.26, 3.5, warm("f0c890"), .12)
        if k % 7 in (2, 5):
            wall.panel(L*.6, 8, L*.22, 3.4, window("dfc79f"), .12)
        if m.detail:
            wall.row(5, .42, 12.4, .5, metal("ccd1d1"), out=.2)
            wall.box(L/2, 6.2, L, 1.5, .4, metal("d8dad8"), .7)
    # Tall sideline decks rise well above the lower ends.
    parts = 12
    for s in (-1, 1):
        def edge(k, u):
            v = -62+124*k/parts
            return s*(u-7*(v/62)**2), v
        for k in range(parts):
            a, b, c, d = edge(k, 85), edge(k+1, 85), edge(k+1, 105.5), edge(k, 105.5)
            if s < 0:
                a, b, c, d = b, a, d, c
            steps = 8 if m.detail else 1
            for j in range(steps):
                t0, t1 = j/steps, (j+1)/steps
                p = lambda x, y, t: tuple(i+(q-i)*t for i, q in zip(x, y))
                z0, z1 = 18.4+9.1*t0, 18.4+9.1*t1
                if m.detail:
                    m.quad((*p(a, d, t0), z0), (*p(b, c, t0), z0), (*p(b, c, t0), z1), (*p(a, d, t0), z1), CHAIR)
                m.quad((*p(a, d, t0), z1 if m.detail else z0), (*p(b, c, t0), z1 if m.detail else z0),
                       (*p(b, c, t1), z1), (*p(a, d, t1), z1), CHAIR)
            m.quad((*b, 17), (*a, 17), (*d, 25.9), (*c, 25.9), STEEL)
            m.quad((*d, 25.9), (*c, 25.9), (*c, 28.1), (*d, 28.1), SOFFIT)
            m.quad((*a, 17), (*b, 17), (*b, 18.4), (*a, 18.4), display("315d92"))
            if m.detail or k % 2 == 0:
                q = edge(k+.5, 104)
                m.beam((s*(abs(q[0])-14), q[1], 15.6), (*q, 25.8), .42, STEEL, 4)
                m.beam((s*(abs(q[0])-13), q[1], 15.6), (s*(abs(q[0])-13), q[1], 19), .42, STEEL, 4)
            if m.detail:
                a, d = edge(k, 85), edge(k, 105.5)
                m.quad((a[0], a[1]-.6, 19.7), (a[0], a[1]+.6, 19.7), (d[0], d[1]+.6, 27.7), (d[0], d[1]-.6, 27.7), "b9b8b2")
        for k in (0, parts):
            a, d = edge(k, 85), edge(k, 105.5)
            m.quad((*a, 17), (*d, 25.9), (*d, 28.1), (*a, 18.4), STEEL)


def halo(m):
    """The suspended, two-sided oval video board, without content."""
    n = 40 if m.detail else 20
    ring, back = oval(24, 53, 2.8, n), oval(21.6, 50.6, 2.8, n)
    def span(i):
        wave = .5+.5*cos(2*tau*i/n)
        return 22.8-1.9*wave, 31.2+.8*wave
    for i in range(n):
        j = (i+1) % n
        (a, h), (b, k) = span(i), span(j)
        for r, flip in ((ring, False), (back, True)):
            p, q = r[i], r[j]
            for low, high, tint in ((0, .3, display("3e6e8f")), (.3, .5, DARK), (.5, 1, display("55869f"))):
                face = [(*p, a+(h-a)*low), (*q, b+(k-b)*low), (*q, b+(k-b)*high), (*p, a+(h-a)*high)]
                m.quad(*(face[::-1] if flip else face), tint)
        m.quad((*ring[i], h), (*ring[j], k), (*back[j], k), (*back[i], h), DARK)
        m.quad((*ring[i], a), (*back[i], a), (*back[j], b), (*ring[j], b), DARK)
        if i % (2 if m.detail else 5) == 0:
            m.wire((*ring[i], h), (*ring[i], roof(*ring[i])-1), .12, "8a959a")


COLUMNS = [  # u, v, foot. South positions near lidar strikes, others spaced by estimate.
    (10.1, -248, -6.6), (-17.6, -222, -7.4), (-44.8, -195.2, -7.6), (-70.8, -165.6, -7.4), (-86, -132, -7.8),
    (-59, 135, -.8), (-39, 140, -.5), (-16, 142, -.5), (10, 143, -.4), (35, 143, -.3), (61, 142, -.2),
    (87, 140, -.3), (111, 136, -.3), (135, 92, -.3), (126, 60, -.3), (122, 24, -.3), (121, -9, -.3),
    (121, -45, -.2), (121, -81, -.2), (122, -117, -.2), (122.5, -153, -.2)]


def theater(m):
    """The separate music hall beneath the solid southeast roof tail."""
    # Plan u, v; surveyed roof; ground. The inner curved wall is estimated.
    plan = [(35, -251, 30, -7), (45.4, -275, 27, -7), (63.4, -291, 23.2, -7.2), (81.3, -304.5, 19.7, -6.8),
            (102.3, -318.5, 15.7, -5.2), (120.9, -326, 13.1, -6.6), (133.6, -310.3, 14, -10.4),
            (131.9, -287.5, 17.6, -10), (130.4, -267, 20.5, -8), (129.8, -220.4, 25.9, -.8),
            (122, -194, 30.4, -.4), (114, -224, 29.4, -2), (99, -241, 28.6, -5), (80, -252, 28.8, -6.6), (57, -257.5, 29.4, -7)]
    cu, cv = 100, -275
    foot = []
    for i, (u, v, top, low) in enumerate(plan):
        d = hypot(u-cu, v-cv)
        lean = .16*(top-low) if i < 5 or i > 11 else .5
        foot.append((u+(u-cu)/d*lean, v+(v-cv)/d*lean, low))
    white = metal("eceeec")
    for i, (p, a) in enumerate(zip(plan, foot)):
        q, b = plan[(i+1) % len(plan)], foot[(i+1) % len(plan)]
        c, d = (*q[:2], q[2]-1), (*p[:2], p[2]-1)
        m.quad(a, b, c, d, white)
        w = hypot(b[0]-a[0], b[1]-a[1])
        nx, ny = (b[1]-a[1])/w, -(b[0]-a[0])/w
        def spot(s, z, out):
            t0, t1 = (z-a[2])/(d[2]-a[2]), (z-b[2])/(c[2]-b[2])
            x, y = [(a[k]+(d[k]-a[k])*t0)*(1-s)+(b[k]+(c[k]-b[k])*t1)*s for k in (0, 1)]
            return x+nx*out, y+ny*out, z
        def pane(s, e, z, h, tint, out=.12):
            m.quad(spot(s, z, out), spot(e, z, out), spot(e, h, out), spot(s, h, out), tint)
        if i in (0, 1, 2, 13, 14):          # recessed upper terrace, blank white wall above
            pane(.0 if i != 13 else .3, 1 if i != 2 else .7, 5.6, 11, glass("3b4a53"))
            pane(.42, .54, 6.2, 10.3, warm("e8bd86"), .2)
        if i in (0, 1, 2, 3, 12, 13, 14):   # street-level doors
            base = max(a[2], b[2])
            pane(.06, .94, base, base+4.2, glass("46565e"))
            if i % 2 == 0:
                pane(.4, .6, base+.2, base+3.6, warm("f3ca92"), .2)
            if m.detail:
                for k in range(9):
                    s = .06+.88*k/8
                    pane(s-.006, s+.006, base, base+4.2, metal("d5d8d6"), .3)
                pane(.02, .98, base+4.2, base+4.7, metal("d5d8d6"), .5)


def entries(m):
    """Broad steps from the lower south plaza to the raised concourse."""
    for u, v, w in ((-44, -129, 17), (-9, -140, 20), (30, -139.5, 17)):
        count = 12 if m.detail else 4
        for k in range(count):
            depth = 17/count
            top = .42-7.8*k/count
            m.box(u, v-depth*(k+.5), -8.6, w, depth, top+8.6, "cbc6bb", bottom=False)
        for s in (-1, 1):
            m.quad((u+s*w/2, v, 1.5), (u+s*w/2, v-17, -6.2), (u+s*w/2, v-17, -8.4), (u+s*w/2, v, -8.4), CONCRETE)
        m.light(u, v-9, -1.5, 15, "ffc98e")
    # Entry portals on the level north and east concourses.
    r = oval(93, 130, 2.9, 48)
    for i in (2, 9, 11, 14, 20, 34, 38):
        wall = m.wall(r[i], r[(i+1) % 48])
        wall.box(wall.length/2, .42, wall.length*.8, 3.4, 5, metal("dfe2e0"), 1.7)
        wall.panel(wall.length/2, .5, wall.length*.68, 3.9, warm("f5d3a4"), 3.5)
        if m.detail:
            wall.row(5, .5, 3.9, .16, DARK, wall.length*.16, 3.6)


def shift(m):
    move = lambda p: (p[0]-HOME[0], p[1]-HOME[1], *p[2:])
    m.faces = [(move(a), move(b), move(c), tint) for a, b, c, tint in m.faces]
    m.wires = [(move(a), move(b), r, tint) for a, b, r, tint in m.wires]
    m.lights = [move(p) for p in m.lights]


def build(m):
    bowl(m)
    halo(m)
    theater(m)
    entries(m)
    for u, v, z in COLUMNS:
        top = 31.2 if u < -50 and v < 0 else roof(u, v)-1.5    # the rim bends down at the southwest
        m.column(u, v, z, 1.75, top-z, metal("d8dbda"), 12 if m.detail else 6, cap=False)
        if m.detail:
            m.light(u, v, z+1.2, 9, "ffd6a3")
    for s in (-1, 1):
        for v in (-90, -45, 0, 45, 90):
            m.light(s*52, v, 24, 34, "eef4ff")
    canopy(m)
    shell(m)
    shift(m)
