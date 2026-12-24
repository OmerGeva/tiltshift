"""Notre Dame's Main Building: buff brick wings, banded slate and the gilded dome.

Local axes follow the building. The origin is the dome axis, x runs along the
long wings and -y faces the south steps. Heights are above grade at 223.9 m.
"""
from math import cos, sin, pi, tau, sqrt, hypot
from art import (brick, washed, shingle, glass, warm, brass, metal, circle,
                 rectangle, edges, along)
from architecture import steps

PLACE = dict(name='Main Building', at=[-86.2389821, 41.7030378], angle=2.45,
             group='landmark', detail=62, replace=[], anchor=[0, 0, 62],
             view=[0, -7, 24, 18.42, 60, 22])

buff = brick("ecd29a")
stone = "dccfb6"
hood = "66504a"
fascia = "51453f"
dark, pale = shingle("5a5558"), shingle("7d8d86")
deck = "4b4c4e"
tan = washed("cdb096")
tanlight = washed("dcc3a9")
bluish = "8d989f"
gilt = brass("f4c645")
iron = "33363a"
granite = "b98a76"
pane, occupied = glass("4a5b68"), warm("806a4c")

EAVE, FLAT = 19.15, 24.0
FLOORS = ((4.5, 3.25), (9.4, 3.15), (14.0, 3.25))

# East half of the brick outline, south door to north door, with bays per edge.
HALF = [((3.6, -34.95), 0), ((3.6, -34.5), 1), ((7.8, -34.5), 1), ((7.8, -33), 2),
        ((16, -33), 1), ((16, -29.2), 1), ((17.7, -27.9), 1), ((17.7, -24.3), 1),
        ((16, -22.9), 1), ((16, -19.2), 2), ((8, -19.2), 0), ((8, -17.6), 1),
        ((9.6, -16.4), 1), ((9.6, -13.2), 1), ((8, -12), 0), ((8, -10.3), 2),
        ((16.7, -10.3), 1), ((16.7, -13.3), 2), ((24.6, -13.3), 0), ((24.6, -13.7), 0),
        ((30.8, -13.7), 0), ((30.8, -13.3), 1), ((34.3, -13.3), 1), ((34.3, -8.3), 3),
        ((45.6, -8.3), 1), ((48.1, -5.6), 3), ((48.1, 4.6), 1), ((45.6, 7.3), 3),
        ((34.3, 7.3), 1), ((34.3, 12.3), 3), ((21.3, 12.3), 0), ((21.3, 11.8), 3),
        ((9.9, 11.8), 3), ((9.9, 23.3), 0)]


def outline():
    ring = [p for p, _ in HALF]
    count = [n for _, n in HALF]
    west = [(-x, y) for x, y in ring[::-1]]
    back = count[-2::-1] + [0]
    # The west pavilion alone has a small flat-roofed block on its north side.
    i = west.index((-34.3, 12.3))
    west[i+1:i+2] = [(-34.3, 11.4), (-37.7, 11.4), (-37.7, 7.3)]
    back[i:i+2] = [0, 1, 1, 3]
    count[-1] = 0
    return ring + west, count + back


def offset(ring, d):
    """Mitred outward offset of a counterclockwise outline."""
    out = []
    for i, (x, y) in enumerate(ring):
        a, b = ring[i-1], ring[(i+1) % len(ring)]
        k1, k2 = hypot(x-a[0], y-a[1]), hypot(b[0]-x, b[1]-y)
        n1, n2 = ((y-a[1])/k1, (a[0]-x)/k1), ((b[1]-y)/k2, (x-b[0])/k2)
        s = d/(1+n1[0]*n2[0]+n1[1]*n2[1])
        out.append((x+(n1[0]+n2[0])*s, y+(n1[1]+n2[1])*s))
    return out


def slope(m, a, b, c, d, n=7):
    """One roof plane from eave a-b to ridge d-c, in alternating slate courses."""
    if not m.detail:
        n = 3
    for i in range(n):
        p, q = along(a, d, i/n), along(b, c, i/n)
        r, s = along(b, c, (i+1)/n), along(a, d, (i+1)/n)
        tint = pale if i % 2 else dark
        if hypot(r[0]-s[0], r[1]-s[1]) < .01:
            m.tri(p, q, s, tint)
        elif hypot(p[0]-q[0], p[1]-q[1]) < .01:
            m.tri(p, r, s, tint)
        else:
            m.quad(p, q, r, s, tint)


def mansard(m, base, top, z=FLAT, only=None):
    for i, ((a, b), (d, c)) in enumerate(zip(edges(base), edges(top))):
        if only is None or i in only:
            slope(m, (*a, EAVE), (*b, EAVE), (*c, z), (*d, z))
            if m.detail:                       # iron cresting
                m.wire((*d, z+.42), (*c, z+.42), .045, iron)
                k = max(1, round(hypot(c[0]-d[0], c[1]-d[1])/1.6))
                for j in range(k):
                    p = along(d, c, (j+.5)/k)
                    m.wire((*p, z), (*p, z+.62), .04, iron)
    m.cap(top, z, deck)


def corners(x0, y0, x1, y1):
    return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]


def mirror(ring, s):
    return ring if s > 0 else [(-x, y) for x, y in ring[::-1]]


def cross(m, x, y, z, h=1.35):
    if m.detail:
        m.wire((x, y, z-.2), (x, y, z+h), .06, iron)
        m.wire((x-.36, y, z+h*.68), (x+.36, y, z+h*.68), .06, iron)


def gable(m, x, y, d, hw, z, low, peak, depth, face, roof=dark, over=.22, light=None, pw=.9):
    """A pointed front facing unit direction d, with its roof running back."""
    tx, ty = -d[1], d[0]

    def at(s, o, h):
        return (x+tx*s+d[0]*o, y+ty*s+d[1]*o, h)
    a, b, c, e, f = at(-hw, 0, z), at(hw, 0, z), at(hw, 0, low), at(0, 0, peak), at(-hw, 0, low)
    m.quad(a, b, c, f, face)
    m.tri(f, c, e, face)
    if m.detail or hw > 1:
        m.quad(b, at(hw, -depth, z), at(hw, -depth, low), c, roof)
        m.quad(at(-hw, -depth, z), a, f, at(-hw, -depth, low), roof)
    k = (peak-low)/hw*over
    m.quad(at(hw+over, over, low-k+.1), at(hw+over, -depth, low-k+.1),
           at(0, -depth, peak+.1), at(0, over, peak+.1), roof)
    m.quad(at(-hw-over, -depth, low-k+.1), at(-hw-over, over, low-k+.1),
           at(0, over, peak+.1), at(0, -depth, peak+.1), roof)
    if m.detail:
        for s in (-1, 1):                     # bargeboard thickness
            p, q = at(s*(hw+over), over, low-k-.14), at(0, over, peak-.14)
            u, v = at(0, over, peak+.1), at(s*(hw+over), over, low-k+.1)
            m.quad(*((q, p, v, u) if s < 0 else (p, q, u, v)), fascia)
    if light and (m.detail or hw < 1):
        z0, z1 = light
        m.quad(at(-pw/2, .05, z0), at(pw/2, .05, z0), at(pw/2, .05, z1), at(-pw/2, .05, z1), pane)
        if m.detail:
            m.quad(at(-.035, .08, z0), at(.035, .08, z0), at(.035, .08, z1), at(-.035, .08, z1), stone)


def pointed(w, s, z, width, h, tint, out, rise=.95):
    """A flat lancet panel."""
    m, spring = w.model, z+h-rise*width
    a, b = w.pt(s-width/2, spring, out), w.pt(s+width/2, spring, out)
    top = w.pt(s, z+h, out)
    w.panel(s, z, width, spring-z, tint, out)
    if m.detail:
        c, d = (w.pt(s+k*width*.36, spring+(z+h-spring)*.6, out) for k in (1, -1))
        m.quad(a, b, c, d, tint)
        m.tri(d, c, top, tint)
    else:
        m.tri(a, b, top, tint)


def lancet(w, s, z, width, h, tint):
    """Sash window below a heavy brown drip hood with a raised upper face."""
    m = w.model
    if not m.detail:
        m.tri(w.pt(s-width/2-.45, z+h*.6, .05), w.pt(s+width/2+.45, z+h*.6, .05),
              w.pt(s, z+h+.55, .05), hood)
        w.panel(s, z, width, h*.88, tint, .11)
        return
    spring, half = z+h-.95*width, width/2
    inner = [(-half, z+h*.52), (-half, spring), (-width*.36, spring+.57*width),
             (0, z+h), (width*.36, spring+.57*width), (half, spring), (half, z+h*.52)]
    o = half+.3
    outer = [(-o, z+h*.52), (-o, spring+.06), (-o*.73, spring+.74*width),
             (0, z+h+.44), (o*.73, spring+.74*width), (o, spring+.06), (o, z+h*.52)]
    for i in range(6):
        a, b, c, d = inner[i], inner[i+1], outer[i+1], outer[i]
        m.quad(w.pt(s+a[0], a[1], .2), w.pt(s+b[0], b[1], .2),
               w.pt(s+c[0], c[1], .2), w.pt(s+d[0], d[1], .2), hood)
        if 0 < i < 5:                         # weathered top edge
            m.quad(w.pt(s+d[0], d[1], .2), w.pt(s+c[0], c[1], .2),
                   w.pt(s+c[0], c[1]), w.pt(s+d[0], d[1]), hood)
    pointed(w, s, z, width, h, tint, .06)
    w.panel(s, z+h*.47, width, .1, stone, .09)
    w.panel(s, z, .08, h*.8, stone, .085)
    w.panel(s, z-.24, width+.4, .24, stone, .1)


def room(edge, bay, floor):
    """Repeatable scatter of occupied rooms, about one in six."""
    return occupied if (edge*7+bay*11+floor*5+edge*bay) % 13 in (2, 9) else pane


def brickwork(m):
    ring, bays = outline()
    m.sides(ring, -.6, ring, 18.0, buff)
    eave = offset(ring, .7)
    m.sides(ring, 18.0, eave, 18.72, stone)
    m.sides(eave, 18.72, eave, EAVE, fascia)
    m.cap(eave, EAVE, deck)
    for i, (w, n) in enumerate(zip(m.walls(ring), bays)):
        if w.length > 1:
            w.panel(w.length/2, 3.35, w.length, .32, stone, .07)
            if m.detail:
                w.panel(w.length/2, 17.5, w.length, .2, hood, .06)
                k = max(1, round(w.length/1.9))
                for j in range(k):            # paired-looking eaves brackets
                    s = (j+.5)*w.length/k
                    a, b, c, d = (w.pt(s-.15, 17.5, .1), w.pt(s+.15, 17.5, .1),
                                  w.pt(s+.15, 18.72, .66), w.pt(s-.15, 18.72, .66))
                    m.quad(a, b, c, d, stone)
        for j in range(n):
            s = (j+.5)*w.length/n
            width = min(1.35, w.length*.42)
            for f, (z, h) in enumerate(FLOORS):
                lancet(w, s, z, width, h, room(i, j, f))
            if m.detail:
                w.panel(s, .75, width+.36, 2.1, stone, .04)
                w.panel(s, .9, width, 1.65, room(i, j, 5), .07)


def roofs(m):
    # Main range between the pavilions, then the north and south arms.
    mansard(m, corners(-28, -11, 28, 12.5), corners(-28, -6.4, 28, 7.8))
    mansard(m, corners(-10.6, 6, 10.6, 24), corners(-6.4, 6, 6.4, 19.7), 23.5, (1, 2, 3))
    mansard(m, corners(-8.7, -24, 8.7, -6), corners(-4.2, -24, 4.2, -6), FLAT+.02, (1, 3))
    mansard(m, corners(-16.7, -33.7, 16.7, -18.5), corners(-12.4, -29.1, 12.4, -23.3), 23.88)
    apex = (0, -26.6, 27.9)
    for a, b in edges(corners(-8.5, -35.2, 8.5, -18)):
        slope(m, (*a, EAVE), (*b, EAVE), apex, apex, 9)
    gable(m, 0, -35.05, (0, -1), 3.6, 18.6, 20.9, 25.2, 7.4, buff)
    cross(m, 0, -35, 25.4, 1.1)
    cross(m, 0, -26.6, 27.9)
    for s in (-1, 1):
        wing = [(28, -9), (45.9, -9), (48.8, -5.9), (48.8, 4.9), (45.9, 8), (28, 8)]
        flat = [(28, -5), (43.6, -5), (44.6, -4), (44.6, 3), (43.6, 4), (28, 4)]
        mansard(m, mirror(wing, s), mirror(flat, s), 24.1, range(5) if s > 0 else (0, 1, 2, 3, 4))
        p, q = (28*s, -7, 26.9), (28*s, 6, 26.9)
        a, b, c, d = [(*v, EAVE) for v in corners(28*s-7, -14, 28*s+7, 13)]
        slope(m, a, b, p, p, 9)
        slope(m, b, c, q, p, 9)
        slope(m, c, d, q, q, 9)
        slope(m, d, a, p, q, 9)
        gable(m, 27.7*s, -13.8, (0, -1), 3.1, 18.6, 20.2, 23.6, 6.5, buff)
        gable(m, 28*s, 12.75, (0, 1), 1.7, 18.6, 21.4, 23.5, 5, buff, light=(19.6, 21.5))
        cross(m, 28*s, -7, 26.9)
        cross(m, 28*s, 6, 26.9)
        for bay, top in (([(16.7, -29.6), (18.4, -28.2), (18.4, -24), (16.7, -22.6)], (13.8, -26.1, 22.3)),
                         ([(8.7, -18), (10.3, -16.8), (10.3, -12.8), (8.7, -11.6)], (5.8, -14.8, 22.35))):
            pts = mirror(bay, s)
            for a, b in zip(pts, pts[1:]):
                slope(m, (*a, EAVE), (*b, EAVE), (top[0]*s, *top[1:]), (top[0]*s, *top[1:]), 5)
        # Gabled dormers, set just behind the gutter.
        for x, y, d in ((40.4, -8.4, (0, -1)), (40.2, 7.4, (0, 1)), (48.2, -.5, (1, 0)),
                        (17.6, 11.9, (0, 1)), (10.6+1.4, 11.9, (0, 1)), (13.9, -10.4, (0, -1)),
                        (5.25, 23.4, (0, 1)), (11.6, -33.1, (0, -1)), (11.4, -19.1, (0, 1)),
                        (8.1, -10.6, (1, 0)), (8.1, -18.3+.3, (1, 0))):
            small = abs(x-8.1) < .1
            gable(m, x*s, y, (d[0]*s, d[1]), .62 if small else .95, 19.2, 21.3, 22.45, 3.6,
                  stone, light=(19.75, 21.3), pw=.65 if small else 1.05)
        # Corbelled chimneys.
        for y in (-3.55, 3.65):
            m.box(20.6*s, y, 23.9, 1.7, 1.8, 4.5, buff, bottom=False)
            m.box(20.6*s, y, 28.4, 2.15, 2.25, .9, stone, top=fascia)
        # Skylights and the pale roof hatches seen from above.
        for x, y, z, w, d in ((35.2, -.5, 24.1, 5.5, 2.2), (12.7, .5, 24, 2.3, 1.6)):
            m.box(x*s, y, z, w, d, .55, metal("cfd3cf"), top=glass("5f98a4"), bottom=False)
        if m.detail:
            m.box(6.1*s, -24.5, 23.88, 1.3, 1.5, .8, "ddd8c9", bottom=False)
            m.box(43*s, -2.1, 24.1, 1.1, 1.1, .7, "ddd8c9", bottom=False)
            m.box(10.2*s, .6, 24, 1.2, 1.5, .7, "b5b7b4", bottom=False)
    for y, z in ((14.9, 23.5), (-14.4, 24.02)):
        pyramid = rectangle(0, y, 2.9, 2.9)
        m.prism(pyramid, z, z+.35, metal("cfd3cf"), cap=False)
        m.prism(pyramid, z+.35, z+1.1, glass("5f98a4"), cap=False, roof=rectangle(0, y, .05, .05))


def towers(m):
    for s in (-1, 1):
        x, y = 19.3*s, -10.7
        m.box(x, y, 18, 5.2, 5.2, 6.5, buff, top=False, bottom=False)
        for z, half, high, tint in ((24.4, 2.95, .5, stone),):
            m.box(x, y, z, half*2, half*2, high, tint)
        for (r0, z0), (r1, z1) in (((2.85, 24.9), (2.1, 26.6)), ((2.1, 26.6), (1.35, 28.7)),
                                  ((1.62, 28.7), (0, 32.7))):
            base = rectangle(x, y, 2*r0, 2*r0)
            for a, b in edges(base):
                k = r1/r0
                c, d = ((x+(p-x)*k, y+(q-y)*k, z1) for p, q in (b, a))
                slope(m, (*a, z0), (*b, z0), c, d, 3)
        m.box(x, y, 28.55, 3.24, 3.24, .15, fascia, top=False)
        cross(m, x, y, 32.6, 1.2)
        for i, w in enumerate(m.walls(rectangle(x, y, 5.2, 5.2))):
            for j in (-1, 1):
                pointed(w, 2.6+j*.82, 20.6, 1.36, 2.95, hood, .05)
                pointed(w, 2.6+j*.82, 20.7, .95, 2.5, pane, .1)
            d = ((0, -1), (1, 0), (0, 1), (-1, 0))[i]
            gable(m, x+d[0]*2.35, y+d[1]*2.35, d, .62, 25, 26.5, 27.6, 1.3, stone,
                  light=(25.25, 26.4) if m.detail else None, pw=.62, over=.15)


def octagon(a, z=0):
    """Regular octagon with flats to the cardinal points. a is centre to flat."""
    return circle(0, 0, a/cos(pi/8), 8, pi/8)


def ringbox(m, a, z, top, tint, cap=None):
    m.prism(octagon(a), z, top, tint, cap)


def rotunda(m):
    m.box(0, 0, 23.4, 15.5, 15.5, 3.9, tan, top=False, bottom=False)
    for w in m.walls(rectangle(0, 0, 15.5, 15.5)):
        for s in (2, 13.5):
            w.panel(s, 24.4, 2.9, 2.2, bluish, .06)
    m.box(0, 0, 27.3, 16.4, 16.4, .5, tanlight)
    m.box(0, 0, 27.8, 15.6, 15.6, .75, tan)
    lower, upper = octagon(6.65), octagon(6.25)
    m.prism(lower, 28.55, 33.1, bluish, cap=False)
    ringbox(m, 7.05, 33.1, 33.85, tanlight)
    m.prism(upper, 33.85, 41.2, bluish, cap=False)
    ringbox(m, 6.55, 41.2, 41.75, tan)
    ringbox(m, 7.35, 41.75, 42.35, tanlight)
    ringbox(m, 6.6, 42.35, 43.75, tan)
    if m.detail:
        ringbox(m, 6.85, 43.45, 43.8, tanlight)
    n = 8 if m.detail else 4
    for w in m.walls(lower):
        # circle() starts at 22.5 degrees, so every other face is cardinal.
        mid = w.xy(w.length/2)
        cardinal = min(abs(mid[0]), abs(mid[1])) < .1
        c = w.length/2
        if cardinal:
            for s in (-1, 1):
                w.box(c+s*2.55, 28.5, 1.95, 1.5, .85, tan, .6)
                w.box(c+s*2.55, 32.95, 2.1, 1.65, .95, tanlight, .6)
                for t in (-.5, .5) if m.detail else (0,):
                    m.column(*w.xy(c+s*2.55+t, .92), 29.35, .3 if m.detail else .7, 3.6, tan, n,
                             .26 if m.detail else .7, cap=False)
                if m.detail:
                    for t in (-.6, .6):
                        x, y = w.xy(c+s*2.55+t, .92)
                        m.column(x, y, 33.9, .24, .5, tan, 5)
                        m.column(x, y, 34.4, .3, .55, tanlight, 6, .05)
            for t in (-.72, .72):
                w.panel(c+t, 29.6, 1.25, 3.1, tanlight, .05)
                w.panel(c+t, 29.75, 1, 2.8, pane, .09)
            w.box(c, 28.55, 3.1, .25, .85, tanlight, .55)
        else:
            for s in (.35, w.length-.35) if m.detail else ():
                w.box(s, 28.55, .7, .3, 4.55, tan, .12)
            k = 12 if m.detail else 6
            for r, tint, out in ((.85, tan, .06), (.55, pane, .1))[0 if m.detail else 1:]:
                hub = w.pt(c, 31.75, out)
                pts = [w.pt(c+r*cos(tau*i/k), 31.75+r*sin(tau*i/k), out) for i in range(k)]
                for a, b in edges(pts):
                    m.tri(hub, a, b, tint)
            if m.detail:
                w.box(c, 28.55, w.length, .2, .7, tanlight, .3)
    for w in m.walls(upper):
        mid = w.xy(w.length/2)
        cardinal = min(abs(mid[0]), abs(mid[1])) < .1
        c = w.length/2
        if cardinal:
            for s in (-1, 1):
                if m.detail:
                    w.box(c+s*2.4, 33.85, 1.7, .95, 1.5, tan, .4)
                w.box(c+s*2.4, 41.05, 1.75, 1, .75, tan, .4)
                for t in (-.42, .42) if m.detail else (0,):
                    m.column(*w.xy(c+s*2.4+t, .58), 35.35, .29 if m.detail else .65, 5.7, tanlight, n,
                             .25 if m.detail else .65, cap=False)
            if m.detail:
                w.arch(c, 34.3, 2.95, 5.35, tan, .1, 8)
            w.arch(c, 34.3, 2.3, 4.85, warm("a98a58"), .15, 8 if m.detail else 4)
            if m.detail:
                for t in (-.4, .4):
                    w.panel(c+t, 34.3, .1, 4.5, tanlight, .19)
                for z in (35.7, 37.2, 38):
                    w.panel(c, z, 2.25, .1, tanlight, .2)
                for s in (-1, 1):             # shallow pointed hood
                    m.beam(w.pt(c+s*1.75, 39.5, .2), w.pt(c, 40.6, .2), .17, hood, 4)
            # Low pediment over the paired columns.
            a, b, t = w.pt(c-3.35, 42.35, 1.05), w.pt(c+3.35, 42.35, 1.05), w.pt(c, 43.75, 1.05)
            e, f, g = w.pt(c-3.35, 42.35, 0), w.pt(c+3.35, 42.35, 0), w.pt(c, 43.75, 0)
            w.box(c, 41.75, 6.7, 1.1, .6, tanlight, .55)
            m.tri(a, b, t, tan)
            m.quad(b, f, g, t, fascia)
            m.quad(e, a, t, g, fascia)
            if m.detail:
                for p, q in ((a, t), (t, b)):
                    m.beam(p, q, .13, tanlight, 4)
        else:
            for s in (.38, w.length-.38) if m.detail else ():
                w.box(s, 33.85, .76, .35, 7.35, tanlight, .14)
            if m.detail:
                w.arch(c, 35.4, 1.9, 4.2, tan, .08, 6)
            w.arch(c, 35.6, 1.3, 3.6, "9b8270", .13, 6 if m.detail else 3)
            if m.detail:
                for s in (-1, 1):
                    m.beam(w.pt(c+s*1.2, 39.5, .2), w.pt(c, 40.35, .2), .15, hood, 4)

    # Eight gilded panels. The lidar rings fit an ellipse on this springline.
    rings, count = [], 9 if m.detail else 5
    for i in range(count+1):
        t = pi/2*.75*i/count
        rings.append((octagon(6.2*cos(t)), 43.75+7.75*sin(t)))
    for (a, z), (b, top) in zip(rings, rings[1:]):
        m.sides(a, z, b, top, gilt)
    # Stepped lantern and the generalized 1880s gilded figure.
    for a, z, top, tint in ((2.5, 50.75, 51.35, tan), (1.95, 51.35, 52.6, tan), (2.2, 52.6, 53.05, tanlight),
                            (1.45, 53.05, 54.2, tan), (1.7, 54.2, 54.6, tanlight)):
        ringbox(m, a, z, top, tint)
    m.lathe(0, 0, [(1.4, 54.6), (1.3, 55.05), (.72, 55.7)], gilt, 8)
    n = 10 if m.detail else 6
    m.lathe(0, 0, [(.88, 55.65), (.74, 56.6), (.8, 57.7), (.68, 58.7), (.72, 59.3), (.24, 59.75),
                   (.27, 59.95), (.33, 60.25), (.24, 60.6), (0, 60.8)], gilt, n)
    if m.detail:
        for s in (-1, 1):
            m.beam((.6*s, 0, 59.2), (.86*s, -.35, 58.1), .2, gilt, 5)
            m.beam((.86*s, -.35, 58.1), (1.0*s, -.75, 57.75), .13, gilt, 5)
            for t in (.25, .55):
                m.beam((t*s, -.6, 55.8), (t*.7*s, -.55, 58.6), .1, gilt, 3)


def entrances(m):
    front = m.wall((-3.6, -34.95), (3.6, -34.95))
    for f, (z, h) in enumerate(FLOORS):
        if f:
            for j in (-1, 1):
                lancet(front, 3.6+j*.92, z, 1.2, h, room(3, j+1, f))
    front.panel(3.6, 13.25, 7.2, .28, stone, .06)
    for j in (-.45, .45):
        front.panel(3.6+j, 21.6, .62, 1.7, pane, .18)
        if m.detail:
            front.panel(3.6+j, 21.38, .78, .2, stone, .2)
    # South porch: granite columns, flat roof and the long stair.
    m.box(0, -36.85, -.4, 16.4, 4.5, 3.4, buff, top=stone, bottom=False)
    m.box(0, -36.95, 7.75, 16.8, 4.1, .55, stone)
    m.box(0, -36.95, 8.3, 17.2, 4.3, .6, hood, top=deck)
    for x in (-7.6, -6.7, -2.6, -1.8, 1.8, 2.6, 6.7, 7.6):
        m.column(x, -38.45, 3, .31, 4.75, granite, 8 if m.detail else 4, .27, cap=False)
        if m.detail:
            m.box(x, -38.45, 3, .78, .78, .5, stone, bottom=False)
            m.box(x, -38.45, 7.4, .74, .74, .35, stone, top=False)
    front.panel(3.6, 3.05, 2.6, 3.9, hood, .06)
    for j in (-.55, .55):
        front.panel(3.6+j, 3.05, 1, 3, warm("7d5138"), .1)
    m.light(0, -37.2, 7.2, 9, "ffc583")
    steps(m.wall((-8, -39.1), (8, -39.1)), 8, 3, 5.4, 7.8, 2.95, "c9c4b8", count=18, base=-.4)
    for s in (-1, 1):
        m.box(3.0*s, -41, -.4, .7, 3.8, 3.2, stone, bottom=False)
        m.box(3.0*s, -44.6, -.4, .7, 3.4, 2.3, stone, bottom=False)
        m.box(3.0*s, -48, -.4, .7, 3.4, 1.65, stone, bottom=False)
    if m.detail:
        ring = [(-8.4, -34.6), (-8.4, -38.9), (8.4, -38.9), (8.4, -34.6)]
        for a, b in zip(ring, ring[1:]):
            m.wire((*a, 9.45), (*b, 9.45), .05, iron)
            k = round(hypot(b[0]-a[0], b[1]-a[1])/.9)
            for j in range(k+1):
                p = along(a, b, j/k)
                m.wire((*p, 8.9), (*p, 9.6), .035, iron)
    # North porch and the paired low service blocks, both in the 2017 survey.
    m.box(0, 25.3, -.4, 12.6, 4, 8.6, buff, top=False, bottom=False)
    m.box(0, 25.35, 8.2, 13.1, 4.3, .4, stone, top=deck)
    north = m.wall((6.3, 27.3), (-6.3, 27.3))
    for s in (2.2, 4.94, 7.66, 10.4):
        lancet(north, s, 3.9, 1.35, 3.3, pane)
    back = m.wall((9.9, 23.3), (-9.9, 23.3))
    for j, s in enumerate((1.75, 5.05, 8.3, 11.5, 14.75, 18.05)):
        for f in (1, 2):
            lancet(back, s, FLOORS[f][0], 1.35, FLOORS[f][1], room(41, j, f))
    for s in (-1, 1):
        m.box(16.8*s, 14, -.4, 10.6, 5, 3.7, buff, top=False, bottom=False)
        m.box(16.8*s, 14, 3.3, 11, 5.3, .25, stone, top=deck)
        # Side doors in the pavilions, reached by straight iron flights.
        x = 27.6*s
        w = m.wall((x-3, -13.7), (x+3, -13.7))
        w.panel(3, 3.45, 2.1, 3.7, hood, .06)
        w.panel(3, 3.45, 1.6, 3.2, warm("7d5138"), .1)
        gable(m, x, -14.55, (0, -1), 1.35, 7.0, 7.15, 8.5, 1, hood)
        for f in (1, 2):
            for j in (-1, 1):
                lancet(w, 3+j*.85, FLOORS[f][0], 1.1, FLOORS[f][1], room(29+s, j+1, f))
        w.panel(3, 20.0, 1.25, 1.9, hood, .18)
        w.panel(3, 20.1, .8, 1.65, pane, .23)
        m.box(x, -14.75, 3.15, 2.2, 2.2, .2, iron)
        n = 12 if m.detail else 1
        for j in range(n):                    # alternating tread and shadow
            y0, y1, z0, z1 = -20.8+5*j/n, -20.8+5*(j+1)/n, .1+3.2*j/n, .1+3.2*(j+1)/n
            m.quad((x-.95, y0, z0), (x+.95, y0, z0), (x+.95, y1, z1), (x-.95, y1, z1),
                   "686c6e" if j % 2 else "44474a")
        for t in (-1, 1):
            m.beam((x+t, -20.8, .15), (x+t, -15.8, 3.2), .13, iron, 4)
            if m.detail:
                m.wire((x+t, -20.8, 1.1), (x+t, -15.8, 4.25), .05, iron)
                for j in range(6):
                    y, z = -20.8+j, .1+j*.64
                    m.wire((x+t, y, z), (x+t, y, z+1), .04, iron)
                m.wire((x+t, -15.8, 4.25), (x+t, -13.8, 4.25), .05, iron)


def build(m):
    brickwork(m)
    roofs(m)
    towers(m)
    rotunda(m)
    entrances(m)
