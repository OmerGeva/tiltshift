"""St. James Building, Bruce Price's 1896 office block at Broadway and West 26th."""
from math import cos, sin, pi, hypot
import numpy as np
import mapbox_earcut as earcut
from art import ashlar, brick, glass, metal, window

# Local +Y faces West 26th Street, +X faces Broadway. Counterclockwise survey ring.
SW, NW, NE, SE = (-17.02, -14.45), (-17.02, 14.95), (16.85, 14.95), (26.91, -11.58)
COURT = [(3.24, -11.58), (3.24, -1.68), (-4.83, -1.68), (-4.83, -14.45)]
RING = [SE, NE, NW, SW, COURT[3], COURT[2], COURT[1], COURT[0]]
PLACE = dict(name="St. James Building · 1133 Broadway", at=[-73.98941, 40.74371],
             angle=-28.87, group="building", view=[3, 3, 37, 18.62, 52, 205],
             detail=86, replace=[RING])

TOP = 68.08                      # survey roof height, 223.35 ft
DECK = 67.3
BASE, STORY, CROWN = 10.2, 3.74, 47.6
ATTIC, FRIEZE = 61.3, 63.9
MARGIN = 1.5

STONE = ashlar("cbc6ba")
CREAM = ashlar("d8ccb4")
TRIM = "e0d6c1"
SHADE = "b9ac94"
RED = brick("88473c")
SIDE = brick("80574c")
COPPER = metal("4f8474")
COPPER_DARK = metal("355a50")
PANE = glass("41525c")
ROOM = window("8f8a78")
ROOF = "b9b6ad"


def pane(bay, floor, face):
    """Same scattered occupied rooms at either scale."""
    seed = (bay * 374761393 + floor * 668265263 + face * 982451653) & 0xffffffff
    seed = ((seed ^ (seed >> 13)) * 1274126177) & 0xffffffff
    return ROOM if (seed ^ (seed >> 16)) % 100 < 24 else PANE


def slab(w, s0, s1, z0, z1, paint, out=0., back=-.35, ends=True, caps=False):
    """Front skin with only the returns that can be seen."""
    m = w.model
    m.quad(w.pt(s0, z0, out), w.pt(s1, z0, out), w.pt(s1, z1, out), w.pt(s0, z1, out), paint)
    if ends:
        m.quad(w.pt(s0, z0, back), w.pt(s0, z0, out), w.pt(s0, z1, out), w.pt(s0, z1, back), paint)
        m.quad(w.pt(s1, z0, out), w.pt(s1, z0, back), w.pt(s1, z1, back), w.pt(s1, z1, out), paint)
    if caps:
        m.quad(w.pt(s0, z1, out), w.pt(s1, z1, out), w.pt(s1, z1, back), w.pt(s0, z1, back), paint)
        m.quad(w.pt(s0, z0, back), w.pt(s1, z0, back), w.pt(s1, z0, out), w.pt(s0, z0, out), paint)


def opening(s, half, sill, spring, n):
    """Arched hole, counterclockwise in wall coordinates."""
    return [(s - half, sill), (s + half, sill)] + [
        (s + half * cos(pi * i / n), spring + half * sin(pi * i / n)) for i in range(n + 1)]


def pierced(w, s0, s1, z0, z1, holes, paint, depth, reveal=None):
    """One wall face with true openings and their reveals."""
    m = w.model
    pts = [(s0, z0), (s1, z0), (s1, z1), (s0, z1)]
    ends = [4]
    for h in holes:
        pts += h
        ends.append(len(pts))
    tri = earcut.triangulate_float64(np.array(pts, float), np.array(ends, np.uint32))
    for a, b, c in tri.reshape(-1, 3):
        p, q, r = pts[a], pts[b], pts[c]
        if (q[0]-p[0])*(r[1]-p[1]) - (q[1]-p[1])*(r[0]-p[0]) < 0:
            q, r = r, q
        m.tri(w.pt(*p), w.pt(*q), w.pt(*r), paint)
    for h in holes:
        for p, q in zip(h, h[1:] + h[:1]):
            if hypot(p[0]-q[0], p[1]-q[1]) > 1e-6:
                m.quad(w.pt(*p), w.pt(*p, -depth), w.pt(*q, -depth), w.pt(*q), reveal or paint)


def annulus(w, s, z, r0, r1, a0, a1, n, paint, out):
    def at(i, r):
        a = a0 + (a1 - a0) * i / n
        return w.pt(s + r * cos(a), z + r * sin(a), out)
    for i in range(n):
        w.model.quad(at(i, r0), at(i, r1), at(i+1, r1), at(i+1, r0), paint)


def base(m, w, n, face):
    """Rusticated two-story limestone base, with blank shop fascias."""
    pitch = (w.length - 2 * MARGIN) / n
    arc = 8 if m.detail else 4
    holes, shops = [], []
    for bay in range(n):
        s = MARGIN + (bay + .5) * pitch
        if face == 0 and bay == 2:
            holes.append(opening(s, 1.6, .06, 4.1, arc + 2))
            holes.append([(s + 1.02*cos(2*pi*i/(2*arc)), 8.15 + 1.02*sin(2*pi*i/(2*arc)))
                          for i in range(2*arc)])
        else:
            if face == 1 and bay == n - 1:
                holes.append(opening(s, 1.35, .06, 2.9, arc))
            else:
                shops.append(s)
                half = pitch / 2 - .42
                holes.append([(s-half, .06), (s+half, .06), (s+half, 5.45), (s-half, 5.45)])
            for side in (-1, 1):
                holes.append(opening(s + side * .95, .66, 6.55, 8.25, arc))
    pierced(w, 0, w.length, 0, BASE, holes, STONE, .42)
    # Dark ground-floor plane sits inside the openings.
    w.panel(w.length/2, 0, w.length - 2*MARGIN, 5.75, glass("33403f"), -.42)
    for bay in range(n):
        s = MARGIN + (bay + .5) * pitch
        if face == 0 and bay == 2:
            w.panel(s, 6.9, 2.5, 2.5, PANE, -.42)
            annulus(w, s, 8.15, 1.02, 1.36, 0, 2*pi, 2*arc, TRIM, .1)
            w.box(s, 6.45, 3.9, .5, .24, TRIM, out=.12)
            annulus(w, s, 4.1, 1.6, 1.98, 0, pi, arc + 2, TRIM, .1)
            for side in (-1, 1):
                w.panel(s + side*1.79, 0, .38, 4.1, TRIM, .1)
                if m.detail:
                    w.box(s + side*1.6, 6.69, .34, .3, 2.65, TRIM, out=.12)
            w.panel(s, .1, 2.1, 2.7, window("8b7a55"), -.38)
            if m.detail:
                w.box(s, 2.85, 3.1, .2, .3, TRIM, out=-.34)
                w.box(s, 5.6, .5, .5, .82, TRIM, out=.14)
                w.panel(s, 5.72, 3.5, .62, TRIM, .06)
                w.box(s, 9.1, .55, .5, .8, TRIM, out=.16)
                for x in (-1.05, 0, 1.05):
                    w.panel(s + x, .1, .07, 2.7, metal("8c7548"), -.34)
            continue
        for side in (-1, 1):
            w.panel(s + side*.95, 6.5, 1.36, 2.45, pane(2*bay + (side > 0), 1, face), -.42)
            if m.detail:
                w.panel(s + side*.95, 7.55, 1.32, .09, metal("4b4a45"), -.38)
        if m.detail:
            w.box(s, 6.32, 3.45, .3, .2, TRIM, out=.06)
            w.box(s, 7.95, .42, .3, .34, TRIM)
            for side in (-1, 1):
                w.box(s + side*.95, 8.95, .3, .3, .5, TRIM, out=.03)
            if bay and not (face == 0 and bay in (2, 3)):
                w.panel(s - pitch/2, 6.9, .5, 1.75, TRIM, .05)
    for i, s in enumerate(shops):
        wide = pitch - .84
        w.panel(s, 3.75, wide, 1.7, metal("aeb1a9"), -.3)
        w.box(s, 3.05, wide + .1, .5, .7, metal("494136"), out=.06)
        if i % 3 != 1:
            w.panel(s, .55, wide * .55, 2.2, ROOM, -.38)
        if m.detail:
            for k in (-1, 0, 1):
                w.panel(s + k*wide/3.1, .1, .09, 2.95, metal("6c6860"), -.32)
                w.panel(s + k*wide/3.1, 3.75, .09, 1.7, metal("d2d2c8"), -.26)
            w.box(s, 5.3, wide, .3, .15, metal("d2d2c8"), out=-.12)
    if m.detail:
        # Channelled joints on corner and party piers.
        joints = [MARGIN/2 + .16, w.length - MARGIN/2 - .16]
        for s in joints:
            for k in range(13):
                w.panel(s, .95 + k*.68, 1.25, .055, SHADE, .02)
    if m.detail:
        w.box(w.length/2, 9.55, w.length, .36, .25, SHADE, out=.1)
        for i in range(2*n + 1):
            w.box(MARGIN + i*pitch/2, 10.05, .34, .4, .42, TRIM, out=.58)
    w.box(w.length/2, 9.8, w.length + .5, 1.1, .34, STONE, out=.1)


def shaft(m, w, n, face):
    """Ten brick stories. Piers and spandrels stand forward of the sash."""
    pitch = (w.length - 2 * MARGIN) / n
    length = w.length
    for s0, s1 in ((0, MARGIN), (length - MARGIN, length)):
        slab(w, s0, s1, BASE, CROWN, CREAM, ends=False)
    # Sash plane backing also closes every joint.
    w.panel(length/2, BASE, length - 2*MARGIN, CROWN - BASE, RED, -.35)
    centers = [MARGIN + (b + .5)*pitch for b in range(n)]
    left = [MARGIN] + [s + 1.62 for s in centers]
    right = [s - 1.62 for s in centers] + [length - MARGIN]
    for a, b in zip(left, right):
        slab(w, a, b, BASE, CROWN, RED)
    for s in centers:
        slab(w, s - .28, s + .28, BASE, CROWN, RED, out=-.06)
    for floor in range(10):
        z = BASE + floor*STORY
        sill = z + (.42 if floor == 0 else 1.32)
        head = z + STORY - .12
        slab(w, MARGIN, length - MARGIN, z - .12, sill, RED, out=-.03, ends=False, caps=m.detail)
        for bay, s in enumerate(centers):
            for side in (0, 1):
                x = s + (side - .5)*1.9
                w.panel(x, sill, 1.34, head - sill, pane(2*bay + side, floor + 2, face), -.3)
                if m.detail:
                    w.panel(x, (sill + head)/2 - .05, 1.34, .1, metal("57524a"), -.26)
            if floor:
                w.panel(s, z + .32, 3.24, .6, TRIM, .035)
                if m.detail:
                    w.panel(s, z + .42, 2.9, .4, CREAM, .05)
                    w.box(s, z + .4, .42, .16, .44, SHADE, out=.06)
        if floor:
            for low, high in ((.02, .22), (1.08, 1.32)):
                if m.detail:
                    w.box(length/2, z + low, length, .24, high - low, TRIM)
                else:
                    w.panel(length/2, z + low, length, high - low, TRIM, .06)
        if m.detail:
            for k in range(3):
                q = sill + .55 + k*.6
                for a, b in zip(left, right):
                    w.panel((a+b)/2, q, b - a, .06, brick("5c2f29"), .015)
            for k in range(5):
                q = z + .08 + k*STORY/5
                for x, sign in ((MARGIN, 1), (length - MARGIN, -1)):
                    w.panel(x + sign*.21, q, .46, .39, CREAM, .04)
                for x in (MARGIN/2, length - MARGIN/2):
                    w.panel(x, q + .42, MARGIN, .055, SHADE, .02)
    w.box(length/2, BASE + 9*STORY + .22, length, .46, .86, TRIM)
    w.box(length/2, CROWN - .5, length + .4, 1.0, .34, SHADE, out=.1)
    w.box(length/2, CROWN - .16, length + .8, 1.7, .4, TRIM, out=.1)
    for i in range(n + 1):
        if not m.detail:
            w.panel(MARGIN + i*pitch, CROWN - 1.75, .62, 1.6, TRIM, .7)
        else:
            w.box(MARGIN + i*pitch, CROWN - 1.75, .62, .7, 1.6, TRIM, out=.35)
            w.box(MARGIN + i*pitch, CROWN + .24, .55, .6, .62, SHADE, out=.7)


def arcade(m, w, n, face):
    """Banded columns, arches and pedimented oriels below the attic."""
    pitch = (w.length - 2 * MARGIN) / n
    low, spring, r = CROWN + .24, 57.75, 1.9
    arc = 10 if m.detail else 5
    centers = [MARGIN + (b + .5)*pitch for b in range(n)]
    pierced(w, 0, w.length, low, FRIEZE,
            [opening(s, r, low + .15, spring, arc) for s in centers], CREAM, .85)
    for bay, s in enumerate(centers):
        w.panel(s, low, 2*r + .1, spring + r - low + .05, SHADE, -.85)
        annulus(w, s, spring, r, r + .4, 0, pi, arc, TRIM, .14)
        if m.detail:
            w.box(s, spring + r - .1, .55, .75, 1.05, TRIM, out=.2)
        else:
            w.panel(s, spring + r - .1, .55, 1.05, TRIM, .2)
        plan = [(-1.62, -.85), (-.86, .12), (.86, .12), (1.62, -.85)]
        head = 56.1
        for k, ((a, o), (b, q)) in enumerate(zip(plan, plan[1:])):
            side = m.wall(w.xy(s + a, o), w.xy(s + b, q))
            side.panel(side.length/2, low + .15, side.length, head - low - .15, CREAM, 0)
            wide = 1.12 if k == 1 else .66
            for f, z in enumerate((low + .75, low + 4.95)):
                if k != 1 and not m.detail:
                    side.panel(side.length/2, z, wide, 2.55, PANE, .04)
                    continue
                room = pane(2*bay + (k > 1), 12 + f, face) if k == 1 else PANE
                side.panel(side.length/2, z, wide, 2.55, room, .04)
                if m.detail:
                    side.panel(side.length/2, z + 1.25, wide, .09, metal("57524a"), .07)
            if k == 1 or m.detail:
                side.panel(side.length/2, low + 3.72, wide, .75, RED, .04)
            if m.detail:
                for z in (low + 3.4, low + 4.6):
                    side.box(side.length/2, z, side.length, .2, .2, TRIM)
        m.cap([w.xy(s + a, o) for a, o in plan], head, TRIM)
        w.box(s, head, 2.5, .95, .28, TRIM, out=-.2)
        # Small pediment, open behind.
        a, b, c = w.pt(s-1.2, head+.28, .2), w.pt(s+1.2, head+.28, .2), w.pt(s, head+1.05, .2)
        d, e, f = w.pt(s-1.2, head+.28, -.85), w.pt(s+1.2, head+.28, -.85), w.pt(s, head+1.05, -.85)
        m.tri(a, b, c, TRIM)
        m.quad(b, e, f, c, SHADE)
        m.quad(d, a, c, f, SHADE)
        for x, wide, high in ((-1.08, .72, 1.35), (0, .95, 1.85), (1.08, .72, 1.35)):
            w.panel(s + x, 57.35, wide, high, PANE, -.8)
    for i in range(n + 1):
        s = MARGIN + i*pitch
        x, y = w.xy(s, .02)
        sides = 10 if m.detail else 5
        if not m.detail:
            m.column(x, y, low, .56, spring - low, TRIM, sides, cap=False)
            continue
        w.box(s, low, 1.12, 1.1, .85, TRIM, out=.08)
        m.column(x, y, low + .85, .5, 57.05 - low - .85, TRIM, sides, cap=False)
        w.box(s, 57.05, 1.2, 1.1, .7, TRIM, out=.08)
        if m.detail:
            for k in range(4):
                m.column(x, y, low + 1.5 + k*1.75, .58, .55, CREAM, sides, cap=TRIM)
            if 0 < i < n:
                w.box(s, 60.05, .62, .22, .62, SHADE)
    if m.detail:
        for s in (.62, w.length - .62):
            for k in range(20):
                w.panel(s, low + .6 + k*.78, 1.05, .06, SHADE, .025)
    # Low attic windows between cream piers.
    w.box(w.length/2, 61.35, w.length, .3, .22, TRIM)
    for i in range(2*n):
        s = MARGIN + (i + .5)*pitch/2
        w.panel(s, 61.75, 1.42, 1.6, pane(i, 15, face), .03)
        if m.detail:
            w.panel(s, 61.75, .08, 1.6, metal("57524a"), .06)


def meet(p, u, q, v):
    d = u[0]*v[1] - u[1]*v[0]
    t = ((q[0]-p[0])*v[1] - (q[1]-p[1])*v[0]) / d
    return p[0] + u[0]*t, p[1] + u[1]*t


def cornice(m):
    """Copper frieze and deep eave around the two street fronts only."""
    ux, uy = NE[0]-SE[0], NE[1]-SE[1]
    k = hypot(ux, uy)
    nx, ny = uy/k, -ux/k

    def corners(o, end):
        p = (SE[0] + nx*o, SE[1] + ny*o)
        return [meet(p, (ux, uy), (0, SE[1]-end), (1, 0)),
                meet(p, (ux, uy), (0, NE[1]+o), (1, 0)), (NW[0]-end, NW[1]+o)]

    def strip(o, end, z0, z1, paint, cap=False, bottom=False):
        ring = corners(o, end) + corners(-1.1, end)[::-1]
        m.prism(ring, z0, z1, paint, cap=cap, bottom=bottom)
    strip(.12, .02, FRIEZE, 65.6, COPPER_DARK)
    strip(.3, .1, 63.8, 64.2, COPPER, COPPER, True)
    strip(.65, .25, 65.35, 65.95, COPPER, COPPER, True)
    strip(1.55, .35, 66.35, 67.35, COPPER_DARK, COPPER, True)
    strip(1.8, .4, 67.35, TOP, COPPER, "a3aaa0", True)
    strip(1.15, .3, 65.95, 66.35, COPPER_DARK, False, True)
    if m.detail:
        for w, n in ((m.wall(SE, NE), 30), (m.wall(NE, NW), 36)):
            for i in range(n):
                w.box((i + .5)*w.length/n, 65.98, .34, .5, .37, COPPER, out=1.2)
            for i in range(n//2):
                w.panel((i + .5)*w.length/(n//2), 64.45, 1.2, .5, COPPER, .15)


def lot_walls(m):
    """Exposed party walls and the light court, plainer than the street fronts."""
    walls = [(NW, SW, 6, 0), (SW, COURT[3], 2, 1), (COURT[3], COURT[2], 3, 2),
             (COURT[2], COURT[1], 2, 3), (COURT[1], COURT[0], 2, 4), (COURT[0], SE, 5, 5)]
    for a, b, n, face in walls:
        w = m.wall(a, b)
        w.panel(w.length/2, 0, w.length, TOP, SIDE, 0)
        if face == 5:
            w.panel(w.length/2, 0, w.length, 23.5, "a9a8a2", .03)
        usable = w.length - 3.2 if face in (0, 5) else w.length
        shift = 3.2 if face == 0 else 0
        for floor in range(16):
            z = 1.6 + floor*4.15 if floor < 2 else BASE + 1.1 + (floor-2)*STORY*1.055
            if floor < (6 if face in (0, 1) else 2):
                continue        # masked by the adjoining low structures
            for i in range(n):
                s = shift + usable*(i + .5)/n
                w.panel(s, z, 1.25, 2.05, pane(i*2, floor, face + 2), .07)
                if m.detail:
                    w.panel(s, z - .16, 1.5, .16, TRIM, .08)
                    w.panel(s, z + .98, 1.25, .08, metal("57524a"), .1)
        if face in (0, 5):
            s = .7 if face == 0 else w.length - .7
            w.panel(s, 0 if face == 0 else 10.2, 1.4, TOP - (0 if face == 0 else 10.2), CREAM, .05)
            if m.detail:
                inward = 1 if face == 0 else -1
                for k in range(38):
                    w.panel(s + inward*.88, 10.8 + k*1.5, .42, .74, CREAM, .05)
                for i in range(n):        # relieving arches near the roof
                    x = shift + usable*(i + .5)/n
                    annulus(w, x, 64.05, .95, 1.25, 0, pi, 6, brick("9b6354"), .06)


def monitor(m, x, y, wide, deep, turn=0):
    """Sloping skylight beside the parapet."""
    c, s = cos(turn), sin(turn)
    p = [(x + u*c - v*s, y + u*s + v*c) for u, v in
         ((-wide/2, -deep/2), (wide/2, -deep/2), (wide/2, deep/2), (-wide/2, deep/2))]
    z = [DECK + .35, DECK + .35, DECK + 1.25, DECK + 1.25]
    for i in range(4) if m.detail else (2,):
        j = (i + 1) % 4
        m.quad((*p[i], DECK), (*p[j], DECK), (*p[j], z[j]), (*p[i], z[i]),
               glass("56666b") if i == 2 else "a7a59d")
    m.quad(*[(*q, h) for q, h in zip(p, z)], "bdbcb5")


def roof(m):
    m.cap(RING, DECK, ROOF)
    for a, b in ((NW, SW), (SW, COURT[3]), (COURT[3], COURT[2]),
                 (COURT[2], COURT[1]), (COURT[1], COURT[0]), (COURT[0], SE)):
        w = m.wall(a, b)
        # Inner parapet face, seen across the roof.
        m.quad(w.pt(w.length, DECK, -.4), w.pt(0, DECK, -.4),
               w.pt(0, TOP, -.4), w.pt(w.length, TOP, -.4), "9a958b")
        w.box(w.length/2, TOP - .1, w.length, .5, .18, "aaa499", out=-.2)
    # Penthouse, lift bulkheads and tanks. Heights are visual estimates.
    m.box(8.4, -3.0, DECK, 8.4, 9.2, 4.2, "aaa69b", top="b5b3ab")
    m.box(-7.6, 3.1, DECK, 6.2, 5.6, 3.6, "a39a8c", top="a9a7a0")
    m.box(4.3, 6.3, DECK, 15.5, 2.9, 2.7, "96958e", top="8f918e")
    for x, y, r, h, paint, cap in ((1.7, 1.0, 1.55, 3.6, metal("b9bcba"), metal("c8cac6")),
                                    (-1.5, 4.0, 1.45, 3.5, "5d5148", metal("575a59"))):
        m.box(x, y, DECK, 2.1, 2.1, 2.6, metal("5e605c"), top=False)
        n = 14 if m.detail else 8
        m.column(x, y, DECK + 2.6, r, h, paint, n, cap=False)
        m.column(x, y, DECK + 2.6 + h, r + .12, .95, cap, n, upper=0)
    for x in (-13.2, -9.0, -4.0, 0.2, 4.4, 8.6, 12.8):
        monitor(m, x, 11.4, 1.9, 2.1)
    lean = -np.arctan2(NE[0]-SE[0], NE[1]-SE[1])
    for y in (7.4, 3.4, -.6, -4.6, -8.2):
        x = SE[0] + (NE[0]-SE[0])*(y-SE[1])/(NE[1]-SE[1]) - 4.0
        monitor(m, x, y, 2.0, 2.1, lean - pi/2)
    for y in (6.6, 2.4, -2.0, -6.4, -10.8):
        monitor(m, -14.5, y, 2.0, 2.0, pi/2)
    for y in (-3.6, -7.6, -11.6):
        monitor(m, -6.9, y, 2.0, 1.9, -pi/2)
    for x in (5.4, 8.0, 10.6, 13.2):
        monitor(m, x, -9.5, 2.0, 1.9, pi)
    if m.detail:
        for k in range(8):
            m.box(-2.4 + k*1.9, 6.3, DECK + 2.7, .16, 2.9, .22, metal("bfc0bb"))
        m.box(13.4, 2.9, DECK, 1.6, 1.4, 1.5, metal("a5a8a5"))
        m.box(-8.6, 7.6, DECK, 2.4, 1.6, 1.6, metal("8f938f"))
        m.box(9.2, -4.0, DECK + 4.2, 1.1, 1.1, .7, metal("c4c5c0"))
        m.beam((-3.6, 1.5, DECK), (-3.6, 1.5, DECK + 5.4), .22, metal("6d5548"), 6)


def build(m):
    for face, (a, b, n) in enumerate(((SE, NE, 5), (NE, NW, 6))):
        w = m.wall(a, b)
        base(m, w, n, face)
        shaft(m, w, n, face)
        arcade(m, w, n, face)
    cornice(m)
    lot_walls(m)
    roof(m)
