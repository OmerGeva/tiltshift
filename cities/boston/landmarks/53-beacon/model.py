"""53 Beacon Street, a brownstone row house with a full-width bow front.

Local axes follow the lot: +X runs east along Beacon Street, +Y runs back to
Branch Street. U and V below are metres from the front west survey corner.
"""
from math import sin, pi, hypot
from art import (ashlar, brick, glass, window, metal, standing_seam, pavers,
                 turf, washed, lit)

U0, V0 = 3, 22.6


def at(points):
    return [(round(u-U0, 3), round(v-V0, 3)) for u, v in points]


# Clip only this house out of the survey mesh for the whole row.
CUTS = [at(p) for p in (
    [(-1.3, -.28), (.4, -1.45), (4.7, -1.45), (6.0, .04), (6.0, 1.42), (-1.3, 1.42)],
    [(-.5, 1.4), (6.04, 1.4), (5.5, 19.75), (-1.18, 19.75)],
    [(-1.18, 19.7), (5.5, 19.7), (5.72, 23.2), (-.5, 23.2)],
    [(-.5, 23.15), (5.72, 23.15), (5.84, 41.5), (-.42, 41.5)],
    [(-.42, 41.4), (6.28, 41.4), (6.28, 45.1), (-.42, 45.1)],
    # The two chimneys stand partly over the next lot.
    [(5.5, 1.4), (6.41, 1.4), (6.41, 4.05), (5.5, 4.05)],
    [(5.4, 12.65), (6.42, 12.65), (6.42, 15.4), (5.4, 15.4)])]

PLACE = dict(name="53 Beacon Street", at=[-71.06806287, 42.35680444], angle=16.33,
             group="building", order=70, detail=70,
             view=[0, -14, 9.5, 19.95, 57, 8],
             replace=[at([(.3, .4), (5.8, .4), (5.6, 44.8), (.5, 44.8)])],
             buildingCut=CUTS)

STONE = ashlar("8d6a54")
BASE = ashlar("7f5d49")
TRIM = "76543f"
JOINT = "644633"
CORNICE = "5a463b"
CREAM = "e2d6b4"
RED = brick("8b5b4b")
CAP = "b9b2a5"
ROOF = "5d6164"
SEAM = "717578"
PANE = glass("39454c")
LIT = window("a98a63")
IRON = metal("292d2e")
COPPER = standing_seam("7fa795")
SKY = glass("8fa5a8")
UNIT = metal("c9cbc6")

# Front wall, west to east. The arc is the full-width bow.
N = 14
FLANK = -.05
BOW = [(-.35+5.45*i/N, FLANK-.86*sin(pi*i/N)**.72) for i in range(N+1)]
FRONT = at([(-1.15, 1.3), (-1.15, FLANK), *BOW, (5.95, FLANK), (5.95, 1.3)])

# Roof stations: v, west wall, east wall, height. Heights come from lidar.
MAIN = [(1.3, -.42, 5.95, 17.74), (8, -.66, 5.72, 18.08), (19.5, -1.09, 5.42, 17.15)]


def offset(path, d):
    """Mitred offset to the right of an open path."""
    out = []
    for i, p in enumerate(path):
        n = []
        for a, b in ((i-1, i), (i, i+1)):
            if a >= 0 and b < len(path):
                x, y = path[b][0]-path[a][0], path[b][1]-path[a][1]
                k = hypot(x, y)
                n.append((y/k, -x/k))
        x, y = sum(q[0] for q in n), sum(q[1] for q in n)
        k = len(n)*d/(x*x+y*y)
        out.append((p[0]+x*k, p[1]+y*k))
    return out


def sheet(m, path, z, top, paint):
    for a, b in zip(path, path[1:]):
        m.quad((*a, z), (*b, z), (*b, top), (*a, top), paint)


def course(m, z, top, d, paint, path=FRONT, under=True):
    """A projecting stone band with a top and a soffit."""
    outer = offset(path, d)
    sheet(m, outer, z, top, paint)
    for (a, b), (p, q) in zip(zip(path, path[1:]), zip(outer, outer[1:])):
        m.quad((*p, top), (*q, top), (*b, top), (*a, top), paint)
        if under:
            m.quad((*a, z), (*b, z), (*q, z), (*p, z), paint)
    for j, k in ((0, 0), (-1, -1)):
        a, p = path[j], outer[k]
        if j:
            a, p = p, a
        m.quad((*a, z), (*p, z), (*p, top), (*a, top), paint)


def front(u, width):
    """A short chord wall tangent to the bow, for one opening."""
    def y(u):
        for a, b in zip(BOW, BOW[1:]):
            if a[0] <= u <= b[0]:
                return a[1]+(b[1]-a[1])*(u-a[0])/(b[0]-a[0])
        return FLANK
    a, b = at([(u-width/2, y(u-width/2)), (u+width/2, y(u+width/2))])
    return MODEL.wall(a, b)


def opening(w, z, width, h, lamp, arched=False, hood=False):
    m, s = w.model, w.length/2
    pane = LIT if lamp else PANE
    shape = (lambda *a: w.arch(*a, n=8 if m.detail else 5)) if arched else w.panel
    if not m.detail:
        shape(s, z-.1, width+.36, h+.28, TRIM, .09)
        shape(s, z, width, h, pane, .13)
        return
    shape(s, z-.12, width+.5, h+.36, TRIM, .09)
    shape(s, z, width, h, CREAM, .13)
    shape(s, z+.09, width-.2, h-.19, pane, .16)
    w.panel(s, z+h*.5, width-.18, .08, CREAM, .19)
    w.panel(s, z+.08, .055, h-.2, CREAM, .19)
    w.box(s, z-.2, width+.62, .3, .16, TRIM, .12)
    if hood:
        w.box(s, z+h+.18, width+.6, .26, .2, TRIM, .12)
        w.box(s, z+h+.38, width+.86, .46, .15, CORNICE, .2)
        for side in (-1, 1):
            w.box(s+side*(width/2+.21), z+h-.32, .18, .3, .52, TRIM, .14)


def facade(m):
    sheet(m, FRONT, -.8, 4.25, BASE)
    sheet(m, FRONT, 4.25, 17.0, STONE)
    face = FRONT[1:-1]
    if m.detail:
        for i in range(8):
            z = .5+i*.47
            sheet(m, offset(face, .018), z, z+.055, JOINT)
        course(m, -.6, .42, .1, BASE, face)
    course(m, 4.22, 4.58, .16, TRIM, face)
    west, east = .95, 3.72
    # Ground floor: arched window to the west, paired door to the east.
    opening(front(west, 1.2), 1.15, 1.02, 2.45, True, True)
    w = front(east, 1.6)
    s = w.length/2
    n = 9 if m.detail else 5
    w.arch(s, .12, 1.66, 3.62, TRIM, .1, n)
    w.arch(s, .12, 1.38, 3.46, CREAM, .13, n)
    w.arch(s, .12, 1.24, 3.38, PANE, .15, n)
    w.panel(s, .12, 1.24, 2.62, "6d3b22", .18)
    if m.detail:
        w.panel(s, 2.7, 1.3, .1, CREAM, .2)
        w.panel(s, .14, .045, 2.55, "3d2115", .2)
        for side in (-1, 1):
            w.panel(s+side*.31, 1.15, .32, 1.25, PANE, .2)
            w.panel(s+side*.31, .34, .34, .55, "57301d", .2)
        w.box(s, -.3, 1.8, .7, .42, "a59a8b", .3)
    # Parlour, second and third floors, two bays each.
    for u, lamps in ((west, (0, 1, 0)), (east, (1, 0, 0))):
        opening(front(u, 1.25), 5.05, 1.2, 3.0, lamps[0], hood=True)
        opening(front(u, 1.2), 9.4, 1.13, 2.5, lamps[1], hood=True)
        opening(front(u, 1.15), 13.05, 1.08, 2.45, lamps[2], arched=True)
    # Heavy bracketed cornice. The far view keeps both tiers.
    course(m, 16.0, 16.28, .12, TRIM, under=m.detail)
    course(m, 16.28, 17.02, .22, CORNICE, under=False)
    course(m, 17.02, 17.38, .66, CORNICE)
    course(m, 17.38, 17.74, .8, "4b3d36", under=m.detail)
    m.cap(FRONT, 17.74, ROOF)
    if m.detail:
        for i in range(13):
            w = front(-.1+4.95*i/12, .22)
            w.box(w.length/2, 16.5, .2, .42, .5, TRIM, .38)
    # Fire-escape balconies at the east windows, and the bare flagpole.
    for z in (9.12, 12.78):
        w = front(east, 1.6)
        s = w.length/2+.12
        w.box(s, z-.1, 1.95, .8, .09, IRON, .55)
        rail = [w.pt(s-.95, z+.88, .16), w.pt(s-.95, z+.88, .93),
                w.pt(s+.95, z+.88, .93), w.pt(s+.95, z+.88, .16)]
        m.rail(rail, .032, IRON, 4)
        if m.detail:
            for i in range(13):
                t = s-.95+1.9*i/12
                m.beam(w.pt(t, z-.05, .93), w.pt(t, z+.88, .93), .016, IRON, 3)
            for side in (-.95, .95):
                m.beam(w.pt(s+side, z-.05, .2), w.pt(s+side, z-.65, .12), .03, IRON, 3)
                m.beam(w.pt(s+side, z-.08, .88), w.pt(s+side, z-.65, .12), .03, IRON, 3)
    w = front(west, 1.2)
    m.beam(w.pt(.75, 10.0, .15), w.pt(.95, 11.55, 2.0), .045, "d8d2c4", 5)
    if m.detail:
        # Wall lantern between the openings, and the copper downspout.
        w = front(2.35, .5)
        m.beam(w.pt(.25, 3.75, 0), w.pt(.25, 3.85, .55), .03, IRON, 4)
        w.box(.25, 2.95, .3, .3, .72, lit("ffd08a"), .55)
        w.box(.25, 3.67, .38, .38, .1, IRON, .55)
        w.box(.25, 2.88, .36, .36, .07, IRON, .55)
        x, y = at([(-.98, FLANK-.09)])[0]
        m.column(x, y, 0, .065, 16.1, metal("6f9485"), 6)
    m.light(*front(2.35, .5).pt(.25, 3.2, .8), 4.5, "ffc27a")


def block(m, rows, paint, base=-.8, roof=ROOF):
    """Party walls and roof through several stations along the lot."""
    for (v, l, r, z), (q, a, b, t) in zip(rows, rows[1:]):
        p = at([(l, v), (r, v), (b, q), (a, q)])
        m.quad((*p[0], z), (*p[1], z), (*p[2], t), (*p[3], t), roof)
        m.quad((*p[1], base), (*p[2], base), (*p[2], t), (*p[1], z), paint)
        m.quad((*p[3], base), (*p[0], base), (*p[0], z), (*p[3], t), paint)


def plain(w, s, z, width, h, lamp=False, trim=CREAM):
    pane = LIT if lamp else PANE
    if w.model.detail:
        w.panel(s, z-.08, width+.2, h+.18, trim, .04)
        w.panel(s, z, width, h, pane, .07)
        w.panel(s, z+h/2, width, .07, trim, .09)
        w.panel(s, z, .06, h, trim, .09)
        w.box(s, z-.18, width+.32, .2, .12, CAP, .05)
    else:
        w.panel(s, z, width, h, pane, .06)


def slab(m, u, v, z, w, d, h, paint, top=None, angle=0):
    x, y = at([(u, v)])[0]
    m.box(x, y, z, w, d, h, paint, angle, top, bottom=False)


def skylight(m, u, v, z, w, d, curb, rise, ridge):
    """Glazed hip on a curb."""
    slab(m, u, v, z, w+.16, d+.16, curb, "aeb3b1")
    x, y = at([(u, v)])[0]
    base = [(x-w/2, y-d/2), (x+w/2, y-d/2), (x+w/2, y+d/2), (x-w/2, y+d/2)]
    a, b, c, e = [(*p, z+curb+.01) for p in base]
    s, n = (x, y-ridge/2, z+curb+rise), (x, y+ridge/2, z+curb+rise)
    if ridge:
        m.quad(b, c, n, s, SKY)
        m.quad(e, a, s, n, SKY)
    else:
        m.tri(b, c, s, SKY)
        m.tri(e, a, s, SKY)
    m.tri(a, b, s, SKY)
    m.tri(c, e, n, SKY)
    if m.detail:
        for p, q in ((a, s), (b, s), (c, n), (e, n)):
            m.beam(p, q, .04, "d3d7d2", 4)
        if ridge:
            m.beam(s, n, .045, "d3d7d2", 4)


def chimney(m, u, v, z, w, d, top):
    slab(m, u, v, z, w, d, top-z-.45, RED)
    slab(m, u, v, top-.45, w+.18, d+.18, .32, brick("75493c"))
    slab(m, u, v, top-.13, w, d, .13, "4a4541")
    if m.detail:
        for i in range(3):
            x, y = at([(u, v+(i-1)*d*.29)])[0]
            m.column(x, y, top-.02, .14, .3, "a8654c", 8)


def unit(m, u, v, z, w, d, h):
    slab(m, u, v, z, w, d, h, UNIT)
    if m.detail:
        x, y = at([(u, v)])[0]
        m.column(x, y, z+h, min(w, d)*.36, .035, "565b5c", 10)
        slab(m, u, v, z+.16, w+.03, d+.03, h*.45, "8f9591")


def parapet(m, a, b, z, h, z2=None, t=.26):
    """Low wall with a pale coping between two lot points."""
    p, q = at([a, b])
    z2 = z if z2 is None else z2
    dx, dy = q[0]-p[0], q[1]-p[1]
    k = hypot(dx, dy)
    x, y = dy/k*t/2, -dx/k*t/2
    ring = [(p[0]+x, p[1]+y), (q[0]+x, q[1]+y), (q[0]-x, q[1]-y), (p[0]-x, p[1]-y)]
    lift = (z, z2, z2, z)
    for i in range(4):
        j = (i+1) % 4
        m.quad((*ring[i], lift[i]-.1), (*ring[j], lift[j]-.1),
               (*ring[j], lift[j]+h), (*ring[i], lift[i]+h), RED)
    m.quad(*[(*r, o+h) for r, o in zip(ring, lift)], CAP)


def main_block(m):
    block(m, MAIN, RED)
    # The brownstone shoulder returns above the lower house next door.
    a, b = at([(-.42, 1.3), (-1.15, 1.3)])
    m.quad((*a, 4), (*b, 4), (*b, 17.74), (*a, 17.74), RED)
    # Curved garden wall on the light well.
    bow = [(3.75, 19.5), (3.35, 20.15), (2.55, 20.5), (1.75, 20.5), (.95, 20.15), (.5, 19.5)]
    ring = at(bow)
    sheet(m, ring, -.8, 17.15, RED)
    m.cap(ring, 17.15, ROOF)
    a, b, c, d = at([(5.42, 19.5), (3.75, 19.5), (.5, 19.5), (-1.09, 19.5)])
    for p, q in ((a, b), (c, d)):
        m.quad((*p, -.8), (*q, -.8), (*q, 17.15), (*p, 17.15), RED)
    w = m.wall(ring[2], ring[3])
    for i, z in enumerate((1.2, 5.3, 9.4, 13.3)):
        plain(w, w.length/2, z, .7, 2.1, i == 2)
    # West wall above the neighbour's yard. Its opening pattern is estimated.
    w = m.wall(*at([(-1.09, 19.5), (-.9, 14.6)]))
    for i, z in enumerate((5.3, 9.4, 13.3)):
        plain(w, 2.6, z, .85, 1.9, i == 1)

    parapet(m, (5.87, 3.95), (5.55, 15.4), 17.84, .95, 17.5)
    skylight(m, 2.45, 11.3, 17.8, 1.5, 3.7, .3, .42, 2.6)
    for v in (8.7, 10.2, 11.7, 14.0):
        unit(m, 4.83, v, 17.95-max(0, v-8)*.081, .82, .82, .9)
    chimney(m, 5.98, 2.85, 17.3, .86, 2.2, 23.4)
    chimney(m, 5.98, 14.25, 17.0, .88, 2.3, 23.7)
    if m.detail:
        for v in (3.4, 5.7, 8, 16.6):
            z = 17.74+(v-1.3)*.0507 if v < 8 else 18.08-(v-8)*.0809
            slab(m, 2.45, v, z-.02, 5.9, .06, .045, SEAM)
        for u, v in ((.6, 5.0), (3.9, 6.8), (.9, 16.4)):
            x, y = at([(u, v)])[0]
            m.column(x, y, 17.4, .075, 1.05, "9da19e", 6)


def link(m):
    """Lower east wing beside the open light well."""
    rows = [(19.5, 3.75, 5.42, 16.12), (23.2, 3.72, 5.58, 16.12)]
    block(m, rows, RED)
    p = at([(-1.09, 19.5), (3.75, 19.5), (3.72, 23.2), (-.4, 23.2)])
    m.cap(p, .08, pavers("8b7f72"))
    parapet(m, (-1.0, 19.6), (-.42, 23.2), 0, 3.1)
    w = m.wall(*at([(3.72, 23.2), (3.75, 19.6)]))
    for i, z in enumerate((1.2, 5.3, 9.4, 13.2)):
        plain(w, 1.9, z, .95, 1.9, i == 1)


def rear_block(m):
    deck, roof = 16.3, 16.45
    block(m, [(23.2, -.4, 5.58, deck), (27.6, -.38, 5.61, deck)], RED,
          roof="a08e79")
    rows = [(27.6, -.38, 5.61, roof), (39.4, -.34, 5.69, roof), (41.4, -.33, 5.7, 15.5)]
    block(m, rows, RED)
    p = at([(-.38, 27.6), (5.61, 27.6)])
    # South wall on the light well, and the small step at the deck.
    w = m.wall(*at([(-.4, 23.2), (5.58, 23.2)]))
    a, b = w.a, w.b
    m.quad((*a, -.8), (*b, -.8), (*b, deck), (*a, deck), RED)
    m.quad((*p[0], deck), (*p[1], deck), (*p[1], roof), (*p[0], roof), RED)
    for i, z in enumerate((1.2, 5.3, 9.4, 13.2)):
        for j, s in enumerate((1.15, 2.95)):
            plain(w, s, z, 1.05, 2.0, (i+j) == 3)
    # Roof deck with its planted bed, screened on all four sides.
    parapet(m, (-.27, 23.33), (5.45, 23.33), deck, .95)
    parapet(m, (-.27, 27.5), (5.48, 27.5), deck, .85)
    parapet(m, (5.46, 23.4), (5.49, 27.4), deck, .8)
    parapet(m, (-.27, 27.4), (-.27, 23.4), deck, .8)
    slab(m, 1.4, 25.4, deck, 1.85, 3.0, .28, "766553", turf("66804a"))
    if m.detail:
        slab(m, 4.2, 25.9, deck, 1.1, 1.1, .6, "b59468")
        for u, v in ((3.3, 25.9), (4.2, 24.9)):
            slab(m, u, v, deck, .5, .5, .45, "ddd3bf")
    # Copper stair roof falling to the north, from 18.6 to 17.2 m.
    x0, x1 = 4.2-U0, 5.6-U0
    y0, y1 = 28.3-V0, 32.4-V0
    hi, lo = 18.6, 17.05
    m.quad((x0, y0, hi), (x1, y0, hi), (x1, y1, lo), (x0, y1, lo), COPPER)
    m.quad((x0, y0, roof), (x1, y0, roof), (x1, y0, hi), (x0, y0, hi), "768b80")
    m.quad((x1, y0, roof), (x1, y1, roof), (x1, y1, lo), (x1, y0, hi), "768b80")
    m.quad((x1, y1, roof), (x0, y1, roof), (x0, y1, lo), (x1, y1, lo), "768b80")
    m.quad((x0, y1, roof), (x0, y0, roof), (x0, y0, hi), (x0, y1, lo), "768b80")
    skylight(m, 2.05, 31.9, roof, 1.6, 3.6, .22, .36, 2.3)
    skylight(m, 3.1, 37.9, roof, 2.1, 2.1, .2, .45, 0)
    for u, v, h in ((3.55, 28.8, 1.45), (3.65, 31.2, .85), (3.9, 34.2, .6), (5.05, 34.9, .8)):
        unit(m, u, v, roof, .75, .75, h)
    if m.detail:
        slab(m, 2.6, 35.9, roof-.02, 5.9, .06, .045, SEAM)
        for u, v in ((.5, 34.6), (5.4, 37.2), (5.3, 36.2)):
            x, y = at([(u, v)])[0]
            m.column(x, y, roof, .09, .9, "9da19e", 6)
    # Set-back top floor over a terrace on Branch Street.
    w = m.wall(*at([(5.7, 41.4), (-.33, 41.4)]))
    m.quad((*w.a, 13), (*w.b, 13), (*w.b, 15.5), (*w.a, 15.5), standing_seam("55595b"))
    for i in range(3):
        plain(w, 1.05+i*1.97, 13.4, 1.2, 1.85, i == 2)
    block(m, [(41.4, -.33, 6.2, 13.3), (44.9, -.33, 6.2, 13.3)], RED,
          roof="9d8b75")
    a, b = at([(6.2, 41.4), (5.7, 41.4)])
    m.quad((*a, -.8), (*b, -.8), (*b, 13.3), (*a, 13.3), RED)
    parapet(m, (6.07, 41.5), (6.07, 44.75), 13.3, .85)
    parapet(m, (-.2, 44.75), (-.2, 41.5), 13.3, .85)
    parapet(m, (6.2, 44.77), (-.33, 44.77), 13.3, .8)
    if m.detail:
        slab(m, 3.0, 43.1, 13.3, 1.5, .85, .7, "c9b088")
        for u in (1.6, 4.5):
            slab(m, u, 43.0, 13.3, .7, .7, .5, "ddd6c6")
    # Branch Street wall: a service door below and two broad window bays.
    w = m.wall(*at([(6.2, 44.9), (-.33, 44.9)]))
    m.quad((*w.a, -.8), (*w.b, -.8), (*w.b, 13.3), (*w.a, 13.3), RED)
    w.panel(2.0, 0, 2.6, 2.6, "3a3f40", .06)
    w.panel(4.95, 0, 1.0, 2.3, "4b3328", .06)
    for i, z in enumerate((4.3, 7.4, 10.4)):
        for j, s in enumerate((1.75, 4.75)):
            plain(w, s, z, 1.5, 2.05, (i, j) in ((0, 1), (2, 0)), washed("e8e2d2"))
    if m.detail:
        for s in (.05, w.length-.05):
            w.panel(s, 0, .1, 13.3, "7b4235", .03)
        w.panel(w.length/2, 3.45, w.length, .2, "b19c86", .05)
        w.panel(w.length/2, 13.0, w.length, .16, "7b4235", .05)
        w.box(2.0, 2.62, 2.9, .2, .24, "b19c86", .06)
        w.box(2.0, .1, .05, .05, 2.4, "202425", .06)


def build(m):
    global MODEL
    MODEL = m
    facade(m)
    main_block(m)
    link(m)
    rear_block(m)
