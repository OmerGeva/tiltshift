"""Collegiate Gothic chapel: a pinnacled entrance tower, buttressed nave and cross arm.

+X runs along the nave from the entrance to the altar, +Y toward the side
chapel. The origin is the tower centre and Z is zero at the front paving.
"""
from math import atan2, cos, pi, sin, sqrt
from art import (ashlar, edges, glass, pavers, rectangle, standing_seam,
                 warm, washed)

PLACE = dict(
    name="Duke Chapel",
    at=[-78.93983458, 36.00169764],
    angle=150.2,
    group="landmark",
    order=10,
    detail=62,
    replace=[],
    view=[24, 0, 22, 18.4, 58, -36],
)

STONE = ashlar("a0947c")
PIER = ashlar("908671")
UPPER = ashlar("c3b69d")
TRIM = "d8ccb4"
PALE = "c8bca5"
LEAD = standing_seam("8f9da2")
SHADE = "3a4044"
DARK = glass("34455a")
GLOW = [warm("3b4a60"), warm("453f58")]
DOOR = "a8662f"

BASE = -3.2            # the walls continue below the sloping lawns
EAVE, RIDGE = 25.4, 28.3
NAVE, AISLE = 6.9, 10.2
AISLE_EAVE, AISLE_TOP = 10.6, 12.6
TOWER_TOP, TIP = 53.8, 64.0


def pointed(w, s, z, width, h, tint, out, n=3):
    """A two-centred arch. Its sides are arcs struck from beyond the centre."""
    r = width*.92
    c = r-width/2
    rise = sqrt(r*r-c*c)
    spring = z+h-rise
    end = atan2(rise, c)
    right = [(s-c+r*cos(end*i/n), spring+r*sin(end*i/n)) for i in range(n+1)]
    pts = [(s-width/2, z), (s+width/2, z)] + right
    pts += [(2*s-u, t) for u, t in right[-2::-1]]
    first = w.pt(*pts[0], out)
    for a, b in zip(pts[1:], pts[2:]):
        w.model.tri(first, w.pt(*a, out), w.pt(*b, out), tint)
    return spring


def light_for(k):
    """A few stable lit windows. The two detail levels share the pattern."""
    return GLOW[k % 2] if k % 5 in (1, 3) else DARK


def window(w, s, z, width, h, k, lights=2):
    """Limestone surround, dark or lit glass, mullions and simple tracery."""
    m = w.model
    n = 4 if m.detail else 2
    pointed(w, s, z-.35, width+1.0, h+.95, TRIM, .07, n)
    spring = pointed(w, s, z, width, h, light_for(k), .13, n)
    if not m.detail:
        return
    for i in range(1, lights):
        u = s-width/2+width*i/lights
        w.panel(u, z, .17, spring-z+.3, TRIM, .18)
    if lights == 1:
        return
    # Each light has a small pointed head, with crossing bars above it.
    step = width/lights
    for i in range(lights):
        u = s-width/2+step*(i+.5)
        for d in (-1, 1):
            m.wire(w.pt(u+d*step/2, spring-.25, .2), w.pt(u, spring+.6*step, .2), .09, PALE)
    top = z+h
    for d in (-1, 1):
        m.wire(w.pt(s, spring+.3, .2), w.pt(s+d*width*.3, spring+(top-spring)*.62, .2), .09, PALE)


def spire(m, x, y, z, h, r, tint=TRIM):
    """A square limestone shaft and a steep crocketed point."""
    shaft = h*.42
    m.box(x, y, z, r*1.5, r*1.5, shaft, tint, top=False, bottom=False)
    m.column(x, y, z+shaft, r*1.2, h-shaft, tint, 4, 0, phase=pi/4)
    if m.detail:
        for t in (.3, .55, .78):
            m.box(x, y, z+shaft+(h-shaft)*t, r*(2.1-1.5*t), r*(2.1-1.5*t), .2, tint, pi/4)


def buttress(w, s, stages, width=1.25):
    """Stepped pier against a wall. Stages are (bottom, top, projection)."""
    m = w.model
    for z, top, depth in stages:
        # A sloping weathering joins each stage to the wall behind it.
        a, b = s-width/2, s+width/2
        p = [w.xy(a, 0), w.xy(b, 0), w.xy(b, depth), w.xy(a, depth)]
        for i, j in ((3, 2), (2, 1), (0, 3)):
            m.quad((*p[i], z), (*p[j], z), (*p[j], top), (*p[i], top), PIER)
        lip = min(1.1, depth*.75)
        c, d = (*p[3], top), (*p[2], top)
        e, f = (*p[1], top+lip), (*p[0], top+lip)
        m.quad(c, d, e, f, TRIM)
        m.tri(d, (*p[1], top), e, TRIM)
        m.tri((*p[0], top), c, f, TRIM)


def shed(m, x0, x1, y0, z0, y1, z1, tint):
    """One sloping roof plane from an outer eave to an inner wall."""
    q = [(x0, y0, z0), (x1, y0, z0), (x1, y1, z1), (x0, y1, z1)]
    m.quad(*(q if y1 > y0 else q[::-1]), tint)


def main_wall(m, a, b, k, count, *, aisle=True, first=True, last=True):
    """One tall side elevation with clerestory windows and pinnacles."""
    w = m.wall(a, b)
    bay = w.length/count
    for i in range(count):
        s = bay*(i+.5)
        window(w, s, 13.8 if aisle else 11.4, min(3.3, bay*.6),
               8.3 if aisle else 10.7, k+i, 3)
        if m.detail:
            for d in (-.25, .25):
                w.panel(s+d*bay, 23.75, .55, .55, TRIM, .07)
    for i in range(count+1):
        if (i == 0 and not first) or (i == count and not last):
            continue
        s = bay*i
        low = 11 if aisle else BASE
        buttress(w, s, [(low, 17.2, 1.35), (17.2, 21.8, .95)] if m.detail
                 else [(low, 21.8, 1.1)], 1.15)
        spire(m, *w.xy(s, .35), 22.2, 7.1, .5)
    w.panel(w.length/2, EAVE-.42, w.length, .42, TRIM, .09)


def body(m, x0, x1):
    """Nave and choir share one ridge, parapet height and gable profile."""
    m.prism([(x0, -NAVE), (x1, -NAVE), (x1, NAVE), (x0, NAVE)], BASE, EAVE, STONE, cap=False)
    inner = NAVE-.45
    for side in (-1, 1):
        shed(m, x0, x1, side*inner, EAVE-.35, 0, RIDGE-.25, LEAD)
        # Coping and the hidden inside face of the parapet.
        a, b = sorted((side*NAVE, side*inner))
        m.quad((x0, a, EAVE), (x1, a, EAVE), (x1, b, EAVE), (x0, b, EAVE), TRIM)


def gable(m, a, b, k, width, sill, h, lights):
    """An end wall with a low pitched head and a great traceried window."""
    w = m.wall(a, b)
    n = w.length
    peak = RIDGE+.25
    m.tri(w.pt(0, EAVE, 0), w.pt(n, EAVE, 0), w.pt(n/2, peak, 0), STONE)
    m.tri(w.pt(n, EAVE, -.5), w.pt(0, EAVE, -.5), w.pt(n/2, peak, -.5), STONE)
    for u, v in ((0, n/2), (n/2, n)):
        zu, zv = (EAVE, peak) if u == 0 else (peak, EAVE)
        m.quad(w.pt(u, zu, .12), w.pt(v, zv, .12), w.pt(v, zv, -.5), w.pt(u, zu, -.5), TRIM)
        m.quad(w.pt(u, zu-.4, .12), w.pt(v, zv-.4, .12), w.pt(v, zv, .12), w.pt(u, zu, .12), TRIM)
    window(w, n/2, sill, width, h, k, lights)
    for s in (.75, n-.75):
        buttress(w, s, [(BASE, 9, 1.9), (9, 16.5, 1.4), (16.5, 21.9, .9)] if m.detail
                 else [(BASE, 14, 1.7), (14, 21.9, 1)], 1.4)
        spire(m, *w.xy(s, .3), 22.4, 9.2, .62)
    return w


def aisle(m, side, x0, x1, count, k):
    """Low side aisle under a lead lean-to, with gabled buttress heads."""
    y = side*AISLE
    lo, hi = sorted((y, side*(NAVE-.1)))
    m.prism([(x0, lo), (x1, lo), (x1, hi), (x0, hi)], BASE, AISLE_EAVE, STONE, cap=False)
    shed(m, x0, x1, y, AISLE_EAVE, side*NAVE, AISLE_TOP, LEAD)
    for x, flip in ((x0, side), (x1, -side)):
        q = [(x, y, AISLE_EAVE), (x, side*NAVE, AISLE_EAVE), (x, side*NAVE, AISLE_TOP)]
        m.tri(*(q[::-1] if flip > 0 else q), STONE)
    a, b = ((x0, y), (x1, y)) if side < 0 else ((x1, y), (x0, y))
    w = m.wall(a, b)
    bay = w.length/count
    for i in range(count):
        window(w, bay*(i+.5), 3.2, 2.5, 5.7, k+i, 2)
    for i in range(count+1):
        s = min(max(bay*i, .6), w.length-.6)
        buttress(w, s, [(BASE, 5.4, 1.7), (5.4, 10.3, 1.25)] if m.detail
                 else [(BASE, 10.3, 1.4)], 1.2)
        # Limestone saddle over the pier, running back to the clerestory.
        u, v = w.xy(s, -1.0)
        p, q = w.pt(s-.75, 10.4, 1.3), w.pt(s+.75, 10.4, 1.3)
        r = w.pt(s, 12.5, 1.3)
        p2, q2, r2 = w.pt(s-.75, 11.3, -2.4), w.pt(s+.75, 11.3, -2.4), w.pt(s, 13.2, -2.4)
        m.tri(p, q, r, TRIM)
        m.quad(q, q2, r2, r, PALE)
        m.quad(p2, p, r, r2, PALE)
    if m.detail:
        w.panel(w.length/2, AISLE_EAVE-.35, w.length, .35, TRIM, .08)
        w.panel(w.length/2, 2.1, w.length, .3, TRIM, .08)


def tower(m):
    core = 5.75
    # Lower dark stone, then a paler limestone belfry above the nave roof.
    m.prism(rectangle(0, 0, core*2, core*2), BASE, 34, STONE, cap=False)
    m.prism(rectangle(0, 0, core*2, core*2), 34, TOWER_TOP-1.2, UPPER, cap="8f9698")
    corners = rectangle(0, 0, core*2-.4, core*2-.4)
    for i, (x, y) in enumerate(corners):
        sx, sy = (1 if x > 0 else -1), (1 if y > 0 else -1)
        # Clasping piers reduce in three steps. The faces never coincide.
        for z, top, size, off, tint in ((BASE, 17.6, 3.5, .55, PIER), (17.6, 31.4, 3.0, .36, PIER),
                                        (31.4, 45.6, 2.45, .16, UPPER)):
            px, py = x+sx*off, y+sy*off
            v = rectangle(px, py, size, size)
            t = rectangle(px-sx*.12, py-sy*.12, size-.65, size-.65)
            m.prism(v, z, top-.9, tint, cap=False)
            m.prism(v, top-.9, top, TRIM, cap=TRIM, roof=t)
            if m.detail:
                for wall in m.walls(v):
                    wall.box(size/2, top-3.2, size*.62, .34, .3, TRIM, .1)
                    a, b, c = wall.pt(size*.22, top-1, .16), wall.pt(size*.78, top-1, .16), wall.pt(size/2, top+.9, .16)
                    m.tri(a, b, c, TRIM)
        # Octagonal turrets continue through the parapet to the four spires.
        n = 8
        m.column(x, y, 45.4, 1.42, 10.4, UPPER, n, cap=False, phase=pi/8)
        m.column(x, y, 55.8, 1.62, .4, TRIM, n, phase=pi/8)
        m.column(x, y, 56.2, 1.12, TIP-56.2, TRIM, n, 0, phase=pi/8)
        if m.detail:
            for j in range(8):
                a = j*pi/4
                u, v = x+1.36*cos(a), y+1.36*sin(a)
                m.column(u, v, 56.0, .24, 2.0, TRIM, 4, 0)
                m.wire((x+1.35*cos(a), y+1.35*sin(a), 47), (x+1.35*cos(a), y+1.35*sin(a), 54.6), .1, SHADE)
            for t in (.3, .5, .7):
                m.column(x, y, 56.2+(TIP-56.2)*t, 1.12*(1-t)+.2, .2, TRIM, 6)
    for i, w in enumerate(m.walls(rectangle(0, 0, core*2, core*2))):
        mid = w.length/2
        # A pair of tall louvred bell openings on every face.
        for d in (-1.62, 1.62):
            pointed(w, mid+d, 36.6, 2.75, 14.1, TRIM, .08, 4 if m.detail else 2)
            pointed(w, mid+d, 37.6, 1.95, 12.5, SHADE, .14, 4 if m.detail else 2)
            if m.detail:
                w.panel(mid+d, 37.6, .2, 11.4, TRIM, .2)
                w.panel(mid+d, 43.0, 1.95, .28, TRIM, .19)
                for j in range(9):
                    w.panel(mid+d, 38.3+j*1.1, 1.95, .16, "767a78", .17)
        w.box(mid, 34, w.length-4.6, .4, .5, TRIM, .12)
        w.box(mid, TOWER_TOP-1.75, w.length-2, .5, .5, TRIM, .15)
        # Battlements around the lead roof, with one slim middle pinnacle.
        w.box(mid, TOWER_TOP-1.25, w.length-2, .45, .75, TRIM, -.2)
        for d in (-3.3, -1.75, 1.75, 3.3):
            w.box(mid+d, TOWER_TOP-.5, .95, .45, .95, TRIM, -.2)
        w.panel(mid, 34.5, .42, 17, TRIM, .2)
        spire(m, *w.xy(mid, 0), TOWER_TOP-1.4, 5.6, .52)
        if m.detail:
            for z in (35.2, 51.0):
                for j in range(6):
                    w.panel(mid+(j-2.5)*1.05, z, .62, .75, PALE, .1)
            for d in (-2.9, 2.9):
                w.panel(mid+d, 18, .34, 16, TRIM, .12)
            w.panel(mid, 26.4, .42, 2.3, SHADE, .12)
        # The nave hides the lower part of the rear face.
        if i == 3:
            continue
        if i != 1:
            window(w, mid, 13.5, 1.5, 6, 5, 1)


def entrance(m):
    """Limestone portal in the tower's front face."""
    w = m.wall((-5.75, 5.75), (-5.75, -5.75))
    mid = w.length/2
    # Two shallow projecting orders make the reveal readable from the lawn.
    w.box(mid, BASE, 8.0, .9, 12.4, TRIM, .45)
    pointed(w, mid, 0, 6.5, 9.0, PALE, .94, 5 if m.detail else 3)
    pointed(w, mid, 0, 5.4, 8.3, "9c907b", .98, 5 if m.detail else 3)
    spring = pointed(w, mid, 0, 4.3, 7.4, warm("6b5946"), 1.02, 5 if m.detail else 3)
    w.panel(mid, 0, 4.1, 3.9, DOOR, 1.07)
    w.panel(mid, 0, .28, 5.8, TRIM, 1.12)
    w.panel(mid, 3.8, 4.3, .3, TRIM, 1.12)
    for d in (-1.45, 1.45):
        window(w, mid+d, 13.0, 1.15, 6.0, 1 if d < 0 else 3, 1)
    for d in (-4.3, 4.3):
        m.light(*w.xy(mid+d, 2.4), 3.3, 9, "ffbd70", m.detail)
    if m.detail:
        for d in (-1.02, 1.02):
            w.panel(mid+d, .2, .07, 3.5, "5b3821", 1.1)
        for j in range(7):
            w.box(mid+(j-3)*1.12, 9.95, .62, .4, .95, PALE, .92)
        for d in (-3.4, 3.4):
            for z in (1.2, 4.4):
                pointed(w, mid+d, z, .75, 2.5, "8e826f", .95, 3)
    # A stone apron follows the ground from the doors to the forecourt.
    with m.drape():
        m.cap([(-13.5, -7), (-5.5, -7), (-5.5, 7), (-13.5, 7)], .12, pavers("cbbfa9"))


def transept(m, x0, x1, reach):
    for side in (-1, 1):
        y0, y1 = sorted((side*NAVE, side*reach))
        m.prism([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], BASE, EAVE, STONE, cap=False)
        mid = (x0+x1)/2
        for x, d in ((x0, 1), (x1, -1)):
            # Roof planes continue to the crossing, where the ridges meet.
            eave = [(x+d*.45, side*reach, EAVE-.35), (x+d*.45, side*(NAVE-.45), EAVE-.35)]
            q = [eave[0], eave[1], (mid, 0, RIDGE-.25), (mid, side*reach, RIDGE-.25)]
            m.quad(*(q if (side*d) < 0 else q[::-1]), LEAD)
            a, b = sorted((x, x+d*.45))
            m.quad((a, y0, EAVE), (b, y0, EAVE), (b, y1, EAVE), (a, y1, EAVE), TRIM)
        ends = ((x0, y0), (x1, y0)) if side < 0 else ((x1, y1), (x0, y1))
        gable(m, *ends, 1 if side < 0 else 8, 5.6, 8.0, 14.6, 5)
        # The side returns carry one tall window beside each inner angle.
        out = side*reach
        inn = side*NAVE
        front = ((x0, max(out, inn)), (x0, min(out, inn)))
        back = ((x1, min(out, inn)), (x1, max(out, inn)))
        for j, (a, b) in enumerate((front, back)):
            w = m.wall(a, b)
            s = w.length*(.46 if (side > 0) == (j == 0) else .54)
            window(w, s, 11.8, 3.5, 10.2, 2+j+side, 3)
            if not (side > 0 and j == 1):
                near = 1 if (side > 0) == (j == 0) else -1
                door = w.length/2+near*-.1
                if j == 0:
                    pointed(w, door, -.2, 4.0, 6.7, TRIM, .09, 4 if m.detail else 2)
                    pointed(w, door, -.2, 3.1, 5.8, "85786a", .14, 4 if m.detail else 2)
                    w.panel(door, -.2, 3.0, 3.5, DOOR, .18)
                    w.panel(door, -.2, .22, 5.2, TRIM, .22)
            for q in (.75, w.length-.9):
                buttress(w, q, [(BASE, 9, 1.7), (9, 16.5, 1.25), (16.5, 21.9, .85)] if m.detail
                         else [(BASE, 14, 1.5), (14, 21.9, .9)], 1.3)
                spire(m, *w.xy(q, .3), 22.4, 7.9, .54)
            w.panel(w.length/2, EAVE-.42, w.length, .42, TRIM, .09)
            if m.detail:
                w.panel(w.length/2, 10.3, w.length, .4, TRIM, .08)


def side_chapel(m, x0, x1, y0, y1):
    """Memorial chapel with a polygonal end and a faceted lead roof."""
    cy, r = (y0+y1)/2, (y1-y0)/2
    cx = x1-r
    ring = [(x0, y0), (cx, y0)]
    ring += [(cx+r*sin(pi*i/6), cy-r*cos(pi*i/6)) for i in range(1, 6)]
    ring += [(cx, y1), (x0, y1)]
    m.prism(ring, BASE, 12.8, STONE, cap=False)
    m.edge(ring, 12.8, .22, TRIM, 4)
    for a, b in edges(ring):
        if a[0] <= x0 and b[0] <= x0:
            continue
        # The roof folds at every angle and closes on a short ridge.
        ra, rb = [(min(cx, max(x0, p[0])), cy, 16.6) for p in (a, b)]
        if ra == rb:
            m.tri((*a, 12.6), (*b, 12.6), ra, LEAD)
        else:
            m.quad((*a, 12.6), (*b, 12.6), rb, ra, LEAD)
    m.tri((x0, y1, 12.6), (x0, y0, 12.6), (x0, cy, 16.6), STONE)
    faces = [w for w in m.walls(ring) if not (w.a[0] <= x0 and w.b[0] <= x0) and w.a[1]+w.b[1] > 2*y0+.1]
    for k, w in enumerate(faces):
        count = max(1, round(w.length/3.6))
        for i in range(count):
            window(w, w.length*(i+.5)/count, 3.7, min(1.9, w.length/count*.55), 7.4, k+i, 2)
        for i in range(count):
            s = w.length*i/count
            buttress(w, s, [(BASE, 11, .85)], .75)
            spire(m, *w.xy(s, .2), 11.6, 5.2, .36)


def cloister(m, side):
    """Low open arcade beside the tower, ending at the neighbouring building."""
    y0, y1 = 7.6, 20.4
    x0, x1 = -3.4, 1.4
    zt = 4.9
    count = 3
    bay = (y1-y0)/count
    a, b = sorted((side*y0, side*y1))
    for x in (x0, x1):
        ends = ((x, b), (x, a)) if x == x0 else ((x, a), (x, b))
        w = m.wall(*ends)
        for i in range(count+1):
            s = min(max(i*bay, .5), w.length-.5)
            w.box(s, BASE, 1.0, .7, zt-BASE, STONE, -.35)
            if m.detail:
                buttress(w, s, [(BASE, 3.4, .7)], .7)
        # Cut spandrels follow each pointed opening. The passage stays open.
        n = 5 if m.detail else 3
        for i in range(count):
            u0, u1 = i*bay+.5, (i+1)*bay-.5
            half = (u1-u0)/2
            r, c = half*2*.92, half*2*.92-half
            rise = sqrt(r*r-c*c)
            end = atan2(rise, c)
            spring = 4.15-rise
            for d in (-1, 1):
                pts = [(half+u0+d*(-c+r*cos(end*j/n)), spring+r*sin(end*j/n)) for j in range(n+1)]
                for p, q in zip(pts, pts[1:]):
                    f = [w.pt(p[0], p[1], 0), w.pt(p[0], zt, 0), w.pt(q[0], zt, 0), w.pt(q[0], q[1], 0)]
                    m.quad(*(f[::-1] if d < 0 else f), STONE)
                    g = [w.pt(p[0], p[1], -.7), w.pt(q[0], q[1], -.7), w.pt(q[0], q[1], 0), w.pt(p[0], p[1], 0)]
                    m.quad(*(g if d > 0 else g[::-1]), TRIM)
        w.panel(w.length/2, zt-.25, w.length, .3, TRIM, .08)
    with m.drape():
        m.cap([(x0, a), (x1, a), (x1, b), (x0, b)], .12, pavers("b5aa97"))
    mid = (x0+x1)/2
    m.quad((x0-.2, a, zt), (mid, a, 6.4), (mid, b, 6.4), (x0-.2, b, zt), LEAD)
    m.quad((mid, a, 6.4), (x1+.2, a, zt), (x1+.2, b, zt), (mid, b, 6.4), LEAD)
    for y in (a, b):
        q = [(x0-.2, y, zt), (x1+.2, y, zt), (mid, y, 6.4)]
        m.tri(*(q if y == a else q[::-1]), STONE)
    for i in range(count):
        m.light(mid, side*(y0+bay*(i+.5)), 3.2, 5.5, "ffbd70", False)


def build(m):
    tx0, tx1, reach = 43.6, 58.8, 18.4
    end = 77.0
    body(m, 5.4, end)
    aisle(m, -1, 5.6, tx0, 6, 0)
    aisle(m, 1, 5.6, tx0, 6, 3)
    main_wall(m, (7.0, -NAVE), (tx0, -NAVE), 0, 6, last=False)
    main_wall(m, (tx0, NAVE), (7.0, NAVE), 2, 6, first=False)
    transept(m, tx0, tx1, reach)
    main_wall(m, (tx1, -NAVE), (end-1, -NAVE), 4, 3, aisle=True, first=False, last=False)
    main_wall(m, (end-1, NAVE), (tx1, NAVE), 1, 3, aisle=True, first=False, last=False)
    gable(m, (end, -NAVE), (end, NAVE), 6, 6.6, 6.5, 16.2, 7)
    aisle(m, -1, tx1, 74.0, 3, 6)
    side_chapel(m, tx1-.1, 75.2, NAVE-.1, 17.4)
    tower(m)
    entrance(m)
    for side in (-1, 1):
        cloister(m, side)
