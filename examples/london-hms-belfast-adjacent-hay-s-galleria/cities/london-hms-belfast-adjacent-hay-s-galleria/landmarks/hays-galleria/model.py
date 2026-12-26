"""Hay's Galleria, the covered dock and warehouses beside HMS Belfast, London."""
from math import cos, hypot, pi, sin

from art import (ashlar, brick, clear_glass, glass, metal, shingle,
                 silvered, standing_seam, warm)

# Generalized outer outline, metres, +Y toward the Thames. Anticlockwise.
WNW, WSW = (-39.9, 47.1), (-35.7, 17.8)
OUTLINE = [(47.8, 47.1), WNW, WSW, (-29.9, 15.1), (-58.9, -47.4),
           (2.4, -69.1), (37.5, 18.9), (44.9, 15.7)]

PLACE = dict(name="Hay's Galleria", at=[-0.0834781, 51.505848], angle=-15.5,
             group="attraction", view=[-2, 4, 12, 17.75, 58, 197], detail=130,
             replace=[OUTLINE],
             lot=dict(ground=[(48.3, 47.6), (-40.5, 47.6), (-36.2, 17.5), (-30.6, 14.9),
                              (-59.6, -47.7), (2.7, -69.7), (37.8, 18.2), (45.3, 15.0)],
                      surface="plaza"))

STOCK = brick("b3945f")
STONE = ashlar("ead6a4")
SLATE = shingle("5e5653")
SEAM = standing_seam("8d7d6c")
ATTIC = metal("294a40")
IRON = metal("20272a")
PANE = glass("33444d")
DARK = glass("1e282d")
LIT = warm("4b4f4e")
DECK = metal("50565a")
CROWN = silvered("7f8885")     # solid tone, so the roof reads from above
CLEAR = clear_glass("d5e2e2")

EAVES, ATTIC_TOP, ROOF, PLANT = 20.8, 23.3, 26.4, 28.9
FLOORS = (6.9, 10.4, 13.9)   # sills of the three plain upper floors
SPRING, RADIUS = 20.6, 7.8   # vault springing and radius, crest at 28.4, river hoop 29.7

# Centre line and half width of the filled dock, river end first.
DOCK = [(2.5, 47.1, 11.5), (2.8, 30, 11.3), (.4, 12, 11),
        (-5.6, -6, 10.6), (-13.1, -25, 10.3), (-20.2, -43, 10)]


def unit(a, b):
    x, y = b[0]-a[0], b[1]-a[1]
    d = hypot(x, y)
    return x/d, y/d


def spine(path):
    """Points with the mean sideways direction at each bend, +X side first."""
    out = []
    for i, (x, y, w) in enumerate(path):
        a = unit(path[max(i-1, 0)], path[max(i-1, 0)+1])
        b = unit(path[min(i, len(path)-2)], path[min(i, len(path)-2)+1])
        tx, ty = unit((0, 0), (a[0]+b[0], a[1]+b[1]))
        if i == 0:
            tx, ty = 0, -1
        out.append((x, y, w, -ty, tx))
    return out


def inset(ring, d):
    """Move every edge of an anticlockwise outline inward."""
    out = []
    for i, p in enumerate(ring):
        a, b = unit(ring[i-1], p), unit(p, ring[(i+1) % len(ring)])
        k = d/max(.35, 1+a[0]*b[0]+a[1]*b[1])
        out.append((p[0]-k*(a[1]+b[1]), p[1]+k*(a[0]+b[0])))
    return out


SPINE = spine(DOCK)
EAST = [(x+w*u, y+w*v) for x, y, w, u, v in SPINE]
WEST = [(x-w*u, y-w*v) for x, y, w, u, v in SPINE]
# River fronts step back slightly beyond the five main bays.
BODY = (WEST[::-1][-1:] + [(-31, 47.1), (-31, 46.2), (-39.8, 46.2)] + OUTLINE[2:8] +
        [(47.7, 46.2), (38, 46.2), (38, 47.1)] + EAST + WEST[:0:-1])


def band(m, ring, z, top, out, tint):
    a, b = inset(ring, -out), inset(ring, .3)
    m.sides(a, z, a, top, tint)
    m.sides(a, top, b, top, tint)
    m.sides(b, z, a, z, tint)


def hood(m, f, s, z, r, wide):
    """Cream arch over the top floor window."""
    n = 5
    def at(j, q):
        return f.pt(s+q*cos(pi*j/n), z+q*sin(pi*j/n), .3)
    for j in range(n):
        m.quad(at(j, r), at(j, r+wide), at(j+1, r+wide), at(j+1, r), STONE)


def bay(m, f, j, i, s, step, plain=False, dock=False):
    tall = i % 4 == 1 and not plain
    w = min(1.85, step*.46)
    near = m.detail
    lamp = [(j*13+i*7+k*11+i*k*3) % 19 < 4 for k in range(4)]
    # Shop arcade below, with a few warm interiors.
    shop = LIT if (i*5+j*3) % 7 < 2 else DARK
    if near:
        f.arch(s, .15, step*.62, 4.5, shop, .06, 6)
    else:
        f.panel(s, .15, step*.58, 4.2, shop, .1)
    if tall:
        f.panel(s, 6.5, w+.35, 11.1, IRON, .07 if near else .1)
    for k, z in enumerate(FLOORS):
        if near or lamp[k]:
            f.panel(s, z, w, 2.15, LIT if lamp[k] else PANE, .13)
        if near and not tall and not dock:
            f.panel(s, z-.2, w+.25, .2, STONE, .12)
    if not near and not tall:
        f.panel(s, FLOORS[0], w*.72, 9.2, PANE, .08)
    top = LIT if lamp[3] else PANE
    if near:
        f.arch(s, 16.9, w, 2.4, top, .13, 5)
        # One slim mullion lines up through all four floors.
        for z in (*FLOORS, 16.9) if not dock else ():
            f.panel(s, z, .1, 2.15, IRON, .17)
        hood(m, f, s, 19.3-w/2, w/2+.12, .42)
    else:
        f.panel(s, 16.9, w, 2.1, top, .13)


def facades(m):
    n = len(BODY)
    for j in range(n):
        a, b = BODY[j], BODY[(j+1) % n]
        f = m.wall(a, b)
        if f.length < 5:
            continue
        river = a[1] > 46 and b[1] > 46
        dock = a in EAST+WEST and b in EAST+WEST
        count = (5 if f.length > 15 else 2) if river else max(2, round(f.length/4.25))
        south = a == (-58.9, -47.4)
        step = f.length/count
        for i in range(count):
            s = step*(i+.5)
            if south and abs(i-(count-1)/2) < 1:
                if i == count//2:
                    gate(m, f)
                continue
            # The two glazed hoist bays of each river front are the second and fourth.
            k = {0: 0, 1: 1, 2: 2, 3: 5, 4: 4}[i] if river else i
            bay(m, f, j, k, s, step, plain=river and count == 2, dock=dock)
        if m.detail:
            for i in range(count+1):
                s = min(max(step*i, .45), f.length-.45)
                if not dock:
                    m.box(*f.xy(s, .02), 6.3, .8, .5, 11.7, STOCK, f.angle, False, False)
                    m.box(*f.xy(s, .02), 17.9, 1, .66, .42, STONE, f.angle, bottom=False)
        # Dark green attic windows. Occupied rooms stay individual.
        for i in range(count):
            on = (i*7+j*5) % 11 < 2
            if m.detail or on:
                f.panel(step*(i+.5), 21.6, step*.7, 1.25, LIT if on else PANE, -.93)


def gate(m, f):
    """Wide middle bay and shallow pediment facing Counter Street."""
    s = f.length/2
    f.box(s, 0, 7.6, .7, 20.9, STOCK, .1)
    f.panel(s, .15, 4.7, 5.3, DARK, .5)
    f.panel(s, 7, 4.2, 9.6, IRON, .5)
    if m.detail:
        f.arch(s, 16.4, 4.2, 3.2, PANE, .52, 10)
        for z in (7.4, 10.6, 13.8):
            for t in (-1.35, 0, 1.35):
                f.panel(s+t, z, 1.1, 2.4, LIT if z == 10.6 and t > 0 else PANE, .56)
        f.box(s, 5.7, 8, .9, .7, STONE, .15)
    front, back = .75, -1.2
    a, b, c = (f.pt(s-4.3, 21, front), f.pt(s+4.3, 21, front), f.pt(s, 22.7, front))
    d, e, g = (f.pt(s-4.3, 21, back), f.pt(s+4.3, 21, back), f.pt(s, 22.7, back))
    m.tri(a, b, c, STONE)
    m.quad(b, e, g, c, STONE)
    m.quad(d, a, c, g, STONE)
    m.quad(a, d, e, b, STONE)


def warehouses(m):
    m.sides(BODY, -.4, BODY, EAVES, STOCK)
    band(m, BODY, 5.55, 6.35, .16, STONE)
    band(m, BODY, 19.95, EAVES, .5, STONE)
    attic = inset(BODY, 1)
    m.sides(inset(BODY, .28), EAVES, attic, EAVES+.02, DECK)
    m.sides(attic, EAVES, attic, ATTIC_TOP, ATTIC)
    lip, ridge = inset(BODY, .55), inset(BODY, 5.4)
    m.sides(attic, ATTIC_TOP, lip, ATTIC_TOP, ATTIC)
    m.sides(lip, ATTIC_TOP, ridge, ROOF, SLATE)
    m.cap(ridge, ROOF, SEAM)


def plant(m, x, y, w, d, angle, units, top=PLANT):
    """Open cream roof enclosure with simplified equipment inside."""
    c, s = cos(angle), sin(angle)
    def put(u, v, z, a, b, h, tint, cap=None):
        m.box(x+u*c-v*s, y+u*s+v*c, z, a, b, h, tint, angle, cap, bottom=False)
    base = ROOF-1.5
    if not m.detail:
        put(0, 0, base, w, d, top-base, STONE, DECK)
        return
    put(0, 0, base, w-.6, d-.6, top-base-.9, DECK)
    for q in (-1, 1):
        put(0, q*(d/2-.2), base, w, .4, top-base, STONE)
        put(q*(w/2-.2), 0, base, .4, d-.8, top-base, STONE)
    for i in range(units):
        u = (i-(units-1)/2)*(w-2)/units
        put(u, (-1)**i*d*.12, top-.9, (w-2)/units*.68, d*.4, .7,
            metal("9aa3a5" if i % 2 else "747d80"))


def equipment(m):
    # River pavilions, then paired enclosures along both ranges.
    plant(m, 28.2, 34.6, 15, 9.5, 0, 4)
    plant(m, -22.6, 34.6, 14.5, 9.5, 0, 4)
    for x, y, w, d, a, n in ((23.5, 12, 8.8, 4.2, -.24, 2), (15.3, -12, 8.6, 4.2, -.38, 2),
                             (3.3, -46.6, 9.6, 10, -.36, 3),
                             (-20.6, 9, 8.8, 4.2, -.24, 2), (-29.5, -14, 8.6, 4.2, -.4, 2),
                             (-43.2, -42.4, 9.6, 10, -.4, 3)):
        plant(m, x, y, w, d, a, n, PLANT-.5)


def stations(count):
    """Even samples on the dock line, each with its sideways direction."""
    marks = [0]
    for a, b in zip(SPINE, SPINE[1:]):
        marks.append(marks[-1]+hypot(b[0]-a[0], b[1]-a[1]))
    out = []
    for i in range(count):
        d = marks[-1]*i/(count-1)
        k = next(k for k in range(len(marks)-1) if d <= marks[k+1]+1e-6)
        t = (d-marks[k])/(marks[k+1]-marks[k])
        out.append(tuple(p+(q-p)*t for p, q in zip(SPINE[k], SPINE[k+1])))
    return out


def vault(m):
    arcs = 12 if m.detail else 8
    ribs = stations(17 if m.detail else 9)

    def rim(p, j, r=RADIUS):
        x, y, _, u, v = p
        c = r*cos(pi*j/arcs)
        return x+c*u, y+c*v, SPRING+r*sin(pi*j/arcs)

    def ledge(p, q):
        x, y, w, u, v = p
        return x+q*(w+.2)*u, y+q*(w+.2)*v, SPRING+.35

    for a, b in zip(ribs, ribs[1:]):
        for j in range(arcs):
            m.quad(rim(a, j), rim(a, j+1), rim(b, j+1), rim(b, j),
                   CROWN if arcs//6 <= j < arcs-arcs//6 else CLEAR)
        for q, j in ((1, 0), (-1, arcs)):
            m.quad(ledge(a, q), rim(a, j), rim(b, j), ledge(b, q), CLEAR)
            m.beam(rim(a, j), rim(b, j), .24, IRON, 3)
    for i, p in enumerate(ribs):
        end = i in (0, len(ribs)-1)
        if m.detail or end or i % 2 == 0:
            r = .34 if end else .15
            for j in range(arcs):
                m.beam(rim(p, j), rim(p, j+1), r, IRON, 3)
        if i % 2 == 0 and i < len(ribs)-1:
            for j in (0, arcs):
                x, y, z = rim(p, j)
                m.column(x, y, 0, .42, z, IRON, 6 if m.detail else 4, cap=False)
                if m.detail:
                    m.column(x, y, z-4, .62, .8, IRON, 6)
        if m.detail:
            for q, j in ((1, 0), (-1, arcs)):
                m.beam(ledge(p, q), rim(p, j), .12, IRON, 3)
    if m.detail:
        # Fine glazing bars. The renderer filters these cables per pixel.
        for a, b in zip(ribs, ribs[1:]):
            for j in range(2, arcs, 2):
                m.wire(rim(a, j, 7.86), rim(b, j, 7.86), .05, metal("dfe5e3"))
    # Double hoop at the river mouth, plain and without lettering.
    p = ribs[0]
    for j in range(arcs):
        m.beam(rim(p, j, 8.9), rim(p, j+1, 8.9), .22, IRON, 4 if m.detail else 3)
        if m.detail and j % 2 == 0:
            m.beam(rim(p, j), rim(p, j, 8.9), .11, IRON, 3)


def piazza(m):
    ring = WEST[::1] + EAST[::-1]
    m.cap(ring, .14, "b39d84")
    for p in stations(6)[:-1]:
        m.light(p[0], p[1], 4.2, 11, "ffcf8f")
    if m.detail:
        # Two brick piers beside the river steps, with globe lamps.
        for x in (-2.6, 7.6):
            m.box(x, 45, 0, 1.6, 1.6, 3.5, STOCK, top=STONE)
            m.column(x, 45, 3.5, .09, 1.4, IRON, 6)
            m.light(x, 45, 5.1, .5, "ffd58f", bulb=True)


def build(m):
    warehouses(m)
    facades(m)
    equipment(m)
    vault(m)
    piazza(m)
