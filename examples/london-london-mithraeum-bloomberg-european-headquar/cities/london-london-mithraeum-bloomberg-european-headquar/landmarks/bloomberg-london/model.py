"""Bloomberg London. Two sandstone blocks either side of a covered arcade."""
from math import hypot, sin, pi, sqrt, cos
from shapely.geometry import LineString, Polygon
from art import (ashlar, circle, clear_glass, curtain, glass, metal, pavers,
                 rectangle, standing_seam, warm)

# Local metres from the OS outline. Counterclockwise, split along the arcade.
NORTH = [(4, -35.5), (34.9, -59.5), (66.2, 21.3), (40.7, 30.8), (47, 47.6),
         (30.1, 54), (-47.5, 24.1), (-50.1, 9), (-39.1, -.2)]
SOUTH = [(-94.4, -35.1), (-68.9, -42.1), (3.8, -69.4), (11, -50.2),
         (-.4, -40.9), (-43.4, -5.7), (-54.8, 3.3), (-89, -10.3)]
MASK = NORTH[:-1] + [(-39.1, -.2), (-43.4, -5.7), (-54.8, 3.3), (-89, -10.3)] + \
    SOUTH[:4] + [(-.4, -40.9)]
SITE = [(-95.6, -36), (-69.1, -43.2), (4.4, -70.7), (35.9, -61.2), (67.8, 21.9),
        (48.6, 48.3), (30.1, 55.5), (-48.9, 25), (-90.2, -9.4)]
# Bays along each edge. The last list marks solid service bays.
NORTH_BAYS = [3, 5, 2, 1, 1, 6, 1, 1, 4]
SOUTH_BAYS = [2, 5, 1, 1, 4, 1, 2, 2]
SOLID = {("n", 1, 2), ("n", 5, 3), ("n", 8, 1), ("s", 1, 3), ("s", 4, 2)}
LOGGIA = ("s", 1, 1)

PLACE = dict(name="Bloomberg London", at=[-0.0912, 51.5125], angle=0,
             group="attraction", view=[-12, -8, 17, 17.8, 56, 22], detail=95,
             replace=[MASK], lot=dict(ground=SITE, surface="plaza"))

STONE = ashlar("e2cfae")
BAND = ashlar("ead9ba")
SOFFIT = ashlar("c0aa88")
BRONZE = metal("8d6550")
SHADE = metal("6d4d3e")
COPPER = standing_seam("a57d66")
GLASS = glass("3b4a54")
DARK = metal("41474a")
STEEL = metal("9da5a6")
PV = glass("35424b")
ROOM = ("d9b27a", "e3bd88", "c99f6b")

BASE, BAY, CORNICE = 9.4, 8.2, 34.0
EAVE, RIM, DECK = 38.6, 41.7, 40.7


def inset(ring, d):
    """Mitred offset. Positive distances move inside a CCW ring."""
    out = []
    for i, (x, y) in enumerate(ring):
        (a, b), (c, e) = ring[i-1], ring[(i+1) % len(ring)]
        ux, uy = x-a, y-b
        vx, vy = c-x, e-y
        k, q = hypot(ux, uy), hypot(vx, vy)
        ux, uy, vx, vy = ux/k, uy/k, vx/q, vy/q
        t = d/(1+ux*vx+uy*vy)
        out.append((x-(uy+vy)*t, y+(ux+vx)*t))
    return out


def fin(m, w, s, width, z, h, flip):
    """One folded bronze gill, hinged at the glass and open on one side."""
    a, b = (s+width, s) if flip else (s, s+width)
    lo, hi = w.pt(a, z, -1.14), w.pt(a, z+h, -1.14)
    p, q = w.pt(b, z+.62, -.13), w.pt(b, z+h-.55, -.13)
    r, t = w.pt(b, z, -1.14), w.pt(b, z+h, -1.14)
    for tri, paint in (((lo, p, q), BRONZE), ((lo, q, hi), BRONZE),
                       ((p, r, t), SHADE), ((p, t, q), SHADE),
                       ((hi, q, t), BRONZE)):
        m.tri(*(tri[::-1] if flip else tri), paint)


def facade(m, key, ring, bays):
    for e, (w, n) in enumerate(zip(m.walls(ring), bays)):
        step = w.length/n
        for i in range(n+1):
            s = min(max(i*step, .75), w.length-.75)
            w.box(s, 0, 1.5, 1.35, CORNICE+.55, STONE, -.68)
        for i in range(n):
            left, clear = i*step+.8, step-1.6
            tag = (key, e, i)
            k = max(2, round(clear/3.9))
            unit = clear/k
            for f in range(3):
                z, top = BASE+.72+f*BAY, BASE+(f+1)*BAY
                h = top-z
                if tag == LOGGIA and f:
                    # Double-height terrace, dark and set back behind the grid.
                    w.panel(left+clear/2, z, clear, h, DARK, -1.2)
                    for j in range(1, k):
                        w.box(left+j*unit, z, .45, .5, h, BRONZE, -.8, top=False)
                    continue
                if tag in SOLID:
                    w.panel(left+clear/2, z, clear, h, SHADE, -1.05)
                    for j in range(k*2 if m.detail else k):
                        q = clear/(k*2 if m.detail else k)
                        w.panel(left+(j+.5)*q, z, q*.55, h, BRONZE, -.7)
                    continue
                flip = (e+(key == "s")) % 2 == 1
                for j in range(k):
                    s = left+j*unit
                    for g in range(2):
                        y = z+g*h/2
                        u = s+unit*(.79 if not flip else .21)
                        if (e*7+i*11+f*5+g*13+j*3+i*j*2+(key == "s")*4) % 19 < 3:
                            w.panel(u, y+.2, unit*.38, h/2-.35,
                                    warm(ROOM[(i+j+f) % 3]), -1.16)
                        if m.detail:
                            fin(m, w, s+(unit*.42 if flip else 0), unit*.58, y, h/2, flip)
                    if not m.detail:
                        w.panel(s+unit*(.71 if flip else .29), z, unit*.58, h, BRONZE, -.6)
                if m.detail:
                    a, b = left, left+clear
                    y = z+h/2
                    m.quad(w.pt(a, y-.1, -.35), w.pt(b, y-.1, -.35),
                           w.pt(b, y+.1, -.35), w.pt(a, y+.1, -.35), BRONZE)
                    m.quad(w.pt(a, y+.1, -.35), w.pt(b, y+.1, -.35),
                           w.pt(b, y+.1, -1.2), w.pt(a, y+.1, -1.2), BRONZE)


def shopfront(m, ring):
    """The glazing meanders behind the freestanding colonnade."""
    line = inset(ring, 4.4)
    if m.detail:
        path = []
        for w in m.walls(line):
            n = max(2, round(w.length/4))
            path += [w.xy(w.length*i/n, .75*sin(2*pi*i*w.length/n/19) if i else 0)
                     for i in range(n)]
        line = path
    m.prism(line, 0, 5.4, GLASS, cap=False)
    m.prism(line, 5.4, BASE, curtain("6e7470"), cap=False)
    if m.detail:
        for i, w in enumerate(m.walls(line)):
            w.panel(w.length/2, 0, .28, BASE, BRONZE, .12)
            if i % 6 == 2:
                w.panel(w.length*.78, .5, w.length*.3, 3.2, warm("d8a96c"), .06)


def crown(m, ring):
    attic = inset(ring, 2.5)
    m.prism(attic, CORNICE, EAVE, GLASS, cap=False)
    for e, w in enumerate(m.walls(attic)):
        n = max(3, round(w.length/(2.6 if m.detail else 4.6)))
        for i in range(n+1):
            s = w.length*i/n
            if m.detail:
                a, b = max(s-.18, 0), min(s+.18, w.length)
                m.quad(w.pt(a, CORNICE, .8), w.pt(b, CORNICE, .8),
                       w.pt(b, EAVE, .8), w.pt(a, EAVE, .8), BRONZE)
                m.quad(w.pt(a, CORNICE, 0), w.pt(a, CORNICE, .8),
                       w.pt(a, EAVE, .8), w.pt(a, EAVE, 0), SHADE)
                m.quad(w.pt(b, CORNICE, .8), w.pt(b, CORNICE, 0),
                       w.pt(b, EAVE, 0), w.pt(b, EAVE, .8), SHADE)
            else:
                w.panel(s, CORNICE, .6, EAVE-CORNICE, BRONZE, .3)
            if i < n and (i*7+e*5) % 23 < 2:
                w.panel(s+w.length/n/2, CORNICE+.8, 1.6, 3, warm(ROOM[i % 3]), .06)
    lip, rim, well = inset(ring, 1.35), inset(ring, 5.3), inset(ring, 5.9)
    m.prism(lip, EAVE, EAVE+.4, BRONZE, cap=False, bottom=True)
    m.prism(lip, EAVE+.4, RIM, COPPER, cap=False, roof=rim)
    m.cap(rim, RIM, COPPER, [well[::-1]])
    # Inner face of the upstand, then the sunken roof.
    m.sides(well[::-1], DECK, well[::-1], RIM, SHADE)
    m.cap(well, DECK, metal("59605f"))
    return Polygon(well)


def lattice(m, roof, holes):
    """Triangular steel grid with solar panels, set out on 60 degree lines."""
    side = 13.85/(2 if m.detail else 1)
    rise = side*sqrt(3)/2
    free = roof.buffer(-.4)
    for hole in holes:
        free = free.difference(hole)
    a, b, c, d = roof.bounds
    turn = -.69  # follows the arcade
    ux, uy = cos(turn), sin(turn)

    def at(i, j):
        u, v = (i+j/2)*side, j*rise
        return (u*ux-v*uy, u*uy+v*ux)

    z = RIM-.12
    for i in range(-32, 33):
        for j in range(-26, 27):
            p, q, r, t = at(i, j), at(i+1, j), at(i, j+1), at(i+1, j+1)
            if max(p[0], q[0], r[0], t[0]) < a or min(p[0], q[0], r[0], t[0]) > c:
                continue
            for up, cell in enumerate(((p, q, r), (q, t, r))):
                if (i+2*j+up) % 3 != 1 and free.contains(Polygon(cell)):
                    x, y = (sum(v[k] for v in cell)/3 for k in (0, 1))
                    m.tri(*[(x+(g-x)*.86, y+(h-y)*.86, z-.25) for g, h in cell], PV)
    span = 170
    for k in range(3):
        g = turn+k*pi/3
        dx, dy = cos(g), sin(g)
        for i in range(-18, 19):
            o = i*rise
            line = LineString([(-dy*o-dx*span, dx*o-dy*span), (-dy*o+dx*span, dx*o+dy*span)])
            cut = line.intersection(free)
            for part in getattr(cut, "geoms", [cut]):
                if part.length > 2:
                    (x, y), (u, v) = part.coords[0], part.coords[-1]
                    w = .13
                    m.quad((x+dy*w, y-dx*w, z), (u+dy*w, v-dx*w, z),
                           (u-dy*w, v+dx*w, z), (x-dy*w, y+dx*w, z), STEEL)


def skylight(m, x, y):
    """Faceted glass over the internal ramp."""
    outer = [(x+a*cos(-.69)-b*sin(-.69), y+a*sin(-.69)+b*cos(-.69))
             for a, b in ((-13, 0), (-6.5, -9), (6.5, -9), (13, 0), (6.5, 9), (-6.5, 9))]
    inner = [(x+(a-x)*.5, y+(b-y)*.5) for a, b in outer]
    m.prism(outer, DECK, RIM-.1, STEEL, cap=False)
    m.prism(outer, RIM-.1, RIM+.7, glass("32424f"), roof=inner)
    ribs = list(zip(outer, inner)) + list(zip(inner, inner[1:]+inner[:1]))
    if m.detail:
        ribs += [(inner[i], inner[i+3]) for i in range(3)]
        ribs += list(zip(outer, outer[1:]+outer[:1]))
    for a, b in ribs:
        za = RIM-.02 if a in outer else RIM+.78
        zb = RIM-.02 if b in outer else RIM+.78
        m.beam((*a, za), (*b, zb), .13, STEEL, 3)


def plant(m):
    """Arched exhaust ducts and a round plant well on the north block."""
    x, y = 24, 20
    n = 8 if m.detail else 5
    for i in range(n):
        s = (i-(n-1)/2)*11/(n-1)
        cx, cy = x+s*.36, y+s*.93
        arc = [(cx+4.4*cos(pi*j/6)*.93, cy-4.4*cos(pi*j/6)*.36, DECK+3.1*sin(pi*j/6))
               for j in range(7)]
        m.rail(arc, .34, metal("b4babb"), 5 if m.detail else 3)
    m.box(x, y, DECK, 6, 10, .9, DARK, -.37, bottom=False)
    m.column(31, -17, DECK, 5.2, .95, STEEL, 20 if m.detail else 12, cap=DARK)
    for a, b in circle(31, -17, 2.6, 4, .5):
        m.column(a, b, DECK+.95, 1.15, .45, STEEL, 10 if m.detail else 6, cap=SHADE)


def arcade(m):
    """Glass roof, stacked link bridges and slim screens at each end."""
    north = m.wall((-39.1, -.2), (4, -35.5))
    gap = 7.0
    roof = [north.xy(.3, 0), north.xy(.3, gap-.1), north.xy(54.2, gap-.1), north.xy(54.2, 0)]
    m.prism(roof, CORNICE-.5, CORNICE-.28, clear_glass("9cb8bd"), bottom=True)
    for i in range(10 if m.detail else 4):
        s = 1+53*i/(9 if m.detail else 3)
        north.box(s, CORNICE-.9, .3, gap, .4, BRONZE, gap/2)
    for s in (15, 28, 41):
        for z in (13.5, 21.7) if m.detail else (13.5,):
            north.box(s, z, 3, gap, 7.4 if m.detail else 15.6, glass("52666d"), gap/2, top=BRONZE)
    for s in (.4, 54.1):
        for z in range(11, 33, 3 if m.detail else 6):
            north.box(s, z, .5, gap, .22, BRONZE, gap/2)


def build(m):
    m.prism(SITE, 0, .06, pavers("b3aca0"))
    for key, ring, bays in (("n", NORTH, NORTH_BAYS), ("s", SOUTH, SOUTH_BAYS)):
        m.prism(inset(ring, 1.3), BASE, CORNICE, GLASS, cap=False)
        trim = inset(ring, .14)
        for f in range(4):
            z = BASE+f*BAY
            cap = SOFFIT if f == 3 else BAND
            m.prism(trim, z, z+.72, BAND, cap=cap, bottom=f == 0)
        shopfront(m, ring)
        facade(m, key, ring, bays)
        roof = crown(m, ring)
        holes = []
        if key == "n":
            holes = [Polygon(circle(-3, 9, 14.2, 6, -.69)), Polygon(circle(24, 20, 8.4)),
                     Polygon(circle(31, -17, 6))]
        lattice(m, roof, holes)
    skylight(m, -3, 9)
    plant(m)
    arcade(m)
    # A blank planted edge at the south-east court. Its sculpture is left out.
    for x, y, h in ((17, -57.5, 9.5), (22.5, -59.2, 8.4), (15.8, -63, 8.8)):
        m.tree(x, y, .06, h)
    for x, y in ((7, -51), (30, -57), (-46, 6), (-88, -12), (45, 34), (-24, -20)):
        m.light(x, y, 5, 9, "ffc98a")
