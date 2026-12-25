"""Princeton University Chapel. A cruciform Gothic church, measured from USGS lidar.

+X runs from the west front to the choir, +Y to the north transept. Heights in
the recipe are above the south-west lawn (65.5 m in the survey). build() lifts
them to the map ground at the anchor.
"""
from math import cos, hypot, pi, sin, sqrt, tau
import numpy as np
import mapbox_earcut as earcut
from art import Wall, ashlar, circle, edges, glass, metal, standing_seam, window

LIFT = .89   # south-west lawn minus the pack's coarse terrain at the anchor
BASE = -4.6  # below the lower ground on the north and east

PLACE = dict(name="Princeton University Chapel", at=[-74.65696368, 40.3488441], angle=24.73,
             group="landmark", detail=60, view=[-3, 0, 14, 18.45, 57, 104],
             anchor=[-2, 0, 37], replace=[])

STONE = ashlar("cfc4ab")
SHADE = ashlar("b9ae97")
TRIM = "dccfb5"
NICHE = "77705f"
FLAT = "8e9799"
ROOF = standing_seam("8b979b")
LEAD = metal("7d8f97")
PANE = glass("34455a")
OAK = "6d432b"
STAINED = [window("4a5061"), window("55505a"), window("40546f")]

NAVE = 7.7     # clerestory wall
AISLE = 10.8   # aisle wall
WEST, EAST = -42., 38.4
BAYS = [-39.6, -32.8, -25.9, -19.1, -12.5, -5.7, 1.3]
CHOIR = [16.7, 23.1, 30., 37.]


def extrude(m, w, outline, tint, depth=.6, holes=(), out=0, back=False, rim=None):
    """A slab drawn on a wall in (along, height), with optional openings."""
    points = np.array(list(outline)+[p for h in holes for p in h], dtype=np.float64)
    ends = np.cumsum([len(outline)]+[len(h) for h in holes], dtype=np.uint32)
    for i, j, k in earcut.triangulate_float64(points, ends).reshape(-1, 3):
        a, b, c = points[i], points[j], points[k]
        if (b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0]) < 0:
            b, c = c, b
        m.tri(w.pt(*a, out), w.pt(*b, out), w.pt(*c, out), tint)
        if back:
            m.tri(w.pt(*a, out-depth), w.pt(*c, out-depth), w.pt(*b, out-depth), tint)
    if rim is not False:
        for a, b in edges(list(outline)):
            if max(a[1], b[1]) > BASE and max(a[0], b[0]) >= 0:   # skip buried faces
                m.quad(w.pt(*a, out), w.pt(*a, out-depth), w.pt(*b, out-depth), w.pt(*b, out), rim or tint)
    for h in holes:
        for a, b in edges(list(h)):
            m.quad(w.pt(*a, out), w.pt(*b, out), w.pt(*b, out-depth), w.pt(*a, out-depth), TRIM)


def pointed(s, z, width, height, n, rise=.82):
    """Counterclockwise two-centred arch."""
    a, r = width/2, width*rise
    R = (a*a+r*r)/(2*a)
    side = []
    for i in range(n+1):
        t = r*i/n
        side.append((a-R+sqrt(max(0, R*R-t*t)), z+height-r+t))
    side[-1] = (0, z+height)
    return ([(s-a, z), (s+a, z)] + [(s+x, y) for x, y in side]
            + [(s-x, y) for x, y in side[-2::-1]])


def fan(m, w, shape, tint, out):
    a = shape[0]
    for b, c in zip(shape[1:], shape[2:]):
        m.tri(w.pt(*a, out), w.pt(*b, out), w.pt(*c, out), tint)


class Bay:
    """One traceried window: s, sill, width, height, number of lights."""
    seed = 0

    def __init__(self, s, z, width, height, lights):
        self.v = s, z, width, height, lights

    def hole(self):
        s, z, width, height, _ = self.v
        return pointed(s, z, width, height, 5)

    def draw(self, m, w, number):
        s, z, width, height, lights = self.v
        deep = -.5 if m.detail else .05
        spring = z+height-.82*width
        fan(m, w, pointed(s, z, width, height, 5 if m.detail else 3), PANE, deep)
        step = width/lights
        # A few separate lights glow. The same ones are lit at both scales.
        for i in range(lights):
            code = (number*7+i*5+number*i*3) % 11
            if code < 3:
                w.panel(s-width/2+step*(i+.5), z+.35, step*.66, (spring-z)*(.82 if code else .55),
                        STAINED[(number+i) % 3], deep+.04)
        if not m.detail:
            return
        for i in range(1, lights):
            w.panel(s-width/2+step*i, z, .17, spring-z+(.3*width if lights > 2 else .2*width), TRIM, deep+.16)
        if lights > 2:
            w.panel(s, z+(spring-z)*.5, width, .1, TRIM, deep+.12)
        for i in range(lights if lights > 2 else 0):   # heads of the lights
            u = s-width/2+step*(i+.5)
            for q in (-1, 1):
                (u1, z1), (u2, z2) = sorted([(u+q*step/2, spring-.15), (u, spring+step*.6)])
                m.quad(*[w.pt(*t, deep+.14) for t in ((u1, z1-.2), (u2, z2-.2), (u2, z2), (u1, z1))], TRIM)
        if width > 2.4:           # foiled circles in the head
            rings = [(0, .3, .17)]
            if width > 4.5:
                rings += [(-.3, .02, .13), (.3, .02, .13)]
            for u, v, r in rings:
                for i in range(8):
                    p = [(s+width*u+width*q*cos(tau*(i+j)/8), spring+width*v+width*q*sin(tau*(i+j)/8))
                         for q, j in ((r, 0), (r, 1), (r-.035, 1), (r-.035, 0))]
                    m.quad(*[w.pt(*t, deep+.18) for t in p], TRIM)
        inner = pointed(s, z, width, height, 5)[1:]+[(s-width/2, z)]
        outer = pointed(s, z, width+.6, height+.4, 5)[1:]+[(s-width/2-.3, z)]
        for a, b, c, d in zip(inner, outer, outer[1:], inner[1:]):
            m.quad(*[w.pt(*t, .07) for t in (a, b, c, d)], TRIM)


def facade(m, a, b, low, high, bays=(), number=0, outline=None):
    w = m.wall(a, b)
    outline = outline or [(0, low), (w.length, low), (w.length, high), (0, high)]
    extrude(m, w, outline, STONE, .55, [v.hole() for v in bays] if m.detail else (), rim=False)
    for i, v in enumerate(bays):
        v.draw(m, w, number+i)
    return w


def pinnacle(m, x, y, z, top, r=.34):
    """Square shaft, spirelet and a leafy finial."""
    mid = z+(top-z)*.42
    m.column(x, y, z, r, mid-z, TRIM, 4, cap=False, phase=pi/4)
    m.column(x, y, mid, r*1.25, top-mid, TRIM, 4, .05, phase=pi/4, cap=False)
    if m.detail:
        m.column(x, y, top-.4, r*.6, .4, TRIM, 4, .04, cap=False)


def buttress(m, x, y, dx, dy, stages, width, low=BASE):
    """Stepped pier with weathered offsets. Stages are (projection, top) from below."""
    side = Wall(m, (x+dy*width/2, y-dx*width/2), (x+dx+dy*width/2, y+dy-dx*width/2))
    path = [(-.3, low), (stages[0][0], low)]
    for i, (d, z) in enumerate(stages):
        inner = stages[i+1][0] if i+1 < len(stages) else 0
        path += [(d, z), (inner, z+(d-inner)*1.05)]
    path.append((-.3, path[-1][1]))
    clean = [p for i, p in enumerate(path) if i == 0 or hypot(p[0]-path[i-1][0], p[1]-path[i-1][1]) > .01]
    extrude(m, side, clean, STONE, width, back=True)


def gable(m, a, b, low, shoulder, peak, top, bays=(), number=0):
    """End wall with a raised coping and a cross at the apex."""
    w = m.wall(a, b)
    c = w.length/2
    outline = [(0, low), (w.length, low), (w.length, shoulder), (c, peak), (0, shoulder)]
    extrude(m, w, outline, STONE, .7, [v.hole() for v in bays] if m.detail else (), back=True, rim=TRIM)
    for i, v in enumerate(bays):
        v.draw(m, w, number+i)
    for s in (0, w.length):
        m.beam(w.pt(s, shoulder, -.35), w.pt(c, peak, -.35), .42, TRIM, 4)
    if m.detail and top > 31:
        for q in range(1, 6):
            for s in (0, w.length):
                u, z = s+(c-s)*q/6, shoulder+(peak-shoulder)*q/6
                m.column(*w.xy(u, -.35), z+.2, .23, .5, TRIM, 4, .1)
    x, y = w.xy(c, -.35)
    if top > peak+.5:
        m.column(x, y, peak-.1, .16, top-peak+.1, TRIM, 4, .1)
        m.column(x, y, top-.95, .1, .35, TRIM, 4, .42, cap=False)
        m.column(x, y, top-.6, .42, .4, TRIM, 4, .08)


def arcade(m, a, b, low, top, niches, spikes):
    """Open parapet arcade of narrow niches below pinnacles."""
    w = m.wall(a, b)
    step = w.length/niches
    shapes = [pointed(step*(i+.5), low+.35, step*.56, (top-low)*.72, 2) for i in range(niches)]
    extrude(m, w, [(0, low), (w.length, low), (w.length, top), (0, top)], STONE, .5,
            shapes if m.detail else (), back=True, rim=TRIM)
    for v in shapes:
        fan(m, w, v, NICHE, -.4 if m.detail else .05)
    for i in range(niches+1):
        x, y = w.xy(step*i, .1)
        if spikes:
            pinnacle(m, x, y, low+.2 if m.detail else top-.6, top+1.05, .19)
        elif m.detail:
            w.panel(step*i, low, .22, top-low, TRIM, .12)
    w.box(w.length/2, low-.22, w.length, .5, .3, TRIM)


def nave(m):
    for side in (-1, 1):
        def run(x1, x2, y):   # keep the outside on the right
            return ((x1, -y), (x2, -y)) if side < 0 else ((x2, y), (x1, y))

        def at(w, x):
            return x-w.a[0] if side < 0 else w.a[0]-x

        # Clerestory above the aisle, then the taller choir wall.
        for lo, hi, base, stops in ((BAYS[0], BAYS[-1], 12, BAYS), (CHOIR[0], EAST, BASE, CHOIR)):
            a, b = run(lo, hi, NAVE)
            w = m.wall(a, b)
            bays = []
            for i, (p, q) in enumerate(zip(stops, stops[1:])):
                s = at(w, (p+q)/2)
                if base == 12:
                    bays.append(Bay(s, 15.5, 4.3, 7.9, 4))
                elif i == 0:
                    bays.append(Bay(s, 16.7, 2.8, 6.3, 3))
                else:
                    bays.append(Bay(s, 8.8, 4.0, 14.3, 4))
            facade(m, a, b, base, 25.1, bays, 3+(side > 0)*9+(base != 12)*17)
            w.box(w.length/2, 24.65, w.length, .4, .65, TRIM)
            if m.detail:
                w.box(w.length/2, 23.95, w.length, .18, .16, TRIM)
        # Two pitches measured across the main roof: steep above, softer at the gutter.
        y = side
        for (y1, z1), (y2, z2) in (((0, 31.95), (5.6, 26.25)), ((5.6, 26.25), (NAVE, 24.95))):
            p = [(-40, y*y1, z1), (-40, y*y2, z2), (EAST-.3, y*y2, z2), (EAST-.3, y*y1, z1)]
            m.quad(*(p if side > 0 else p[::-1])[::-1], ROOF)

        # Aisle with small paired lancets below its lean-to roof.
        a, b = run(BAYS[0], BAYS[-1], AISLE)
        w = m.wall(a, b)
        bays = [Bay(at(w, (p+q)/2), 5.5 if i == 0 else 3.9, 1.6 if i == 0 else 2.3, 3.6 if i == 0 else 5.2, 2)
                for i, (p, q) in enumerate(zip(BAYS, BAYS[1:]))]
        facade(m, a, b, BASE, 12.8, bays, 41+(side > 0)*8)
        w.box(w.length/2, 12.35, w.length, .4, .6, TRIM)
        p = [(BAYS[0], y*NAVE, 14.3), (BAYS[0], y*AISLE, 12.8), (BAYS[-1], y*AISLE, 12.8), (BAYS[-1], y*NAVE, 14.3)]
        m.quad(*(p if side > 0 else p[::-1])[::-1], ROOF)
        # Narthex side door
        s = at(w, -36.2)
        fan(m, w, pointed(s, .7, 2.1, 4.1, 4), TRIM, .1)
        fan(m, w, pointed(s, .7, 1.5, 3.2, 3), OAK, .16)
        for i in range(3):
            w.box(s, BASE, 3+i*.6, 1+i*.7, .65-BASE-i*.22, SHADE, .4)

        for x in BAYS[1:-1]:
            buttress(m, x, y*AISLE, 0, y, [(1.15, 5.8), (.85, 14.9)], 1.25)
            m.prism([(x-.7, y*11.75), (x+.7, y*11.75), (x+.7, y*10.6), (x-.7, y*10.6)][::-y], 14.9, 16.75, TRIM,
                    cap=False, roof=[(x-.04, y*11.75), (x+.04, y*11.75), (x+.04, y*10.6), (x-.04, y*10.6)][::-y])
            buttress(m, x, y*NAVE, 0, y, [(1.65, 21.6)], 1.15, 12)
            pinnacle(m, x, y*(NAVE+.15), 24.4, 26.95)
        for x in CHOIR[1:]:
            buttress(m, x, y*NAVE, 0, y, [(2.9, 6.5), (2.5, 13.6), (1.65, 21.9)], 1.35)
            pinnacle(m, x, y*(NAVE+.1), 24.2, 28.5 if x == CHOIR[-1] else 26.95, .4)
        for x, z in ((BAYS[0], 8.6), (CHOIR[0], 1.1)):
            a, b = run(x, BAYS[-1] if x < 0 else EAST, (AISLE if x < 0 else NAVE)+.06)
            t = m.wall(a, b)
            for h in ((1.1, 10.9) if x < 0 else (1.1, 7.6)):
                if m.detail:
                    t.box(t.length/2, h, t.length, .22, .2, TRIM)


def west_front(m):
    # Main face with the seven-light window, two walls deep to the gable.
    a, b = (WEST, 6.1), (WEST, -6.1)
    w = facade(m, a, b, BASE, 23.3, [Bay(6.1, 11.2, 6.9, 11.2, 7)], 5)
    m.quad((WEST, -6.1, 23.3), (-39.4, -6.1, 23.3), (-39.4, 6.1, 23.3), (WEST, 6.1, 23.3), LEAD)
    arcade(m, a, b, 23.3, 28, 7, True)
    gable(m, (-39.7, NAVE), (-39.7, -NAVE), 23, 25.2, 32.6, 34.3)
    g = m.wall((-39.7, NAVE), (-39.7, -NAVE))
    for i in range(3):   # trefoil light
        t = pi/2+tau*i/3
        fan(m, g, [(NAVE+.42*cos(t)+.44*cos(tau*k/7), 29.7+.42*sin(t)+.44*sin(tau*k/7)) for k in range(7)], PANE, .06)

    for y in (-1, 1):
        cx, cy = -40.45, y*7.4
        m.box(cx, cy, BASE, 3.1, 3.1, 23.2-BASE, STONE, bottom=False)
        m.box(cx, cy, 23.2, 3.35, 3.35, .35, TRIM)
        # Octagonal turret and crocketed spire
        r = 1.5
        ring = circle(cx, cy, r, 8, pi/8)
        m.prism(ring, 23.5, 28.7, STONE, cap=False)
        for t in m.walls(ring):
            shape = pointed(t.length/2, 24.8, .62, 2.9, 2)
            fan(m, t, shape, PANE, .04)
        if m.detail:
            for u, v in ring:
                m.column(u, v, 23.5, .15, 6.3, TRIM, 4, .05, cap=False)
        m.column(cx, cy, 28.6, 1.68, .3, TRIM, 8, phase=pi/8)
        m.column(cx, cy, 28.9, 1.2, 3.1, TRIM, 8, .16, phase=pi/8)
        m.column(cx, cy, 31.7, .12, .45, TRIM, 4, .38, cap=False)
        m.column(cx, cy, 32.15, .38, .45, TRIM, 4, .05)
        # Deep pair of angle buttresses
        buttress(m, WEST, y*7.45, -1, 0, [(3.0, 5.), (2.75, 13.2), (1.7, 20.8)], 2.1)
        m.prism([(WEST-2.75, y*7.45-1.1), (WEST-1.6, y*7.45-1.1), (WEST-1.6, y*7.45+1.1), (WEST-2.75, y*7.45+1.1)],
                13.1, 15.4, TRIM, cap=False,
                roof=[(WEST-2.75, y*7.45-.04), (WEST-1.6, y*7.45-.04), (WEST-1.6, y*7.45+.04), (WEST-2.75, y*7.45+.04)])
        pinnacle(m, WEST-2.4, y*7.45, 14.6, 16.4, .2)
        buttress(m, -40.4, y*8.9, 0, y, [(3.0, 5.), (2.7, 13.3), (1.0, 21.6)], 3.2)
        # Niches beside the porch
        w.panel(6.1-y*4.95, 4.9, .85, 2.9, NICHE, .06)

    # Porch, balcony and a deep, plain portal
    front = m.wall((WEST-1.35, 3.6), (WEST-1.35, -3.6))
    opening = pointed(3.6, .95, 4.7, 6.7, 6, .72)
    extrude(m, front, [(0, BASE), (7.2, BASE), (7.2, 8.8), (0, 8.8)], TRIM, 1.3, [opening], rim=STONE)
    for width in ((5.3,) if m.detail else ()):
        arch = pointed(3.6, .95, width, 6.7+(width-4.7)*.8, 6, .72)[2:]
        for p, q in zip(arch, arch[1:]):
            m.beam(front.pt(*p, .04), front.pt(*q, .04), .14, STONE, 4)
    fan(m, front, pointed(3.6, .95, 4.7, 6.7, 6, .72), ashlar("d8ccb3"), -1.25)
    for s in (-1, 1):
        front.panel(3.6+s*.98, .95, 1.55, 3.1, OAK, -1.15)
        if m.detail:
            front.panel(3.6+s*.98, .95, .07, 3.1, "3c281d", -1.1)
        pinnacle(m, *front.xy(3.6+s*3.25, .15), 7.2, 13.2, .36)
        front.box(3.6+s*3.25, BASE, .75, .75, 7.3-BASE, TRIM, .15)
        m.light(*front.pt(3.6+s*2.0, 4.2, .35), 4.5, "ffc58a", True)
    m.box(WEST-.65, 0, 8.8, 1.7, 7.6, .25, TRIM)
    rail = m.wall((WEST-1.42, 3.7), (WEST-1.42, -3.7))
    extrude(m, rail, [(0, 9.05), (7.4, 9.05), (7.4, 10.5), (0, 10.5)], TRIM, .25, back=True)
    if m.detail:
        for i in range(7):
            fan(m, rail, [(3.7+(i-3)*.86+.29*cos(tau*k/6), 9.78+.29*sin(tau*k/6)) for k in range(6)], NICHE, .05)
    for i in range(5):
        m.box(WEST-1.7-i*.2, 0, BASE, 1.6+i*.45, 5.2+i*.5, .92-BASE-i*.18, SHADE, bottom=False)


def transepts(m):
    x1, x2, mid = 1.3, 16.7, 9.
    for y in (-1, 1):
        Y = 15.2
        a, b = ((x1, -Y), (x2, -Y)) if y < 0 else ((x2, Y), (x1, Y))
        end = facade(m, a, b, BASE, 23.6, [Bay(7.7, 9.6, 5.4, 12.6, 5)], 60+y*3)
        arcade(m, a, b, 23.6, 28, 11, False)
        inner = Y-.75
        a, b = ((x1+.8, -inner), (x2-.8, -inner)) if y < 0 else ((x2-.8, inner), (x1+.8, inner))
        gable(m, a, b, 23, 25.2, 30.4, 30.9)
        for x, sx in ((x1, -1), (x2, 1)):
            # Side returns, each with one clerestory window
            near, far = sorted((y*NAVE, y*Y))
            p, q = ((x, near), (x, far)) if sx > 0 else ((x, far), (x, near))
            t = facade(m, p, q, BASE, 25.1, [Bay(3.55 if (y > 0) == (sx > 0) else 3.95, 16.5, 3., 6.5, 3)], 70+sx+y*4)
            t.box(t.length/2, 24.65, t.length, .4, .65, TRIM)
            roof = [(mid, 0, 29.65), (x, 0, 24.9), (x, y*(Y-.4), 24.9), (mid, y*(Y-.4), 29.65)]
            m.quad(*(roof if sx*y > 0 else roof[::-1]), ROOF)
            # Angle buttresses
            buttress(m, x-sx*.7, y*Y, 0, y, [(1.9, 6.5), (1.6, 14.2), (1.2, 21.5)], 1.4)
            if (sx, y) != (-1, 1):
                buttress(m, x, y*(Y-.8), sx, 0, [(1.5, 6.5), (1.2, 14.2), (.8, 21.5)], 1.4)
                cx, cy = x-sx*.8, y*14.6
                m.column(cx, cy, 23, .85, 5.2, STONE, 8, phase=pi/8)
                m.column(cx, cy, 28.1, 1., .25, TRIM, 8, phase=pi/8)
                m.column(cx, cy, 28.35, .72, 2.9, TRIM, 8, .07, phase=pi/8)
        for h in (1.1, 8.4):
            if m.detail:
                end.box(end.length/2, h, end.length, .25, .2, TRIM)

    # Domed stair turret on the north-west corner
    x, y, r = 1., 14.85, 1.62
    m.box(x, y, BASE, 3.1, 3.1, 21-BASE, STONE, bottom=False)
    m.prism([(x-1.55, y-1.55), (x+1.55, y-1.55), (x+1.55, y+1.55), (x-1.55, y+1.55)], 21, 22.2, STONE, cap=False,
            roof=[(x-1.15, y-1.15), (x+1.15, y-1.15), (x+1.15, y+1.15), (x-1.15, y+1.15)])
    ring = circle(x, y, r, 8, pi/8)
    m.prism(ring, 20.9, 31.8, STONE, cap=False)
    for t in m.walls(ring):
        for z, h in ((22.8, 3.), (26.9, 3.9)):
            fan(m, t, pointed(t.length/2, z, .64, h, 2), PANE if z > 25 else NICHE, .04)
        if m.detail:
            t.panel(t.length/2, 26.9, .1, 3.3, TRIM, .08)
    if m.detail:
        for u, v in ring:
            m.column(u, v, 21.5, .16, 10.9, TRIM, 4, .1)
    for z in (26.1, 31.6):
        m.column(x, y, z, r+.17, .35, TRIM, 8, phase=pi/8)
    m.lathe(x, y, [(1.5, 31.95), (1.42, 32.9), (1.12, 33.8), (.6, 34.55), (.22, 35.)], LEAD, 8)
    m.column(x, y, 34.95, .12, 1., LEAD, 5, .03)


def annexes(m):
    # Polygonal chapel and its lead roof, north of the choir
    x, y = 19.4, 10.6
    m.box(19.75, 8.6, BASE, 6.1, 1.9, 15.4-BASE, STONE, top=FLAT, bottom=False)
    ring = circle(x, y, 2.95, 8, pi/8)
    m.prism(ring, BASE, 5.3, SHADE, TRIM)
    ring = circle(x, y, 2.7, 8, pi/8)
    m.prism(ring, 5.3, 11.2, STONE, cap=False)
    for i, t in enumerate(m.walls(ring)):
        if i in (0, 1, 2, 7):
            fan(m, t, pointed(t.length/2, 6.3, 1.1, 3.8, 4 if m.detail else 2), PANE, .05)
            if m.detail:
                t.panel(t.length/2, 6.3, .11, 3.3, TRIM, .09)
    m.column(x, y, 11.0, 3., .35, TRIM, 8, phase=pi/8)
    m.column(x, y, 11.35, 2.95, 3.75, ROOF, 8, .1, phase=pi/8)

    # Flat-roofed vestry in the south-east angle, and its lower east wing
    m.box(20., -12.2, BASE, 6.6, 6.6, 15.8-BASE, STONE, top=FLAT, bottom=False)
    ring = [(16.7, -15.5), (23.3, -15.5), (23.3, -NAVE), (16.7, -NAVE)]
    for w in (m.wall(ring[0], ring[1]), m.wall(ring[1], ring[2])):
        w.box(w.length/2, 15.8, w.length, .4, .8, TRIM, -.1)
        for k in (.3, .7):
            for z in (2.2, 9.6):
                w.panel(w.length*k, z, 1.5, 2.9, PANE, .05)
                if m.detail:
                    w.panel(w.length*k, z, .12, 2.9, TRIM, .09)
                    w.box(w.length*k, z-.2, 1.9, .2, .2, TRIM)
    m.box(26.5, -10.4, BASE, 6.4, 5.6, 7.1-BASE, STONE, top=FLAT, bottom=False)
    w = m.wall((23.3, -13.2), (29.7, -13.2))
    w.box(3.2, 6.7, 6.6, .35, .55, TRIM)
    for k in (1.7, 4.7):
        w.panel(k, 2., 1.5, 2.8, PANE, .05)


def east_end(m):
    gable(m, (EAST, -NAVE), (EAST, NAVE), BASE, 25.2, 32.6, 34.2,
          [Bay(NAVE, 9.6, 5.6, 12.4, 5)], 90)
    w = m.wall((EAST, -NAVE), (EAST, NAVE))
    fan(m, w, pointed(NAVE, 26.6, .95, 2.8, 3), PANE, .06)
    for y in (-1, 1):
        buttress(m, EAST, y*6.9, 1, 0, [(2.3, 6.5), (2., 13.6), (1.2, 22.4)], 1.5)
        pinnacle(m, EAST-.25, y*6.05, 25.2, 27.4, .3)
    if m.detail:
        for h in (1.1, 7.6):
            w.box(w.length/2, h, w.length, .25, .2, TRIM)
    # Stone gateway reaching the neighbouring hall
    side = m.wall((EAST, -8.1), (46.9, -8.1))
    extrude(m, side, [(0, BASE), (8.5, BASE), (8.5, 7.75), (0, 7.75)], STONE, 2.4,
            [pointed(5.6, BASE+.01, 3.3, 5.9-BASE, 5)], back=False)
    # The far face repeats the same opening
    other = m.wall((46.9, -5.7), (EAST, -5.7))
    extrude(m, other, [(0, BASE), (8.5, BASE), (8.5, 7.75), (0, 7.75)], STONE, .1,
            [pointed(2.9, BASE+.01, 3.3, 5.9-BASE, 5)], rim=False)
    m.box(42.65, -6.9, 7.75, 8.5, 2.7, .35, TRIM)


def build(m):
    nave(m)
    west_front(m)
    transepts(m)
    annexes(m)
    east_end(m)
    m.faces = [tuple((x, y, z+LIFT) for x, y, z in f[:3])+(f[3],) for f in m.faces]
    m.lights = [(x, y, z+LIFT, *rest) for x, y, z, *rest in m.lights]
