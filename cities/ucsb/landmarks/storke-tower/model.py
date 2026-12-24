"""Storke Tower, the 1969 carillon campanile at UC Santa Barbara.

Heights are measured above the map terrain at the centre, 13.25 m in the
survey datum. The surrounding deck stands about 2.5 m above that point, so
the four legs carry on below it as they do beside the sunken court.
"""
from math import cos, sin, pi, radians
import numpy as np
import mapbox_earcut as earcut
from art import glass, metal, warm, edges, rectangle

PLACE = dict(name="Storke Tower", at=[-119.84837942, 34.41263842], angle=0,
             group="attraction", view=[0, 0, 27, 18.7, 60, 28], detail=40,
             anchor=[0, 0, 56], replace=[])

HALF = 3.87             # plan half width
ROOF = 55.68            # flat roof
SLAB = 2.29             # floor inside the legs
DECK = 2.50             # surrounding deck, at the threshold of each arch
ARCH, SPRING = 2.72, 3.90
SILL, CROWN = 44.0, 53.9
FLOORS = (47.0, 49.4)
SLOTS, SLOT = (-1.93, 0, 1.93), .43
JOINTS = [8.0+5.85*i for i in range(7)]

STONE, PALE, REVEAL = "dccca9", "e3d5b6", "c2b190"
GROOVE, JOINT, SHADE = "bfad8b", "a8956f", "857862"
BRONZE, IRON = "6d6048", "4b4a45"


def arched(s, z, r, spring, n):
    """Counterclockwise opening, seen from outside."""
    return [(s-r, z), (s+r, z)] + [(s+r*cos(pi*i/n), spring+r*sin(pi*i/n)) for i in range(n+1)]


def sheet(m, w, ring, holes, out, tint, back=False):
    """One upright concrete face with real holes."""
    pts = ring+[p for h in holes for p in h]
    ends = np.cumsum([len(ring)]+[len(h) for h in holes], dtype=np.uint32)
    p3 = [w.pt(s, z, out) for s, z in pts]
    for a, b, c in earcut.triangulate_float64(np.array(pts, dtype=np.float64), ends).reshape(-1, 3):
        m.tri(*((p3[c], p3[b], p3[a]) if back else (p3[a], p3[b], p3[c])), tint)


def reveal(m, w, path, depth, tint):
    for p, q in zip(path, path[1:]):
        m.quad(w.pt(*p, 0), w.pt(*q, 0), w.pt(*q, -depth), w.pt(*p, -depth), tint)


def lip(m, w, inner, outer, tint):
    """The smooth raised edge cast around each arch."""
    for (p, q), (a, b) in zip(zip(inner, inner[1:]), zip(outer, outer[1:])):
        m.quad(w.pt(*p, .06), w.pt(*a, .06), w.pt(*b, .06), w.pt(*q, .06), tint)
        m.quad(w.pt(*a, .06), w.pt(*a, 0), w.pt(*b, 0), w.pt(*b, .06), tint)
        m.quad(w.pt(*q, .06), w.pt(*q, 0), w.pt(*p, 0), w.pt(*p, .06), tint)


def ray(s, z, angle, r, limits, width=.06):
    """A board mark fanning from an arch, stopped at a rectangular limit."""
    left, right, top = limits
    c, d = cos(angle), sin(angle)
    far = (top-z)/d
    if c > .001: far = min(far, (right-s)/c)
    if c < -.001: far = min(far, (left-s)/c)
    a, b, u, v = (s+r*c, z+r*d), (s+far*c, z+far*d), -d*width/2, c*width/2
    return [(a[0]-u, a[1]-v), (b[0]-u, b[1]-v), (b[0]+u, b[1]+v), (a[0]+u, a[1]+v)]


def lift(m, w, k, side):
    """One concrete pour. Marks and wall share the plane so neither can shimmer."""
    lo, hi = JOINTS[k]+.055, JOINTS[k+1]-.055
    cuts = [0]
    if m.detail:
        for i in range(10):
            s = .42+i*.767+.13*sin(2.4*i+1.7*k+side)
            wide = .09 if (i+k+side) % 3 == 0 else .055
            cuts += [s-wide/2, s+wide/2]
    cuts.append(w.length)
    for i, (a, b) in enumerate(zip(cuts, cuts[1:])):
        w.panel((a+b)/2, lo, b-a, hi-lo, GROOVE if i % 2 else STONE, 0)


def face(m, w, side):
    mid, fine = w.length/2, m.detail
    n = 20 if fine else 10
    base = arched(mid, 0, ARCH, SPRING, n)
    slots = [arched(mid+s, SILL, SLOT, CROWN-SLOT, 10 if fine else 4) for s in SLOTS]
    marks, fans = [], []
    if fine:
        marks = [ray(mid, SPRING, radians(a), ARCH+.27, (.12, w.length-.12, JOINTS[0]-.18))
                 for a in range(12, 169, 12)]
        fans = [ray(mid+s, CROWN-SLOT, radians(a), SLOT+.22, (mid+s-.96, mid+s+.96, ROOF-.12), .055)
                for s in SLOTS for a in (71, 90, 109)]
    # The base notch belongs to the outline, the belfry openings are holes.
    top, low = JOINTS[0]-.055, JOINTS[-1]+.055
    sheet(m, w, [(0, 0), base[0]]+base[2:][::-1]+[base[1], (w.length, 0), (w.length, top), (0, top)],
          marks, 0, STONE)
    sheet(m, w, [(0, low), (w.length, low), (w.length, ROOF), (0, ROOF)],
          [h[::-1] for h in slots]+fans, 0, STONE)
    for q in marks+fans:
        m.quad(*[w.pt(*p) for p in q], GROOVE)
    for k in range(len(JOINTS)-1):
        lift(m, w, k, side)
    reveal(m, w, base[1:]+base[:1], .8, REVEAL)
    for h in slots:
        reveal(m, w, h+h[:1], .55, REVEAL)
    lip(m, w, base[1:]+base[:1], [(mid+ARCH+.2, 0)]+arched(mid, 0, ARCH+.2, SPRING, n)[2:]+[(mid-ARCH-.2, 0)], PALE)
    for z in JOINTS:
        w.panel(mid, z-.055, w.length, .11, JOINT, 0)
    # Threshold of the surrounding deck and the floor behind it.
    w.box(mid, SLAB-.35, 2*ARCH, .5, DECK-SLAB+.35, PALE, -.3)
    # Glazed clavier rooms behind the lower half of the slots.
    for i, s in enumerate(SLOTS):
        for j, (z, top) in enumerate(((SILL, FLOORS[0]), FLOORS)):
            glow = (side, i, j) in ((0, 1, 1), (1, 0, 1), (2, 2, 1), (3, 1, 1))
            w.panel(mid+s, z, 2*SLOT, top-z-.16, warm("6b5b48") if glow else glass("33434b"), -.42)
        for z in FLOORS:
            w.panel(mid+s, z-.16, 2*SLOT, .32, SHADE, -.4)
    if not fine:
        return
    for s, h in zip(SLOTS, slots):
        big = arched(mid+s, SILL, SLOT+.15, CROWN-SLOT, 10)
        lip(m, w, h[1:]+h[:1], big[1:]+big[:1], PALE)
    # Guard rail at the deck, where the survey caught returns near 3.55 m.
    for z in (DECK+.12, 3.55):
        m.beam(w.pt(mid-ARCH, z, -.2), w.pt(mid+ARCH, z, -.2), .035, IRON, 4)
    for i in range(1, 18):
        p = mid-ARCH+2*ARCH*i/18
        m.wire(w.pt(p, DECK, -.2), w.pt(p, 3.55, -.2), .014, IRON)


def bell(m, x, y, top, r):
    m.lathe(x, y, [(r, top-1.7*r), (.83*r, top-1.42*r), (.6*r, top-.75*r), (.5*r, top-.22*r), (0, top)],
            metal(BRONZE), 12)


def build(m):
    plan = rectangle(0, 0, 2*HALF, 2*HALF)
    for i, w in enumerate(m.walls(plan)):
        face(m, w, i)
    m.cap(plan, ROOF, "cdc3ad")
    # Inner faces, seen through the legs and between the bells.
    t = HALF-.8
    for w in m.walls(rectangle(0, 0, 2*t, 2*t)):
        n, mid = 20 if m.detail else 10, w.length/2
        a = arched(mid, 0, ARCH, SPRING, n)
        sheet(m, w, [(0, 0), a[0]]+a[2:][::-1]+[a[1], (w.length, 0), (w.length, 7.3), (0, 7.3)], [], 0, SHADE, True)
    m.quad(*[(x, y, 7.3) for x, y in rectangle(0, 0, 2*t, 2*t)[::-1]], SHADE)
    m.box(0, 0, SLAB-.3, 2*t+.4, 2*t+.4, .3, REVEAL)
    m.box(0, 0, 0, 2.5, 2.5, 7.3, REVEAL, top=False, bottom=False)
    t = HALF-.55
    for w in m.walls(rectangle(0, 0, 2*t, 2*t)):
        holes = [arched(w.length/2+s, FLOORS[1], SLOT, CROWN-SLOT, 10 if m.detail else 4)[::-1] for s in SLOTS]
        sheet(m, w, [(0, FLOORS[1]-.2), (w.length, FLOORS[1]-.2), (w.length, 55.2), (0, 55.2)], holes, 0, SHADE, True)
    m.quad(*[(x, y, FLOORS[1]) for x, y in rectangle(0, 0, 2*t, 2*t)], SHADE)
    m.quad(*[(x, y, 55.2) for x, y in rectangle(0, 0, 2*t, 2*t)[::-1]], SHADE)
    if m.detail:
        # A representative set of bells on the frame, largest at the bottom.
        for z, r, n in ((51.75, .68, 3), (53.15, .47, 4), (54.35, .31, 5)):
            for i in range(n):
                p = -2.05+4.1*i/(n-1)
                m.beam((p, -2.6, z+.05), (p, 2.6, z+.05), .07, IRON, 4)
                for j in range(n):
                    if i in (0, n-1) or j in (0, n-1):
                        bell(m, p, -2.05+4.1*j/(n-1), z, r)
        for x in (-2.75, 2.75):
            for y in (-2.75, 2.75):
                m.beam((x, y, FLOORS[1]), (x, y, 55.2), .09, IRON, 4)
    else:
        m.box(0, 0, 50.2, 4.6, 4.6, 4.2, BRONZE)
    # Low roof equipment. The survey resolves only its position and top.
    m.box(-.3, -1.35, ROOF, 2.9, .95, 1.05, "a9a08f", top="c3baa8", bottom=False)
    m.box(0, 2.45, ROOF, .9, .7, 1.15, "8f8a7f", top="b3ad9f", bottom=False)
    m.box(2.6, .1, ROOF, .9, .8, .34, "a9a08f", top="c3baa8", bottom=False)
    if m.detail:
        m.box(0, 0, ROOF, .7, .7, .75, "9a9384", bottom=False)
    m.wire((0, 2.45, ROOF+1.1), (0, 2.45, ROOF+4.1), .03, "d5d5cf")
    m.wire((-1.6, -1.35, ROOF+1), (-1.6, -1.35, ROOF+2.9), .025, "d5d5cf")
    # Quiet light in the arches and the bell chamber.
    for x, y in ((0, -2.9), (2.9, 0), (0, 2.9), (-2.9, 0)):
        m.light(x, y, 5.6, 7, "ffc68a")
        m.light(x, y, 51.4, 5, "ffcf96")
