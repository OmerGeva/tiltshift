"""JMA Wireless Dome, Syracuse University. Original geometry.

Heights below are written as survey elevations (metres, same datum as the
city's lidar) and moved to the local frame by m.z(). The concrete base comes
from the lidar. The 2020 crown truss postdates it: see source.json.
"""
from math import atan2, cos, hypot, pi, sin, tau
from art import along, edges, glass, metal, warm, washed

BASE = 168.9          # rendered ground elevation at PLACE
EAVE = 189.7          # top of the ring beam, level all round
HX, HY = 92.75, 78.0  # half extents of the ring beam
OCT = [(-50.5, -HY), (50.5, -HY), (HX, -42), (HX, 42),
       (50.5, HY), (-50.5, HY), (-HX, 42), (-HX, -42)]
RING_HIGH, RING_LOW = 218.3, 208.6
TIP = .86             # reach of the membrane diamond towards the ring beam
CELLS = 6

PLACE = dict(name='JMA Wireless Dome', at=[-76.13636529, 43.03621772], angle=0,
             group="attraction", view=[0, -4, 17, 17.3, 58, 38], detail=105,
             replace=[], anchor=[0, 0, 54], area=OCT)

CONCRETE = "e3d9c3"
BUFF = "d3c8b1"
FLUTE = "ebe2cf"
SHADE = "b0a58f"
STEEL = metal("f1f3f0")
PANEL = "e3e7e8"
MEMBRANE = metal("f6f1e6")
DARK = "41474b"


def z(level):
    return level-BASE


def inset(d):
    """Move every side of the octagon inward by d metres."""
    lines = []
    for (x1, y1), (x2, y2) in edges(OCT):
        k = hypot(x2-x1, y2-y1)
        nx, ny = (y2-y1)/k, (x1-x2)/k
        lines.append((nx, ny, nx*x1+ny*y1-d))
    ring = []
    for (a, b, c), (p, q, r) in zip(lines[-1:]+lines[:-1], lines):
        det = a*q-b*p
        ring.append(((c*q-b*r)/det, (a*r-c*p)/det))
    return ring


def reach(ring, x, y):
    """How far along the ray through x,y the ring is crossed, as a fraction."""
    best = 0
    for (x1, y1), (x2, y2) in edges(ring):
        nx, ny = y2-y1, x1-x2
        best = max(best, (nx*x+ny*y)/(nx*x1+ny*y1))
    return best


# Median survey heights at equal steps from the centre to the ring beam.
RISE = [209.1, 209.1, 208.5, 208.0, 206.9, 205.6, 204.2, 202.1, 199.2, 195.2, 190.1]


def roof(x, y):
    flat = reach(OCT, x, y)
    soft = ((abs(x)/HX)**2.6+(abs(y)/HY)**2.6)**(1/2.6)
    t = min(1, flat**3*flat+(1-flat**3)*soft)*10
    i = min(9, int(t))
    return RISE[i]+(RISE[i+1]-RISE[i])*(t-i)


EAST, NORTH = (HX*TIP, 0), (0, HY*TIP)


def weave(s, t):
    """Diamond coordinates, both 0..1, along the two cable directions."""
    return ((s-t)*EAST[0], (s+t-1)*NORTH[1])


def crown(i):
    """Upper node i of 36 on the rounded, saddle-shaped steel ring."""
    x, y = feet()[i]
    a = atan2(y/HY, x/HX)
    c, s = cos(a), sin(a)
    k = (abs(c)**2.9+abs(s)**2.9)**(-1/2.9)
    return (77.5*c*k, 66*s*k, z(RING_LOW+(RING_HIGH-RING_LOW)*c*c)-1.1)


def feet(d=2.2):
    """Column centres: six on each long side and three on each diagonal."""
    out = []
    for i, (a, b) in enumerate(edges(OCT)):
        long = hypot(b[0]-a[0], b[1]-a[1])
        ux, uy = (b[0]-a[0])/long, (b[1]-a[1])/long
        n, gap = ((6, 18.2) if i % 4 == 0 else (6, 15.2)) if i % 2 == 0 else (3, 14.6)
        for j in range(n):
            s = long/2+(j-(n-1)/2)*gap
            out.append((a[0]+ux*s-uy*d, a[1]+uy*s+ux*d))
    return out


def base(m):
    outer, wall, plinth = OCT, inset(3.3), inset(2.1)
    m.prism(plinth, z(155.8), z(171.6), BUFF, cap=False)
    m.sides(wall, z(171.6), wall, z(187.1), SHADE if m.detail else BUFF)
    for (a, b), (c, d) in zip(edges(plinth), edges(wall)):
        m.quad((*a, z(171.6)), (*b, z(171.6)), (*d, z(171.6)), (*c, z(171.6)), CONCRETE)
    # The ring beam shades the ribbed panels below it.
    m.sides(outer, z(187.1), outer, z(EAVE), CONCRETE)
    for (a, b), (c, d) in zip(edges(outer), edges(wall)):
        m.quad((*b, z(187.1)), (*a, z(187.1)), (*c, z(187.1)), (*d, z(187.1)), SHADE)
    walk = inset(5)
    for (a, b), (c, d) in zip(edges(outer), edges(walk)):
        m.quad((*a, z(EAVE)), (*b, z(EAVE)), (*d, z(EAVE)), (*c, z(EAVE)), "d3cec3")
    m.sides(walk, z(EAVE), walk, z(EAVE+.45), PANEL)
    # A drip shelf closes the small corners outside the faceted roof edge.
    shelf = inset(8)
    for (a, b), (c, d) in zip(edges(walk), edges(shelf)):
        m.quad((*a, z(EAVE+.45)), (*b, z(EAVE+.45)), (*d, z(EAVE+.4)), (*c, z(EAVE+.4)), PANEL)
    if m.detail:
        rim = inset(.35)
        for (a, b) in edges(rim):
            m.wire((*a, z(EAVE+1.1)), (*b, z(EAVE+1.1)), .04, metal("7c858b"))
            n = int(hypot(b[0]-a[0], b[1]-a[1])/6)
            for j in range(n):
                p = along(a, b, j/n)
                m.wire((*p, z(EAVE)), (*p, z(EAVE+1.1)), .035, metal("7c858b"))
    for i, w in enumerate(m.walls(wall)):
        n, gap = ((6, 18.2) if i % 4 == 0 else (6, 15.2)) if i % 2 == 0 else (3, 14.6)
        posts = [w.length/2+(j-(n-1)/2)*gap for j in range(n)]
        low = 171.6
        for s in posts:
            m.box(*w.xy(s, 1.15), z(low), 2.7, 2.3, 187.1-low, CONCRETE, w.angle,
                  top=False, bottom=False)
            # Paired, narrower shafts continue down the hillside.
            for q in ((-.72, .72) if m.detail else (0,)):
                m.box(*w.xy(s+q, 1.75), z(155.8), 1.05 if m.detail else 2.5, 1.5,
                      low-155.8, CONCRETE, w.angle, top=False, bottom=False)
            if m.detail:
                m.box(*w.xy(s, 1.45), z(low-.55), 3.1, 2.9, .75, CONCRETE, w.angle)
        stops = [0]+posts+[w.length]
        for j, (a, b) in enumerate(zip(stops, stops[1:])):
            lo, hi = a+(1.35 if j else 0), b-(1.35 if j < len(stops)-2 else 0)
            count = max(2, round((hi-lo)/1.9))
            size = (hi-lo)/count
            if m.detail:
                for k in range(count):
                    s = lo+size*k
                    # A flat pan and one projecting triangular rib.
                    p, q, r = s+size*.08, s+size*.60, s+size*.98
                    m.quad(w.pt(p, z(171.6), .08), w.pt(q, z(171.6), .08),
                           w.pt(q, z(187.1), .08), w.pt(p, z(187.1), .08), CONCRETE)
                    m.quad(w.pt(q, z(171.6), .08), w.pt(r, z(171.6), .62),
                           w.pt(r, z(187.1), .62), w.pt(q, z(187.1), .08), FLUTE)
            braced = i % 2 == 1 and j in (1, 2)
            if braced:
                for u, v, p, q in ((lo, hi, 175.4, 186.8), (hi, lo, 175.4, 186.8),
                                   (lo, hi, 181.1, 181.1)):
                    m.beam(w.pt(u, z(p), 1.1), w.pt(v, z(q), 1.1), .34, CONCRETE, 4)
            elif i % 2 == 0 and 0 < j < len(stops)-2 and m.detail:
                mid = (lo+hi)/2
                if i == 4 and j in (3, 4, 5):       # north mechanical louvres
                    w.panel(mid, z(172), 4.6, 8.8, DARK, .72)
                elif i in (0, 6):
                    for u in (-5.2, -3.2, 2.2, 4.2):
                        w.panel(mid+u*(hi-lo)/16, z(183), .85, 1.5, SHADE, .72)


def crown_truss(m):
    low = [(x, y, z(EAVE+.75)) for x, y in feet()]
    top = [crown(i) for i in range(len(low))]
    n = len(low)
    # A continuous box girder, canted with the legs.
    rings = []
    for x, y, h in top:
        k = hypot(x/77.5**2, y/66**2)
        u, v = x/77.5**2/k, y/66**2/k
        rings.append([(x-u*1.15, y-v*1.15, h+1.1), (x+u*.95, y+v*.95, h+1.1),
                      (x+u*1.45, y+v*1.45, h-1.1), (x-u*.65, y-v*.65, h-1.1)])
    for i in range(n):
        a, b = rings[i], rings[(i+1) % n]
        for j in range(4):
            k = (j+1) % 4
            m.quad(a[k], b[k], b[j], a[j], STEEL)
    sides = 7 if m.detail else 4
    for i in range(n):
        m.beam(low[i], top[i], .52, STEEL, sides)
        if i % 2 == 0:
            for j in (i-1, i+1):
                m.beam(low[i], top[j % n], .66, STEEL, sides)
            m.light(*low[i], 7, "ff8d45", True)
        if m.detail:
            x, y, h = low[i]
            a = atan2(y/HY**2, x/HX**2)
            m.box(x, y, z(EAVE), 2.1, 2.1, .95, metal("d8dcda"), a, bottom=False)
            a, b = rings[i], rings[(i+1) % n]
            for j in (0, 1):
                p, q = a[j], b[j]
                m.wire((p[0], p[1], p[2]+1.05), (q[0], q[1], q[2]+1.05), .035, metal("9aa3a8"))
                m.wire(p, (p[0], p[1], p[2]+1.05), .035, metal("9aa3a8"))
    return top


def covering(m, top):
    # Translucent membrane: a six by six weave of shallow pillows.
    k = 4 if m.detail else 2
    n = CELLS*k

    def point(i, j):
        x, y = weave(i/n, j/n)
        puff = 1.55*abs(sin(pi*i/k)*sin(pi*j/k))**.8
        return (x, y, z(roof(x, y)-.35+puff))
    for i in range(n):
        for j in range(n):
            m.quad(point(i, j), point(i+1, j), point(i+1, j+1), point(i, j+1), MEMBRANE)
    # Four fields of rigid roof panels between the diamond and the ring beam.
    rim = inset(5)
    path = ([(i, 0) for i in range(n)]+[(n, i) for i in range(n)] +
            [(n-i, n) for i in range(n)]+[(0, n-i) for i in range(n)])
    rows = 6 if m.detail else 3
    loft = []
    for i, j in path:
        x, y = weave(i/n, j/n)
        f = 1/reach(rim, x, y)
        line = []
        for r in range(rows+1):
            t = 1+(f-1)*r/rows
            line.append((x*t, y*t, z(roof(x*t, y*t)-.35) if r < rows else z(EAVE+.45)))
        loft.append(line)
    for a, b in zip(loft, loft[1:]+loft[:1]):
        for r in range(rows):
            m.quad(a[r], a[r+1], b[r+1], b[r], PANEL)
    # Each cable line runs from a steel node down to the weave.
    seam = metal("aeb8bd")
    for g in range(CELLS+1):
        for flip in (0, 1):
            f = g/CELLS
            ends = [weave(f, q) if flip else weave(q, f) for q in (0, 1)]
            if m.detail:
                for q in range(CELLS):
                    a, b = (weave(f, t/CELLS) if flip else weave(t/CELLS, f) for t in (q, q+1))
                    m.wire((*a, z(roof(*a)-.24)), (*b, z(roof(*b)-.24)), .075, seam)
            for p, o in (ends, ends[::-1]):
                ux, uy = p[0]-o[0], p[1]-o[1]
                s = hypot(ux, uy)
                hit = min(top, key=lambda t: abs((t[0]-p[0])*uy-(t[1]-p[1])*ux)/s +
                          (0 if (t[0]-p[0])*ux+(t[1]-p[1])*uy > 0 or
                           hypot(t[0]-p[0], t[1]-p[1]) < 12 else 1000))
                a = along(p, o, 1/CELLS)
                foot = (*a, z(roof(*a)+1.5))
                m.wire((hit[0], hit[1], hit[2]-1), foot, .10, metal("8c969b"))
                if m.detail:
                    m.wire((*a, z(roof(*a)-.5)), foot, .13, metal("d9dddc"))


def slab(m, ring, top, thick, rail=1.1):
    """A concrete deck with its solid parapet."""
    m.prism(ring, z(top-thick), z(top), CONCRETE, cap="a9a69e", bottom=True)
    if not m.detail:
        m.sides(ring, z(top), ring, z(top+rail), CONCRETE)
        m.sides(ring[::-1], z(top), ring[::-1], z(top+rail), CONCRETE)
        return
    cx = sum(p[0] for p in ring)/len(ring)
    cy = sum(p[1] for p in ring)/len(ring)
    inner = [(cx+(x-cx)*.95, cy+(y-cy)*.95) for x, y in ring]
    m.sides(ring, z(top), ring, z(top+rail), CONCRETE)
    m.sides(inner[::-1], z(top), inner[::-1], z(top+rail), BUFF)
    for (a, b), (c, d) in zip(edges(ring), edges(inner)):
        m.quad((*a, z(top+rail)), (*b, z(top+rail)), (*d, z(top+rail)), (*c, z(top+rail)), CONCRETE)


def lobe(tip, root, r, n=8):
    """A half-round landing reaching back from its tip to the wall."""
    a = atan2(tip[1]-root[1], tip[0]-root[0])
    ux, uy = cos(a), sin(a)
    centre = (tip[0]-ux*r, tip[1]-uy*r)
    ring = [(centre[0]+r*cos(a-pi/2+pi*i/n), centre[1]+r*sin(a-pi/2+pi*i/n)) for i in range(n+1)]
    return ring+[(root[0]-uy*r, root[1]+ux*r), (root[0]+uy*r, root[1]-ux*r)]


def entries(m):
    walls = m.walls(inset(3.3))
    for i in (1, 3, 5, 7):
        w = walls[i]
        for side in (-1, 1):
            s = w.length/2+side*7.3
            # Glazed doors below a deep concrete lintel, inside the braced bay.
            w.box(s, z(170.6), 11.6, .5, 3.1, DARK, .95)
            w.box(s, z(173.4), 11.9, 3.7, 1.1, CONCRETE, 1.9)
            for j in range(6):
                u = s+(j-2.5)*1.86
                paint = warm("ffd39a") if j % 3 == (0 if side > 0 else 1) else glass("55707b")
                w.panel(u, z(170.95), 1.55, 2.25, paint, 1.27)
            m.light(*w.pt(s, z(173), 4.4), 8, "ffcf96")
    # West gates: two curved stairs on the southwest diagonal, one northwest.
    ox, oy = -192.75, -198
    lands = [((-299, -248), (-279.6, -248), 5.2, 7, (4, 15)),
             ((-271.6, -271.2), (-253.4, -271.2), 4.9, 7, (38, 49)),
             ((-299.4, -146.4), (-279.6, -146.4), 5.2, 5, (37, 48))]
    for (tx, ty), (rx, ry), r, wall, (a, b) in lands:
        tip, root = (tx-ox, ty-oy), (rx-ox, ry-oy)
        slab(m, lobe(tip, root, r), 168.5, .7)
        if wall == 7:
            slab(m, lobe((tip[0]+.8, tip[1]), root, r-.5), 164.6, .7)
        m.column(tip[0]+r+.6, tip[1], z(157), 1.5, 168-157, CONCRETE, 10, 2.6, cap=False)
        # The upper landing meets the 171 m concourse with a flight of steps.
        w = m.wall(*list(edges(OCT))[wall])
        s = (a+b)/2
        w.box(s, z(169.9), b-a, 8.2, 1, CONCRETE, 2.4, top="a9a69e")
        steps = 5 if m.detail else 2
        for j in range(steps):
            t = (j+.5)/steps
            x = tip[0]+(root[0]-tip[0])*(.52+.40*t)
            # Keep treads clear of local zero, which the map drops to the terrain.
            h = min(2.4, 2.4*(j+1)/steps+.2)
            m.box(x, tip[1], z(168.5), (root[0]-tip[0])*.40/steps+.02, r*1.35, h,
                  "b7b2a8", bottom=False)
    # Intermediate walkway shared by the two southwestern stairs.
    w = m.wall(*list(edges(OCT))[7])
    w.box(w.length/2, z(165.6), w.length-14, 5, .7, CONCRETE, .6, top="a9a69e")
    w.box(w.length/2, z(166.3), w.length-14, .35, 1, CONCRETE, 2.95)
    for side in (-1, 1):
        w.box(w.length/2+side*7.3, z(159.6), 11, .3, 5.2, DARK, -1.7)
    # Tall southern stair tower beside the stadium wall.
    m.box(-238.5-ox, -276.1-oy, z(158), 12.2, 7.8, 179.7-158, BUFF, bottom=False, top="aaa69c")
    if m.detail:
        for h in (166, 172, 177.4):
            m.box(-238.5-ox, -276.1-oy, z(h), 12.35, 7.95, 1.1, CONCRETE, top=False, bottom=False)


def masts(m):
    """Slender rods on the high ends of the steel ring and a flag at north."""
    pale = metal("dfe4e4")
    for x, y, h in ((-77.5, 6, z(RING_HIGH)), (74.6, 32, z(216.8))):
        m.beam((x, y, h-.6), (x, y, h+5.2), .13, pale, 4, .05)
    x, y, h = 5, 66, z(RING_LOW)
    m.beam((x, y, h-.6), (x, y, h+5.2), .13, pale, 4, .07)
    red, blue, white = "c94d48", "3c5382", "f6f3ea"

    def cloth(u1, v1, u2, v2, tint):
        def at(u, v):
            return (x+u, y+.22*sin(u*2.1), h+5+v-.1*u)
        m.quad(at(u1, v1), at(u2, v1), at(u2, v2), at(u1, v2), tint)
    for j in range(5):
        tint = white if j % 2 else red
        cloth(1.1 if j >= 3 else .1, -1.6+j*.32, 2.8, -1.28+j*.32, tint)
    cloth(.1, -.64, 1.1, 0, blue)


def build(m):
    base(m)
    top = crown_truss(m)
    covering(m, top)
    entries(m)
    masts(m)
