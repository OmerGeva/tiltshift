"""Memorial Union · University of Missouri, Columbia.

Local origin is the centre of the 1926 tower. Plan positions and roof heights
come from the USGS survey cited in source.json. Openings and carving are
simplified original drawing.
"""
from math import cos, pi, sin, tau

from art import ashlar, glass, metal, pavers, rectangle, shingle, washed, window

PLACE = dict(name="Memorial Union", at=[-92.32530422, 38.94501711], angle=0,
             group="attraction", view=[6, 0, 11, 18.4, 57, 52],
             detail=60, replace=[], anchor=[0, 0, 44.5])

STONE = ashlar("d6cbb3")
BUFF = ashlar("cdc1a8")
TRIM = "e6dcc6"
SHADE = "a99d86"
SLATE = shingle("76827f")
FLAT = "5d6265"
DUCT = "b4babb"
PANE = glass("3d4b55")
LEAD = metal("574a40")
BASE = -3.2


def rib(w, s, z, width, depth, h, tint, out=0, top=None):
    """Wall-mounted block without an unseen underside."""
    w.model.box(*w.xy(s, out), z, width, depth, h, tint, w.angle, top, bottom=False)


def occupied(i, j=0, k=0):
    """The same scattered rooms stay lit in both detail levels."""
    return (i*7+j*5+k*11) % 9 in (2, 6)


def extrude(m, line, v0, v1, roof=SLATE, wall=BUFF, along="y", base=BASE, ends=(1, 1)):
    """A roof section [(u, z), ...] carried from v0 to v1 along one axis."""
    flip = along == "x"

    def face(a, b, c, d, tint):
        pts = [(v, u, z) if flip else (u, v, z) for u, v, z in (a, b, c, d)]
        m.quad(*(pts[::-1] if flip else pts), tint)

    for (a, h), (b, k) in zip(line, line[1:]):
        if ends[0]:
            face((a, v0, base), (b, v0, base), (b, v0, k), (a, v0, h), wall)
        if ends[1]:
            face((b, v1, base), (a, v1, base), (a, v1, h), (b, v1, k), wall)
        face((a, v0, h), (b, v0, k), (b, v1, k), (a, v1, h), roof)
    (a, h), (b, k) = line[0], line[-1]
    face((a, v1, base), (a, v0, base), (a, v0, h), (a, v1, h), wall)
    face((b, v0, base), (b, v1, base), (b, v1, k), (b, v0, k), wall)


def coping(m, wall, line, out=0):
    """Raised stone edge on a gable. line holds (distance, height)."""
    for (a, h), (b, k) in zip(line, line[1:]):
        m.beam(wall.pt(a, h, out), wall.pt(b, k, out), .24, TRIM, 4 if m.detail else 3)


def casement(m, w, s, z, width, h, lights=3, lamp=False, transom=.56):
    w.panel(s, z-.16, width+.42, h+.32, TRIM, .05)
    w.panel(s, z, width, h, window("b3925f") if lamp else PANE, .12)
    if m.detail:
        for i in range(1, lights):
            w.panel(s+width*(i/lights-.5), z, .13, h, TRIM, .17)
        if transom:
            w.panel(s, z+h*transom, width, .15, TRIM, .19)


def pointed(m, w, s, z, width, h, out=.08, lights=2, transom=None, tint=PANE, frame=.24):
    """Gothic opening whose two arcs meet at the top."""
    def shape(half, low, top, tint, o):
        rise = min(half*1.7, (top-low)*.6)
        n = 5 if m.detail else 2
        rows = [(half, low)]+[(half*cos(pi/2*i/n)**.8, top-rise+rise*sin(pi/2*i/n)) for i in range(n+1)]
        for (a, p), (b, q) in zip(rows, rows[1:]):
            m.quad(w.pt(s-a, p, o), w.pt(s+a, p, o), w.pt(s+b, q, o), w.pt(s-b, q, o), tint)
    shape(width/2+frame, z-frame*.7, z+h+frame*1.4, TRIM, out)
    shape(width/2, z, z+h, tint, out+.07)
    if m.detail:
        for i in range(1, lights):
            w.panel(s+width*(i/lights-.5), z, .11, h-width*.42, TRIM, out+.12)
        for t in transom or ():
            w.panel(s, z+h*t, width, .17, TRIM, out+.14)


def spire(m, x, y, z, r, top, n=8):
    """Slim crocketed finial. Its full height remains in the overview."""
    m.column(x, y, z, r, top-z, TRIM, n if m.detail else 4, .05, cap=False,
             phase=pi/8 if m.detail else pi/4)
    if m.detail:
        for k in (.28, .52, .74):
            m.box(x, y, z+(top-z)*k, r*2*(1-k)+.24, r*2*(1-k)+.24, .15, TRIM, pi/4)


def lantern(m, x, y, z, top, r=1.0):
    """Octagonal stair turret at a wing corner with an open stone crown."""
    if not m.detail:
        m.column(x, y, BASE, r, z+.3-BASE, STONE, 6)
        m.column(x, y, z+.3, r*.8, 2.2, TRIM, 6)
        spire(m, x, y, z+2.5, r*.66, top)
        return
    n = 8
    m.column(x, y, BASE, r, z-BASE, STONE, n)
    m.column(x, y, z, r+.16, .3, TRIM, n)
    m.column(x, y, z+.3, r*.5, 1.9, SHADE, n)
    for i in range(8):
        a = tau*(i+.5)/8
        u, v = x+r*.86*cos(a), y+r*.86*sin(a)
        m.box(u, v, z+.3, .24, .24, 1.9, TRIM, a, bottom=False)
        m.column(u, v, z+2.5, .15, .85, TRIM, 4, 0, cap=False)
    m.column(x, y, z+2.2, r+.04, .3, TRIM, n)
    spire(m, x, y, z+2.5, r*.66, top)


def chimney(m, x, y, z, top, w=3.3, d=1.35):
    m.box(x, y, z, w, d, top-z-.5, STONE, bottom=False)
    m.box(x, y, top-.5, w+.35, d+.35, .5, TRIM)
    if m.detail:
        for i in (-1, 0, 1):
            m.box(x+i*w*.3, y, top, .6, .7, .05, "4c4a45", bottom=False)


def parapet(m, a, b, z, h=.8, t=.4, cap=True):
    w = m.wall(a, b)
    if not m.detail:                 # same finished height, in one piece
        rib(w, w.length/2, z, w.length, t, h+.16, STONE, -t/2, top=TRIM)
        return
    rib(w, w.length/2, z, w.length, t, h, STONE, -t/2)
    if cap:
        rib(w, w.length/2, z+h, w.length, t+.16, .16, TRIM, -t/2)


def portal(m, side):
    """West or east side of the tower with a real vehicle-high opening."""
    n = 14 if m.detail else 6
    x = side*7.2
    curve = [(-3.2*cos(pi*i/n), 4.35+3.95*sin(pi*i/n)**.86) for i in range(n+1)]
    for (a, h), (b, k) in zip(curve, curve[1:]):
        pts = [(x, a, h), (x, b, k), (x, b, 9.6), (x, a, 9.6)]
        m.quad(*(pts if side > 0 else pts[::-1]), STONE)
        if side > 0:                 # one vault joins both arches
            m.quad((-7.2, a, h), (-7.2, b, k), (7.2, b, k), (7.2, a, h), SHADE)
    edge = [(-3.2, .1)]+curve+[(3.2, .1)]
    for off, r in ((.16, .3), (.55, .2)) if m.detail else ((.25, .36),):
        m.rail([(x+side*.08, u*(1+off/3.4), z+off*max(0, z-4)/4.3) for u, z in edge], r, TRIM, 4)
    # Ogee hood and finial. The carved figures are intentionally omitted.
    hood = ((2.7, 7.7), (1.1, 8.85), (.3, 10), (0, 11.4)) if m.detail else ((2.7, 7.7), (0, 11.4))
    for k in (-1, 1):
        m.rail([(x+side*.22, k*u, z) for u, z in hood], .16, TRIM, 4 if m.detail else 3)
    m.box(x+side*.22, 0, 11.3, .3, .85, .3, TRIM)
    m.box(x+side*.22, 0, 11.3, .3, .3, 1.15, TRIM)


def tower(m):
    for y in (-4.7, 4.7):
        m.box(0, y, BASE, 14.4, 3, 9.6-BASE, STONE, top=False)
    m.box(0, 0, -.6, 17.4, 6.36, 1.05, pavers("b9ae9a"))
    if m.detail:                    # broad shallow steps at both approaches
        for side in (-1, 1):
            m.box(side*9.05, 0, -.6, .7, 6.8, .85, TRIM)
    for side in (-1, 1):
        portal(m, side)
    m.box(0, 0, 9.6, 14.4, 12.4, 21.8, STONE, top=FLAT, bottom=False)
    for z, h, grow in ((9.5, .3, .3), (13.4, .3, .28), (21.7, .28, .26), (30.9, .45, .4)):
        m.box(0, 0, z, 14.4+grow, 12.4+grow, h, TRIM)

    plan = rectangle(0, 0, 14.4, 12.4)
    for k, w in enumerate(m.walls(plan)):
        mid = w.length/2
        front = k in (1, 3)          # the east and west portal faces
        # Four shafts rise from each face to the intermediate pinnacles.
        for u in (-4.1, -1.35, 1.35, 4.1):
            rib(w, mid+u, 13.7, .48, .5, 21, TRIM, .12)
            spire(m, *w.xy(mid+u, .05), 34.7, .4, 37.8, 6)
        for u in (-2.73, 2.73):
            pointed(m, w, mid+u, 22.8, 1.65, 7.3, transom=(.34, .62), lights=3)
            pointed(m, w, mid+u, 14.6, 1.6, 4.5, transom=(.55,), lights=3)
            if m.detail:
                pointed(m, w, mid+u, 10.4, .7, 1.45, lights=1, frame=.18)
                w.panel(mid+u, 20.1, .45, 1.1, PANE, .08)
        if front:
            rib(w, mid, 15.4, 2.5, .22, 3.5, TRIM, .1)
            if m.detail:
                w.clock(mid, 17.15, 1.35, .44, face=washed("fff0cd"), ink="3c3d3b", hour=10, minute=9)
            else:
                m.beam(w.pt(mid, 17.15, .2), w.pt(mid, 17.15, .42), 1.35, washed("f0e2c0"), 12)
                c = w.pt(mid, 17.15, .46)
                for i in range(12):
                    p, q = (w.pt(mid+1.3*cos(tau*j/12), 17.15+1.3*sin(tau*j/12), .46) for j in (i, i+1))
                    m.tri(c, p, q, washed("fff0cd"))
            # Plain blocks stand in for the canopied relief above the dial.
            rib(w, mid, 22.4, .75, .3, 4.8, TRIM, .1)
            rib(w, mid, 19.15, 1.9, .35, 2.1, TRIM, .12)
            rib(w, mid, 27.1, 1.3, .55, 1.1, TRIM, .2)
            m.column(*w.xy(mid, .2), 28.2, .5, 1.7, TRIM, 6, .04, cap=False)
        # Pierced parapet and merlons.
        rib(w, mid, 31.35, w.length, .42, .75, STONE, -.12)
        rib(w, mid, 33.85, w.length, .46, .3, TRIM, -.12)
        n = 15 if k in (0, 2) else 12
        for i in range(n+1) if m.detail else ():
            u = 1.2+(w.length-2.4)*i/n
            rib(w, u, 32.1, .3, .32, 1.75, TRIM, -.12)
        for i in range(0, n, 2):
            u = 1.2+(w.length-2.4)*(i+.5)/n
            rib(w, u, 34.15, .85, .42, .7, STONE, -.12, top=TRIM if m.detail else STONE)

    for sx in (-1, 1):
        for sy in (-1, 1):
            x, y = sx*6.65, sy*5.7
            n = 8 if m.detail else 6
            steps = ((BASE, 2.02, 9.5), (9.5, 1.86, 21.7), (21.7, 1.7, 30.9), (30.9, 1.42, 38.1))
            for z, r, top in steps:
                m.column(x, y, z, r, top-z, STONE, n, phase=pi/8, cap=TRIM)
                if m.detail:
                    m.column(x, y, top-.22, r+.13, .3, TRIM, n, phase=pi/8)
            if m.detail:
                for i in range(8):
                    a = tau*i/8
                    m.box(x+1.36*cos(a), y+1.36*sin(a), 34.2, .1, .42, 3.1, SHADE, a, bottom=False)
                    m.column(x+1.3*cos(a+pi/8), y+1.3*sin(a+pi/8), 38.3, .16, 1.5, TRIM, 4, 0, cap=False)
            spire(m, x, y, 38.3, 1.12, 43.5)
    if m.detail:
        m.box(-1, .4, 31.4, 2.4, 1.8, .45, "878984")
    for side in (-1, 1):
        m.light(side*4.4, 0, 5.4, 9, "ffbf84", True)


def bays(m, w, start, stop, count, seed, top=10.9, buttress=True, width=2.75, lights=4):
    """Two principal storeys separated by a carved spandrel."""
    pitch = (stop-start)/count
    for i in range(count):
        s = start+pitch*(i+.5)
        casement(m, w, s, 5.95, width, 2.9, lights, occupied(i, 1, seed))
        casement(m, w, s, 1.55, width, 3.05, lights, occupied(i, 0, seed))
        if m.detail:
            w.panel(s, 4.78, width, .9, TRIM, .08)
            casement(m, w, s, -.35, width*.62, .8, 2, transom=0)
    if buttress:
        for i in range(count+1):
            s = start+pitch*i
            if not m.detail:
                rib(w, s, BASE, .66, .9, 9.1-BASE, STONE, .25, top=TRIM)
                continue
            rib(w, s, BASE, .72, 1.1, 5.2-BASE, STONE, .3, top=TRIM)
            rib(w, s, 5.2, .62, .75, 3.9, STONE, .2, top=TRIM)
    for z in (.95, 9.75) if m.detail else (9.75,):
        rib(w, (start+stop)/2, z, stop-start, .26, .24, TRIM, .08)


def end_gable(m, w, s, z, peak, half, eave):
    coping(m, w, [(s-half, eave), (s, peak), (s+half, eave)], .05)
    x = w.pt(s, peak, .05)
    m.column(x[0], x[1], peak, .22, .9, TRIM, 4, .05, cap=False)


def west_bay(m, y, seed):
    """Low cross-gabled bay beside the memorial arch."""
    extrude(m, [(y-3.8, 10.8), (y, 13.6), (y+3.8, 10.8)], -9.6, -2.4, along="x")
    w = m.wall((-9.6, y+3.8), (-9.6, y-3.8))
    end_gable(m, w, 3.8, 0, 14, 3.8, 11)
    casement(m, w, 3.8, 6, 3.6, 2.8, 5, occupied(seed, 2))
    casement(m, w, 3.8, 1.5, 3.6, 3, 5, occupied(seed, 4))
    casement(m, w, 3.8, 11, 1.1, 1.3, 2, transom=0)
    if m.detail:
        rib(w, 3.8, .95, 7.6, .24, .24, TRIM, .08)
        rib(w, 3.8, 9.9, 7.6, .24, .24, TRIM, .08)
        w.panel(3.8, 4.75, 3.6, .95, TRIM, .08)


def north_wing(m):
    y0, y1 = 17.7, 51.5
    old = [(-11.5, 10.8), (-9.2, 10.8), (-5.2, 14.3), (-2.9, 14.3), (2.6, 10.1), (3.3, 10.1)]
    extrude(m, old, y0, y1)
    # The current roof carries a raised deck over most of the old east slope.
    m.box(.35, 31.4, 10, 6.3, 27.2, 3.85, metal("8d958f"), top=FLAT, bottom=False)
    m.box(-1.1, 33.8, 13.85, 2.4, 2.9, .75, DUCT)
    parapet(m, (-11.5, y1), (-11.5, y0), 10.7, .6)
    west = m.wall((-11.5, y1), (-11.5, y0))
    bays(m, west, 1.3, y1-y0-1.3, 6, 3)
    for y, a, b in ((y1, 3.3, -11.5), (y0, -11.5, 3.3)):
        w = m.wall((a, y), (b, y))
        def at(x): return abs(x-a)
        coping(m, w, [(at(x), z+.2) for x, z in (old if y == y0 else old[::-1])])
        chimney(m, -3.75, y-.35 if y == y1 else y+.6, 10, 17.9)
    north = m.wall((3.3, y1), (-11.5, y1))
    rib(north, 7.05, BASE, 4.3, 1.5, 8.2-BASE, STONE, .3, top=TRIM)
    rib(north, 7.05, 8.2, 3.3, 1.1, 5.9, STONE, .2, top=TRIM)
    for i, s in enumerate((2.75, 11.35)):
        casement(m, north, s, 1.55, 2.3, 3, 3, i == 1)
        casement(m, north, s, 5.95, 2.3, 2.7, 3)
        casement(m, north, s+(.7 if i == 0 else -.7), 10.05, .85, 1.15, 2, transom=0)
    for x, y in ((-11.3, 51.2), (-11.3, 17.9), (3.2, 51.2)):
        lantern(m, x, y, 12.1, 16.8)

    # Hall behind the west wing, one roof lower.
    hall = [(3.3, 8.5), (13.5, 8.5), (13.5, 7.4), (33.3, 7.4), (33.3, 51), (3.3, 51)]
    m.prism(hall, BASE, 10.2, BUFF, FLAT)
    for a, b in (((3.3, 8.5), (13.5, 8.5)), ((13.5, 7.4), (33.3, 7.4)),
                 ((33.3, 7.4), (33.3, 51)), ((27, 51), (3.3, 51))):
        parapet(m, a, b, 10.1, .4)
    for a, b, n, seed in (((13.5, 7.4), (33.3, 7.4), 4, 1), ((33.3, 51), (3.3, 51), 5, 5)):
        w = m.wall(a, b)
        for i in range(n):
            s = w.length*(i+.5)/n
            casement(m, w, s, 6.3, 3.35, 2.35, 5, occupied(i, 3, seed), .5)
            casement(m, w, s, 1.7, 3.35, 2.7, 5, occupied(i, 0, seed), .5)
        rib(w, w.length/2, 5.3, w.length, .22, .25, TRIM, .06)
        for i in range(n+1) if m.detail else ():
            rib(w, w.length*i/n, BASE, .55, .6, 9.6-BASE, STONE, .12, top=TRIM)
    link = m.wall((3.3, 8.5), (13.5, 8.5))
    for i, s in enumerate((5.8, 8.4)):
        casement(m, link, s, 6.3, 1.4, 2.1, 2, i == 0)
        casement(m, link, s, 1.8, 1.4, 2.1, 2)
    east = m.wall((33.3, 7.4), (33.3, 51))
    for i in range(7):
        casement(m, east, 3.4+i*5.6, 6.9, 3.4, 2.1, 5, occupied(i, 2, 1), .5)

    # Lower east addition.
    low = [(33.3, 7.45), (44.8, 7.45), (44.8, 40.6), (39.2, 40.6), (39.2, 50.8), (33.3, 50.8)]
    m.prism(low, BASE, 6, BUFF, FLAT)
    for a, b in zip(low[:5], low[1:]):
        parapet(m, a, b, 5.9, .35)
    w = m.wall(low[1], low[2])
    for i in range(6):
        casement(m, w, 2.9+i*5.45, 1.5, 3.5, 2.8, 5, occupied(i, 1, 6), .55)
    w = m.wall(low[0], low[1])
    for i in range(2):
        casement(m, w, 3+i*5.4, 1.5, 3.3, 2.8, 5, i == 0, .55)

    # Northeast stair and lift head.
    m.box(30.2, 51.9, BASE, 5, 4.7, 14.1-BASE, BUFF, top=FLAT)
    m.box(35.3, 51.5, BASE, 5.2, 3.9, 13.6-BASE, BUFF, top=FLAT)
    for a, b in zip(rectangle(30.2, 51.9, 5, 4.7), rectangle(30.2, 51.9, 5, 4.7)[1:]+rectangle(30.2, 51.9, 5, 4.7)[:1]):
        parapet(m, a, b, 14, .45, .32)
    w = m.wall((32.7, 54.25), (27.7, 54.25))
    for i in range(4):
        w.panel(2.5, 1.5+i*3, 1, 1.7, PANE, .06)

    # Exposed supply ducts from the raised deck, visible in the current roof.
    for x, y, a, d in ((9.5, 37.7, 14, 1.65), (6.7, 33.3, 8, 1.55), (12.6, 34.7, 5, 1.55),
                       (9.2, 28.7, 11.4, 1.55), (12.5, 31.2, 4.8, 1.4), (7.7, 16.6, 4.8, 1.7),
                       (15.55, 41.8, 1.8, 6.7), (17.4, 35.2, 1.7, 6.5), (15.2, 30, 1.5, 4),
                       (6.1, 21.8, 1.65, 12.1), (10, 18.6, 1.6, 2.4)):
        m.box(x, y, 10.65, a, d, 1.25, DUCT)


def north_link(m):
    extrude(m, [(-7.7, 11), (-2.4, 13.5), (-1.9, 13.5), (3.3, 10.05)], 6.5, 17.7, ends=(0, 0))
    west_bay(m, 14.1, 2)
    w = m.wall((-7.7, 10.2), (-7.7, 6.5))
    casement(m, w, 1.5, 6, 1.35, 2.4, 2, True)


def south_link(m):
    extrude(m, [(-7.7, 11.1), (-1.6, 14.6), (.2, 13.4), (11.7, 13.4)], -18.2, -6.5, FLAT, ends=(0, 1))
    # Slate remains only on the west half of the narrow connector.
    m.quad((-7.72, -18.2, 11.15), (-1.6, -18.2, 14.66), (-1.6, -6.5, 14.66), (-7.72, -6.5, 11.15), SLATE)
    west_bay(m, -13.2, 4)
    w = m.wall((-7.7, -6.5), (-7.7, -9.4))
    casement(m, w, 1.7, 6, 1.2, 2.4, 2)
    parapet(m, (11.7, -18.2), (11.7, -6.5), 13.35, .5)
    parapet(m, (11.7, -6.5), (8.2, -6.5), 13.35, .5)
    # The southeast shed roof finishes the service bay.
    extrude(m, [(-24.2, 11.2), (-20.2, 13.55), (-18.2, 13.55)], 2, 13.8, along="x")
    w = m.wall((13.8, -24.2), (13.8, -18.2))
    coping(m, w, [(0, 11.3), (4, 13.65), (6, 13.65)])
    for z in (2, 6.2):
        casement(m, w, 3, z, 2.5, 2.4, 4, z > 3)
    w = m.wall((5.4, -24.2), (13.8, -24.2))
    for z in (2, 6.2):
        casement(m, w, 4.8, z, 3, 2.4, 4)
    w = m.wall((11.7, -14), (11.7, -6.5))
    casement(m, w, 3.2, 8.6, 2.6, 2.2, 3)
    for x, y, a, b, h in ((4.8, -9.7, 2.3, 1.9, 1), (6.4, -16.7, 1.9, 1.4, .8), (8.9, -16.6, 1.6, 1.3, .8),
                          (7.4, -13.7, 1.8, 1.5, 1.1)):
        m.box(x, y, 13.4, a, b, h, DUCT)


def south_wing(m):
    y0, y1 = -49.6, -16.5
    line = [(-12, 10.8), (-9.9, 10.9), (-5.1, 15.3), (-2.1, 15.3), (3.3, 11), (5.4, 11)]
    extrude(m, line, y0, y1)
    parapet(m, (-12, y1), (-12, -43.2), 10.75, .55)
    parapet(m, (5.4, y0), (5.4, -24.2), 10.75, .55)
    west = m.wall((-12, y1), (-12, y0))
    east = m.wall((5.4, y0), (5.4, y1))
    bays(m, west, .8, 26.6, 5, 2)
    bays(m, east, 1.1, 25.4, 5, 7)
    for i in range(5):
        for x, y, side in ((-8.35, -19.8-5.2*i, -1), (1.6, -24.9-5.25*i, 1)):
            m.box(x, y, 10.9, 2.9, 2.35, 2.05, TRIM, top=metal("7e8986"), bottom=False)
            w = m.wall((x+side*1.45, y-side*1.17), (x+side*1.45, y+side*1.17))
            w.panel(1.17, 11.85, 1.95, .8, window("b3925f") if occupied(i, 3, side) else PANE, .06)
            if m.detail:
                for u in (.85, 1.5):
                    w.panel(u, 11.85, .1, .8, TRIM, .1)
    for y, a, b in ((y0, -12, 5.4), (y1, 5.4, -12)):
        w = m.wall((a, y), (b, y))
        coping(m, w, [(abs(x-a), z+.2) for x, z in (line if y == y0 else line[::-1])])
        chimney(m, -3.4, y+.5 if y == y0 else y-.1, 10.6, 18.9)
    south = m.wall((-12, y0), (5.4, y0))
    rib(south, 8.6, BASE, 4.4, 1.5, 8.3-BASE, STONE, .3, top=TRIM)
    rib(south, 8.6, 8.3, 3.3, 1.1, 6.6, STONE, .2, top=TRIM)
    for i, s in enumerate((4.1, 13.7)):
        casement(m, south, s, 1.6, 2.4, 3, 3, i == 0)
        casement(m, south, s, 6, 2.4, 2.8, 3, i == 1)
        casement(m, south, s+(1.1 if i == 0 else -1.1), 11, .9, 1.15, 2, transom=0)
    for x, y in ((-11.8, -16.8), (-11.7, -49.4), (5.2, -49.4)):
        lantern(m, x, y, 12.4, 17.1)

    # Projecting southwest entrance bay with its lower flat corner.
    porch = [(-49.9, 11), (-46.8, 13.75), (-43.1, 10.7)]
    extrude(m, porch, -17.2, -7, along="x")
    m.box(-14, -51.55, BASE, 6.4, 3.3, 11.2-BASE, BUFF, top="a3a9a8")
    w = m.wall((-17.2, -43.1), (-17.2, -53.2))
    coping(m, w, [(0, 10.9), (3.7, 14), (6.8, 11.2), (10.1, 11.3)])
    x, y = w.xy(3.7)
    m.column(x, y, 14, .22, .85, TRIM, 4, .05, cap=False)
    casement(m, w, 3.7, 6.1, 3.7, 2.8, 5, True)
    casement(m, w, 3.7, 2, 2.6, 2.6, 4)
    casement(m, w, 3.7, 11, 1.2, 1.3, 2, transom=0)
    pointed(m, w, 8.45, -.7, 1.65, 3.7, lights=1, frame=.34, tint=glass("29333a"))
    s = m.wall((-17.2, -53.2), (-10.8, -53.2))
    pointed(m, s, 1.9, -.9, 1.9, 3.9, lights=1, frame=.34, tint=glass("29333a"))
    casement(m, s, 3.2, 6.1, 2.5, 2.7, 3)
    for f, length in ((w, 10.1), (s, 6.4)) if m.detail else ():
        f.box(length/2, 9.9, length, .26, .24, TRIM, .08)
        f.box(length/2, 4.2, length, .22, .22, TRIM, .06)
    n = m.wall((-12, -43.1), (-17.2, -43.1))
    casement(m, n, 2.6, 6, 2, 2.7, 3)
    m.light(-18, -51.6, 2.8, 5, "ffbf84")


def chapel(m):
    """Small worship hall attached to the southeast side of the tower link."""
    line = [(-14.6, 4.1), (-10.7, 6.75), (-6.8, 4.1)]
    extrude(m, line, 11.7, 32.3, along="x", ends=(0, 1))
    w = m.wall((32.3, -14.6), (32.3, -6.8))
    coping(m, w, [(0, 4.3), (3.9, 7), (7.8, 4.3)])
    for s in (.25, 2.55, 5.25, 7.55):
        rib(w, s, BASE, .5, .6, 3.5-BASE, STONE, .12, top=TRIM)
    w.panel(3.9, -.35, 1.65, 2.8, TRIM, .06)
    w.panel(3.9, -.35, 1.05, 2.05, "78915c", .12)
    rib(w, 3.9, -1.4, 2.6, 1.5, 1.02, TRIM, .75)
    for s in (1.4, 6.4):
        casement(m, w, s, .5, .75, 1.75, 1, s < 2, 0)
    pointed(m, w, 3.9, 4.05, .55, 1.35, lights=1, frame=.16)
    for a, b in (((13.8, -14.6), (32.3, -14.6)), ((32.3, -6.8), (11.7, -6.8))):
        f = m.wall(a, b)
        n = 5
        for i in range(n):
            s = f.length*(i+.5)/n
            casement(m, f, s, .7, 1.1, 2.2, 2, i in (1, 3), 0)
            if m.detail:
                f.box(s+f.length/n/2, BASE, .45, .55, 3.1-BASE, STONE, .15, top=TRIM)
    m.column(27.5, -10.7, 6, .62, 2, LEAD, 8, .55)
    m.column(27.5, -10.7, 8, .7, 3, LEAD, 8 if m.detail else 6, .04, cap=False)


def build(m):
    tower(m)
    north_link(m)
    north_wing(m)
    south_link(m)
    south_wing(m)
    chapel(m)
