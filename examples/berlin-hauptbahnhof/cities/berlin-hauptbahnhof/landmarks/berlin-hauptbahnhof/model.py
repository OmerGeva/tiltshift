"""Berlin Hauptbahnhof. A curved glass train hall crossed by a glazed hall between two bridging office blocks.

The hall is published as 321 m long, up to 66 m wide and 16 m high, the office blocks as 46 m high and the vent tower as 60 m.
Plan positions and the other heights are rounded from Berlin's open building model. Bays, frames, glass bars, platforms,
trains and shops are judged by eye. Metres, with the origin at the crossing. +X runs east and +Y north.
"""
from math import cos, hypot, pi, sin
from art import clear_glass, curtain, glass, lit, metal, pavers, warm, washed

SKEW = .427                      # the blocks lean west as they run north
MID, BLOCK, HALF = .8, 34, 12    # centre line, block offset and half width
SOUTH, NORTH = -88.5, 72
LEVELS = [6, 14, 22, 30, 38, 46]
BAYS = 18
WEST, EAST = -178, 130
DECK, SPRING, RISE = 9, 11.5, 16
WIDTH = 32


def at(u, y):
    return u-SKEW*y, y


PLACE = dict(name="Berlin Hauptbahnhof", at=[13.369389, 52.525083], angle=0,
             group="attraction", view=[8, -12, 14, 16.9, 60, -30], detail=90, anchor=[0, 0, 50],
             # The streets under the west end of the train hall stay on the map, so the lot stops short of them.
             replace=[[at(-45.4, SOUTH), at(47, SOUTH), at(47, NORTH), at(-45.4, NORTH)],
                      [(-72, -59), at(-45, -59), at(-45, 14), (-72, 14)],
                      [at(46, -37), (129, -34), (129, 35), at(46, 35)],
                      [(-60.5, -75.5), at(-45, -75.5), at(-45, -59), (-60.5, -59)]],
             lot=dict(ground=[at(-46.4, SOUTH-1), at(48, SOUTH-1), at(48, -38), (100, -38), (130, -35), (130, 36), at(48, 36),
                              at(48, NORTH+1), at(-46.4, NORTH+1), at(-46.4, 15), (-73, 15), (-73, -60), (-61.5, -60),
                              (-61.5, -76.5), at(-46.4, -76.5)], surface="plaza"))

PANE = clear_glass("4f7f9c")
SKIN = curtain("78a9a8")
FAR = glass("7f9fb0")
FRAME = washed("757c80")
EDGE = lit("a3b0bd")
STEEL = metal("8d979c")
BAR = metal("a9b5ba")
DARK = "34393d"
ROOF = "4a4e51"
CONCRETE = "b9b6ad"
BALLAST = "6b645c"
PLATFORM = washed("c9c5ba")
CANOPY = "dfddd4"
SOLAR = "2c3d57"
FLOOR = pavers("c2beb4")
SHOP = warm("d9c6a4")
SIGN = lit("e9ecee")
LAMP = lit("efe6d0")
RED = "b3262b"
WHITE = "e6e8e8"


def axis(x):
    """Centre line of the train hall, straightening towards the east."""
    return 2.3-70.3*((EAST-x)/(EAST-WEST))**2.3 if x < EAST else 2.3


def stations(n):
    """Points an equal distance apart along the hall, each with its northward normal."""
    fine = [WEST+(EAST-WEST)*i/400 for i in range(401)]
    run = [0]
    for a, b in zip(fine, fine[1:]):
        run.append(run[-1]+hypot(b-a, axis(b)-axis(a)))
    out, j = [], 0
    for i in range(n+1):
        want = run[-1]*i/n
        while j < 399 and run[j+1] < want:
            j += 1
        x = fine[j]+(fine[j+1]-fine[j])*(want-run[j])/(run[j+1]-run[j])
        slope = (axis(x+.5)-axis(x-.5))
        k = hypot(1, slope)
        out.append((x, axis(x), -slope/k, 1/k))
    return out


def off(s, v, z):
    return s[0]+v*s[2], s[1]+v*s[3], z


def arch(n, out=0):
    """A basket arch: steep at the deck, flat over the tracks."""
    ring = []
    for i in range(n+1):
        a = pi*i/n
        c, s = cos(a), sin(a)
        ring.append(((WIDTH+out)*(1 if c > 0 else -1)*abs(c)**.8, SPRING+(RISE+out)*max(0, s)**.8))
    return ring


def between(p, q, t):
    return tuple(a+(b-a)*t for a, b in zip(p, q))


def viaduct(m, line):
    """The track deck with its edge beams, three platforms and steel columns."""
    for a, b in zip(line, line[1:]):
        for v, p, q in ((34, b, a), (-34, a, b)):
            m.quad(off(p, v, DECK), off(q, v, DECK), off(q, v, SPRING), off(p, v, SPRING), CONCRETE)
        m.quad(off(a, -34, SPRING-.4), off(b, -34, SPRING-.4), off(b, 34, SPRING-.4), off(a, 34, SPRING-.4), BALLAST)
        m.quad(off(a, 34, DECK), off(b, 34, DECK), off(b, -34, DECK), off(a, -34, DECK), DARK)
        for v in (18, 0, -18):
            for w, z, tint in ((4.5, .6, PLATFORM), (.5, 4.1, LAMP)):
                m.quad(off(a, v-w, SPRING+z), off(b, v-w, SPRING+z), off(b, v+w, SPRING+z), off(a, v+w, SPRING+z), tint)
    for s, d in ((line[0], 1), (line[-1], -1)):
        m.quad(off(s, 34*d, DECK), off(s, -34*d, DECK), off(s, -34*d, SPRING), off(s, 34*d, SPRING), CONCRETE)
    if m.detail:
        # Rails, only where they show beyond the glass.
        for a, b in ((line[0], line[1]), (line[-4], line[-3]), (line[-3], line[-1])):
            for v in (29, 24.7, 11.3, 6.7, -6.7, -11.3, -24.7, -29):
                for w in (v-.75, v+.75):
                    m.quad(off(a, w-.12, SPRING-.3), off(b, w-.12, SPRING-.3), off(b, w+.12, SPRING-.3), off(a, w+.12, SPRING-.3), BAR)
        for s in line:
            for v in (31, 11, -11, -31):
                x, y, _ = off(s, v, 0)
                if not inside_blocks(x, y):
                    m.column(x, y, 0, .6, DECK, DARK, n=6, cap=False)


def train_hall(m):
    n, k = (24, 12) if m.detail else (12, 6)
    line = stations(n)
    # Stacked sheets give the roof its blue-grey body and keep the trains in view.
    sheets = [arch(k, -.3*i) for i in range(3 if m.detail else 1)]
    raised = arch(k, .14)
    # The curved viaduct runs on a short way east of the hall towards the river bridge.
    viaduct(m, line+[(EAST+x, axis(EAST), 0, 1) for x in (14, 28)])
    for v in (0, -18):
        m.box(EAST+14, axis(EAST)+v, SPRING+4.2, 27, 8, .5, CANOPY)
    # Glass, ribs and glazing bars.
    for i, (a, b) in enumerate(zip(line, line[1:])):
        for sheet in sheets:
            for (v, z), (w, h) in zip(sheet, sheet[1:]):
                m.quad(off(b, v, z), off(b, w, h), off(a, w, h), off(a, v, z), PANE if m.detail else FAR)
        if not m.detail:
            continue
        for t in (1/3, 2/3):
            c, d = between(a, b, t-.012), between(a, b, t+.012)
            for (v, z), (w, h) in zip(raised, raised[1:]):
                m.quad(off(d, v, z), off(d, w, h), off(c, w, h), off(c, v, z), BAR)
        for j in range(1, k):
            (v0, z0), (v, z), (v1, z1) = raised[j-1:j+2]
            r = .14/hypot(v1-v0, z1-z0)
            dv, dz = (v1-v0)*r, (z1-z0)*r
            m.quad(off(b, v-dv, z-dz), off(b, v+dv, z+dz), off(a, v+dv, z+dz), off(a, v-dv, z-dz), BAR)
    if m.detail:
        rib = arch(k, .3)
        for s in line:
            m.rail([off(s, v, z) for v, z in rib], .34, STEEL, 3)
        # Light struts stand off the ribs and carry the stay cables.
        out = arch(k, 1.7)
        for s in line:
            for j in (4, 6, 8):
                m.beam(off(s, *rib[j]), off(s, *out[j]), .1, STEEL, 3)
            for j, i in zip((2, 4, 6, 8), (4, 6, 8, 10)):
                a, b = (rib if j == 2 else out)[j], (rib if i == 10 else out)[i]
                m.wire(off(s, *a), off(s, *b), .05, STEEL)
        # Both ends are glazed above the trains.
        for s, d in ((line[0], -1), (line[-1], 1)):
            low = SPRING+7
            for (v, z), (w, h) in zip(sheets[0][2:-2], sheets[0][3:-1]):
                a, b = (v, w) if d < 0 else (w, v)
                x, y = (z, h) if d < 0 else (h, z)
                m.quad(off(s, a, low), off(s, a, x), off(s, b, y), off(s, b, low), PANE)
            for v, z in sheets[0][2:-1]:
                m.beam(off(s, v, low), off(s, v, z), .1, STEEL, 3)
            m.beam(off(s, 31.4, low), off(s, -31.4, low), .22, STEEL, 4)
    # Solar cells on the south slope, one field to a bay.
    face = arch(k, .3)
    lo, hi = (8, 10) if m.detail else (4, 5)
    step = n//12
    for i in [*range(1*step//2, 9*step//2), *range(n-2*step, n)]:
        a, b = line[i], line[i+1]
        c, d = between(a, b, .1), between(a, b, .9)
        for (v, z), (w, h) in zip(face[lo:hi], face[lo+1:hi+1]):
            m.quad(off(d, v, z), off(d, w, h), off(c, w, h), off(c, v, z), SOLAR)


def inside_blocks(x, y):
    u = x+SKEW*y-MID
    return abs(abs(u)-BLOCK) < HALF+1


def trains(m):
    line = stations(24)
    for v, first, last, body, band in ((10.6, 2, 13, WHITE, RED), (-7.2, 9, 22, RED, WHITE), (-26, 1, 9, WHITE, RED)):
        for a, b in zip(line[first:last], line[first+1:last+1]):
            c, d = between(a, b, .01), between(a, b, .97)
            lo, hi = SPRING-.2, SPRING+3.8
            for w, s in ((v+1.5, 1), (v-1.5, -1)):
                p, q = (d, c) if s > 0 else (c, d)
                m.quad(off(p, w, lo), off(q, w, lo), off(q, w, hi), off(p, w, hi), body)
                m.quad(off(p, w+.04*s, lo+2), off(q, w+.04*s, lo+2), off(q, w+.04*s, lo+3), off(p, w+.04*s, lo+3), SHOP)
            m.quad(off(c, v-1.5, hi), off(d, v-1.5, hi), off(d, v+1.5, hi), off(c, v+1.5, hi), body)


def beam(m, a, b, z, w, h, tint, out):
    """A square frame member along a wall, set outside the glass."""
    wall = m.wall(a, b)
    m.box(*wall.xy(wall.length/2, out), z, wall.length+w, w, h, tint, wall.angle)


def block(m, u, gap):
    """One office block. `gap` is the run of bays that bridges the train hall."""
    step = (NORTH-SOUTH)/BAYS
    ys = [SOUTH+step*i for i in range(BAYS+1)]
    core = HALF-1.1
    y0, y1 = ys[gap[0]], ys[gap[1]]
    def ring(a, b, w=core):
        return [at(u-w, a), at(u+w, a), at(u+w, b), at(u-w, b)]
    m.prism(ring(SOUTH+1.1, y0), 0, 30, SKIN, cap=False)
    m.prism(ring(y1, NORTH-1.1), 0, 30, SKIN, cap=False)
    m.prism(ring(SOUTH+1.1, NORTH-1.1), 30, 45.6, SKIN, cap=ROOF, bottom=True)
    m.prism(ring(SOUTH+9, NORTH-9, 6), 45.6, 49.5, DARK, cap=ROOF)
    if m.detail:
        for i in range(2, BAYS-1, 2):
            m.box(*at(u, ys[i]), 49.5, 4.5, 3, .9, "7a7f82")
        for w in (-9, 9):
            a, b = at(u+w, SOUTH+5), at(u+w, NORTH-5)
            m.quad((a[0]-.7, a[1], 45.75), (a[0]+.7, a[1], 45.75), (b[0]+.7, b[1], 45.75), (b[0]-.7, b[1], 45.75), "8b9093")
    f = .95 if m.detail else 1.2
    corners = ring(SOUTH, NORTH, HALF)
    for side, (a, b) in enumerate(zip(corners, corners[1:]+corners[:1])):
        wall = m.wall(a, b)
        long = side % 2
        # Columns.
        if long:
            stops = [wall.length*i/BAYS for i in range(BAYS+1)]
        else:
            stops = [wall.length*t for t in (.38, .62)]
        for i, s in enumerate(stops):
            bay = i if side == 1 else BAYS-i
            foot = 30 if long and gap[0] < bay < gap[1] else 0
            if not m.detail and long and i % 2:
                continue
            wall.box(s, foot, f, f, 46-foot, FRAME)
            if m.detail:
                wall.panel(s, foot, .16, 46-foot, EDGE, f/2+.03)
        # Floor beams at every second storey.
        for z in LEVELS:
            runs = [(0, wall.length)]
            if long and z < 30:
                p, q = sorted(wall.length*(g if side == 1 else BAYS-g)/BAYS for g in gap)
                runs = [(0, p), (q, wall.length)]
            for p, q in runs:
                wall.box((p+q)/2, z-f, q-p, f, f, FRAME)
                if m.detail:
                    wall.panel((p+q)/2, z-f/2-.08, q-p, .16, EDGE, f/2+.03)
        # Diagonals carry the bridge over the tracks.
        if long and m.detail:
            mid = sum(gap)/2
            for g in range(gap[0], gap[1]):
                for z in (30, 38):
                    p, q = (wall.length*(h if side == 1 else BAYS-h)/BAYS for h in (g, g+1))
                    if g+.5 < mid:
                        p, q = q, p
                    m.beam(wall.pt(p, z, .1), wall.pt(q, z+7.6, .1), .28, FRAME, 4)


def vault(s):
    return 24+4.1*(1-s*s)


def entrance_hall(m):
    """The shallow glass vault between the blocks and its two projecting fronts."""
    n, k = (32, 8) if m.detail else (8, 4)
    span = 22
    lo, hi = -103, 86.5
    ss = [-1+2*i/k for i in range(k+1)]
    ys = [lo+(hi-lo)*i/n for i in range(n+1)]
    def p(s, y, dz=0):
        if y == lo:
            y += 3.5*s*s
        if y == hi:
            y -= 3.5*s*s
        return *at(MID+span*s, y), vault(s)+dz
    for a, b in zip(ys, ys[1:]):
        for s, t in zip(ss, ss[1:]):
            for i in range(3 if m.detail else 1):
                m.quad(p(s, a, -.3*i), p(t, a, -.3*i), p(t, b, -.3*i), p(s, b, -.3*i), PANE if m.detail else FAR)
    if m.detail:
        w = .16
        for i, s in enumerate(ss):
            for a, b in zip(ys, ys[1:]) if i in (0, k) else ((ys[0], ys[1]), (ys[1], ys[-2]), (ys[-2], ys[-1])):
                m.quad(p(s-w/span, a, .12), p(s+w/span, a, .12), p(s+w/span, b, .12), p(s-w/span, b, .12), BAR)
        for y in ys[1:-1]:
            for s, t in zip(ss, ss[1:]):
                m.quad(p(s, y-w, .14), p(t, y-w, .14), p(t, y+w, .14), p(s, y+w, .14), BAR)
        # The canopy edges are deep curved trusses.
        for y, d in ((lo, 1), (hi, -1)):
            top = [p(s, y, .1) for s in ss]
            low = [(*p(s, y+d*4)[:2], 23.6+1.4*(1-s*s)) for s in ss]
            m.rail(top, .34, STEEL, 4)
            m.rail(low, .24, STEEL, 4)
            for i in range(k):
                m.beam(top[i], low[i], .12, STEEL, 3)
                m.beam(low[i], top[i+1], .12, STEEL, 3)
    # Glazed fronts, set back under the canopies.
    for y, d in ((-82, -1), (66, 1)):
        a, b = at(MID-d*-span, y), at(MID+d*-span, y)
        if d > 0:
            a, b = at(MID+span, y), at(MID-span, y)
        wall = m.wall(a, b)
        for i in range(k):
            s, t = i/k, (i+1)/k
            m.quad(wall.pt(s*wall.length, 0), wall.pt(t*wall.length, 0), wall.pt(t*wall.length, vault(2*t-1)), wall.pt(s*wall.length, vault(2*s-1)), PANE if m.detail else FAR)
        if m.detail:
            for i in range(17):
                t = i/16
                wall.panel(t*wall.length, 0, .22, vault(2*t-1)-.1, STEEL, .1)
            for z in (4.6, 9, 13.5, 18, 22.5):
                wall.panel(wall.length/2, z, wall.length, .2, STEEL, .12)
            wall.box(wall.length/2, 4, wall.length-6, 3, .35, DARK, 1.6)
            wall.panel(wall.length/2, .3, wall.length-14, 3.4, SHOP, .06)
    # Shops on galleries either side of the open middle.
    m.quad(*[(*q, .1) for q in (at(MID-span, -82), at(MID+span, -82), at(MID+span, 66), at(MID-span, 66))], FLOOR)
    if m.detail:
        for y0, y1 in ((-80, -44), (32, 64)):
            for side in (-1, 1):
                for z, w in ((0, 7), (4.8, 9)):
                    u, v = sorted((MID+side*span, MID+side*(span-w)))
                    ring = [at(u, y0), at(v, y0), at(v, y1), at(u, y1)]
                    m.prism(ring, z+.1, z+4.1, SHOP, cap=PLATFORM)
                    m.edge(ring, z+5, .06, STEEL, 3)


def tower(m):
    """The glazed ventilation tower. Its sign is left blank."""
    foot = [(-49, -70.5), (-36.5, -72), (-41.5, -60.5)]
    m.prism(foot, 0, 58, glass("a9b8b6"), cap=DARK)
    if m.detail:
        for a, b in zip(foot, foot[1:]+foot[:1]):
            wall = m.wall(a, b)
            for i in range(14):
                wall.panel(wall.length/2, 4.4+i*4.1, wall.length, .3, FRAME, .08)
            for t in (0, .25, .5, .75, 1):
                wall.panel(t*wall.length, 4, .3 if 0 < t < 1 else .8, 56, FRAME, .1)
            wall.panel(wall.length/2, 8, wall.length*.2, 44, lit("c9d0cc"), .05)
            wall.panel(wall.length/2, 53, 4.6, 3.6, SIGN, .3)
            m.beam(wall.pt(0, 58), wall.pt(0, 62), .12, STEEL, 4)
        m.edge(foot, 60, .12, STEEL, 4)


def terraces(m):
    south = [(-60.5, -75.5), at(MID-BLOCK-HALF, -75.5), at(MID-BLOCK-HALF, -50), (-41, -52), (-60.5, -57)]
    m.prism(south, 0, 4.6, CONCRETE, cap=FLOOR)


def build(m):
    train_hall(m)
    block(m, MID-BLOCK, (4, 13))
    block(m, MID+BLOCK, (5, 13))
    entrance_hall(m)
    tower(m)
    terraces(m)
    if m.detail:
        trains(m)
        for i, s in enumerate(stations(12)):
            m.light(*off(s, 0, 14), 26, "ffe2b0")
        for y in (-90, 74):
            m.light(*at(MID, y), 1, 24, "ffd9a0")
