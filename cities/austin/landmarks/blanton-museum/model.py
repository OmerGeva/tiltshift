"""Blanton Museum of Art · Austin, Texas."""
from math import cos, hypot, pi, sin
from art import (ashlar, ceramic, edges, glass, lit_stone, metal, pavers,
                 standing_seam, warm, window)
from details import bench, shrub

PLACE = {'name': 'Blanton Museum of Art',
 'at': [-97.7378663, 30.28111729],
 'angle': -5,
 'group': 'building',
 'order': 15,
 'view': [15, -2, 6, 18.35, 57, 152],
 'detail': 67,
 'replace': [[38.01, -5.75, 3, 3], [-29.91, 0.13, 3, 3]],
 'clear': [[(-52, -30), (-20.8, -36), (67.8, -52), (82.5, 28), (-52, 28)]],
 'anchor': [20, -5, 23]}

# Eave lines, roof planes and the raised strips follow the 2017 lidar.
EAST = [(6.67, -40.2), (67.8, -51.4), (82.45, 27.8), (6.67, 27.8)]
WEST = [(-51.7, -29.4), (-20.8, -35.05), (-9.45, 27.8), (-51.7, 27.8)]
EAVE, RIM, WELL = 13.4, 21.9, 16.2
# Vertical divisions of the walls are estimated by eye.
SPRING, LOFT, HEAD = 3.4, 5.65, 14.25
PAVED = .24
OVERHANG, WALK = 3.5, 4.4

LIME = ashlar("f3e7ca")
INLAY = ashlar("ead9b2")
TRIM = "f6ecd4"
GRANITE = ashlar("a98882")
RED = "b4654f"
STEEL = metal("3f474a")
SLATE = standing_seam("59676a")
TILE = ceramic("b8674c")
WOOD = "8e5a3a"
GOLD = "eebc3c"
DARK = glass("3d5661")
LIT = window("4a626b")


def inset(ring, *gaps):
    """Move each side of a convex counterclockwise ring inward."""
    if len(gaps) == 1:
        gaps *= len(ring)
    lines = []
    for ((ax, ay), (bx, by)), g in zip(edges(ring), gaps):
        n = hypot(bx-ax, by-ay)
        u, v = (bx-ax)/n, (by-ay)/n
        lines.append((ax-v*g, ay+u*g, u, v))
    out = []
    for i, (x, y, u, v) in enumerate(lines):
        a, b, p, q = lines[i-1]
        t = ((x-a)*v-(y-b)*u)/(p*v-q*u)
        out.append((a+p*t, b+q*t))
    return out


def arches(m, w, centres, width, depth=.85):
    """Open round arches. The piers or columns below are drawn separately."""
    r, n = width/2, 8 if m.detail else 4
    left = centres[0]-r
    for c in centres:
        if c-r-left > .01:
            w.panel((left+c-r)/2, SPRING, c-r-left, LOFT-SPRING, LIME, 0)
            m.quad(w.pt(left, SPRING, -depth), w.pt(c-r, SPRING, -depth),
                   w.pt(c-r, SPRING), w.pt(left, SPRING), GRANITE)
        left = c+r
        pts = [(c-r*cos(pi*j/n), SPRING+r*sin(pi*j/n)) for j in range(n+1)]
        for (a, h), (b, k) in zip(pts, pts[1:]):
            m.quad(w.pt(a, h), w.pt(b, k), w.pt(b, LOFT), w.pt(a, LOFT), LIME)
            m.quad(w.pt(a, h, -depth), w.pt(b, k, -depth), w.pt(b, k), w.pt(a, h), TRIM)


def pier(m, w, a, b, depth=.85):
    """Limestone pier with a granite foot and a band at the springing."""
    s, size = (a+b)/2, b-a
    w.box(s, -3, size, depth, LOFT+3, LIME, -depth/2, top=False)
    w.box(s, -3, size+.12, depth+.12, 4.05, GRANITE, -depth/2)
    w.box(s, SPRING-.12, size+.08, depth+.08, .26, GRANITE, -depth/2)


def loggia(m, w, vault):
    """Ten column bays, a central portal and an arch between piers at each end."""
    length, mid = w.length, w.length/2
    first, door = 6.55, 3.0
    step = (mid-door-first)/5
    span = step-.92
    pier(m, w, 0, 1.55)
    pier(m, w, 5.0, first)
    pier(m, w, length-first, length-5.0)
    pier(m, w, length-1.55, length)
    arches(m, w, [3.275], 3.45)
    arches(m, w, [length-3.275], 3.45)
    for start in (first, mid+door):
        row = [start+step*(j+.5) for j in range(5)]
        arches(m, w, row, span)
        for e in (start, start+5*step):
            w.panel(e+(.23 if e == start else -.23), -3, .46, LOFT+3, LIME, 0)
        for a in row[:-1]:
            x, y = w.xy(a+step/2, -.43)
            m.column(x, y, -3, .5, SPRING+2.75, GRANITE, 10 if m.detail else 6, cap=False)
            m.box(x, y, SPRING-.25, 1.08, .92, .27, GRANITE, w.angle)
    for s in (-1, 1):
        pier(m, w, mid+s*2.35-.65, mid+s*2.35+.65)
    w.panel(mid, 4.6, 3.4, LOFT-4.6, LIME, 0)
    # A gold vault marks each entrance. One is inverted as a gallery lookout.
    if vault == "lookout":
        pts = [(mid-1.7*cos(pi*j/10), 6.0-1.7*sin(pi*j/10)) for j in range(11)]
        pts += [(mid+1.7, 13.2), (mid-1.7, 13.2)]
    else:
        pts = [(mid+1.7*cos(pi*j/10), 4.0+1.7*sin(pi*j/10)) for j in range(11)]
        pts += [(mid-1.7, 0), (mid+1.7, 0)]
    for (a, h), (b, k) in edges(pts):
        m.quad(w.pt(a, h, -.6), w.pt(b, k, -.6), w.pt(b, k, 1.25), w.pt(a, h, 1.25), GOLD)
        m.quad(w.pt(b, k, -.6), w.pt(a, h, -.6), w.pt(a, h, 1.25), w.pt(b, k, 1.25), GOLD)
        m.tri(w.pt(mid, 6 if vault == "lookout" else 4, .7), w.pt(a, h, .7), w.pt(b, k, .7), LIT)


def upper(m, w, plaza, side, lookout):
    """Corner windows, square stone inlays and joints under a stepped cornice."""
    length = w.length
    for j, s in enumerate((3.275, length-3.275)):
        w.panel(s, 7.0, 2.7, 6.1, STEEL, .04)
        w.panel(s, 7.85, 2.4, 5.1, LIT if (j+side) % 3 == 0 else DARK, .08)
        if m.detail:
            w.panel(s, 8.75, 2.4, .13, STEEL, .11)
            w.panel(s, 7.85, .12, .9, STEEL, .11)
    a = 5.5
    n = max(3, round((length-2*a)/6.9))
    if plaza and n % 2 == 0:
        n -= 1
    bay = (length-2*a)/n
    for j in range(n+1):
        w.panel(a+j*bay, SPRING if not plaza else LOFT, .16, HEAD-LOFT+(0 if plaza else 2.25), STEEL, .05)
    for j in range(n):
        s = a+(j+.5)*bay
        if plaza and lookout and j == n//2:
            continue
        size = min(5.3, bay-1.5)
        w.panel(s, 6.85, size-.2, 5.3, GRANITE, .05)
        w.panel(s, 7.0, size-.5, 5.0, INLAY, .09)
        if m.detail:
            for k in range(1, 4):
                w.panel(s+(k/4-.5)*(size-.5), 7.0, .07, 5.0, TRIM, .115)
                w.panel(s, 7.0+k*1.25, size-.5, .07, TRIM, .115)
        if not plaza:
            for q in (-1, 1):
                w.panel(s+q*bay*.21, 1.1, bay*.29, 2.18, RED, .05)
    for z, h, out in ((12.75, .4, .13), (13.15, .5, .26), (13.65, .6, .4)):
        if m.detail or out > .2:
            w.box(length/2, z, length+2*out, out, h, TRIM, out/2)


def eaves(m, roof, walls):
    """Timber soffit and paired steel outriggers below the tiled planes."""
    lip = EAVE-.36
    m.sides(roof, lip, roof, EAVE, STEEL)
    for (a, b), (c, d) in zip(edges(roof), edges(walls)):
        m.quad((*b, lip), (*a, lip), (*c, HEAD), (*d, HEAD), WOOD)
        if m.detail:
            w = m.wall(c, d)
            n = round(w.length/6.9)
            for j in range(n+1):
                for q in (-.55, .55):
                    s = min(w.length-.3, max(.3, 1+(w.length-2)*j/n+q))
                    m.beam(w.pt(s, HEAD-.3, .1), w.pt(s, lip-.04, OVERHANG-.12), .13, STEEL, 4)


def dormer(m, low, high, side):
    """Metal strip lifted from a clay plane, with a continuous clerestory."""
    (a, b), (c, d) = low, high
    base, top, back = 19.2, 21.4, 22.15
    w = m.wall(a, b)
    m.quad((*a, base), (*b, base), (*b, top), (*a, top), DARK)
    m.tri((*b, base), (*d, RIM-.2), (*d, back), STEEL)
    m.tri((*b, base), (*d, back), (*b, top), STEEL)
    m.tri((*c, RIM-.2), (*a, base), (*a, top), STEEL)
    m.tri((*c, RIM-.2), (*a, top), (*c, back), STEEL)
    m.quad((*a, top+.05), (*b, top+.05), (*d, back), (*c, back), SLATE)
    w.box(w.length/2, top-.22, w.length+.3, .5, .27, STEEL, .1, top=SLATE)
    n = round(w.length/2.3)
    for j in range(n):
        if (5*j+side) % 11 == 0:
            w.panel((j+.5)*w.length/n, base+.35, w.length/n-.2, 1.5, LIT, .04)
        if m.detail and j:
            w.panel(j*w.length/n, base, .13, top-base, STEEL, .07)


def strip(ring, i, near, far, trim):
    """Low and high edges of one dormer, trimmed back from the hips."""
    out = []
    for d, t in ((near, trim), (far, .15)):
        r = inset(ring, d)
        a, b = r[i], r[(i+1) % 4]
        size = hypot(b[0]-a[0], b[1]-a[1])
        u, v = (b[0]-a[0])/size, (b[1]-a[1])/size
        out.append(((a[0]+u*t, a[1]+v*t), (b[0]-u*t, b[1]-v*t)))
    return out


def lightwell(m, rim):
    """Galleries' white skylights and the folded monitors, below the roofline."""
    white, shade, frost = "eceee9", "d5dad8", glass("b9cdd2")
    for a, b in edges(rim):
        m.quad((*b, WELL), (*a, WELL), (*a, RIM), (*b, RIM), white)
    m.cap(rim, WELL, "cfd2cd")
    boxes = [(27.2, 7.2), (35, 7), (42.5, 7.2), (56.8, 2.5), (55.2, -4.7), (54.2, -12.2),
             (52.5, -19.8), (51.4, -27.0), (43.8, -26), (37.7, -24.8), (30.2, -23.4),
             (27.2, -.4), (27.2, -8.1)]
    for x, y in boxes:
        m.box(x, y, WELL, 4.1, 4.1, 2.7, white, bottom=False)
        if m.detail:
            m.box(x, y, WELL+2.7, 3.3, 3.3, .16, frost, bottom=False)
    # Alternating ridges rise toward opposite ends, so each roof is a wedge.
    ridges = [(2.9, 3.3, 18.1, 21.8, 50.6), (.9, -1.6, 22.4, 18.2, 50.1),
              (-3.8, -4.1, 18.1, 21.7, 49.6), (-5.9, -8.4, 22.4, 18.2, 49.1),
              (-10.6, -10.7, 18.1, 21.7, 48.6), (-12.3, -15.1, 22.2, 18.2, 48.1),
              (-17.0, -18.1, 18.2, 21.3, 47.3), (-20.2, -21.8, 16.7, 16.7, 46.9)]
    x = 30.5
    for (a, b, h, k, e), (c, d, _, _, f) in zip(ridges, ridges[1:]):
        p, q, r, s = (x, a, h), (e, b, k), (x, c, 17), (f, d, 17)
        m.quad((e, b, WELL), (x, a, WELL), p, q, shade)
        m.quad(r, s, q, p, white)
        m.quad((x, a, WELL), (x, c, WELL), r, p, white)
        m.quad((f, d, WELL), (e, b, WELL), q, s, white)


def museum(m, roof, rim, plaza, vault, lit):
    walls = inset(roof, OVERHANG)
    gaps = [0]*4
    gaps[plaza] = WALK
    ground = inset(walls, *gaps)
    m.prism(walls, LOFT, HEAD, LIME, cap=False)
    m.prism(ground, -3, LOFT, LIME, cap=False)
    m.cap(walls[::-1], LOFT-.02, WOOD)
    for i, w in enumerate(m.walls(walls)):
        upper(m, w, i == plaza, i+lit, vault == "lookout")
        if i == plaza:
            loggia(m, w, vault)
            continue
        # The covered walk opens through one arch on each end elevation.
        a, b = 0, w.length
        if i == (plaza+1) % 4:
            a = WALK+1.6
            pier(m, w, 0, 1.0)
            pier(m, w, 4.45, a)
            arches(m, w, [2.725], 3.45)
        elif i == (plaza-1) % 4:
            b = w.length-WALK-1.6
            pier(m, w, w.length-1.0, w.length)
            pier(m, w, b, w.length-4.45)
            arches(m, w, [w.length-2.725], 3.45)
        w.box((a+b)/2, -3, b-a, .12, 4.05, GRANITE, .02)
        w.panel((a+b)/2, SPRING-.12, b-a, .26, GRANITE, .06)
    # Glazed rooms and lanterns behind the arcade.
    w = m.walls(ground)[plaza]
    w.panel(w.length/2, 1.05, w.length, LOFT-1.1, lit_stone("ecd3a2"), .03)
    w.panel(w.length/2, -3, w.length, 4.05, GRANITE, .03)
    n = 12
    for j in range(n):
        s = w.length*(j+.5)/n
        w.panel(s, .35, 3.0, 3.6, warm("d8a868") if (j*5+lit) % 7 == 0 else DARK, .06)
        if j % 2:
            m.light(*w.xy(s, WALK*.5), 4.3, 5.2, "ffc477", m.detail)
    eaves(m, roof, walls)
    m.sides(roof, EAVE, rim, RIM, TILE)


def plazas(m):
    stone = pavers("d9cdb8")
    with m.drape():
        m.cap([(-29, -36.8), (-20, -41.2), (15, -48.2), (15, 31), (-18.5, 31)], PAVED, stone)
        m.cap([(-52, 24), (-19.8, 24), (-18.5, 31), (-52, 31)], PAVED, stone)
        m.cap([(15, 24), (82, 24), (82.4, 31), (15, 31)], PAVED, stone)
        # Low gardens leave a diagonal way through the court.
        for x, y, rx, ry, turn in ((-9.2, -20, 3.4, 8.2, -.2), (.9, -24, 3.2, 7.4, .12),
                                   (1.6, -4.5, 2.7, 7.0, -.12), (-6.8, 6.5, 2.5, 6.6, -.22),
                                   (1.9, 14.5, 2.6, 6.2, .05)):
            n = 14 if m.detail else 8
            bed = []
            for i in range(n):
                a = 2*pi*i/n
                u, v = rx*cos(a)*(1+.14*sin(2*a)), ry*sin(a)
                bed.append((x+u*cos(turn)-v*sin(turn), y+u*sin(turn)+v*cos(turn)))
            m.cap(bed, .31, "6f9553")
            m.tree(x+.4, y+ry*.45, .31, 4.6, "oak")
            if m.detail:
                for i in range(5):
                    v = ry*(i/2.5-.85)
                    shrub(m, x+(.9 if i % 2 else -.9)-v*sin(turn), y+v*cos(turn), .31, .62, "6b8a56", 7)
                bench(m, x-rx-.8, y, PAVED, 2.4, pi/2+turn)


def build(m):
    plazas(m)
    well = inset(EAST, 17.4)
    museum(m, EAST, well, 3, "lookout", 0)
    for i in range(4):
        dormer(m, *strip(EAST, i, 12, 17.45, 1.4), i)
    lightwell(m, well)
    ridge = [(-34.95, -15.1), (-34.55, -15.17), (-29.75, 11.0), (-34.95, 11.0)]
    museum(m, WEST, ridge, 1, "portal", 2)
    m.cap(ridge, RIM, "b9bcb6")
    dormer(m, [(-40.2, 9.6), (-40.2, -15.4)], [(-35, 10.9), (-35, -15.2)], 5)
    dormer(m, [(-28.8, -15.4), (-24.3, 9.6)], [(-34.5, -15.2), (-29.8, 10.9)], 8)
    # Four small pyramidal skylights sit astride the hips of the larger roof.
    for x, y in inset(EAST, 10.35):
        m.column(x, y, 17.9, 1.75, .75, STEEL, 4, cap=False, phase=pi/4)
        m.column(x, y, 18.65, 1.75, .8, glass("a9c4cd"), 4, upper=0, phase=pi/4)
