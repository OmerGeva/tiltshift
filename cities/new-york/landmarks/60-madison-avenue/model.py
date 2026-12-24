"""60 Madison Avenue, the L-shaped Neptune Building of 1910 north of Madison Square."""
from math import cos, sin, pi
from art import ashlar, brick, glass, metal, window, circle

# Counterclockwise in the local street grid. The notch is the light court
# shared with 50 Madison Avenue, which closes its open side.
OUTLINE = [(-11.36, -33.5), (6.88, -33.5), (6.88, -15.4), (.4, -15.4), (.4, 7.7),
           (6.95, 7.7), (6.95, -4.65), (15.97, -4.65), (16, 26.12), (-11.33, 26.15)]
COURT = [(.4, -15.4), (6.88, -15.4), (6.88, -4.65), (6.95, -4.65), (6.95, 7.7), (.4, 7.7)]
PLACE = dict(name="60 Madison Avenue · Neptune Building", at=[-73.9866287, 40.7432348],
             angle=-29, group="building", view=[7, 6, 23, 18.75, 55, -139],
             detail=86, replace=[OUTLINE])

LIME = ashlar("cfc2aa")
TRIM = "d8ccb6"
BUFF = brick("cabba4")
SIDE = brick("ab9179")
COPPER = metal("84978a")
GRANITE = "a39c93"
FRAME = metal("75695a")
DARK = glass("56676d")
LAMP = window("a39d88")
SHOP = window("7f8480")
ROOF = "918c84"
DECK = 46.9        # surveyed main roof
WING = 45.6        # surveyed roof of the 26th Street wing
FOOT = -1.3        # masonry continues below the sloping sidewalk
BACK = .42         # window reveal
HALF = 2.06        # half of a bay opening
BASE = 13.75       # top of the limestone base
FLOOR = 3.6        # floors four to nine


def relief(wall, s, z, w, h, paint, out=0., back=-BACK, ends=True, bed=True):
    """A masonry piece with an exposed front and returns, open against the wall."""
    a, b, t = s-w/2, s+w/2, z+h
    p, q = wall.pt, wall.model.quad
    q(p(a, z, out), p(b, z, out), p(b, t, out), p(a, t, out), paint)
    q(p(a, t, out), p(b, t, out), p(b, t, back), p(a, t, back), paint)
    if bed:
        q(p(a, z, back), p(b, z, back), p(b, z, out), p(a, z, out), paint)
    if ends:
        q(p(a, z, back), p(a, z, out), p(a, t, out), p(a, t, back), paint)
        q(p(b, z, out), p(b, z, back), p(b, t, back), p(b, t, out), paint)


def curve(half, spring, rise, n):
    """Low segmental arch."""
    r = (half*half + rise*rise) / (2*rise)
    return [(u, spring + (r*r-u*u)**.5 - (r-rise))
            for u in (half*(2*i/n-1) for i in range(n+1))]


def spandrel(wall, s, path, top, paint):
    """Wall above an arched opening, with the soffit."""
    p, q = wall.pt, wall.model.quad
    for (u, z), (v, y) in zip(path, path[1:]):
        q(p(s+u, z, 0), p(s+v, y, 0), p(s+v, top, 0), p(s+u, top, 0), paint)
        q(p(s+u, z, -BACK), p(s+v, y, -BACK), p(s+v, y, 0), p(s+u, z, 0), paint)


def arched(wall, s, z, path, paint, out):
    p, q = wall.pt, wall.model.quad
    for (u, a), (v, b) in zip(path, path[1:]):
        q(p(s+u, z, out), p(s+v, z, out), p(s+v, b, out), p(s+u, a, out), paint)


def occupied(face, bay, floor, k):
    return (face*13 + bay*7 + floor*11 + k*5 + bay*floor*3) % 17 < 4


def pane(face, bay, floor, k=0):
    return LAMP if occupied(face, bay, floor, k) else DARK


def courses(m):
    """Continuous mouldings, mitred at the corner of Madison and 27th."""
    for z, h, out, end, paint, top in [
            (13.05, .3, .39, .08, TRIM, TRIM), (13.35, .4, .86, .3, LIME, COPPER),
            (42.55, .38, .64, .15, TRIM, TRIM), (45.95, .4, .61, .15, TRIM, TRIM),
            (46.6, .34, 1.62, .5, TRIM, TRIM), (46.94, .42, 1.8, .65, COPPER, COPPER)]:
        corner = [(15.55, -4.65-end), (15.97+out, -4.65-end), (16+out, 26.13+out),
                  (-11.33-end, 26.13+out), (-11.33-end, 25.7), (15.55, 25.7)]
        park = [(-11.36-end, -33.5-out), (6.88+end, -33.5-out), (6.88+end, -33.08), (-11.36-end, -33.08)]
        for ring in (corner, park):
            m.prism(ring, z, z+h, paint, cap=top)


def triple(m, wall, s, z, h, face, bay, floor, out):
    """Side lights with a wider middle window."""
    lit = occupied(face, bay, floor, 0)
    if not lit and not m.detail:
        wall.panel(s, z, 2*HALF-.2, h, DARK, out)
        return
    for k, (u, w) in enumerate([(-1.45, 1.02), (0, 1.62), (1.45, 1.02)]):
        wall.panel(s+u, z, w, h, LAMP if lit else DARK, out)
        if m.detail and k != 1:
            wall.panel(s+u, z+h*.5, w, .09, FRAME, out+.04)


def facade(m, wall, bays, face, margin):
    length = wall.length
    span = (length-2*margin)/bays
    centres = [margin+(i+.5)*span for i in range(bays)]
    near = m.detail
    out = -BACK+.03 if near else .04
    second = curve(HALF, 8.15, .95, 8 if near else 4)
    eleventh = curve(HALF, 41.05, .85, 8 if near else 4)

    if near:
        # Piers run full height. Their end returns form the window reveals.
        cuts = [0] + [v for s in centres for v in (s-HALF, s+HALF)] + [length]
        for a, b in zip(cuts[::2], cuts[1::2]):
            relief(wall, (a+b)/2, FOOT, b-a, BASE-FOOT, LIME, bed=False)
            relief(wall, (a+b)/2, BASE, b-a, 42.75-BASE, BUFF, bed=False)
            relief(wall, (a+b)/2, 42.75, b-a, DECK-42.75, TRIM, bed=False)
            relief(wall, (a+b)/2, FOOT, b-a, 1.35-FOOT, GRANITE, .1, 0, bed=False)
            w = min(b-a, 1.5)
            c = w/2 if a == 0 else length-w/2 if b == length else (a+b)/2
            # Scrolled capitals at the spring of the upper arches.
            wall.box(c, 40.95, w*.9, .5, .3, TRIM, .2)
            wall.box(c, 41.25, w*.6, .66, 1.25, TRIM, .28)
            wall.panel(c, 43.5, w*.55, 1.85, BUFF, .05)

    if near:
        n = round(length/.62)
        for i in range(n):
            relief(wall, (i+.5)*length/n, 46.35, .28, .25, TRIM, .92, .5, bed=True)

    for bay, s in enumerate(centres):
        entry = face == 0 and bay == 0
        freight = face == 1 and bay == bays-1
        front = SHOP if not freight and (bay+face) % 4 != 3 else DARK
        # Shopfront, second-floor arch and triple third-floor window.
        if near:
            relief(wall, s, 4.75, 2*HALF, .8, LIME, -.06, ends=False)
            spandrel(wall, s, second, 10.1, LIME)
            relief(wall, s, 12.45, 2*HALF, BASE-12.45, LIME, ends=False)
            if entry or freight:
                wall.panel(s, FOOT, 3.9, 4.7-FOOT, FRAME, out-.01)
            else:
                relief(wall, s, FOOT, 2*HALF, .78-FOOT, FRAME, -.12, ends=False, bed=False)
                wall.panel(s, 3.8, 3.95, .85, TRIM, out)
            for u in (-1.33, 0, 1.33):
                wall.panel(s+u, .12 if entry else .84, 1.22, 2.85,
                           DARK if freight else front, out+.02)
            wall.box(s, 9.9, 4.7, .85, .22, TRIM, .3)
            for u in (-1.8, 1.8):
                wall.box(s+u, 9.35, .5, .58, .55, TRIM, .22)
            wall.box(s, 8.95, .62, .42, .95, TRIM, .12)
            for u in (-.86, .86):
                wall.box(s+u, 10.12, .2, .42, 2.33, TRIM, -.2)
                wall.box(s+u, 11.95, .26, .5, .5, TRIM, .05)
                wall.box(s+u, 5.55, .15, .26, 3.35, FRAME, -.3)
        else:
            wall.panel(s, .5, 3.9, 3.9, front, out)
        arched(wall, s, 5.55, second, pane(face, bay, 2), out)
        triple(m, wall, s, 10.15, 2.25, face, bay, 3, out)
        if entry:
            wall.box(s, 3.85, 4.5, 1.55, .16, metal("52585b"), .75)

        # Six floors of paired sash in pale brick.
        if near:
            relief(wall, s, BASE, .78, 35.2-BASE, BUFF, ends=True, bed=False)
        for floor in range(4, 10):
            z = BASE+(floor-4)*FLOOR+.45
            if near:
                relief(wall, s, z+2.35, 2*HALF, FLOOR-2.35, BUFF, .005, ends=False)
            for k, u in enumerate((-1.225, 1.225)):
                wall.panel(s+u, z, 1.62, 2.35, pane(face, bay, floor, k), out)
                if near:
                    wall.panel(s+u, z+1.15, 1.62, .1, FRAME, out+.05)
                    relief(wall, s+u, z-.2, 1.95, .22, TRIM, .24, 0)
                    wall.panel(s+u, z+2.35, 1.8, .3, TRIM, .02)
                else:
                    wall.panel(s+u, z-.2, 1.9, .2, TRIM, .05)

        # Balcony and pedimented tenth floor, arched eleventh, square twelfth.
        wall.box(s, 35.15, 4.95, 1.05, .42, TRIM, .45)
        triple(m, wall, s, 35.7, 2.45, face, bay, 10, out)
        if near:
            relief(wall, s, 38.15, 2*HALF, .85, TRIM, -.04, ends=False)
            spandrel(wall, s, eleventh, 42.75, TRIM)
            relief(wall, s, 42.75, 2*HALF, .7, TRIM, ends=False)
            relief(wall, s, 45.4, 2*HALF, DECK-45.4, TRIM, ends=False)
            for u in (-2, 2):
                wall.box(s+u, 34.6, .55, .75, .55, TRIM, .36)
            for u in (-.92, .92):
                for z, h in ((35.57, 2.6), (39, 2.75), (43.45, 1.95)):
                    wall.box(s+u, z, .22, .36, h, TRIM, -.22)
                wall.box(s+u, 37.45, .3, .7, .7, TRIM, .1)
                wall.box(s+u, 45.0, .3, .6, .75, TRIM, .12)
            wall.box(s, 38.15, 2.5, .72, .16, TRIM, .2)
            p = [wall.pt(s+u, z, .5) for u, z in ((-1.25, 38.31), (1.25, 38.31), (0, 38.95))]
            r = [wall.pt(s+u, z, -.04) for u, z in ((-1.25, 38.31), (1.25, 38.31), (0, 38.95))]
            m.tri(*p, TRIM)
            m.quad(p[1], r[1], r[2], p[2], TRIM)
            m.quad(p[2], r[2], r[0], p[0], TRIM)
            # Raised archivolt and three keystones.
            for (u, a), (v, b) in zip(eleventh, eleventh[1:]):
                m.quad(wall.pt(s+u, a, .1), wall.pt(s+v, b, .1),
                       wall.pt(s+v, b+.32, .1), wall.pt(s+u, a+.32, .1), LIME)
            for u, z in ((-1.1, 41.55), (0, 41.8), (1.1, 41.55)):
                wall.box(s+u, z, .34, .5, .8, TRIM, .16)
        arched(wall, s, 39.05, eleventh, pane(face, bay, 11), out)
        triple(m, wall, s, 43.5, 1.85, face, bay, 12, out)


def lot_windows(wall, n, floors, face, margin=1.2, base=1.0):
    """Scattered windows of the plain brick lot-line and court walls."""
    for floor in floors:
        z = BASE+(floor-4)*FLOOR+base
        for i in range(n):
            s = margin+(wall.length-2*margin)*(i+.5)/n
            wall.panel(s, z, 1.25, 1.85, pane(face, i, floor), .04)


def curb(m, a, b, z, top):
    """Solid parapet just inside a wall line."""
    wall = m.wall(a, b)
    wall.box(wall.length/2, z, wall.length, .34, top-z, SIDE, -.17, TRIM)


def tank(m, x, y, z):
    steel = metal("54514d")
    if m.detail:
        for u in (-1.35, 1.35):
            for v in (-1.35, 1.35):
                m.box(x+u, y+v, z, .2, .2, 4.4, steel, top=False, bottom=False)
            m.beam((x+u, y-1.35, z+.4), (x+u, y+1.35, z+4), .06, steel, 4)
            m.beam((x-1.35, y+u, z+4), (x+1.35, y+u, z+.4), .06, steel, 4)
    else:
        m.box(x, y, z, .7, .7, 4.4, steel, top=False, bottom=False)
    m.box(x, y, z+4.4, 3.5, 3.5, .22, steel)
    n = 16 if m.detail else 8
    m.column(x, y, z+4.62, 1.9, 3.3, "987553", n, cap=False)
    m.column(x, y, z+7.92, 2.05, 1.05, "b59163", n, upper=0)
    if m.detail:
        for h in (5.2, 6.3, 7.3):
            m.column(x, y, z+h, 1.94, .07, steel, n, cap=False)


def build(m):
    near = m.detail
    d = BACK if near else 0
    # Street faces step back to the glass line up close.
    core = [(-11.36, -33.5+d), (6.88, -33.5+d), *OUTLINE[2:7],
            (15.97-d, -4.65), (16-d, 26.12-d), (-11.33, 26.15-d)]
    for i, wall in enumerate(m.walls(core)):
        court = i in (2, 3, 4)
        z = 20.9 if court or i == 5 else FOOT
        paint = BUFF if i in (0, 7, 8) else SIDE
        wall.panel(wall.length/2, z, wall.length, DECK-z, paint, 0)
        if not near and i in (0, 7, 8):
            wall.panel(wall.length/2, FOOT, wall.length, BASE-FOOT, LIME, .02)
            wall.panel(wall.length/2, 42.75, wall.length, DECK-42.75, TRIM, .02)
    m.cap(COURT, 20.9, "716f6b")

    courses(m)
    facade(m, m.wall(OUTLINE[7], OUTLINE[8]), 5, 0, .85)   # Madison Avenue
    facade(m, m.wall(OUTLINE[8], OUTLINE[9]), 5, 1, .7)    # East 27th Street
    facade(m, m.wall(OUTLINE[0], OUTLINE[1]), 3, 2, .6)    # East 26th Street
    # The west wall rises over number 21. The court is lined with offices.
    lot_windows(m.wall(OUTLINE[9], OUTLINE[0]), 9, range(9, 13), 3, 3)
    for k, (a, n) in enumerate([(2, 2), (3, 7), (4, 2), (5, 4)]):
        lot_windows(m.wall(OUTLINE[a], OUTLINE[a+1]), n, range(7, 13), 4+k, .6)

    # Two surveyed roof levels.
    wing = [OUTLINE[0], OUTLINE[1], OUTLINE[2], OUTLINE[3], (.4, -7.9), (-11.35, -7.9)]
    north = [(-11.35, -7.9), (.4, -7.9), *OUTLINE[4:]]
    m.cap(wing, WING, "aaa396")
    m.cap(north, DECK, ROOF)
    m.wall((-4.4, -7.9), (.4, -7.9)).panel(2.4, WING, 4.8, DECK-WING, SIDE, 0)
    for a, b, z in [((-11.36, -14.1), (-11.36, -33.5), WING), ((-11.36, -33.5), (6.88, -33.5), WING),
                    ((6.88, -33.5), (6.88, -15.4), WING), ((6.88, -15.4), (.4, -15.4), WING),
                    ((.4, -15.4), (.4, -7.9), WING), ((6.95, 7.7), (6.95, 1.8), DECK),
                    ((-11.33, 26.15), (-11.33, 13.3), DECK)]:
        curb(m, a, b, z, 47.45)

    # Brick penthouses. Heights and plans follow the surveyed roof planes.
    low = [(-11.3, -1.9), (-4.4, -1.9), (-4.4, -7.9), (.35, -7.9), (.35, 7.75), (10, 7.75),
           (10, 13.3), (-11.3, 13.3)]
    m.prism(low, DECK, 49.6, SIDE, cap="85817b")
    lift = [(-11.3, -14.1), (-9.1, -14.1), (-9.1, -15.2), (-4.4, -15.2), (-4.4, -1.9), (-11.3, -1.9)]
    m.prism(lift, WING, 53.2, SIDE, cap="c5beb0")
    m.box(11.45, -1.42, DECK, 8.9, 6.4, 2.7, SIDE, top="aeb0ae")
    # Shallow metal roof on the largest penthouse, with its ridge along 27th Street.
    x0, x1, y0, y1, e, r = -9.2, 9.8, 13.3, 23.6, 51.75, 52.2
    ym = (y0+y1)/2
    m.box((x0+x1)/2, ym, DECK, x1-x0, y1-y0, e-DECK, SIDE, top=False, bottom=False)
    seam = metal("9ca3a6")
    m.quad((x0, y0, e), (x1, y0, e), (x1, ym, r), (x0, ym, r), seam)
    m.quad((x1, y1, e), (x0, y1, e), (x0, ym, r), (x1, ym, r), seam)
    m.tri((x1, y0, e), (x1, y1, e), (x1, ym, r), SIDE)
    m.tri((x0, y1, e), (x0, y0, e), (x0, ym, r), SIDE)
    tank(m, -1.7, -25.2, WING)

    if near:
        plant, duct = metal("a9adab"), metal("c9cbc7")
        m.box(-8.7, -30.3, WING, 4.2, 4.8, .12, "8b5647")          # red roof deck
        m.box(-7.4, -26.1, WING+.3, 4.9, 1, 1.5, plant)            # recorded cooling units
        for i in range(5):
            m.column(-9.36+i*.98, -26.1, WING+1.8, .36, .14, "4c5051", 8)
        m.box(-8.2, -20.5, WING+.3, 2.1, 1.75, 1.9, plant)
        m.column(-8.2, -20.5, WING+2.2, .6, .2, "4c5051", 10)
        m.box(3.4, -23.2, WING+.5, .75, 10.5, .6, duct)            # long wing duct
        m.box(1.9, -18.3, WING+.5, 2.3, .75, .6, duct)
        for u, v, w, l in [(-2.6, -2.9, 4.4, .8), (-.8, -1, .8, 3), (-3.2, 9.6, 6.2, .8),
                           (-.4, 11.4, .9, 2.8), (6.4, 9.2, 4.6, .8), (8.3, 10.6, .8, 2)]:
            m.box(u, v, 49.9, w, l, .65, duct)
        m.box(-7.4, 5.4, 49.6, 3.2, 2.6, .35, metal("70837d"), top=glass("6f8f92"))
        for i in (-1, 1):
            m.box(-7.4+i*.53, 5.4, 49.95, .08, 2.6, .07, plant)
        m.box(-7.4, 5.4, 49.96, 3.2, .08, .07, plant)
        for x in (-5.5, 0, 5.5):                                    # penthouse windows
            m.wall((x0, y0), (x1, y0)).panel(x-x0, 49.95, 1.5, 1.2, DARK)
            m.wall((x1, y1), (x0, y1)).panel(x1-x, 48.2, 2.2, 1.9, DARK)
