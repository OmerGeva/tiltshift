"""Central Presbyterian Church, Austin, Texas.

A steep limestone sanctuary of 1957 with a transept, a low entrance chapel
carrying an open metal spire, and the older L-shaped education building
around a planted court. Local +X runs along Eighth Street, +Y along Brazos.
"""
from math import hypot
from art import ashlar, brick, glass, metal, shingle, warm
from details import roundel

PLACE = {'name': 'Central Presbyterian Church',
 'at': [-97.7403227, 30.2697744],
 'angle': -18.74,
 'group': 'attraction',
 'order': 79,
 'view': [-4, -10, 5.5, 20.0, 60, 51],
 'detail': 67,
 # Bounds of the one survey ring, including its open court.
 'replace': [[(-23.7, -24.7), (29.3, -24.7), (29.3, 15.6), (-23.7, 15.6)]],
 # Survey pavement gives way to the raised terraces.
 'cut': [[(-24.1, -26.5), (-16, -26.5), (-16, -7.2), (-24.1, -7.2)],
         [(-22.6, -28), (29.2, -28), (29.2, -12.5), (-22.6, -12.5)],
         [(-7.2, -15.5), (17.3, -15.5), (17.3, 4.9), (-7.2, 4.9)]],
 'anchor': [-0.8, -19, 25]}

BASE = -3.6
RUBBLE = brick("cdb98f")
SMOOTH = ashlar("cbbb9b")
TRIM = "b9b2a2"
ROOF = shingle("77736c")
PATINA = metal("4c5552")
BRONZE = metal("59564f")
DARK = glass("2c3a45")
SASH = "7b4638"


def pane(i, every, shade="ffcf91"):
    """A fixed scatter of occupied rooms, identical at both scales."""
    return warm(shade) if (i*7+i//3) % every == 1 else DARK


def slab(m, x0, x1, y0, y1, tops, side, top):
    """Terrace with a sloping surface. Tops run SW, SE, NE, NW."""
    p = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    for i in range(4):
        j = (i+1) % 4
        m.quad((*p[i], BASE), (*p[j], BASE), (*p[j], tops[j]), (*p[i], tops[i]), side)
    m.quad(*[(*a, z) for a, z in zip(p, tops)], top)


def coping(m, a, peak, b, out, tint, r=.27):
    """Raised stone verge with a small kneeler at either foot."""
    m.beam(a, peak, r, tint, 4)
    m.beam(peak, b, r, tint, 4)
    if m.detail:
        for x, y, z in (a, b):
            m.box(x, y, z-1.05, .62, .62, 1.35, tint)
            m.column(x, y, z+.3, .44, .5, tint, 4, 0, phase=.7854)


def slot(w, s, z, top, index, width=.74):
    """Full-height stained glass between shallow stone piers."""
    n = 6
    h = (top-z)/n
    for j in range(n):
        w.panel(s, z+j*h, width, h, pane(index*5+j, 6, "d99a62"), .05)
    if w.model.detail:
        for j in range(1, n):
            w.box(s, z+j*h-.03, width, .05, .07, TRIM, .08)
        w.panel(s-.12, z, .05, top-z, TRIM, .075)
        w.box(s, z-.62, width, .1, .62, TRIM, .04)


def casements(w, stops, floors, seed, every=5, width=1.05, height=1.85):
    """Paired steel sashes of the education building."""
    for f, z in enumerate(floors):
        for j, s in enumerate(stops):
            w.panel(s, z, width, height, pane(seed+f*11+j*3, every), .05)
            if w.model.detail:
                w.panel(s, z, .06, height, SASH, .075)
                w.panel(s, z+height*.62, width, .06, SASH, .075)
                w.box(s, z-.14, width+.25, .2, .14, TRIM, .08)


def spaced(length, n, margin=1.7):
    return [margin+(length-2*margin)*(i+.5)/n for i in range(n)]


def sanctuary(m):
    west, east, south, north = -19.8, -7.2, -24.7, 15.6
    ridge, top, eave = -13.5, 14.95, 8.7
    m.sides([(west, south), (east, south), (east, north), (west, north)], BASE,
            [(west, south), (east, south), (east, north), (west, north)], eave, RUBBLE)
    m.tri((west, south, eave), (east, south, eave), (ridge, south, top), RUBBLE)
    m.tri((east, north, eave), (west, north, eave), (ridge, north, top), RUBBLE)
    o = .4
    m.quad((west-o, north, eave-o), (west-o, south, eave-o), (ridge, south, top),
           (ridge, north, top), ROOF)
    m.quad((east+o, south, eave-o), (east+o, north, eave-o), (ridge, north, top),
           (ridge, south, top), ROOF)
    for y in (south, north):
        coping(m, (west-.1, y, eave+.12), (ridge, y, top+.14), (east+.1, y, eave+.12), 0, TRIM)
    # Three slots climb almost to the verge, separated by projecting piers.
    f = m.wall((west, south), (east, south))
    c = ridge-west
    for i, (d, h) in enumerate(((-1.5, 12.3), (0, 13.5), (1.5, 12.3))):
        slot(f, c+d, 1.0, h, i)
    for d, h in ((-2.2, 11.9), (-.75, 13.2), (.75, 13.2), (2.2, 11.9)):
        f.box(c+d, BASE, .62, .3, h-BASE, RUBBLE, .12)
    f = m.wall((west, -7.2), (west, south))
    for i, s in enumerate((1.6, 3.6, 5.6, 7.7)):
        slot(f, s, .5, 8.1, i+4)
    f = m.wall((east, -15.5), (east, -7.2))
    for i, s in enumerate((2.2, 4.2, 6.2)):
        slot(f, s, 1.4, 8.1, i+9)
    if m.detail:
        # Copper downpipes and dark gutters mark the long eaves.
        for x in (west-.45, east+.45):
            m.box(x, -16, eave-.62, .2, 17, .2, PATINA)
        m.box(west-.14, south+.75, BASE, .2, .2, eave-BASE-.5, PATINA)

    # Cross gable. The west arm reaches Brazos Street, the east arm is short.
    x0, x1, y0, y1, r, t, e = -23.9, -4.2, -7.2, 3.3, -1.95, 13.6, 8.65
    m.sides([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], BASE,
            [(x0, y0), (x1, y0), (x1, y1), (x0, y1)], e, RUBBLE)
    m.tri((x0, y1, e), (x0, y0, e), (x0, r, t), RUBBLE)
    m.tri((x1, y0, e), (x1, y1, e), (x1, r, t), RUBBLE)
    m.quad((x0, y0-.35, e-.33), (x1, y0-.35, e-.33), (x1, r, t), (x0, r, t), ROOF)
    m.quad((x1, y1+.35, e-.33), (x0, y1+.35, e-.33), (x0, r, t), (x1, r, t), ROOF)
    for x in (x0, x1):
        coping(m, (x, y0-.05, e+.12), (x, r, t+.14), (x, y1+.05, e+.12), 0, TRIM)
    f = m.wall((x0, y1), (x0, y0))
    for i, (d, h) in enumerate(((-1.4, 11), (0, 12.1), (1.4, 11))):
        slot(f, y1-r+d, 1.2, h, i+13)
    for d, h in ((-2.1, 10.7), (-.7, 11.9), (.7, 11.9), (2.1, 10.7)):
        f.box(y1-r+d, BASE, .6, .3, h-BASE, RUBBLE, .12)

    # A shallower roof covers the northwest aisle.
    a, low, high = -23.7, 7.35, 9.2
    m.quad((a, y1, BASE), (a, north, BASE), (a, north, low), (a, y1, low), RUBBLE)
    m.quad((a, north, BASE), (a, north, low), (west, north, high-.2), (west, north, BASE), RUBBLE)
    f = m.wall((a, north), (a, y1))
    f.model.quad(f.pt(0, BASE), f.pt(f.length, BASE), f.pt(f.length, low), f.pt(0, low), RUBBLE)
    f = m.wall((west, north), (a, north))
    m.quad(f.pt(0, BASE), f.pt(f.length, BASE), f.pt(f.length, low), f.pt(0, high-.2), RUBBLE)
    m.quad((a-.3, north+.15, low-.12), (a-.3, y1, low-.12), (-19.3, y1, high),
           (-19.3, north+.15, high), ROOF)
    f = m.wall((a, north), (a, y1))
    for i, s in enumerate(spaced(f.length, 4, 1)):
        f.panel(s, 1.5, .7, 3.6, pane(i+22, 5), .05)


def education(m):
    """L plan. Equal ridges meet over a hipped northeast corner."""
    w, e, s, n, x, y = -7.2, 29.3, -12.5, 15.6, 17.3, 4.9
    rx, ry, top, eave = 23.3, 10.25, 14.9, 9.2
    ring = [(w, y), (x, y), (x, s), (e, s), (e, n), (w, n)]
    m.sides(ring, BASE, ring, eave, SMOOTH)
    m.tri((x, s, eave), (e, s, eave), (rx, s, top), SMOOTH)
    o, d = .3, .29
    x0, e0, y0, n0, z = x-o, e+o, y-o, n+o, eave-d
    # The west end dies into the sanctuary's east pitch.
    m.quad((e0, n0, z), (w, n0, z), (-13.4, ry, top), (rx, ry, top), ROOF)
    m.quad((w, y0, z), (x0, y0, z), (rx, ry, top), (-13.4, ry, top), ROOF)
    m.quad((e0, s, z), (e0, n0, z), (rx, ry, top), (rx, s, top), ROOF)
    m.quad((x0, y0, z), (x0, s, z), (rx, s, top), (rx, ry, top), ROOF)
    m.beam((x-.2, s, eave+.02), (rx, s, top+.08), .2, TRIM, 4)
    m.beam((rx, s, top+.08), (e+.2, s, eave+.02), .2, TRIM, 4)
    if m.detail:
        # Pale ridge and hip caps are conspicuous from above.
        m.beam((-13.2, ry, top), (rx, ry, top), .1, TRIM, 4)
        m.beam((rx, ry, top), (rx, s, top), .1, TRIM, 4)
        m.beam((rx, ry, top), (e0, n0, z), .09, TRIM, 4)

    floors = (.95, 4.15, 7.05)
    f = m.wall((x, s), (e, s))
    casements(f, (1.7, 4.55, 7.45, 10.3), floors[1:], 2, 4)
    casements(f, (1.7, 10.3), floors[:1], 6, 4)
    f.arch(6, -.35, 2.5, 3.2, TRIM, .06, 8 if m.detail else 5)
    f.arch(6, -.35, 1.95, 2.85, "5b3329", .1, 8 if m.detail else 5)
    # A blank stone medallion below a small belfry opening.
    roundel(f, 6, 10.55, 1.12, "bdae90", TRIM, .1, .16, 24 if m.detail else 10)
    f.arch(6, 12.35, .6, 1.3, DARK, .06, 6 if m.detail else 3)
    f = m.wall((e, s), (e, n))
    casements(f, spaced(f.length, 9, 1), floors, 31)
    f = m.wall((e, n), (w, n))
    casements(f, spaced(f.length, 11, 1), floors, 60, 6)
    f = m.wall((x, y), (x, s))
    casements(f, spaced(f.length, 5, 1), floors, 94)
    f = m.wall((-4.2, y), (x, y))
    casements(f, spaced(f.length, 7, .8), floors, 117)

    # Four roof vents over the alley, and the two chimneys.
    for vx in (-5.2, -2.7, -.3, 2.1):
        a, b, c = (vx-.7, 14.95, 9.98), (vx+.7, 14.95, 9.98), (vx, 14.95, 11.75)
        back = (vx, 13.14, 11.75)
        m.tri(b, a, c, "4e5250")
        m.tri(a, (vx-.7, 14.78, 10.1), back, ROOF)
        m.tri(a, back, c, ROOF)
        m.tri(b, c, back, ROOF)
    for cx, cy, h in ((4.25, 15.3, 15.05), (17.95, 14.9, 15.9)):
        m.box(cx, cy, 8.8, 1.3, 1.2, h-8.8, SMOOTH, top="77736c")
        m.box(cx, cy, h-.32, 1.55, 1.45, .32, TRIM, top="57534d")


def chapel(m):
    """Low entrance block with a gently pitched metal-edged roof."""
    x0, x1, s, n, r, eave, top = -7.2, 1.3, -23.1, -15.5, -19.3, 7.65, 8.4
    m.sides([(x0, s), (x1, s), (x1, n), (x0, n)], BASE,
            [(x0, s), (x1, s), (x1, n), (x0, n)], eave, RUBBLE)
    m.tri((x1, s, eave), (x1, n, eave), (x1, r, top), RUBBLE)
    m.quad((x0, s-.25, eave), (x1+.25, s-.25, eave), (x1+.25, r, top), (x0, r, top), "8c8a80")
    m.quad((x1+.25, n+.25, eave), (x0, n+.25, eave), (x0, r, top), (x1+.25, r, top), "8c8a80")
    m.beam((x1+.2, s-.2, eave-.08), (x1+.2, r, top-.08), .17, PATINA, 4)
    m.beam((x1+.2, r, top-.08), (x1+.2, n+.2, eave-.08), .17, PATINA, 4)
    m.box((x0+x1)/2, s-.2, eave-.28, x1-x0+.4, .22, .32, PATINA)
    m.box((x0+x1)/2, n+.2, eave-.28, x1-x0+.4, .22, .32, PATINA)
    # Porch recess, with a plain metal grille over the doors.
    f = m.wall((x1, s), (x1, n))
    f.panel(3.8, .4, 3.7, 2.7, "3f3329", .05)
    f.panel(3.8, .55, 1.7, 2.25, warm("e9b67c"), .08)
    f.panel(3.8, 3.35, 3.7, 3.9, "9b9684", .05)
    for t in (1.95, 5.65):
        f.box(t, 3.25, .13, .22, 4.05, PATINA, .12)
    for z in (3.2, 7.2):
        f.box(3.8, z, 3.83, .24, .16, PATINA, .12)
    if m.detail:
        for i, (z, h) in enumerate(((3.6, 2.5), (3.9, 3.2), (3.4, 3.8), (3.4, 3), (4.2, 3), (3.4, 2.2))):
            f.box(2.45+i*.54, z, .07, .1, h, PATINA, .16)
        for t, z, wd in ((2.7, 5.1, 1.1), (4, 4.4, 1.6), (4.8, 5.9, 1.1)):
            f.panel(t, z, wd, .6, BRONZE, .15)
    m.light(3.2, -19.3, 3, 5, "ffc98d")


def spire(m):
    """Open tapering frame, closed at its tip. The survey's top return is 23.8 m."""
    x, y, low, neck, tip, top = -.8, -19.1, 7.9, 18.1, 22.35, 23.9

    def corner(i, z):
        r = .66+(.27-.66)*(z-low)/(neck-low)
        u, v = ((-1, -1), (1, -1), (1, 1), (-1, 1))[i % 4]
        return (x+u*r, y+v*r, z)

    for i in range(4):
        m.beam(corner(i, low), corner(i, neck), .1, BRONZE, 4, .08)
    levels = [low+(neck-low)*t for t in (.02, .17, .32, .47, .61, .74, .87, 1)]
    for k, z in enumerate(levels):
        if not m.detail and k % 3:
            continue
        for i in range(4):
            m.beam(corner(i, z), corner(i+1, z), .055, BRONZE, 4)
    if m.detail:
        m.box(x, y, low, .1, .1, neck-low, BRONZE)
        for k in range(7):
            a, b = levels[k], levels[k+1]
            for i in range(4):
                if (i+k) % 2:
                    m.beam(corner(i, a), corner(i+1, b), .04, BRONZE, 3)
                else:
                    p, q = corner(i, a+(b-a)*.35), corner(i+1, a+(b-a)*.35)
                    r, s = corner(i+1, a+(b-a)*.72), corner(i, a+(b-a)*.72)
                    m.quad(p, q, r, s, BRONZE)
                    m.quad(q, p, s, r, BRONZE)
    m.column(x, y, neck, .4, tip-neck, BRONZE, 4, .07, phase=.7854)
    m.box(x, y, tip, .1, .1, top-tip, BRONZE)
    m.box(x, y, top-.66, .85, .1, .1, BRONZE)


def grounds(m):
    """Raised lawn and court behind the stone retaining walls."""
    wall, lawn, paving = brick("bcab88"), "839967", "c3b69c"
    slab(m, -24.2, -19.8, -26.6, -7.2, (-.5, -.4, -.4, -.5), wall, lawn)
    slab(m, -19.8, -16, -26.6, -24.7, (0, 0, .1, .1), wall, lawn)
    slab(m, -16, 1.3, -28.1, -23.1, (0, -.2, .4, .1), wall, lawn)
    slab(m, 1.3, 17.3, -28.1, -15.5, (-.2, -.4, .3, .5), wall, lawn)
    slab(m, -7.2, 17.3, -15.5, 4.9, (.5, .3, .7, .7), wall, paving)
    slab(m, 17.3, 29.3, -28.1, -12.5, (-.4, -.55, 0, .1), wall, paving)
    # Stair from the corner, rising along Eighth Street.
    n = 13 if m.detail else 5
    for i in range(n):
        x, run = -22.6+6.6*i/n, 6.6/n
        z = -2.25+2.25*(i+1)/n
        m.box(x+run/2, -27.35, BASE, run, 1.5, z-BASE, "c9bda5", bottom=False)
    path = [(-24.05, -7.4, -.5), (-24.05, -26.45, -.5), (-22.7, -26.45, -.5)]
    front = [(-16, -27.95, 0), (1.3, -27.95, -.2), (17.3, -27.95, -.45), (21.6, -27.95, -.53)]
    for run in (path, front):
        m.rail([(x, y, z+.1) for x, y, z in run], .19, TRIM, 4)
    if m.detail:
        steel = "333a39"
        rail = [(-22.6, -26.7, -2.1), (-16, -26.7, 0)]
        for run in (rail, front):
            for h in (.55, 1.05):
                m.rail([(x, y, z+h) for x, y, z in run], .035, steel, 3)
            for a, b in zip(run, run[1:]):
                k = max(1, round(hypot(b[0]-a[0], b[1]-a[1])/2.4))
                for j in range(k):
                    x, y, z = (p+(q-p)*j/k for p, q in zip(a, b))
                    m.box(x, y, z, .06, .06, 1.08, steel)
    # Crown heights in the court follow the laser returns.
    m.tree(4.2, -3.4, .6, 15.6, "Live Oak")
    m.tree(9.2, -14.6, .4, 12.6, "Live Oak")
    m.tree(14.6, -17.2, .2, 11.8, "Live Oak")
    m.light(-18, -26, 2.2, 5, "ffd6a0")


def build(m):
    grounds(m)
    sanctuary(m)
    education(m)
    chapel(m)
    spire(m)
