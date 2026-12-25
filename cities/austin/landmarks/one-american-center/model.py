"""One American Center (600 Congress) · Austin, Texas.

Three interlocking slabs of pale precast rise 90, 106 and 122 m from south to
north. A terraced block wraps them on the west and south. A lower granite-capped
podium faces Congress, joined to the slabs by vaulted glass. Every roof falls on
one 3.9 m storey grid, so each window row is counted down from its parapet.
"""
from math import cos, hypot, pi, sin

from art import curtain, edges, glass, metal, warm, window

PLACE = {'name': 'One American Center',
 'at': [-97.74321399, 30.26860927],
 'angle': -17.32,
 'group': 'building',
 'order': 92,
 'view': [3, 0, 50.67, 17.86, 55, -50],
 'detail': 67,
 'replace': [[-0.31, -0.47, 3, 3]],
 'anchor': [-1, 22, 127.18]}

STOREY = 3.9
PALE = "ebe6dc"        # precast of the slabs
CREAM = "e5dac0"       # warmer limestone near the street
GRANITE = "775f54"
GRANITE_TOP = "8d7467"
SILL = "715f59"
TERRACE = "c6bcac"
FRAME = metal("8d7c74")
PANE = glass("39424f")
ROOMS = [window("454b56"), window("4b4b4e"), window("404957")]
VAULT = glass("6d7f8a")

X0, X1 = -18.7, 16.4   # west and east faces shared by the three slabs
MID = 3.0              # axis of the Congress entrance


def offset(ring, d):
    """Move each side of a counterclockwise ring outward by d, with mitres."""
    lines = []
    for (ax, ay), (bx, by) in edges(ring):
        n = hypot(bx-ax, by-ay)
        nx, ny = (by-ay)/n, (ax-bx)/n
        lines.append((nx, ny, nx*ax+ny*ay+d))
    out = []
    for (a, b, c), (p, q, r) in zip(lines[-1:]+lines[:-1], lines):
        det = a*q-b*p
        out.append(((c*q-b*r)/det, (a*r-c*p)/det))
    return out


def inside(ring, x, y):
    hit = False
    for (ax, ay), (bx, by) in edges(ring):
        if (ay > y) != (by > y) and x < ax+(y-ay)*(bx-ax)/(by-ay):
            hit = not hit
    return hit


def bevelled(x0, y0, x1, y1, c, corners="abcd"):
    """Rectangle with chosen corners cut, from the southwest counterclockwise."""
    out = []
    for key, x, y, first, last in (("a", x0, y0, (0, c), (c, 0)), ("b", x1, y0, (-c, 0), (0, c)),
                                   ("c", x1, y1, (0, -c), (-c, 0)), ("d", x0, y1, (c, 0), (0, -c))):
        out += [(x+first[0], y+first[1]), (x+last[0], y+last[1])] if key in corners else [(x, y)]
    return out


# The shallow V folds between slabs have a window on each side.
T1 = [(X0+2.6, 13.05), (13.8, 13.05), (X1, 14.9), (X1, 30.7), (13.9, 33.2),
      (X0+2.5, 33.2), (X0, 30.7), (X0, 14.9)]
T2 = [(X0+2.6, -7), (13.8, -7), (X1, -5.2), (X1, 11.2), (13.8, 13), (X0+2.6, 13),
      (X0, 11.2), (X0, -5.2)]
T3 = [(X0+2.5, -27), (13.9, -27), (X1, -24.5), (X1, -8.9), (13.8, -7.1), (X0+2.6, -7.1),
      (X0, -8.9), (X0, -24.5)]

W, S, N = -35.4, -33.9, 33.2
BASE = [(W+2.4, S), (-22.6, S), (-20.9, S+1.6), (-19.2, S), (13.2, S), (15.6, S+2.4), (15.6, -29),
        (13.8, -27.2), (13.8, -20), (-10, -20), (-10, 20), (-16.2, N), (W+2.4, N), (W, N-2.4),
        (W, 14.7), (W+1.6, 13), (W, 11.3), (W, -5.4), (W+1.6, -7.1), (W, -8.8),
        (W, -26.2), (W+1.6, -27.9), (W, -29.6), (W, S+2.4)]

# (outline, roof height). Upper steps hold a single, lower row of windows.
SLABS = [(T1, 114.0), (T2, 98.4), (T3, 82.9), (BASE, 40.1)]
STEPS = [(bevelled(-15.4, 16.1, 13.1, 30.2, 2.2), 117.9), (bevelled(-11.9, 18.9, 9.8, 27.3, 2), 121.8),
         (bevelled(-15.5, -4, 13.1, 14, 2.2, "ab"), 102.2), (bevelled(-11.4, -1, 9.9, 14, 2, "ab"), 106.0),
         (bevelled(-15.5, -24, 13.1, -6, 2.2, "ab"), 86.8), (bevelled(-11.4, -21, 9.9, -6, 2, "ab"), 90.6),
         (bevelled(-32.6, -31.6, 12.3, 22.3, 2.2, "abd"), 44.0),
         (bevelled(-29.5, -29.3, 9.6, 19.2, 2.1, "abd"), 47.9),
         (bevelled(-26.3, -26.7, -14, 16, 2, "ad"), 51.8)]


def fold(x, y, d=1.5, w=1.6):
    return [(x, y-w), (x-d, y), (x, y+w)]


# Congress podium. The lowest front has four folds and a central recess.
E = 37.2
FRONT = [(20.5, -32.6), (22.4, -34.3), (E-2.6, -34.3), (E, -31.7), *fold(E, -20.2), *fold(E, -6.8),
         (E, MID-3.1), (E-1.5, MID-1.6), (E-1.5, MID+1.6), (E, MID+3.1), *fold(E, 12.9), *fold(E, 25),
         (E, 32.4), (E-2.4, 34.8), (32.4, 34.8), (32.4, 32.9), (16, 32.9), (16, -32.6)]


def terrace(x, y0, y1, cut, deep):
    return [(16, y0), (x-2.3, y0), (x, y0+2.3), (x, MID-cut-deep), (x-deep, MID-cut), (x-deep, MID+cut),
            (x, MID+cut+deep), (x, y1-2.3), (x-2.3, y1), (16, y1)]


PODIUM = [(FRONT, 17.3), (terrace(34.5, -31, 32, 3.3, 1.9), 21.4), (terrace(31.5, -27.3, 29.7, 4.9, 1.9), 25.5)]
GALLERY = [(16, -26.3), (21.6, -26.3), (21.6, 29.4), (16, 29.4)]


def buried(x, y, z):
    """Leave out openings behind a taller part of the building."""
    for ring, top in SLABS+STEPS+PODIUM:
        if z < top+.15 and inside(ring, x, y):
            return True
    if z < 30.4 and inside(GALLERY, x, y):
        return True
    return abs(y-MID) < 4.9 and X1 < x < 30 and z < 31


def room(key):
    a, b, c = key
    seed = (a*73+b*151+c*37+(a*b*11 ^ c*29)) % 101
    return ROOMS[seed % 3] if seed < 20 else None


def opening(m, w, s, z, width, height, key, sill=.45, out=.05):
    """Bronze pane over a granite sill. About one room in five stays lit."""
    if buried(*w.xy(s, .4), z+height*.5):
        return
    paint = room(key) or PANE
    w.panel(s, z, width, height, paint, out)
    if m.detail:
        w.panel(s, z-sill, width, sill, SILL, out)
        w.panel(s, z, .12, height, FRAME, out+.04)


def row(m, ring, z, height, serial, floor, width=1.95, pitch=3.1, sill=.45):
    for i, w in enumerate(m.walls(ring)):
        # The narrow folds near the street stay plain in the overview.
        if w.length < (1.9 if m.detail or z > 17 else 2.5):
            continue
        n = max(1, round((w.length-.5)/pitch))
        step = (w.length-.5)/n
        for j in range(n):
            opening(m, w, .25+step*(j+.5), z, min(width, step*.68), height,
                    (serial*9+i, floor, j), sill)


def distant_grid(m, ring, top, serial, floors):
    """The same punched grid for the overview: dark columns behind pale belts.

    Occupied rooms keep their exact positions between the belts.
    """
    for i, w in enumerate(m.walls(ring)):
        if w.length < 1.9:
            continue
        n = max(1, round((w.length-.5)/3.1))
        step = (w.length-.5)/n
        wide = min(1.95, step*.68)
        columns = [[f for f in range(floors)
                    if not buried(*w.xy(.25+step*(j+.5), .4), top-STOREY*f-2.7)] for j in range(n)]
        seen = sorted({f for c in columns for f in c})
        if not seen:
            continue
        for j, c in enumerate(columns):
            if n == 1:
                for f in c:
                    w.panel(w.length/2, top-STOREY*f-3.8, wide, 2.2,
                            room((serial*9+i, round((top-STOREY*f)/STOREY), 0)) or PANE, .08)
                continue
            s = .25+step*(j+.5)
            if c:
                low = top-STOREY*c[-1]-3.9
                w.panel(s, low, wide, top-STOREY*c[0]-1.6-low, PANE, .06)
            for f in c:
                lit = room((serial*9+i, round((top-STOREY*f)/STOREY), j))
                if lit:
                    w.panel(s, top-STOREY*f-3.8, wide, 2.2, lit, .16)
        for f in seen[:-1] if n > 1 else ():
            w.panel(w.length/2, top-STOREY*f-5.5, w.length, 1.55, PALE, .22)


def parapet(m, ring, top, height=1.5):
    """Vertical granite band, sloping cap, and the terrace set inside it."""
    lip = offset(ring, .28)
    inner = offset(ring, -.55)
    mid = top-height*.5
    for (a, b), (c, d) in zip(edges(lip), edges(inner)):
        w = m.wall(a, b)
        if not all(buried(*w.xy(w.length*t, .3), top+.2) for t in (.03, .5, .97)):
            m.quad((*a, top-height), (*b, top-height), (*b, mid), (*a, mid), GRANITE)
            m.quad((*a, mid), (*b, mid), (*d, top+.25), (*c, top+.25), GRANITE_TOP)
    m.cap(inner, top+.25, TERRACE)


def guard(m, ring, top):
    if m.detail:
        path = offset(ring, -.65)
        for a, b in edges(path):
            x, y = (a[0]+b[0])/2, (a[1]+b[1])/2
            if not buried(x, y, top+1):
                m.wire((*a, top+1.15), (*b, top+1.15), .035, "5d5552")


def lunette(m, x, y, r, spring, base, paint, spokes=6):
    """Upright arched glazing facing Congress, with a broad bronze rim."""
    n = 12 if m.detail else 6
    w = m.wall((x, y-r), (x, y+r))
    w.panel(r, base, 2*r, spring-base, paint, 0)
    centre = w.pt(r, spring)
    arc = [(r+r*cos(pi*i/n), spring+r*sin(pi*i/n)) for i in range(n+1)]
    for (s, z), (u, v) in zip(arc, arc[1:]):
        m.tri(centre, w.pt(s, z), w.pt(u, v), paint)
        k = 1+.42/r
        rim = [(r+(q-r)*k, spring+(h-spring)*k) for q, h in ((s, z), (u, v))]
        m.quad(w.pt(s, z, .12), w.pt(*rim[0], .12), w.pt(*rim[1], .12), w.pt(u, v, .12), FRAME)
    for s in (-.2, 2*r+.2):
        w.panel(s, base, .42, spring-base, FRAME, .12)
    if m.detail:
        for i in range(1, spokes):
            a = pi*i/spokes
            m.beam(w.pt(r, spring, .06), w.pt(r+r*cos(a), spring+r*sin(a), .06), .055, FRAME, 3)
        for k in (.36, .7):
            ring = [w.pt(r+r*k*cos(pi*i/8), spring+r*k*sin(pi*i/8), .06) for i in range(9)]
            m.rail(ring, .05, FRAME, 3)
        for i in range(1, 5):
            w.panel(2*r*i/5, base, .1, spring-base, FRAME, .06)
        w.panel(r, spring-.08, 2*r, .16, FRAME, .07)


def barrel(m, x0, x1, y, r, spring):
    n = 12 if m.detail else 6
    k = r+.3
    arc = [(y+k*cos(pi*i/n), spring+k*sin(pi*i/n)) for i in range(n+1)]
    for (a, z), (b, t) in zip(arc, arc[1:]):
        m.quad((x0, a, z), (x1, a, z), (x1, b, t), (x0, b, t), VAULT)
    if m.detail:
        for i in range(1, 4):
            x = x0+(x1-x0)*i/4
            m.rail([(x, a, z) for a, z in arc], .07, FRAME, 3)


def quarter(m, y0, y1, low, top, ends, foot):
    """Half vault leaning on the slabs, with glazed quarter-round ends."""
    n = 6 if m.detail else 4
    arc = [(17.8+3.7*cos(pi*i/n/2), low+(top-low)*sin(pi*i/n/2)) for i in range(n+1)]+[(15.4, top)]
    for (a, z), (b, t) in zip(arc, arc[1:]):
        m.quad((a, y0, z), (a, y1, z), (b, y1, t), (b, y0, t), VAULT)
    for y, sign in ((y0, 1), (y1, -1)):
        if sign not in ends:
            continue
        fan = [(15.4, low)]+arc
        for p, q in zip(fan[1:], fan[2:]):
            tri = [(fan[0][0], y, low), (p[0], y, p[1]), (q[0], y, q[1])]
            m.tri(*(tri if sign > 0 else tri[::-1]), curtain("4d565c"))
        w = m.wall((15.4, y), (21.5, y)) if sign > 0 else m.wall((21.5, y), (15.4, y))
        w.panel(w.length/2, foot, w.length, low-foot, curtain("4d565c"), 0)
        m.rail([(a, y-.06*sign, z) for a, z in arc], .2, FRAME, 4)
        if m.detail:
            for a in (.25, .5, .75):
                m.beam((17.2, y-.05*sign, low), (17.8+3.7*cos(pi*a/2), y-.05*sign, low+(top-low)*sin(pi*a/2)),
                       .06, FRAME, 3)
            m.beam((15.6, y-.05*sign, low), (21.5, y-.05*sign, low), .08, FRAME, 3)
    if m.detail:
        count = round((y1-y0)/3.7)
        for i in range(1, count):
            y = y0+(y1-y0)*i/count
            m.rail([(a, y, z+.02) for a, z in arc], .06, FRAME, 3)


def storefronts(m, w, serial, start=.6):
    """Granite-framed shops, grouped in separate notched openings."""
    if w.length < 5:
        return
    n = max(1, round((w.length-start)/6.4))
    step = w.length/n
    for j in range(n):
        s = step*(j+.5)
        if buried(*w.xy(s, .4), 2):
            continue
        w.panel(s, .1, 4.5, 4.05, warm("695747") if (j+serial) % 3 else glass("353a40"), .06)
        if not m.detail:
            w.panel(s, 4.15, 5.2, .5, GRANITE, .3)
        else:
            w.box(s, 4.15, 5.2, .42, .5, GRANITE, .15)
            w.arch(s, 4.65, 1.9, .95, CREAM, .3, 6)
            for u in (-1.2, 1.2):
                w.box(s+u, -.4, .4, .32, 4.55, CREAM, .12)
            for u in (-2.4, 2.4):
                w.panel(s+u, -.4, .3, 4.55, GRANITE, .1)


def entrance(m):
    """Arched Congress portal below the smallest vault, with a blank lintel."""
    w = m.wall((E, MID-6), (E, MID+6))
    # A shallow frontispiece carries the arch across the recessed fold.
    w.box(6, -3.2, 9, 1.7, 13.4, CREAM, -.6)
    w.panel(6, 0, 8.2, 4.6, warm("8b6b4b"), .3)
    w.box(6, 4.7, 8.8, .7, .95, metal("a1968a"), .5)
    n = 12 if m.detail else 6
    for r, paint, out in ((4.05, CREAM, .3), (3.75, GRANITE, .34), (3.05, warm("70818a"), .38)):
        c = w.pt(6, 5.65, out)
        arc = [w.pt(6+r*cos(pi*i/n), 5.65+r*sin(pi*i/n), out) for i in range(n+1)]
        for a, b in zip(arc, arc[1:]):
            m.tri(c, a, b, paint)
    for u in (2.9, 9.1):
        m.column(*w.xy(u, .62), -.5, .42, 5.2, "bcae9b", 10 if m.detail else 6)
    w.box(6, 10.15, 5.2, .7, .55, GRANITE, .2)
    if m.detail:
        for u in (4.4, 6, 7.6):
            w.panel(u, 5.65, .1, 2.55 if u != 6 else 3.05, FRAME, .42)
        w.panel(6, 7.1, 5.2, .1, FRAME, .42)
        for u in (4, 6, 8):
            w.panel(u, 0, .12, 4.6, FRAME, .34)
        for u in (2.2, 9.8):
            for k in range(8):
                a, b = pi*k/4, pi*(k+1)/4
                m.tri(w.pt(u, 9, .3), w.pt(u+.62*cos(a), 9+.62*sin(a), .3),
                      w.pt(u+.62*cos(b), 9+.62*sin(b), .3), PANE)
    # Paired flags lean out from the sill. They hang limp from the pole.
    for side in (-1, 1):
        a = w.pt(6+side*.5, 10.7, .4)
        b = w.pt(6+side*3.2, 15.4, 2.6)
        m.beam(a, b, .07, metal("4d4744"), 4)
        p, q = [tuple(u+(v-u)*t for u, v in zip(a, b)) for t in (.55, .98)]
        # The hoist follows the pole. Blue field, white over red, no star.
        for t0, t1, d0, d1, paint in ((0, 1, 0, .8, "34507f"), (0, .5, .8, 2.4, "b5463e"),
                                      (.5, 1, .8, 2.4, "f3eee2")):
            hoist = [tuple(i+(j-i)*t for i, j in zip(p, q)) for t in (t0, t1)]
            corner = [(x, y, z-d) for (x, y, z), d in
                      ((hoist[0], d0), (hoist[1], d0), (hoist[1], d1), (hoist[0], d1))]
            m.quad(*corner, paint)
            m.quad(*corner[::-1], paint)
    m.light(*w.xy(6, 2.2), 4.4, 9, "ffc07a", True)


def rooftop(m):
    """Sunken plant court inside the top parapet, and three slim masts."""
    ring, top = STEPS[1]
    m.prism(offset(ring, .28), top-1.5, top-.75, GRANITE, cap=False)
    inner = offset(ring, -.55)
    m.sides(offset(ring, .28), top-.75, inner, top+.25, GRANITE_TOP)
    x0, y0, x1, y1 = -9.9, 23.2, 7.9, 25.9
    pit = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    m.cap(inner, top+.25, TERRACE, [pit[::-1]])
    m.sides(pit[::-1], 118.1, pit[::-1], top+.25, "a99c8d")
    m.cap(pit, 118.1, "8b857d")
    for x in (-6.7, -1, 4.7):
        m.box(x, 24.55, 118.1, 3.9, 1.7, 2.5, "a9aaa4", bottom=False)
        if m.detail:
            for dx in (-.95, .95):
                m.column(x+dx, 24.55, 120.6, .62, .22, "555f64", 10)
    m.box(-1, 21.1, top+.25, 6.2, 2.1, 1.1, "b9aea0", bottom=False)
    for x, y, z in ((-6.8, 26.3, 128.4), (-.9, 19.9, 128.1), (-9.4, 26.3, 127.9)):
        m.column(x, y, top+.2, .13, z-top-.2, metal("77746f"), 4 if m.detail else 3, .06)


def build(m):
    # Main volumes and the punched windows, storey by storey.
    for k, (ring, top) in enumerate(SLABS):
        # Limestone turns creamier under the granite belt of the lower block.
        foot = 18 if ring is BASE else -4 if ring is T1 else 17
        m.prism(ring, foot, top-1.5, PALE, cap=False)
        if ring is BASE:
            m.prism(ring, -4, foot, CREAM, cap=False)
        parapet(m, ring, top)
        guard(m, ring, top)
        floors = 0
        while top-STOREY*floors > (30 if ring in (T2, T3) else 21):
            if m.detail:
                level = round((top-STOREY*floors)/STOREY)
                row(m, ring, top-STOREY*floors-3.8, 2.2, k, level)
            floors += 1
        if not m.detail:
            distant_grid(m, ring, top, k, floors)
    for k, (ring, top) in enumerate(STEPS):
        m.prism(ring, top-STOREY-.6, top-1.4, PALE, cap=False)
        if k == 1:
            rooftop(m)
        else:
            parapet(m, ring, top)
        guard(m, ring, top)
        row(m, ring, top-3.2, 1.55, 5+k, round(top/STOREY), 1.95, 3.1, .25)

    # Granite belt and the lower west and south elevations.
    belt = offset(BASE, .14)
    m.prism(belt, 17, 18.1, GRANITE, cap=False)
    row(m, BASE, 12.7, 2.3, 21, 3)
    for w in m.walls(BASE):
        if w.length > 3 and not buried(*w.xy(w.length/2, .4), 3):
            w.panel(w.length/2, -4, w.length, 5, GRANITE, .06)
            if m.detail:
                n = round((w.length-.5)/3.1)
                for j in range(n):
                    s = .25+(w.length-.5)*(j+.5)/n
                    w.panel(s, 19, 1.95, .6, SILL, .05)
                    w.panel(s, 10.4, 1.95, .6, SILL, .05)
    south = m.walls(BASE)[3]
    storefronts(m, south, 1)
    storefronts(m, m.walls(BASE)[0], 2)

    # Three terraces on Congress, narrowing toward the glazed arches.
    for k, (ring, top) in enumerate(PODIUM):
        m.prism(ring, -4 if k == 0 else top-STOREY-.4, top-1.6, CREAM, cap=False)
        parapet(m, ring, top, 1.7)
        guard(m, ring, top)
        if k:
            row(m, ring, top-3.35, 1.5, 30+k, k, 2.15, 3.5, .2)
        else:
            row(m, ring, 11.4, 2.9, 30, 0, 2.15, 3.7)
            row(m, ring, 6.6, 2.7, 33, 1, 2.35, 3.2, .3)
    for i, w in enumerate(m.walls(FRONT)):
        if w.length > 2 and not buried(*w.xy(w.length/2, .4), 3):
            w.panel(w.length/2, -4, w.length, 5, GRANITE, .06)
            if abs(w.xy(w.length/2)[1]-MID) > 7:
                storefronts(m, w, i)

    # Glass between the slabs and podium. The cross vaults step down to the door.
    quarter(m, -26.3, 29.4, 25.5, 30.1, (1, -1), 21)
    quarter(m, -30.4, -26.3, 21.4, 26.1, (1,), 17)
    quarter(m, 29.4, 31.7, 21.4, 26.1, (-1,), 17)
    quarter(m, -33, -30.4, 17.3, 21.9, (1,), 0)
    for x0, x1, r, spring, foot in ((17.8, 30, 4.6, 25.7, 21.4), (29.8, 33, 3.2, 21.6, 17.3),
                                    (32.8, 36.1, 1.5, 17.5, 11)):
        barrel(m, x0, x1, MID, r, spring)
        lunette(m, x1, MID, r, spring, foot, curtain("4d565c"))
    entrance(m)
    m.light(31.5, MID, 22.5, 7, "ffc98f")
