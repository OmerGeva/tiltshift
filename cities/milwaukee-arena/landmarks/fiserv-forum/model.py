"""Fiserv Forum, Milwaukee. An arched roof folds down into a zinc north wall.

Coordinates are metres east and north of the site survey origin. Heights are
above the street at that point, 181.1 m in the 2020 lidar. The roof section,
edges, annex levels and canopies follow lidar returns. See source.json.
"""
from math import hypot
import numpy as np
from art import (along, ashlar, brick, curtain, earcut, edges, glass,
                 lit, metal, mirror, washed)

PLACE = dict(name="Fiserv Forum", at=[-87.917, 43.045], angle=0,
             group="arena", order=6, view=[-20, 0, 13, 17.5, 63, -52],
             anchor=[-22, 2, 39], detail=95, replace=[],
             area=[(-139, -58), (-109, -61), (46, -63.6), (69, 46.4),
                   (54, 52.3), (22, 60.8), (-10, 66.2), (-50, 68.4),
                   (-90, 65.9), (-107, 62.8), (-138, 63)])

SW, SE, NW, NE = (-109.2, -61.0), (45.6, -63.6), (-107.4, 62.7), (69.0, 46.4)
RIM = [(-107.4, 62.7), (-98, 64.7), (-90, 65.9), (-82, 66.9), (-74, 67.4), (-66, 67.8),
       (-58, 68.2), (-50, 68.4), (-34, 68.1), (-26, 67.7), (-18, 67), (-10, 66.2),
       (-2, 65.2), (6, 64), (14, 62.5), (22, 60.8), (30, 59.1), (38, 57.1),
       (46, 54.8), (54, 52.3), (62, 49.4), (69, 46.4)]
# Six glazed cuts through the north shell, west to east.
SLOTS = [(-98.6, -90.6), (-71.6, -65.6), (-47.1, -44.4), (-18.0, -15.4),
         (7.4, 16.0), (44.0, 52.4)]
NOTCH = [-93.6, -69.2, -44.8, -20.4, 3.8, 28.2]
# Distance in from the north rim, and height of the skin there.
FALL = [(0, 23.5), (.5, 25.2), (1, 26.3), (2, 28.1), (3, 29.2), (4.2, 30.0)]
TUCK = [(5.4, 5.6), (4.3, 9), (3.3, 12), (2.4, 15), (1.3, 18), (.3, 21)]
CREST = [(4.7, 30.6), (5.4, 31), (7, 32.2), (9, 33.3), (11, 34.1), (14, 35.4), (20, 38)]

ZINC = ashlar("89745a")
EDGE = metal("85694a")
SOFFIT = washed("b98350")
MEMBRANE = "eceeec"
GUTTER = "a9a69e"
SILVER = metal("bcc3c8")
PALE = metal("d3d8da")
SLATE = metal("7d858c")
LOUVRE = metal("656e76")
FRAME = metal("cdd3d6")
CREAM = brick("cfb78d")
STONE = "c9b28c"
ATRIUM = curtain("3f7f97")
PANE = mirror("4a87a3")
SHOP = curtain("37586a")
DARK = glass("2b4350")
STEEL = metal("d5dadc")
CANOPY = "c3c9cb"
GREEN = lit("55b36a")
WARM = lit("ffd9a0")


def rim_y(x):
    return float(np.interp(x, *zip(*RIM)))


def eave_y(x):
    return SW[1] + (x - SW[0]) * (SE[1] - SW[1]) / (SE[0] - SW[0])


def skin(d):
    return float(np.interp(d, *zip(*FALL, *CREST)))


def crown(x, y):
    """Main arch, softened where it meets the curved north edge."""
    return min(37.9 - .00185 * (y - 4) ** 2, skin(rim_y(x) - y))


def station(x):
    """A north rim point and its unit run toward the matching south eave."""
    u = (x - NW[0]) / (NE[0] - NW[0])
    sx, sy = along(SW, SE, u)
    y = rim_y(x)
    return x, y, (sx - x) / (y - sy), sx, sy


def inward(s, d, z):
    return s[0] + s[2] * d, s[1] - d, z


def slab(w, poly, tint, back=-.05, front=.3, side=None):
    """Extrude a counterclockwise facade outline, with an open back."""
    pts = np.asarray(poly, dtype=np.float64)
    tri = earcut.triangulate_float64(pts, np.array([len(poly)], dtype=np.uint32))
    for a, b, c in tri.reshape(-1, 3).tolist():
        p, q, r = poly[a], poly[b], poly[c]
        if (q[0]-p[0])*(r[1]-p[1]) - (q[1]-p[1])*(r[0]-p[0]) < 0:
            q, r = r, q
        w.model.tri(w.pt(*p, front), w.pt(*q, front), w.pt(*r, front), tint)
    if side is not False:
        for p, q in edges(poly):
            w.model.quad(w.pt(*p, back), w.pt(*q, back), w.pt(*q, front),
                         w.pt(*p, front), side or tint)


def block(s0, z0, s1, z1):
    return [(s0, z0), (s1, z0), (s1, z1), (s0, z1)]


def band(line, width):
    """A mitred strip below a polyline that runs left to right."""
    low = []
    for i, p in enumerate(line):
        a, b = line[max(i-1, 0)], line[min(i+1, len(line)-1)]
        k = hypot(b[0]-a[0], b[1]-a[1])
        nx, nz = (b[1]-a[1])/k, -(b[0]-a[0])/k
        if 0 < i < len(line)-1:
            e = hypot(p[0]-a[0], p[1]-a[1])
            width_i = width / max(.7, abs(nx*(p[1]-a[1])/e - nz*(p[0]-a[0])/e))
        else:
            width_i = width
        low.append((p[0]+nx*width_i, p[1]+nz*width_i))
    return low + line[::-1]


def roof(m):
    xs = {NW[0], NE[0], *[v for s in SLOTS for v in s]}
    marks = sorted(xs)
    for a, b in zip(marks, marks[1:]):
        n = max(1, round((b - a) / 7.5))
        xs |= {a + (b - a) * i / n for i in range(n)}
    line = [station(x) for x in sorted(xs)]
    # The white membrane is one surface from the zinc edge to the south gutter.
    grid = []
    for s in line:
        run = s[1] - s[4] - 4.3
        ds = [4.7, 5.4, 7, 9, 11, 14, 20] + [20 + (run-20)*i/8 for i in range(1, 9)]
        row = []
        for d in ds:
            x, y, _ = inward(s, d, 0)
            row.append((x, y, crown(x, y)))
        grid.append(row)
    for p, q in zip(grid, grid[1:]):
        for i in range(len(p)-1):
            m.quad(p[i+1], q[i+1], q[i], p[i], MEMBRANE)
        # Upstand between the white roof and the zinc gutter.
        a, b = p[0], q[0]
        m.quad(b, a, (*a[:2], 29.6), (*b[:2], 29.6), GUTTER)
    skinline = TUCK + FALL
    for s, t in zip(line, line[1:]):
        cut = any(a - .01 <= s[0] and t[0] <= b + .01 for a, b in SLOTS)
        inset = .75 if cut else 0
        prof = [(d + inset, z) for d, z in skinline]
        for (d, z), (e, h) in zip(prof, prof[1:]):
            m.quad(inward(t, d, z), inward(s, d, z), inward(s, e, h), inward(t, e, h),
                   PANE if cut else ZINC)
        d, z = prof[-1]
        m.quad(inward(t, d, z), inward(s, d, z), inward(s, 4.8, 29.6),
               inward(t, 4.8, 29.6), GUTTER)
        # The skin floats over a recessed cream brick base.
        m.quad(inward(s, 5.4, 5.6), inward(t, 5.4, 5.6), inward(t, 7.6, 5.6),
               inward(s, 7.6, 5.6), SOFFIT)
        m.quad(inward(t, 7.4, 0), inward(s, 7.4, 0), inward(s, 7.4, 5.6),
               inward(t, 7.4, 5.6), CREAM)
    # Reveals and mullions give each cut the depth seen from the street.
    for a, b in SLOTS:
        for x, flip in ((a, 0), (b, 1)):
            s = station(x)
            for (d, z), (e, h) in zip(skinline, skinline[1:]):
                f = [inward(s, d, z), inward(s, d+.8, z), inward(s, e+.8, h), inward(s, e, h)]
                m.quad(*(f if flip else f[::-1]), EDGE)
        if m.detail:
            n = 4 if b - a > 5 else 2
            for i in range(1, n):
                s = station(a + (b-a)*i/n)
                m.rail([inward(s, d+.68, z) for d, z in skinline], .09, FRAME, 4)
            for d, z in skinline[1:-1]:
                m.beam(inward(station(a), d+.68, z), inward(station(b), d+.68, z), .06, FRAME, 4)
    # Bronze south eave in seven lengths, with braces rising into the gaps.
    stops = [SW[0]] + [v for x in NOTCH for v in (x-1.4, x+1.4)] + [SE[0]]
    for i, (a, b) in enumerate(zip(stops, stops[1:])):
        out = 2.6 if i % 2 else 0
        ring = [(a, eave_y(a)+out), (b, eave_y(b)+out), (b, eave_y(b)+4.4), (a, eave_y(a)+4.4)]
        m.prism(ring, 28, 29.7, EDGE, cap=GUTTER)
        m.quad(*[(*p, 27.99) for p in ring[::-1]], SOFFIT)
    for p, q in zip(grid, grid[1:]):
        a, b = p[-1], q[-1]
        m.quad((*a[:2], 29.7), (*b[:2], 29.7), b, a, EDGE)
    # Small mechanical housings in their surveyed positions.
    for x, y, z in ((-66.4, 56.3, 34.1), (-28.2, 59.7, 33.5), (6.5, 55.1, 34.3),
                    (-51, -52.6, 33.55), (-25.9, -52.9, 33.55), (-3.7, -52.8, 33.65)):
        base = crown(x, y) - .7
        m.box(x, y, base, 6.1, 2.7, z-base, PALE, bottom=False)
    if m.detail:
        # Drainage and snow rails, spaced by eye from the overhead photograph.
        for y in (-47, -39, -30, 2, 28, 38, 43):
            a, b = (y-SW[1])/(NW[1]-SW[1]), (y-SE[1])/(NE[1]-SE[1])
            x0, x1 = along(SW, NW, a)[0]+.8, along(SE, NE, b)[0]-.8
            path = [(x0+(x1-x0)*i/14, y) for i in range(15)]
            m.rail([(x, v, crown(x, v)+.1) for x, v in path], .13, "c6cacb", 4)


def end_line(x0):
    """The east or west rim section as (distance from the eave, height)."""
    s = station(x0)
    south = (s[3], s[4])
    k = hypot(1, s[2])
    top = s[1] - s[4]
    outer = [((top-d)*k, z) for d, z in TUCK + FALL[:-1]]
    for d in (5.4, 7, 9, 11, 14, 18, 24):
        x, y, _ = inward(s, d, 0)
        outer.append(((top-d)*k, crown(x, y)+.25))
    for i in range(1, 8):
        d = 24 + (top - 4.3 - 24)*i/7
        x, y, _ = inward(s, d, 0)
        outer.append(((top-d)*k, crown(x, y)+.25))
    outer += [(4.0*k, 29.75), (0, 29.75)]
    return south, (s[0], s[1]), outer, k


def rims(m):
    """Deep zinc hoods at each end. Fascia, underside and the wall inside it."""
    result = {}
    for name, x0, depth in (("east", NE[0], 4.2), ("west", NW[0], 2.25)):
        south, north, outer, k = end_line(x0)
        inner = []
        for i, p in enumerate(outer):
            a, b = outer[max(i-1, 0)], outer[min(i+1, len(outer)-1)]
            if i >= len(outer)-2:
                inner.append((p[0], 28.0))
                continue
            t = hypot(b[0]-a[0], b[1]-a[1])
            inner.append((p[0]-(b[1]-a[1])/t*1.7, p[1]+(b[0]-a[0])/t*1.7))
        inner[0] = (inner[0][0], 5.6)
        inner = inner[:-2] + [(4.3*k, 28.35), (0, 28)]
        east = name == "east"
        w = m.wall(south, north) if east else m.wall(north, south)
        size = w.length

        def at(p, out):
            return w.pt(p[0] if east else size-p[0], p[1], out)
        for i in range(len(outer)-1):
            a, b, c, d = outer[i], outer[i+1], inner[i+1], inner[i]
            f = [at(a, .02), at(b, .02), at(c, .02), at(d, .02)]
            g = [at(d, .02), at(c, .02), at(c, -depth-.1), at(d, -depth-.1)]
            if not east:
                f, g = f[::-1], g[::-1]
            m.quad(*f, EDGE)
            m.quad(*g, SOFFIT)
            if outer[i+1][1] > 24 and i < len(outer)-3:
                # Close the small rim that stands proud of the membrane.
                h = [at(b, .02), at(a, .02), at(a, -.5), at(b, -.5)]
                m.quad(*(h if east else h[::-1]), EDGE)
        # The wall plane lies back beneath the hood.
        k0 = 3.66 if east else 4.3
        wall = [(p[0], p[1]) for p in inner[:-1]] + [(k0, 0), (inner[0][0], 0)]
        wall = [(max(p[0], k0), p[1]) for p in wall]
        if not east:
            wall = [(size-s, z) for s, z in wall][::-1]
        slab(w, wall, SLATE, front=-depth, side=False)
        result[name] = w, depth, inner
    return result


def east(m, w, depth):
    o = -depth
    # Tall atrium glass. Its upper edge steps down beneath the club terrace.
    line = [(3.7, 25.0), (45.5, 25.0), (55.5, 19.9), (97, 19.9)]
    slab(w, [(3.7, 9.5), (97, 9.5), *line[::-1]], ATRIUM, o, o+.12)
    slab(w, band([(3.7, 26.0), (45.8, 26.0), (55.8, 20.9), (98, 20.9)], 1.0), FRAME, o, o+.62)
    slab(w, block(97, 9.5, 98, 20), FRAME, o, o+.62)
    slab(w, block(3.7, 8.7, 98, 9.5), FRAME, o, o+.7)
    slab(w, block(3.7, .3, 98, 8.7), SHOP, o, o+.12)
    slab(w, block(3.6, 0, 4.1, 28.2), FRAME, o-.5, o+.25)
    # The open club terrace sits in a projecting angular frame.
    slab(w, [(50.5, 26.5), (58.6, 22.4), (95, 22.4), (95, 26.5)], DARK, o, o+.35)
    slab(w, [(59.6, 22.4), (95, 22.4), (95, 23.6), (57.3, 23.6)], WARM if m.detail else DARK,
         o, o+.45, side=False)
    slab(w, [(47, 27.3), (57.6, 21.5), (96, 21.5), (96, 22.5), (58.1, 22.5), (49.4, 27.3)],
         FRAME, o, -.6)
    slab(w, block(47, 26.6, 96, 27.4), FRAME, o, -.55)
    slab(w, block(95, 22.4, 96, 26.7), FRAME, o, -.6)
    slab(w, block(70, 23.7, 95, 24.4), SILVER, o, -.65)
    slab(w, block(50.4, 26.25, 95, 26.5), GREEN, o, -.9)
    # Entrance canopies at surveyed positions, a little below the first band.
    for a, b in ((2.5, 28), (34, 70.8), (78, 90), (92, 99)):
        slab(w, block(a, 4.05, b, 4.55), CANOPY, o, 1.85 if a == 34 else .6)
        n = max(1, round((b-a)/16))
        for j in range(n):
            x, y = w.xy(a+(b-a)*(j+.5)/n, 2.4)
            m.light(x, y, 2.6, 7, "c98f52")
    if not m.detail:
        return
    for i in range(1, 8):
        z = 9.5 + i*1.94
        end = 97 if z < 19.8 else 45.5 + (25-z)*1.96
        w.panel((4.4+end)/2, z, end-4.4, .1, FRAME, o+.17)
    for i in range(1, 16):
        s = 4.4 + i*92.6/16
        top = float(np.interp(s, *zip(*line)))
        w.panel(s, 9.5, .13, top-9.5, FRAME, o+.2)
    for i in range(1, 38):
        w.panel(4.4+i*2.5, .3, .1, 8.4, SILVER, o+.18)
    # Door leaves below the main canopy.
    for i in range(15):
        w.panel(36+i*2.3, .3, 1.9, 2.75, WARM if i % 3 == 1 else DARK, o+.24)
    # Louvred plant level between the terrace and the hood.
    for s in range(50, 88, 6):
        slab(w, block(s, 28.4, s+4.8, 31.3), LOUVRE, o, o+.12, side=False)
        for j in range(3):
            w.panel(s+2.4, 29+j*.8, 4.8, .1, SLATE, o+.17)
    # Seams are broad enough to survive at street level.
    for z in (28, 32, 34):
        w.panel(60, z, 50, .07, SILVER, o+.06)


def west(m, w, depth):
    o = -depth
    size = w.length

    def n(s):
        return size-s
    # Pale metal field with a horizontal cap, dark clerestory above.
    slab(w, block(n(100), 6.4, n(4.35), 25.0), SILVER, o, o+.25)
    slab(w, block(n(100), 25.0, n(4.35), 25.8), PALE, o, o+.6)
    slab(w, block(n(114), 12, n(101), 25.8), ATRIUM, o, o+.18)
    slab(w, block(n(79), 21.2, n(62), 23.4), PANE, o, o+.36)
    if m.detail:
        for i in range(1, 7):
            w.panel(n(107.5), 12+i*2, 13, .1, FRAME, o+.24)
        for z in (10, 13, 16, 19, 22):
            w.panel(n(52), z, 95, .06, SLATE, o+.29)
        # Offset raised panels, a loose reading of the cladding rhythm.
        for i, (s, z) in enumerate(((92, 20), (84, 17.4), (74, 18.8), (68, 15.6), (58, 19.5),
                                   (54, 14.4), (45, 17), (38, 20.3), (30, 14.5), (90, 14.8))):
            slab(w, block(n(s), z, n(s)+6+i % 3*2, z+.85), PALE, o, o+.42)
        for s in (37, 43, 49, 69, 75, 81):
            slab(w, block(n(s), 28.2, n(s)+4.7, 31.5), LOUVRE, o, o+.12, side=False)


def south(m):
    """Metal and glass wall behind the braces, on a cream masonry base."""
    a, b = (-106.95, eave_y(-106.95)+4.4), (42.25, eave_y(42.25)+4.4)
    w = m.wall(a, b)
    size = w.length

    def s(x):
        return x-a[0]
    slab(w, block(0, 6.4, size, 28.1), SILVER, -.1, 0, side=False)
    # Three glazed bays, west of centre, plus the southeast atrium corner.
    slab(w, block(s(-54), 9.5, s(-6), 25), ATRIUM, 0, .12)
    slab(w, block(s(23), 9.5, size, 25), ATRIUM, 0, .12)
    slab(w, block(0, 25, size, 25.9), PALE, 0, .45)
    slab(w, block(0, 8.7, size+.6, 9.5), FRAME, 0, .7)
    for x in (-99, -86, -77, -62, 2.5, 15.5):
        slab(w, block(s(x)-.9, 9.8, s(x)+.9, 25), PANE, 0, .13)
    # The base runs forward to carry the brace feet.
    slab(w, block(-1.2, 0, s(23), 6.5), CREAM, 0, 2.1, side=STONE)
    slab(w, block(s(23), .3, size, 8.7), SHOP, 0, .12)
    slab(w, block(s(24), 4.05, size+.5, 4.5), CANOPY, 0, 2.6)
    for p, q in zip(NOTCH, NOTCH[1:]):
        foot = (p+q)/2
        base = w.pt(s(foot), 6.3, 1.3)
        w.box(s(foot), 0, 3.0, 1.3, 7.0, CREAM, out=2.3, top=STONE)
        for x, k in ((p, -.7), (q, .7)):
            tip = (x, eave_y(x)+1.7, 28.7)
            m.beam((base[0]+k, base[1]-.4, 6.8), tip, .62, STEEL, 4)
    if m.detail:
        for x0, x1 in ((-54, -6), (23, 42.2)):
            for i in range(1, 8):
                w.panel(s((x0+x1)/2), 9.5+i*1.94, x1-x0, .1, FRAME, .17)
            n = round((x1-x0)/6)
            for i in range(1, n):
                w.panel(s(x0+(x1-x0)*i/n), 9.5, .13, 15.5, FRAME, .2)
        for z in (12.5, 15.5, 18.5, 21.5):
            for x0, x1 in ((-106.8, -54.2), (-5.8, 22.8)):
                w.panel(s((x0+x1)/2), z, x1-x0, .06, SLATE, .05)
        for i in range(1, 8):
            w.panel(s(23)+i*2.4, .3, .1, 8.4, SILVER, .18)
        for i, x in enumerate(range(-103, 20, 8)):
            if min(abs(x-(p+q)/2) for p, q in zip(NOTCH, NOTCH[1:])) < 3.8:
                continue
            w.panel(s(x), .2, 4.4, 4.1, LOUVRE if i < 6 else DARK, 2.14)
            if i % 4 == 1:
                w.panel(s(x), 4.7, 2.2, .3, WARM, 2.16)


def annex(m):
    """Low west range. The five levels are distinct roofs in the lidar."""
    def part(x0, y0, x1, y1, z, tint, top="b9bbb8"):
        ring = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
        m.prism(ring, 0, z, tint, cap=top)
        return m.walls(ring)
    s = part(-139.1, -57.4, -106.6, -.5, 6.4, CREAM)
    part(-138.8, -.5, -105.6, 17, 9.2, SLATE)
    part(-125.7, 17, -112.4, 49, 9.15, SLATE)
    part(-112.4, 17, -105.2, 54.6, 13.9, SILVER)
    lobby = part(-138.2, 49, -112.4, 62.8, 12.1, SLATE)
    # Open service yard with a screen wall and two air handlers.
    m.box(-131.7, 33, 0, 12.2, 32, 3.2, "8e9290", bottom=False)
    m.box(-138.2, 33, 0, .7, 32, 10.1, SLATE, bottom=False)
    for y in (28.6, 37):
        m.box(-131.5, y, 3.2, 8.4, 7.4, 6.3, PALE, bottom=False)
        if m.detail:
            for x in (-133.4, -129.6):
                m.column(x, y, 9.5, 1.35, .5, LOUVRE, 12)
    # Northwest entrance: a glowing corner box over clear storefront glass.
    west_wall, north_wall = lobby[3], lobby[2]
    for w, a, b in ((west_wall, .3, 13.5), (north_wall, 11, north_wall.length-.3)):
        slab(w, block(a, 1.9, b, 6.0), SHOP, 0, .12)
        slab(w, block(a, 7.0, b, 11.7), curtain("4b7b82"), 0, .3)
        slab(w, block(a, 6.3, b, 7.0), CANOPY, 0, 2.2)
        if m.detail:
            n = round((b-a)/1.9)
            for i in range(1, n):
                w.panel(a+(b-a)*i/n, 7, .09, 4.7, FRAME, .35)
                w.panel(a+(b-a)*i/n, 1.9, .1, 4.1, SILVER, .18)
    m.light(-139.8, 56, 4.4, 7, "c98f52")
    m.light(-131, 65.6, 4.4, 7, "c98f52")
    if m.detail:
        w = s[3]
        for i in range(6):
            w.panel(5+i*8.6, .9, 4.4, 3.9, LOUVRE, .06)
        for i in range(7):
            w.box(.7+i*8.6, 0, .9, .3, 6.2, STONE, out=.15)
        for r, z in (([(-139.1, -57.4), (-106.6, -57.4), (-106.6, -.5), (-139.1, -.5)], 6.4),
                     ([(-138.2, 49), (-112.4, 49), (-112.4, 62.8), (-138.2, 62.8)], 12.1)):
            m.edge(r, z+.05, .2, PALE, 4)


def north_base(m):
    """Doors and pilasters in the brick plinth below the zinc curve."""
    if not m.detail:
        return
    for i in range(1, 25):
        x = -104 + i*6.9
        p, q = station(x-.35), station(x+.35)
        a, b = inward(q, 7.15, 0), inward(p, 7.15, 0)
        m.quad(a, b, (*b[:2], 5.55), (*a[:2], 5.55), STONE)
    for x, wide in ((-30, 4.2), (18, 4.2), (36, 2.4)):
        a, b = inward(station(x+wide/2), 7.1, .2), inward(station(x-wide/2), 7.1, .2)
        m.quad(a, b, (*b[:2], 3), (*a[:2], 3), DARK)
        m.quad((*a[:2], 3.2), (*b[:2], 3.2), (*b[:2], 3.6), (*a[:2], 3.6), WARM)


def build(m):
    roof(m)
    ends = rims(m)
    east(m, *ends["east"][:2])
    west(m, *ends["west"][:2])
    south(m)
    annex(m)
    north_base(m)
