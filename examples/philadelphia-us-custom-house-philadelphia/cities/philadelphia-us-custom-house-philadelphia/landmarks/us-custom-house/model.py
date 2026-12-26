"""U.S. Custom House, 200 Chestnut Street, Philadelphia.

Local -Y is the Chestnut Street front (true north), +X is American Street.
"""
from math import cos, sin, pi, tau
from art import (ashlar, brick, ceramic, glass, metal, pavers, standing_seam,
                 warm, washed, window, rectangle)

BASE, WING, FRONT, SIDE = 41.3, 40.9, 43.2, 42.35
PLACE = dict(name="U.S. Custom House", at=[-75.14476955, 39.9479682],
             group="attraction", angle=170.4, view=[0, 0, 34, 18.0, 60, 212],
             detail=54,
             replace=[[(-41.3, -41.3), (-10.4, -41.3), (-10.4, -43.2), (10.4, -43.2),
                       (10.4, -41.3), (41.3, -41.3), (41.3, 41.3), (26, 41.3), (26, 44.5),
                       (-26, 44.5), (-26, 41.3), (-41.3, 41.3)]],
             lot=dict(ground=[-42.9, -46, 42.9, 44.75], surface="plaza"))

STONE = ashlar("d5c9b5")
TRIM = ashlar("e3d9c6")
SHADE = ashlar("b9ac97")
GRANITE = ashlar("a9a59d")
BRICK = brick("724a40")
WHITE = ceramic("ece7db")
CREAM = ceramic("d9d2c3")
PANE = glass("4d5e69")
DARK = metal("4a4a47")
FRAME = washed("cfc8b4")
ALUMINUM = metal("aeb1ae")
GRAVEL = pavers("bdb8ac")
ROOF = pavers("cbc7bd")
SEDUM = pavers("5e5646")
LIT = (warm("9d9f94"), warm("8f958f"), warm("a5a393"))
GRILLE = window("75664c")


def turn(k, x, y):
    """Quarter turns take the Chestnut side to each other side."""
    return ((x, y), (-y, x), (-x, -y), (y, -x))[k]


def square(k, w, s, e, n):
    return [turn(k, *p) for p in ((w, s), (e, s), (e, n), (w, n))]


def offset(ring, d):
    """Move every edge of a counterclockwise outline outward by d."""
    out = []
    for (ax, ay), (bx, by), (cx, cy) in zip(ring[-1:]+ring[:-1], ring, ring[1:]+ring[:1]):
        l, r = ((bx-ax)**2+(by-ay)**2)**.5, ((cx-bx)**2+(cy-by)**2)**.5
        ux, uy, vx, vy = (by-ay)/l, (ax-bx)/l, (cy-by)/r, (bx-cx)/r
        k = d/(1+ux*vx+uy*vy)
        out.append((bx+k*(ux+vx), by+k*(uy+vy)))
    return out


def tier(m, ring, z, roof, top, tint, floor=ROOF, coping=None, thick=.5, holes=()):
    """Walls with a real parapet around a lower roof."""
    inner = offset(ring, -thick)
    m.sides(ring, z, ring, top, tint)
    m.cap(ring, top, coping or tint, holes=[inner[::-1]])
    m.sides(inner[::-1], roof, inner[::-1], top, tint)
    m.cap(inner, roof, floor, holes=holes)


def course(m, ring, z, h, d, tint):
    wide = offset(ring, d)
    m.sides(wide, z, wide, z+h, tint)
    m.cap(wide, z+h, tint, holes=[ring[::-1]])
    m.cap(wide[::-1], z, tint, holes=[ring])


def clad(m, f, s, z, w, depth, h, tint, out=0):
    """A block against a wall. Its buried back and underside are left out."""
    a, b = s-w/2, s+w/2
    p, q = out+depth/2, out-depth/2
    plan = [f.xy(a, q), f.xy(a, p), f.xy(b, p), f.xy(b, q)]
    for u, v in zip(plan, plan[1:]):
        m.quad((*u, z), (*v, z), (*v, z+h), (*u, z+h), tint)
    m.quad(*[(*u, z+h) for u in plan], tint)
    if m.detail:
        m.quad(*[(*u, z) for u in plan[::-1]], tint)


def occupied(*key):
    n = 17
    for v in key:
        n = (n*31+int(v)*47+11) % 1009
    return LIT[n % 3] if n % 100 < 15 else None


def sash(m, f, s, z, w, h, key, out=0):
    """A double-hung window in a pale surround."""
    pane = occupied(*key) or PANE
    if m.detail:
        f.panel(s, z-.24, w+.34, h+.42, TRIM, out+.04)
    f.panel(s, z, w, h, pane, out+.08)
    if m.detail:
        f.panel(s, z+h*.48, w, .09, FRAME, out+.11)
        f.panel(s, z, .07, h, FRAME, out+.11)


def arched(m, f, s, z, w, h, key, out=0):
    if m.detail:
        f.arch(s, z-.12, w+.44, h+.34, TRIM, out+.04, 8)
    pane = occupied(*key) or PANE
    if not m.detail:
        f.panel(s, z, w, h-.12*w, pane, out+.08)
    else:
        f.arch(s, z, w, h, pane, out+.08, 8)
        f.panel(s, z+h-w/2, w, .1, FRAME, out+.11)
        for t in (-w/6, w/6):
            f.panel(s+t, z, .08, h-w/2, FRAME, out+.11)


def tall(m, f, s, w, key, out=0, jamb=.32, z=8.05, h=6.75):
    """Two office floors share one opening with a cast panel between them."""
    if jamb:
        f.panel(s, z-.12, w+2*jamb, h+.62, BRICK, out+.03)
    if m.detail:
        f.panel(s, z, w, h, FRAME, out+.06)
        f.panel(s, z+3.0, w*.93, .95, washed("9b998c"), out+.09)
    for i, (u, v) in enumerate(((.5, 2.35), (4.1, 2.5))):
        pane = occupied(*key, i) or PANE
        if m.detail:
            for t in (-1, 0, 1):
                f.panel(s+t*w*.323, z+u, w*.27, v, pane, out+.09)
        else:
            f.panel(s, z+u, w*.93, v, pane, out+.1)


def base_ring():
    ring = []
    for k in range(4):
        p = (FRONT if k in (0, 2) else SIDE)-.7
        for x, y in ((-BASE, -BASE), (-32.5, -BASE), (-32.5, -WING), (-10.4, -WING),
                     (-10.4, -p), (10.4, -p), (10.4, -WING), (32.5, -WING), (32.5, -BASE)):
            ring.append(turn(k, x, y))
    return ring


def base(m):
    ring = base_ring()
    courts = [[(s*a, b) for a, b in ((10.9, -10.9), (16.6, -10.9), (16.6, -24.1), (10.9, -24.1))]
              for s in (1, -1)]
    # Two light courts flank the Chestnut arm, stepping down toward the street.
    holes = [courts[0], courts[1][::-1]]
    tier(m, ring, 0, 17.1, 17.95, STONE, GRAVEL, TRIM, .7, holes)
    for s in (1, -1):
        for a, b, z in ((-18.3, -10.9, 12.4), (-24.1, -18.3, 7.8)):
            w, e = sorted((s*10.9, s*16.6))
            hole = rectangle((w+e)/2, (a+b)/2, e-w, b-a)
            m.cap(hole, z, ROOF)
            m.sides(hole[::-1], z, hole[::-1], 17.1, brick("a5816f"))
    if m.detail:
        course(m, ring, 15.95, .42, .38, TRIM)
        course(m, ring, 7.3, .32, .16, TRIM)
        course(m, ring, 0, 1.05, .1, GRANITE)
    for k in range(4):
        wing(m, k)
        pavilion(m, k)
    south_terrace(m)
    pads(m)


def wing(m, k):
    for side in (0, 1):
        a, b = ((-32.5, -10.4), (10.4, 32.5))[side]
        f = m.wall(turn(k, a, -WING), turn(k, b, -WING))
        pitch = f.length/6
        for i in range(6):
            s = pitch*(i+.5)
            tall(m, f, s, 1.95, (k, side, i, 3))
            if m.detail:
                f.panel(s, 16.72, 2.5, .8, BRICK, .04)
            if k != 2 or abs(a+s) > 26:
                arched(m, f, s, 2.0, 1.65, 3.45, (k, side, i, 5))
                if m.detail and k != 2:
                    f.panel(s, .3, 1.05, .6, DARK, .13)
            if i and m.detail:
                f.box(pitch*i, 7.62, .98, .5, 8.33, TRIM, .02)
                for t in (-.27, 0, .27):
                    f.panel(pitch*i+t, 8.1, .09, 7.1, SHADE, .3)
        if not m.detail:
            f.panel(f.length/2, 16.72, f.length-1.2, .8, BRICK, .04)
        a, b = ((-BASE, -32.5), (32.5, BASE))[side]
        f = m.wall(turn(k, a, -BASE), turn(k, b, -BASE))
        s = f.length/2
        tall(m, f, s, 2.6, (k, side, 7), jamb=.45)
        arched(m, f, s, 2.0, 2.1, 3.7, (k, side, 9))
        if m.detail:
            f.panel(s, 16.65, 3.1, .85, SHADE, .04)


def pavilion(m, k):
    p = FRONT if k in (0, 2) else SIDE

    def slab(x, z, w, h, tint=STONE, depth=.7, front=0.):
        face = m.wall(turn(k, -10.4, -p), turn(k, 10.4, -p))
        if z > 16.4:
            m.box(*turn(k, x, -p-front+depth/2), z, w, depth, h, tint, k*pi/2, bottom=False)
        else:
            clad(m, face, 10.4+x, z, w, depth, h, tint, front-depth/2)

    slab(0, 0, 20.8, 7.62)
    for x in (-8.75, 8.75):
        slab(x, 7.62, 3.3, 8.33)
    for x in (-6.3, -2.1, 2.1, 6.3):
        slab(x, 7.62, 1.28, 8.33, TRIM, .66)
    slab(0, 15.95, 20.8, .55, TRIM, 1.15, .45)
    # The crown is stepped. Its inscription field and round seal stay blank.
    for w, top in ((20.8, 18.35), (13.6, 19.05), (5.6, 19.62)):
        slab(0, 16.5, w, top-16.5, STONE, .95+w*.002, .02 if w < 7 else 0)
    f = m.wall(turn(k, -10.4, -p), turn(k, 10.4, -p))
    c = f.length/2
    f.panel(c, 16.85, 12.6, 1.55, TRIM, .04)
    for x in (-4.2, 0, 4.2):
        tall(m, f, c+x, 2.45, (k, x*5, 4), out=-.68, jamb=0, h=7.1)
    if m.detail:
        for x in (-6.3, -2.1, 2.1, 6.3):
            for t in (-.4, -.13, .13, .4):
                f.panel(c+x+t, 8.0, .1, 7.5, SHADE, .02)
        slab(0, 7.3, 21.1, .34, TRIM, .9, .17)
        disk = [f.pt(c+1.02*cos(tau*i/16), 17.62+1.02*sin(tau*i/16), .09) for i in range(16)]
        for i in range(1, 15):
            m.tri(disk[0], disk[i], disk[i+1], SHADE)
    if k == 2:
        return
    for x in (-4.2, 0, 4.2):
        if k:
            arched(m, f, c+x, 2, 2, 3.8, (k, x*5, 6))
            continue
        if m.detail:
            f.arch(c+x, .9, 2.9, 5.35, TRIM, .05, 10)
        f.arch(c+x, .9, 2.1, 4.75, metal("6d6b63"), .09, 10 if m.detail else 4)
        for t in (-.47, .47):
            f.panel(c+x+t, .95, .82, 2.5, warm("b5a07a") if x else glass("5b6462"), .13)
        if m.detail:
            f.panel(c+x, 3.55, 2.1, .3, ALUMINUM, .14)
            for t in (-.95, 0, .95):
                f.panel(c+x+t, .92, .1, 2.65, ALUMINUM, .16)
            f.box(c+x, 6.1, .7, .3, .85, SHADE, .12)
    if k == 0:
        for i in range(5 if m.detail else 1):
            depth = 3.1-i*.4 if m.detail else 2.3
            m.box(0, -p-depth/2, .18*i, 15.4-i*.4, depth, .18 if m.detail else .9, GRANITE)
        for x in (-8.75, 8.75):
            m.box(x, -p-1.1, 0, 1.5, 1.5, 1.5, GRANITE)
            m.column(x, -p-1.1, 1.5, .52, 2.75, window("8f8b7d"), 8 if m.detail else 4, cap=False)
            m.column(x, -p-1.1, 4.25, .6, .55, ALUMINUM, 8 if m.detail else 4, .16)
            m.light(x, -p-1.1, 3, 5.5, "ffd39a")
            if m.detail:
                for i in range(8):
                    q = (x+.55*cos(tau*i/8), -p-1.1+.55*sin(tau*i/8))
                    m.beam((*q, 1.5), (*q, 4.35), .055, ALUMINUM, 3)
        if m.detail:
            for x in (-6.3, -2.1, 2.1, 6.3):
                m.beam((x, -p-2.9, 1.05), (x, -p-.5, 1.85), .05, DARK, 4)
                m.beam((x, -p-2.9, 0), (x, -p-2.9, 1.08), .06, DARK, 4)


def south_terrace(m):
    """The arcaded loading range lies one storey high along the court."""
    m.box(0, 42.65, 0, 52, 3.7, 7.35, STONE, top=ROOF, bottom=False)
    m.box(0, 44.3, 7.35, 52, .4, .95, TRIM, bottom=False)
    f = m.wall((26, 44.5), (-26, 44.5))
    for i in range(9):
        s = f.length*(i+.5)/9
        if m.detail:
            f.arch(s, .4, 3.1, 5.2, FRAME, .04, 10)
        f.panel(s, .4, 2.7, 2.7, DARK, .08)
        if m.detail:
            for t in (-1, -.35, .35, 1):
                f.panel(s+t, 3.3, .34, 1.35, washed("8d8b80"), .08)


def pads(m):
    """Extensive green roof beds, separated by gravel walks."""
    for sx in (-1, 1):
        for sy in (-1, 1):
            for a, b in ((18.6, 27.2), (29.2, 38.2)):
                for c, d in ((13, 24.2), (26.4, 37.6)):
                    m.quad(*[(*p, 17.2) for p in rectangle(sx*(a+b)/2, sy*(c+d)/2, b-a, d-c)], SEDUM)
            # Flags and floodlight poles stand near the four corners.
            x, y = sx*36.4, sy*36.6
            m.beam((x, y, 17.1), (x, y, 29.45), .11, ALUMINUM, 5 if m.detail else 3, .07)
            colors = ("a94442", "ece8df", "a94442", "ece8df", "a94442") if m.detail else ("b8615d",)
            h = 1.75/len(colors)
            for i, tint in enumerate(colors):
                z = 27.4+i*h
                a, b = (x, y), (x+2.9, y+.75)
                m.quad((*a, z), (*b, z-.25), (*b, z-.25+h), (*a, z+h), washed(tint))
                m.quad((*b, z-.25), (*a, z), (*a, z+h), (*b, z-.25+h), washed(tint))
            a, b = (x, y), (x+1.25, y+.32)
            for o in (.04, -.04) if m.detail else ():
                q = [(a[0], a[1]+o, 28.2), (b[0], b[1]+o, 28.1), (b[0], b[1]+o, 29.05), (a[0], a[1]+o, 29.15)]
                m.quad(*(q[::-1] if o > 0 else q), washed("3d4e70"))
        m.quad(*[(*p, 17.2) for p in rectangle(sx*37.4, 0, 3.2, 20)], SEDUM)
        m.quad(*[(*p, 17.2) for p in rectangle(0, sx*37.7, 25, 3)], SEDUM)
        # Low equipment beside the south arm.
        if m.detail:
            for i in range(4):
                m.box(sx*13.6, 14+i*2.7, 17.1, 1.5, 1.7, 1.25, ALUMINUM, bottom=False)


def floor(i):
    return 18.35+3.6*i


def arm(m, k):
    outer = square(k, -10.9, -34.1, 10.9, -26.4)
    tier(m, outer, 17.1, 24.45, 25.35, BRICK, ROOF, TRIM, .45)
    upper = square(k, -9.1, -26.85, 9.1, -13)
    m.box(*turn(k, 0, -26.65), 24.45, 18.2, .4, 21.3, STONE, k*pi/2, bottom=False)
    m.box(*turn(k, 0, -34.15), 17.1, 18.2, .4, 8.3, STONE, k*pi/2, bottom=False)
    south = k == 2
    tier(m, upper, 45.75, 47.4 if south else 50.1, 51.7, STONE, ROOF, TRIM, .5)
    # Raised centre with a plain shield-shaped block.
    m.box(*turn(k, 0, -26.6), 51.7, 9.4, .5, .45, STONE, k*pi/2, bottom=False)
    m.box(*turn(k, 0, -26.75), 49.9, 1.5, .6, 2.75, TRIM, k*pi/2, bottom=False)
    if m.detail:
        for t in (-1.35, 1.35):
            m.box(*turn(k, t, -26.8), 50.3, 1.1, .35, .55, TRIM, k*pi/2)

    for part, y, floors in ((0, -34.35, (0, 1)), (1, -26.85, range(2, 7))):
        f = m.wall(turn(k, -10.9, y), turn(k, 10.9, y))
        for x in (-2.5, 0, 2.5):
            z = 17.2 if part == 0 else 24.6
            if m.detail:
                f.panel(10.9+x, z, 1.65, 25-z if part == 0 else 45.2-z, SHADE, .03)
        for i in floors:
            for j, x in enumerate((-10, -6.7, -2.5, 0, 2.5, 6.7, 10)):
                if not (m.detail or part) and j in (0, 6):
                    continue
                # The outer pair sits on the slightly recessed brick returns.
                recess = (-.4 if part else -.25) if j in (0, 6) else .02
                sash(m, f, 10.9+x, floor(i), .95 if j in (0, 6) else 1.15, 2.05, (k, i, j, 1), recess)
        if part:
            for x in (-10, 10):
                eye(m, f, 10.9+x, -.4)
            for x in (-2.5, 0, 2.5):
                if m.detail:
                    f.panel(10.9+x, 43.35, .8, 1.1, PANE, .08)
                arched(m, f, 10.9+x, 46.1, 1.5, 3.15, (k, x*2, 12))
            for x in (-6.7, 6.7):
                sash(m, f, 10.9+x, 46.5, 1.15, 2.05, (k, x, 13))
                if m.detail:
                    f.panel(10.9+x, 43.2, 2.6, 1.1, TRIM, .05)
    for side in (-1, 1):
        def run(x, a, b):
            p, q = turn(k, side*x, a), turn(k, side*x, b)
            return m.wall(p, q) if side > 0 else m.wall(q, p)
        f = run(10.9, -26.4, -13.4)
        g = run(10.9, -34.1, -26.4)
        h = run(9.1, -26.4, -13.4)
        for j in range(5):
            s = 1.45+2.5*j
            s = s if side > 0 else f.length-s
            for i in range(7):
                sash(m, f, s, floor(i), 1.15, 2.05, (k, side+2, i, j, 2))
            eye(m, f, s)
            arched(m, h, s, 46.8, 1.45, 2.3, (k, side+2, j, 8))
        for j in range(3):
            for i in range(2):
                sash(m, g, g.length*(j+.5)/3, floor(i), 1.15, 2.05, (k, side+2, i, j, 4))
        if m.detail:
            for j in range(12):
                f.panel(f.length*(j+.5)/12, 45.75, .5, .55, SHADE, .16)


def eye(m, f, s, out=0):
    """Eight-sided windows below the terrace."""
    if not m.detail:
        return
    for r, tint, o in ((.72, TRIM, .05), (.45, PANE, .09)):
        p = [f.pt(s+r*cos(tau*(i+.5)/8), 43.88+r*sin(tau*(i+.5)/8), out+o) for i in range(8)]
        for i in range(1, 7):
            m.tri(p[0], p[i], p[i+1], tint)


def tower(m):
    cross = []
    collar = []
    for k in range(4):
        cross += [turn(k, *p) for p in ((-10.9, -10.9), (-10.9, -26.45), (10.9, -26.45))]
        plan = ((-10.7, -12.1), (-10.7, -13.4), (10.7, -13.4), (10.7, -12.1), (12.1, -12.1))
        collar += [turn(k, *p) for p in (plan if m.detail else ((-10.9, -13.4), (10.9, -13.4)))]
    m.sides(cross, 7.8, cross, 45.0, BRICK)
    tier(m, cross, 45.0, 45.75, 46.6, TRIM, ROOF, TRIM, .35)
    if m.detail:
        course(m, cross, 42.35, .34, .1, TRIM)
    for k in range(4):
        arm(m, k)
    m.sides(collar, 17.1, collar, 51.9, BRICK)
    tier(m, collar, 51.9, 53.9, 54.85, WHITE, ROOF, WHITE, .4)
    for k in range(4):
        # Paired narrow windows on the piers in the angles.
        for a, b in (((10.7, -12.1), (12.1, -12.1)), ((12.1, -12.1), (12.1, -10.7))) if m.detail else ():
            f = m.wall(turn(k, *a), turn(k, *b))
            for i in range(7):
                sash(m, f, .7, floor(i), .8, 2.05, (k, i, a[0]*10, 7))
        f = m.wall(turn(k, -10.7, -13.4), turn(k, 10.7, -13.4))
        if m.detail:
            for x in range(24):
                f.panel(.9+x*.853, 53.75, .34, .8, SHADE, .04)
            for x in (-10.4, -5.9, 5.9, 10.4):
                p = turn(k, x, -13.1)
                m.column(*p, 54.85, .22, .3, WHITE, 6)
                m.ellipsoid(*p, 55.55, .42, .42, .42, WHITE, 6, 4)
        # Round corner finials. The eagle sculpture is intentionally absent.
        p = turn(k, 10.6, -10.6)
        m.box(*p, 53.9, 1.9, 1.9, 1.5, WHITE, k*pi/2, bottom=False)
        if m.detail:
            m.ellipsoid(*p, 56.4, 1.15, 1.15, 1.15, WHITE, 10, 6)
        else:
            m.column(*p, 55.4, .85, 2, WHITE, 4)
        m.column(*p, 57.3, .55, 2.85, WHITE, 6 if m.detail else 4, .3)


def crown(m):
    m.box(0, 0, 53.9, 18, 18, 9.3, BRICK, top=False, bottom=False)
    for k in range(4):
        wing = square(k, -5.7, -11.4, 5.7, -8.9)
        if m.detail:
            tier(m, wing, 53.9, 62.65, 63.9, WHITE, ROOF, WHITE, .4)
        else:
            m.prism(wing, 53.9, 63.9, WHITE)
        f = m.wall(turn(k, -5.7, -11.4), turn(k, 5.7, -11.4))
        for x in (-2.75, 0, 2.75):
            f.panel(5.7+x, 55.1, 1.35, 5.3, occupied(k, x*4, 21) or PANE, .05)
            if m.detail:
                f.panel(5.7+x, 57.65, 1.35, .13, FRAME, .09)
                f.panel(5.7+x, 55.1, .08, 5.3, FRAME, .08)
                f.panel(5.7+x, 61.7, 1.5, .9, CREAM, .05)
        if m.detail:
            f.box(5.7, 61.05, 11.6, .3, .28, WHITE, .1)
    block = rectangle(0, 0, 18, 18)
    tier(m, block, 63.2, 66.75, 67.15, WHITE, ROOF, WHITE, .45)
    for k in range(4):
        f = m.wall(turn(k, -9, -9), turn(k, 9, -9))
        m.box(*turn(k, 0, -8.95), 63.2, 10.2, .9, 4.4, WHITE, k*pi/2, bottom=False)
        if m.detail:
            for x in (-7.3, 7.3):
                f.panel(9+x, 64.5, 2.2, 1.5, CREAM, .05)
        # Small stone lamps mark the corners below the great lantern.
        x, y = turn(k, 7.55, -7.55)
        n = 8 if m.detail else 4
        m.box(x, y, 66.75, 1.7, 1.7, .95, WHITE, bottom=False)
        m.column(x, y, 67.7, .58, 3, WHITE, n, cap=False)
        if m.detail:
            m.column(x, y, 70.4, .78, .3, WHITE, n)
        m.column(x, y, 70.7, .6, 1.0, WHITE, n, .15)
        if m.detail:
            for i in range(4):
                a = tau*(i+.5)/4
                m.box(x+.56*cos(a), y+.56*sin(a), 68.1, .1, .42, 1.8, DARK, a)


def octagon(a, b):
    """Broad faces look along the streets. a is the reach, b their half width."""
    return [turn(k, *p) for k in range(4) for p in ((-b, -a), (b, -a))]


def lantern(m):
    main = octagon(6.35, 3.75)
    m.prism(main, 66.75, 77.1, WHITE)
    if m.detail:
        course(m, main, 76.25, .85, .42, WHITE)
        course(m, main, 66.75, .7, .3, WHITE)
    for k in range(4):
        f = m.wall(turn(k, -3.75, -6.35), turn(k, 3.75, -6.35))
        s = f.length/2
        for x, w, h in ((-1.62, .92, 5.6), (0, 1.55, 7.35), (1.62, .92, 5.6)):
            if x:
                f.panel(s+x, 68.0, w, h, GRILLE, .05)
            else:
                f.arch(s, 68.0, w, h, GRILLE, .05, 8 if m.detail else 4)
            if m.detail:
                # Crossed bars suggest the pierced terra-cotta screens.
                n = 6
                for i in range(n):
                    z, d = 68.0+(h-.55)*i/n, (h-.55)/n
                    for e in (-1, 1):
                        m.wire(f.pt(s+x-e*w/2, z, .1), f.pt(s+x+e*w/2, z+d, .1), .065, WHITE)
        f.panel(s, 75.55, 4.9, .5, CREAM, .05)
        m.light(*f.xy(s, 1.4), 69, 7.5, "ffe0b0")
        g = m.wall(turn(k, 3.75, -6.35), turn(k, 6.35, -3.75))
        for wall, ends in ((f, (.55, f.length-.55)), (g, (.45, g.length-.45))):
            for t in ends:
                clad(m, wall, t, 66.9, .72, .5, 9.4, WHITE, .1)
                if m.detail:
                    for q in (-.17, .17):
                        wall.panel(t+q, 67.7, .09, 7.6, CREAM, .37)
        for x, y in (turn(k, -3.6, -6.1), turn(k, 3.6, -6.1)):
            if m.detail:
                m.column(x, y, 77.1, .42, 1.0, WHITE, 6)
                m.column(x, y, 78.1, .5, .55, WHITE, 6, .12)
            else:
                m.column(x, y, 77.1, .55, 1.55, WHITE, 4, .2, cap=False)
    middle = octagon(5.1, 3.0)
    m.prism(middle, 77.1, 80.75, WHITE)
    high = octagon(3.95, 2.35)
    tier(m, high, 80.75, 82.9, 83.7, WHITE, ROOF, WHITE, .4)
    for k in range(4):
        for ring, z, h in ((middle, 77.1, 4.2), (high, 80.75, 2.4)):
            f = m.wall(ring[2*k], ring[2*k+1])
            for t in (.22, .78) if h > 3 else (.5,):
                clad(m, f, f.length*t, z, .75, .5, h, WHITE, .08)
    # Openwork crown and radio mast.
    n = 12 if m.detail else 8
    for r, z in ((3.7, 83.75), (3.35, 84.45), (2.75, 84.9)):
        for i in range(n):
            a, b = tau*i/n, tau*(i+1)/n
            m.wire((r*cos(a), r*sin(a), z), (r*cos(b), r*sin(b), z), .055, DARK)
    if m.detail:
        for i in range(24):
            a = tau*i/24
            for e in (-1, 1):
                b = a+e*tau/24
                m.wire((3.7*cos(a), 3.7*sin(a), 83.75), (2.75*cos(b), 2.75*sin(b), 84.9), .04, DARK)
    m.beam((0, 0, 82.9), (0, 0, 90), .2, DARK, 4 if m.detail else 3, .09)
    if m.detail:
        for i in range(4):
            a = tau*i/4
            m.wire((.55*cos(a), .55*sin(a), 82.9), (0, 0, 88.2), .05, DARK)
    for x, y, top in ((-2.6, -1.4, 88.6), (2.7, -.9, 87.6), (1.0, 2.7, 86.6)):
        m.wire((x, y, 82.9), (x, y, top), .06, TRIM)


def equipment(m):
    """Exposed ducts on three arms and the solar canopy on the south arm."""
    for k in (0, 1, 3):
        n = 5 if m.detail else 0
        if not n:
            m.box(*turn(k, 0, -21), 50.1, 7.2, 5.2, 1.1, ALUMINUM, k*pi/2, bottom=False)
        for i in range(n):
            x = -3.4+6.8*i/(n-1)
            a, b = turn(k, x, -23.6), turn(k, x, -18.4)
            m.beam((*a, 50.85), (*b, 50.85), .36 if m.detail else .7, ALUMINUM, 6 if m.detail else 4)
            if m.detail:
                m.box(*b, 50.1, .9, .9, 1.1, ALUMINUM, bottom=False)
        if m.detail and k != 0:
            for x in (-4, 1):
                m.box(*turn(k, x, -30.4), 24.45, 2.4, 1.5, 1.4, ALUMINUM, k*pi/2, bottom=False)
    m.box(0, 19.8, 47.4, 9.4, 7.6, 2.3, metal("77756e"), bottom=False)
    for x in (-2.35, 2.35):
        for y in (17.8, 21.8):
            m.box(x, y, 50.85, 4.4, 3.7, .14, glass("27313d"))
    if m.detail:
        for x in (-4.4, 0, 4.4):
            for y in (16.2, 23.4):
                m.beam((x, y, 49.6), (x, y, 50.85), .09, DARK, 4)


def build(m):
    base(m)
    tower(m)
    crown(m)
    lantern(m)
    equipment(m)
