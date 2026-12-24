"""172 Tremont Street, Emerson College. A dark glass box over a recessed base
at the corner of Avery Street, with grey metal panels behind and a stepped
penthouse above the roof terrace.
"""
from math import cos, hypot, sin
from art import glass, warm, window, pavers, edges

# Boston 3D survey roof corners in local metres: SW, SE, NE, NW.
RING = [(-12.34, -4.18), (9.2, -9.68), (12.56, 2.94), (-8.48, 10.4)]
PLACE = dict(name="172 Tremont Street", group="building", at=[-71.0639489, 42.3534527], angle=0,
             view=[0, 0, 8.5, 19.95, 57, 68], replace=[RING], detail=64)

SOFFIT, DECK, TOP = 4.2, 15.4, 17.0
SLABS = [(4.2, 5.1), (7.9, 8.8), (11.6, 12.5), (15.2, 16.15)]
ROOMS = [(5.1, 7.9), (8.8, 11.6), (12.5, 15.2)]

PANE = glass("3f6279")
BAND = glass("2c4353")
SHOP = glass("5d7c84")
FRAME = "98a4aa"
PANEL = "7d8387"
SEAM = "62686d"
COPING = "e4e6e3"
STONE = "2d3033"
DARK = "3b4247"
ROOF = "a9a7a1"
LIT = [warm("4b6d82"), window("456679"), warm("55768a")]


def inset(ring, by):
    """Move every edge inwards. `by` follows the edges of the ring."""
    lines = []
    for (a, b), d in zip(edges(ring), by):
        dx, dy = b[0]-a[0], b[1]-a[1]
        k = hypot(dx, dy)
        lines.append((a[0]-dy/k*d, a[1]+dx/k*d, dx/k, dy/k))
    out = []
    for (x, y, dx, dy), (u, v, ex, ey) in zip(lines[-1:]+lines[:-1], lines):
        t = ((u-x)*ey-(v-y)*ex)/(dx*ey-dy*ex)
        out.append((x+t*dx, y+t*dy))
    return out


def bays(start, end, n):
    """Pane centres and width between two stations."""
    step = (end-start)/n
    return [(start+(i+.5)*step, step) for i in range(n)]


def strip(w, a, b, z, top, paint, out):
    w.panel((a+b)/2, z, b-a, top-z, paint, out)


def glazing(m, w, cells, lit):
    """Curtain wall. `cells` are (centre, width), `lit` maps storey to panes."""
    a = cells[0][0]-cells[0][1]/2
    b = cells[-1][0]+cells[-1][1]/2
    strip(w, a, b, SOFFIT, TOP, PANE, .03)
    for z, top in SLABS:
        strip(w, a, b, z, top, BAND, .06)
    for j, (z, top) in enumerate(ROOMS):
        for i in lit.get(j, ()):
            s, width = cells[i]
            w.panel(s, z+.1, width-.16, top-z-.2, LIT[(i+j) % 3], .075)
    # Full-height mullions and paired transoms at each floor.
    rails = [z for pair in SLABS for z in pair] if m.detail else [z for z, _ in SLABS]
    for z in rails:
        w.box((a+b)/2, z-.035, b-a, .1, .07, FRAME, .07)
    stations = [c-width/2 for c, width in cells]+[b]
    for s in stations:
        if m.detail:
            w.box(s, SOFFIT, .085, .16, TOP-SOFFIT, FRAME, .08)
        else:
            w.panel(s, SOFFIT, .1, TOP-SOFFIT, FRAME, .11)


def panels(m, w, a, b, windows, lit):
    """Grey rain screen with dark ribbon windows."""
    strip(w, a, b, SOFFIT, TOP, PANEL, .03)
    for j, (z, top) in enumerate(ROOMS):
        for lo, hi, n in windows:
            strip(w, lo, hi, z+.35, top-.35, BAND, .06)
            for i, (s, width) in enumerate(bays(lo, hi, n)):
                if (j, lo, i) in lit:
                    w.panel(s, z+.42, width-.14, top-z-.84, LIT[(i+j) % 3], .075)
                if m.detail and i:
                    w.panel(s-width/2, z+.35, .07, top-z-.7, FRAME, .09)
            if m.detail:
                w.box((lo+hi)/2, z+.25, hi-lo+.12, .16, .1, FRAME, .08)
    if m.detail:
        for z in (SOFFIT+.9, 7.9, 8.8, 11.6, 12.5, 15.2):
            w.panel((a+b)/2, z, b-a, .035, SEAM, .045)
        n = round((b-a)/2.1)
        for i in range(1, n):
            s = a+(b-a)*i/n
            if not any(lo-.1 < s < hi+.1 for lo, hi, _ in windows):
                w.panel(s, SOFFIT, .035, TOP-SOFFIT, SEAM, .045)


def base(m):
    """Ground floor set back below the projecting glass."""
    ring = inset(RING, [1.05, .12, .75, .75])
    m.prism(ring, -.8, SOFFIT, DARK, cap=False)
    south, east, north, west = m.walls(ring)
    # The underside of the overhang.
    for (a, b), (c, d) in zip(edges(RING), edges(ring)):
        m.quad((*a, SOFFIT), (*c, SOFFIT), (*d, SOFFIT), (*b, SOFFIT), "777e80")
    # Tremont storefront, continued around both corners.
    shop = [(west, .15, west.length-.15, 6, (1, 4)),
            (south, .15, 8.55, 4, (2,)),
            (north, north.length-4.65, north.length-.15, 2, ())]
    for w, a, b, n, on in shop:
        strip(w, a, b, .55, 3.75, SHOP, .03)
        w.box((a+b)/2, -.8, b-a, .14, 1.35, STONE, .06)
        cells = bays(a, b, n)
        for i in on:
            w.panel(cells[i][0], .7, cells[i][1]-.2, 2.05, LIT[i % 3], .06)
        for z in (.55, 2.82, 3.7):
            w.box((a+b)/2, z, b-a, .12, .085, FRAME, .07)
        if m.detail:
            for s in [c-width/2 for c, width in cells]+[b]:
                w.box(s, .55, .085, .13, 3.2, FRAME, .07)
    # Entry with a blank address panel towards Avery Street.
    s = west.length-1.35
    w = west
    w.box(s, 0, 2.1, .2, 2.75, STONE, .1)
    w.panel(s, .06, 1.75, 2.45, warm("81909a"), .22)
    w.box(s, 3.02, 3.1, .5, .42, STONE, .28)
    if m.detail:
        w.panel(s, .06, .07, 2.45, FRAME, .25)
        for x in (-.16, .16):
            w.box(s+x, .85, .035, .07, .9, FRAME, .28)
        for i in range(1, 6):
            p = west.xy(west.length*i/6, .38)
            m.box(*p, SOFFIT-.05, .2, .2, .04, warm("eee0c5"))
    m.light(*west.xy(s, .9), 2.9, 4.2, "ffd49a")
    # Service openings on Avery and Mason Streets.
    for w, s, width in ((south, 17.2, 1.3), (east, 3.6, 3.6), (east, 9.4, 1.3)):
        w.panel(s, 0, width, 2.85, "555d61", .04)
        if m.detail:
            w.box(s, 2.85, width+.2, .14, .12, FRAME, .07)
            if width > 2:
                for i in range(1, 7):
                    w.panel(s, i*.4, width, .035, SEAM, .06)


def facades(m):
    # A closed shell behind the cladding keeps the corners solid.
    m.sides(RING, SOFFIT, RING, TOP, PANEL)
    south, east, north, west = m.walls(RING)
    # Narrow end panes frame six broad bays along the Common.
    front = [(.4, .8)]+bays(.8, west.length-.8, 6)+[(west.length-.4, .8)]
    glazing(m, west, front, {0: (2, 5), 1: (4,), 2: (1, 2, 6)})
    glazing(m, south, bays(0, 6.6, 3), {0: (1,), 2: (0,)})
    glazing(m, north, bays(north.length-4.7, north.length, 2), {1: (1,)})
    # Closed stair core below the penthouse.
    panels(m, south, 6.6, south.length, [(7.4, 9.7, 1), (17.0, 21.2, 2)],
           {(1, 17.0, 0), (0, 7.4, 0)})
    panels(m, east, 0, east.length, [(1.1, 5.9, 2), (7.1, 11.9, 2)],
           {(0, 1.1, 1), (2, 7.1, 0), (1, 7.1, 1)})
    fin = north.length-4.7
    panels(m, north, 0, fin, [(1.5, 5.7, 2), (9.3, 11.4, 1)], {(1, 1.5, 0), (2, 9.3, 0)})
    # A tall recessed-looking bay with close horizontal fins beside a grey pier.
    lo, hi = fin-3.7, fin-.95
    strip(north, lo, hi, SOFFIT, TOP, BAND, .1)
    n = 13 if m.detail else 4
    for i in range(1, n):
        north.box((lo+hi)/2, SOFFIT+(TOP-SOFFIT)*i/n, hi-lo+.3, .26, .07, "687176", .15)
    # Thin reveal around the bottom of the projecting volume.
    for w in (south, east, north, west):
        w.box(w.length/2, SOFFIT-.02, w.length+.12, .2, .14, FRAME, .06)


def at(ring, u, v):
    """Bilinear position across the roof, west to east and south to north."""
    a, b, c, d = ring
    return tuple((p*(1-u)+q*u)*(1-v)+(s*(1-u)+r*u)*v for p, q, r, s in zip(a, b, c, d))


def roof(m):
    inner = inset(RING, [.32]*4)
    m.cap(inner, DECK, ROOF)
    for a, b in edges(inner):
        m.quad((*b, DECK), (*a, DECK), (*a, TOP), (*b, TOP), "9da1a0")
    outer = inset(RING, [-.1]*4)
    m.cap(outer, TOP+.09, COPING, [inner])
    m.sides(outer, TOP-.05, outer, TOP+.09, COPING)
    for a, b in edges(inner):
        m.quad((*b, TOP), (*a, TOP), (*a, TOP+.09), (*b, TOP+.09), COPING)
    # Paved terrace overlooking the Common.
    terrace = [at(inner, *p) for p in ((.02, .04), (.435, .04), (.435, .71), (.02, .71))]
    m.prism(terrace, DECK, DECK+.09, pavers("c9c2b4"))
    # Survey penthouse, its upper box and the small enclosure at the front.
    pent = [(-2.08, -6.36), (3.56, -7.84), (6.44, 2.84), (.8, 4.36)]
    m.prism(pent, DECK, 19.4, PANEL, cap="aaa59d")
    m.prism([(.32, -1.52), (3.48, -2.24), (4.0, -.08), (.84, .64)], 19.4, 21.2, PANEL, cap="918f8a")
    front = [(-9.72, 4.0), (-6.72, 3.4), (-6.12, 6.56), (-8.94, 7.08)]
    m.prism(front, DECK, 18.8, "747d82", cap="7e8689")
    west = m.wall(pent[3], pent[0])
    west.panel(2.4, DECK+.1, 1.1, 2.15, DARK, .03)
    west.panel(7.0, DECK+.1, 3.1, 2.3, BAND, .03)
    if m.detail:
        for w in m.walls(pent):
            w.box(w.length/2, 19.32, w.length+.12, .14, .14, FRAME, .03)
        for s in (5.45, 7.0, 8.55):
            west.box(s, DECK+.1, .07, .09, 2.3, FRAME, .05)
        for i in range(1, 6):
            for w in m.walls(front):
                w.panel(w.length/2, DECK+.4+i*.5, w.length-.2, .06, SEAM, .03)
    # Paired-fan condensers at the four surveyed equipment positions.
    for x, y, a in ((7.04, -7.18, -.24), (7.7, -4.62, -.24), (9.46, -1.05, 1.3), (9.44, 2.08, -.24)):
        m.box(x, y, DECK+.25, 2.35, 1.0, 1.25, "d8dad5", a)
        if m.detail:
            for k in (-.56, .56):
                px, py = x+k*cos(a), y+k*sin(a)
                m.column(px, py, DECK+1.5, .39, .05, "596064", 12)
            m.box(x, y, DECK, 2.1, .7, .25, DARK, a, top=False)
    if m.detail:
        # Vents and pipe runs behind the penthouse and on its roof.
        for x, y, z, r in ((3.1, 2.35, 19.4, .38), (7.35, .1, DECK, .33), (7.15, .95, DECK, .25)):
            m.column(x, y, z, r*.6, .45, "a5aaa9", 10)
            m.dome(x, y, z+.45, r, r*.65, COPING, 12, 4)
        m.beam((6.55, -4.9, DECK+.3), (7.7, .2, DECK+.3), .09, "b7b9b5", 5)


def build(m):
    base(m)
    facades(m)
    roof(m)
