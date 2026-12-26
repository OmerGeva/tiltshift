"""Flower Dome, Gardens by the Bay. Sixteen leaning arches over a glass shell.

Local x runs along the building toward the arrival canopy. Local y points to
the reservoir. Every arch leaves the waterside foot steeply, peaks early and
runs down a long limb to the planted bank.
"""
from math import hypot
from art import glass, leaf, metal, warm, washed

SHIFT = 18       # the published point sits landward of the long axis
RIBS = 16
PEAK = 38.0

PLACE = dict(name="Flower Dome", at=[103.86471, 1.28448], angle=-30, group="attraction",
             view=[-2, 18, 10, 18.1, 58, 172], detail=90, anchor=[-6, 20, 40],
             replace=[[(-86, 35), (-76, 1), (-58, -17), (-34, -26), (18, -27), (46, -15),
                       (68, 2), (86, 27), (78, 62), (0, 50)]],
             lot=dict(ground=[(-91, 38), (-81, -2), (-61, -23), (-35, -32), (20, -34), (51, -21),
                              (73, -2), (90, 26), (82, 66), (0, 55)], surface="lawn"))

WHITE = washed("eef0ec")
SIDE = washed("cfd4d2")
STEEL = metal("dfe4e3")
PANES = [glass(c) for c in ("456670", "3d5c67", "50727a")]
LIT = warm("4d666a")
BANK = [leaf("5f7b45"), leaf("6a8349")]
KERB = "b9b5a8"


def mix(a, b, t):
    return tuple(p+(q-p)*t for p, q in zip(a, b))


def crest(t):
    """Arch height from the canopy end, t=0, to the low western arch, t=1."""
    if t < .5:
        return PEAK-3.2*(1-t/.5)**2
    return PEAK-24.5*((t-.5)/.5)**1.75


def arch(t, s):
    """A point on the outer surface. s runs from the water to the bank."""
    if t <= 1:
        a, c, b = (mix((75, 42), (-84, 16), t), mix((-20, 24), (-75, -32), t),
                   mix((83, 10), (18, -42), t**1.12))
        top = crest(t)
    else:
        # The glass nose falls away to a flat curve on the ground.
        k = t-1
        a, c, b = (mix((-84, 16), (-78, 13), k), mix((-75, -32), (-90, -50), k),
                   mix((18, -42), (15, -42), k))
        top = crest(1)*(1-k**1.6)
    x, y = (p*(1-s)**2+2*q*s*(1-s)+r*s*s for p, q, r in zip(a, c, b))
    s0 = .40
    f = (1-(1-s/s0)**2.1)**.82 if s < s0 else 1-((s-s0)/(1-s0))**1.75
    return x, y+SHIFT, top*f


def unit(v):
    n = hypot(*v) or 1
    return tuple(p/n for p in v)


def cross(a, b):
    return (a[1]*b[2]-a[2]*b[1], a[2]*b[0]-a[0]*b[2], a[0]*b[1]-a[1]*b[0])


def frame(t, s):
    """Tangent along the arch and the outward normal of the fan."""
    h = .004
    u = unit([q-p for p, q in zip(arch(t, max(0, s-h)), arch(t, min(1, s+h)))])
    v = [q-p for p, q in zip(arch(max(0, t-h), s), arch(min(2, t+h), s))]
    return u, unit(cross(v, u))


def inner(t, s):
    """The glass surface, held inside the arches."""
    if t > 1:
        # Carry the edge under the last arch down to the ground without a step.
        x, y, z = inner(1, s)
        (a, b, _), (c, d, _) = arch(1, s), arch(t, s)
        return x+c-a, y+d-b, z*(1-(t-1)**1.6)
    p, (_, n) = arch(t, s), frame(t, s)
    d = 1.9+2.6*max(0, 1-s/.3)**2
    if s in (0, 1):
        w = unit((n[0], n[1], 0))
        return p[0]-w[0]*d, p[1]-w[1]*d, 0
    return p[0]-n[0]*d, p[1]-n[1]*d, max(.1, p[2]-n[2]*d)


def gable(n):
    """Matching heights on the two limbs of the canopy-end arch."""
    pairs = []
    for i in range(n+1):
        q = i/n
        f = (1-(1-q)**2.1)**.82
        pairs.append((inner(0, .4*q), inner(0, .4+.6*(1-f)**(1/1.75))))
    return pairs


def girder(m, t, path):
    rows = []
    for s in path:
        p, (u, n) = arch(t, s), frame(t, s)
        w = cross(n, u)
        taper = min(1, .5+3*s, .42+2.4*(1-s))
        half, deep = .88*taper, 1.12*taper
        rows.append([tuple(p[i]+w[i]*a*half+n[i]*b*deep for i in range(3))
                     for a, b in ((-1, 0), (1, 0), (1, -1), (-1, -1))])
    for one, two in zip(rows, rows[1:]):
        for j in range(4):
            if not m.detail and j == 2:
                continue
            k = (j+1) % 4
            m.quad(one[j], two[j], two[k], one[k], WHITE if j == 0 else SIDE)


def shell(m, path):
    rows = [i/(RIBS-1) for i in range(RIBS)]+[1.35, 1.7, 2]
    grid = [[inner(t, s) for s in path] for t in rows]
    for i, (one, two) in enumerate(zip(grid, grid[1:])):
        for j in range(len(path)-1):
            m.quad(two[j], two[j+1], one[j+1], one[j], PANES[(i*5+j*3) % 3])
    # The end face closes the two limbs of the last arch, under the canopy side.
    end = gable(8 if m.detail else 5)
    for (a, d), (b, c) in zip(end, end[1:]):
        m.quad(d, c, b, a, PANES[1])
    return rows


def rooms(m):
    """The same few lamps behind the panes at both scales."""
    for i in range(RIBS):
        for j in range(12):
            if (i*i*7+j*j*5+i*j*3+j) % 17 > 2:
                continue
            s = .05+j*.022 if j < 7 else .62+(j-7)*.065
            t = (i+.28+.44*((i*3+j*5) % 4)/3)/(RIBS-1)
            if t > 1:
                continue
            pts = []
            for a, b in ((-.0065, 0), (.0065, 0), (.0065, .015), (-.0065, .015)):
                p, (_, n) = inner(t+a, s+b), frame(t+a, s+b)
                pts.append(tuple(q+r*.24 for q, r in zip(p, n)))
            m.quad(*pts, LIT)


def bars(m, path, rows):
    """Glazing lines across the arches, plus the bracing at each shoulder."""
    def lift(t, s):
        p, (_, n) = inner(t, s), frame(t, s)
        return tuple(a+b*.07 for a, b in zip(p, n))
    for s in path[1:-1]:
        for a, b in zip(rows, rows[1:]):
            m.wire(lift(a, s), lift(b, s), .055, STEEL)
    for a, b in zip(rows, rows[1:]):
        t = (a+b)/2
        for s, e in zip(path[1:], path[2:]):
            p, q = (tuple((v+w)/2 for v, w in zip(lift(a, k), lift(b, k))) for k in (s, e))
            m.wire(p, q, .05, STEEL)
    for a, b in gable(8)[1:-1]:
        m.wire(*(tuple(v+w for v, w in zip(e, (.16, 0, .16))) for e in (a, b)), .06, STEEL)

    def under(t, s):
        p, (_, n) = arch(t, s), frame(t, s)
        return tuple(v-w for v, w in zip(p, n))
    for i in range(RIBS):
        t = i/(RIBS-1)
        zig = [.17+.025*k for k in range(9)]
        for k, (a, b) in enumerate(zip(zig, zig[1:])):
            p, q = (under(t, a), inner(t, b)) if k % 2 else (inner(t, a), under(t, b))
            m.wire(p, q, .075, STEEL)
        for s in (.5, .62, .74, .86):
            m.wire(under(t, s), inner(t, s), .09, STEEL)


def bank(m):
    """Low planting rises against the landward feet."""
    n = 9 if m.detail else 5
    top, foot = [], []
    for i in range(n+1):
        t = .12+.88*i/n
        x, y, _ = arch(t, 1)
        u, v, _ = arch(max(0, t-.05), 1)
        k = hypot(x-u, y-v)
        nx, ny = -(y-v)/k, (x-u)/k
        rise = 3.4*min(1, i/1.5, (n-i)/1.5)
        top.append((x-nx*2.6, y-ny*2.6, rise+.1))
        out = 1.2+rise*1.15
        foot.append((x+nx*out, y+ny*out, .06))
    for i in range(n):
        m.quad(top[i], top[i+1], foot[i+1], foot[i], BANK[i % 2])


def build(m):
    path = [0, .015, .04, .075, .115, .16, .205, .25, .29, .33, .365, .4, .44, .49, .55, .62, .69, .76, .83, .9, .95, 1]
    low = [0, .04, .115, .205, .29, .365, .44, .55, .69, .83, 1]
    use = path if m.detail else low
    rows = shell(m, use)
    for i in range(RIBS):
        girder(m, i/(RIBS-1), use)
    rooms(m)
    bank(m)
    if m.detail:
        bars(m, path, rows)
        for i in range(RIBS):
            x, y, _ = arch(i/(RIBS-1), 0)
            m.box(x, y, 0, 2, 2.2, .6, KERB, bottom=False)
    for i in range(1, RIBS, 3):
        x, y, _ = arch(i/(RIBS-1), .03)
        m.light(x, y-3, 2.4, 9, "ffd9a0")
