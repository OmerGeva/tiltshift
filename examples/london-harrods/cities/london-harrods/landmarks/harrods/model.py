"""Harrods, the whole store block between Brompton Road, Hans Road, Basil Street
and Hans Crescent. Brompton Road lies on the negative Y side."""
from math import cos, hypot, pi, sin, tau
from shapely.geometry import Polygon, box as area
from shapely.geometry.polygon import orient
from art import (ashlar, circle, glass, metal, rectangle, scale, standing_seam,
                 warm, washed)

# OS OpenMap Local outline, turned so that Brompton Road runs along X.
SITE = [(-60.91, -63.12), (72.66, -63.12), (78.08, -61.24), (53.66, 42.38), (49.61, 49.98),
        (45.58, 55.68), (16.59, 79.36), (11.68, 82.99), (-64.12, 50.38), (-68.07, 47.21),
        (-66.98, 30.66), (-66.99, -1.74)]
PLACE = dict(name="Harrods", at=[-0.1628768584, 51.4991716515], angle=-137.0541,
             group="attraction", view=[6, -10, 12, 17.7, 58, 108], detail=150, replace=[SITE],
             lot=dict(ground=[(-61.8, -64.12), (72.83, -64.12), (79.24, -61.9), (54.6, 42.73),
                              (50.46, 50.5), (46.31, 56.37), (17.2, 80.15), (11.82, 84.13),
                              (-64.64, 51.24), (-69.1, 47.65), (-67.98, 30.69), (-67.99, -1.79)],
                      surface="plaza"))

CLAY = ashlar("c59268")
PALE = ashlar("dab086")
SHADE = ashlar("aa7656")
RUST = ashlar("8b5643")
BRONZE = metal("5b4538")
STONE = metal("3d4043")
PANE = glass("52646b")
SHOP = glass("36454b")
ROOM = warm("7e8a86")
DISPLAY = warm("8d8574")
COPPER = standing_seam("7fa792")
FLAT = ashlar("a39d92")
LEAD = metal("747b7d")
PLANT = metal("8b8780")
AWNING = metal("2d5a3d")
BULB = warm("dfb488")
STRING = washed("e0a56b")
TANK = metal("4a5257")

N1, N2 = (-61.32, -58.94), (-56.7, -63.12)
# Photos show the west tower wrapping its corner, so the body stops inside it.
OUTLINE = [N2, SITE[1], (76.6, -61.6), (77.51, -58.81)] + SITE[3:] + [N1]
MIDDLE = 6.2


def occupied(*key):
    """Same scattered rooms in both levels of detail."""
    h = 17
    for k in key:
        h = (h*131+int(k*10)+71) % 100003
        h = h*h % 100003
    return h % 100


def bulbs(m, a, b, normal, step=1.6):
    """A row of outline lamps. A fine strand stands in for them at a distance."""
    if not m.detail:
        m.wire(a, b, .05, STRING)
        return
    n = max(1, round(hypot(*(q-p for p, q in zip(a, b)))/step))
    x, y = normal
    for i in range(n):
        p = [u+(v-u)*(i+.5)/n for u, v in zip(a, b)]
        m.quad((p[0]+.1*y, p[1]-.1*x, p[2]-.1), (p[0]-.1*y, p[1]+.1*x, p[2]-.1),
               (p[0]-.1*y, p[1]+.1*x, p[2]+.1), (p[0]+.1*y, p[1]-.1*x, p[2]+.1), BULB)


def strand(face, s0, z0, s1, z1, out=.5):
    bulbs(face.model, face.pt(s0, z0, out), face.pt(s1, z1, out), (face.sn, -face.cs))


def ledge(face, s0, s1, z, h, depth, tint, ends=False):
    """Cornice: front, lid and soffit. The wall hides its back."""
    m, a, b = face.model, face.pt, z+h
    m.quad(a(s0, z, depth), a(s1, z, depth), a(s1, b, depth), a(s0, b, depth), tint)
    m.quad(a(s0, b, depth), a(s1, b, depth), a(s1, b), a(s0, b), tint)
    if m.detail:
        m.quad(a(s0, z), a(s1, z), a(s1, z, depth), a(s0, z, depth), tint)
        if ends:
            m.quad(a(s0, z), a(s0, z, depth), a(s0, b, depth), a(s0, b), tint)
            m.quad(a(s1, z, depth), a(s1, z), a(s1, b), a(s1, b, depth), tint)


def pier(face, s, z, w, out, h, tint):
    """Pilaster with two returns near by and one face at a distance."""
    m, a = face.model, face.pt
    face.panel(s, z, w, h, tint, out)
    if m.detail:
        m.quad(a(s-w/2, z), a(s-w/2, z, out), a(s-w/2, z+h, out), a(s-w/2, z+h), tint)
        m.quad(a(s+w/2, z, out), a(s+w/2, z), a(s+w/2, z+h), a(s+w/2, z+h, out), tint)


def sash(face, s, z, w, h, key, tint=PANE, rate=17, sill=True):
    room = occupied(key, s, z) < rate
    if face.model.detail:
        face.panel(s, z-.18, w+.62, h+.5, PALE, .05)
    face.panel(s, z, w, h, ROOM if room else tint, .1)
    if face.model.detail:
        for u in (-w/6, w/6) if w > 2 else (0,):
            face.panel(s+u, z, .13, h, SHADE, .14)
        if sill:
            face.panel(s, z-.45, w+.95, .3, SHADE, .34)
            face.model.quad(face.pt(s-w/2-.48, z-.15, .34), face.pt(s+w/2+.48, z-.15, .34),
                            face.pt(s+w/2+.48, z-.15), face.pt(s-w/2-.48, z-.15), PALE)


def shopfront(face, s, w, key, awning=True):
    """Street bay: display glass, granite pier, scalloped blind and arched showroom."""
    m = face.model
    face.panel(s, .55, w-1.05, 3.1, DISPLAY if occupied(key, s, 1) < 66 else SHOP, .12)
    if awning:
        steps = 4 if m.detail else 2
        half = w/2-.45
        ring = [(1.75*sin(pi*i/2/steps), 2.75+1.65*cos(pi*i/2/steps)) for i in range(steps+1)]
        for (o0, z0), (o1, z1) in zip(ring, ring[1:]):
            m.quad(face.pt(s-half, z1, o1+.1), face.pt(s+half, z1, o1+.1),
                   face.pt(s+half, z0, o0+.1), face.pt(s-half, z0, o0+.1), AWNING)
            if m.detail:
                m.tri(face.pt(s-half, 2.75, .1), face.pt(s-half, z1, o1+.1), face.pt(s-half, z0, o0+.1), AWNING)
                m.tri(face.pt(s+half, 2.75, .1), face.pt(s+half, z0, o0+.1), face.pt(s+half, z1, o1+.1), AWNING)


def showroom(face, s, w, key):
    m = face.model
    pane = ROOM if occupied(key, s, 6) < 38 else PANE
    span, n = w-1.15, 6 if m.detail else 3

    def low_arch(width, base, spring, rise, out, tint):
        face.panel(s, base, width, spring-base, tint, out)
        pts = [face.pt(s+width/2*cos(pi*i/n), spring+rise*sin(pi*i/n), out) for i in range(n+1)]
        for a, b in zip(pts[1:], pts[2:]):
            m.tri(pts[0], a, b, tint)
    if m.detail:
        low_arch(span+.55, 5.45, 7.75, 1.5, .06, PALE)
    low_arch(span, 5.6, 7.7, 1.25, .11, pane)
    if m.detail:
        for u in (-span/4, 0, span/4):
            face.panel(s+u, 5.6, .13, 2.95, BRONZE, .16)
        face.panel(s, 7.62, span, .14, BRONZE, .17)
        for i in range(6):
            a = pi*(i+.5)/6
            p = face.pt(s+(span/2+.3)*cos(a), 7.75+1.5*sin(a), .2)
            bulbs(m, p, (p[0], p[1], p[2]+.01), (face.sn, -face.cs))


def base(m, face, s0, s1, bays, key, arches=True):
    """Two trading floors below the first long cornice."""
    face.panel((s0+s1)/2, 0, s1-s0, 5.15, STONE, .06)
    w = (s1-s0)/bays
    for i in range(bays):
        s = s0+w*(i+.5)
        shopfront(face, s, w, key)
        if arches:
            showroom(face, s, w, key)
    if m.detail:
        ledge(face, s0, s1, 5.05, .35, .4, STONE)
    if arches:
        ledge(face, s0, s1, 9.6, .5, .6, PALE)
        strand(face, s0, 9.85, s1, 9.85, .62)


def upper(m, face, s0, s1, bays, key, floors=3, attic=True, cornice=20.7, pilasters=True):
    """Tall residential floors, pilasters and the crowning windows."""
    w = (s1-s0)/bays
    for i in range(bays):
        s = s0+w*(i+.5)
        for f in range(floors):
            sash(face, s, 11.05+f*3.35, 2.9 if f < 2 else 2.7, 2.15, key)
        if attic:
            sash(face, s, 21.95, 2.5, 1.75, key, sill=False)
    for i in range(bays+1):
        s = min(max(s0+w*i, s0+.45), s1-.45)
        if pilasters:
            pier(face, s, 10.1, .85, .4, cornice-10.1, PALE)
        if pilasters:
            strand(face, s, 10.4, s, cornice, .45)
    ledge(face, s0, s1, cornice, .6, .75, PALE)
    strand(face, s0, cornice+.3, s1, cornice+.3, .78)


def parapet(m, face, s0, s1, z, posts=0):
    ledge(face, s0, s1, z-.45, .45, .5, PALE)
    strand(face, s0, z-.15, s1, z-.15, .53)
    if m.detail:
        for i in range(posts+1):
            face.box(s0+.5+(s1-s0-1)*i/max(posts, 1), z, .7, .7, 1.15, CLAY, -.35)


def dormer(m, face, s, z, key, h=3.3, w=2.8):
    face.box(s, z, w, 2.8, h, CLAY, -1.25, COPPER)
    face.panel(s, z+.65, w-1.25, h-1.35, ROOM if occupied(key, s, z) < 22 else PANE, .22)
    if face.model.detail:
        face.box(s, z+h, w*.72, 1, .75, PALE, -.35)
    strand(face, s-w/2, z+h, s+w/2, z+h, .25)


def pediment(m, face, s, half, z, rise, out, tint=CLAY):
    """Triangular gable with an abstract relief. No lettering or figures."""
    a, b, c = face.pt(s-half, z, out), face.pt(s+half, z, out), face.pt(s, z+rise, out)
    d, e, f = face.pt(s-half, z, -4), face.pt(s+half, z, -4), face.pt(s, z+rise, -4)
    m.tri(a, b, c, tint)
    m.tri(e, d, f, tint)
    m.quad(b, e, f, c, LEAD)
    m.quad(d, a, c, f, LEAD)
    for p, q in ((a, c), (c, b)):
        m.beam(p, q, .3, PALE, 4)
        bulbs(m, tuple(v+(w*.36) for v, w in zip(p, (face.sn, -face.cs, 1))),
              tuple(v+(w*.36) for v, w in zip(q, (face.sn, -face.cs, 1))), (face.sn, -face.cs))
    if m.detail:
        for u, h in ((0, .52), (-.16, .37), (.16, .37), (-.33, .23), (.33, .23), (-.5, .13), (.5, .13)):
            face.box(s+u*half, z+.3, half*.13, .3, rise*h, SHADE, out+.1)


def flag(m, x, y, z, h, tints, turn=.5):
    m.wire((x, y, z), (x, y, z+h), .075, metal("dedbd0"))
    u, v = cos(turn), sin(turn)
    for i, tint in enumerate(tints):
        r0, r1 = 2.7*i/len(tints)+.08, 2.7*(i+1)/len(tints)+.08
        p = [(x+r*u, y+r*v, z+k-.12*r) for r, k in ((r0, h-1.75), (r1, h-1.75), (r1, h-.1), (r0, h-.1))]
        m.quad(*p, tint)
        m.quad(*p[::-1], tint)


def octagon(x, y, r):
    return circle(x, y, r, 8, pi/8)


def ring_strand(m, x, y, r, z, step=1.6):
    ring = octagon(x, y, r)
    for a, b in zip(ring, ring[1:]+ring[:1]):
        mid = (a[0]+b[0])/2-x, (a[1]+b[1])/2-y
        k = hypot(*mid)
        bulbs(m, (*a, z), (*b, z), (mid[0]/k, mid[1]/k), step)


# Massing ---------------------------------------------------------------

def edge(a, b, s0, s1, depth):
    """A range of rooms behind one length of street wall."""
    k = hypot(b[0]-a[0], b[1]-a[1])
    u, v = (b[0]-a[0])/k, (b[1]-a[1])/k

    def at(s, d):
        return a[0]+u*s-v*d, a[1]+v*s+u*d
    return Polygon([at(s0, 0), at(s1, 0), at(s1, depth), at(s0, depth)])


W, S, SE = SITE[2], SITE[3], SITE[7]
E, NE = SITE[8], SITE[11]
PAV_W, PAV_N = area(56.4, -70, 90, -48.4), area(-75, -70, -44.3, -47.6)
RANGES = [
    (PAV_W, 25.2, CLAY), (PAV_N, 25.2, CLAY),
    (area(-44.3, -70, -19.4, -50.2), 24.75, CLAY), (area(31.8, -70, 56.4, -50.2), 24.75, CLAY),
    (area(-19.4, -70, 31.8, -46.2), 25.5, CLAY),
    (edge(W, S, 12, 30.5, 13), 21.3, CLAY), (edge(W, S, 30.5, 46.5, 13.4), 22.4, CLAY),
    (edge(W, S, 46.5, 62.5, 13), 18.1, CLAY), (edge(W, S, 62.5, 79, 12.6), 28.4, CLAY),
    (edge(W, S, 79, 120, 13), 23.5, CLAY),
    (edge(NE, N1, 0, 18, 13), 22.6, CLAY), (edge(NE, N1, 18, 46.6, 13), 21.3, CLAY),
    (edge(SITE[5], SITE[6], -1, 40, 13), 22.7, RUST),
    (edge(SE, E, -5, 90, 13), 22.7, RUST),
    (edge(SITE[9], SITE[10], -5, 17, 13), 22.7, RUST),
    (edge(SITE[10], NE, -1, 33, 13), 22.7, RUST),
]


def masses(m):
    left = Polygon(OUTLINE)
    for shape, top, tint in RANGES:
        part = left.intersection(shape)
        left = left.difference(shape)
        for p in getattr(part, "geoms", [part]):
            if p.area > 1:
                ring = [(round(x, 2), round(y, 2)) for x, y in orient(p).exterior.coords[:-1]]
                m.prism(ring, 0, top, tint, FLAT)
    for p in getattr(left, "geoms", [left]):
        if p.area > 1:
            ring = [(round(x, 2), round(y, 2)) for x, y in orient(p).exterior.coords[:-1]]
            m.prism(ring, 0, 20.6, SHADE, FLAT)


def mansard(m, shape, z, h, k=.8):
    p = orient(Polygon(OUTLINE).intersection(shape).buffer(-1.1, join_style="mitre"))
    ring = list(p.exterior.coords[:-1])
    c = p.centroid
    m.prism(ring, z, z+h, COPPER, FLAT, roof=scale(ring, k, c.x, c.y))


# Streets ---------------------------------------------------------------

def brompton(m):
    face = m.wall((0, -63.12), (100, -63.12))
    for s0, s1, bays, key in ((-56.7, -44.3, 2, 1), (-44.3, -19.4, 4, 2), (31.8, 56.4, 4, 3), (56.4, 68.8, 2, 4)):
        base(m, face, s0, s1, bays, key)
        upper(m, face, s0, s1, bays, key)
        corner = bays == 2
        parapet(m, face, s0, s1, 25.2 if corner else 24.75, bays)
        if corner:
            for i in (0, 1):
                dormer(m, face, s0+(s1-s0)*(.25+.5*i), 25.2, key)
    # The middle nine bays step forward and close in tall round arches.
    front = m.wall((0, -63.85), (100, -63.85))
    m.box(MIDDLE, -63.4, 0, 51.2, .9, 25.5, CLAY)
    base(m, front, -19.4, 31.8, 9, 5)
    w = 51.2/9
    for i in range(9):
        s = -19.4+w*(i+.5)
        for f in range(3):
            sash(front, s, 11.05+f*3.35, 2.8, 2.15, 5)
        front.arch(s, 20.75, 3.5, 3.35, PALE, .05, 8 if m.detail else 4)
        front.arch(s, 20.95, 2.75, 2.75, ROOM if occupied(5, s, 21) < 15 else SHOP, .1, 8 if m.detail else 4)
        if m.detail:
            front.panel(s, 20.95, .13, 2.7, SHADE, .15)
            for j in range(7):
                a = pi*(j+.5)/7
                p = front.pt(s+2*cos(a), 22.5+2*sin(a), .22)
                bulbs(m, p, (p[0], p[1], p[2]+.01), (0, -1))
    for i in range(10):
        s = min(max(-19.4+w*i, -18.9), 31.3)
        pier(front, s, 10.1, .95, .43, 14.75, PALE)
        strand(front, s, 10.4, s, 24.6, .48)
    if m.detail:
        ledge(front, -19.4, 31.8, 20.15, .3, .3, SHADE)
    ledge(front, -19.4, 31.8, 24.85, .65, .85, PALE)
    strand(front, -19.4, 25.2, 31.8, 25.2, .9)
    pediment(m, front, MIDDLE, 9.2, 25.5, 4.4, .3)
    for s in (-17.2, 29.6):
        front.box(s, 25.5, 4, 3, 1.5, CLAY, -1.6)
    # Rooftop flags over the wings and the smaller street flags.
    red, white, blue = metal("b83a37"), metal("e9e4d8"), metal("304d80")
    gold, green = metal("dcae3f"), metal("3d7a56")
    for x, tints in ((-50, (white, red)), (-38, (blue, white, red)), (-31, (red, white)), (-24, (green, white, red)),
                     (37, (gold, red)), (44, (blue, white, red)), (51, (white, blue)), (60, (white, red))):
        flag(m, x, -61, 28 if abs(x) > 55 or x == -50 else 24.7, 7.3, tints)
    if m.detail:
        for s in (-47.5, -38.1, -31.9, -25.6, 38, 44.1, 50.3, 59.4):
            a, b = face.pt(s, 9.9, .6), face.pt(s, 14.2, 4)
            m.wire(a, b, .06, white)
            p = [face.pt(s, 11.9, 2.2), face.pt(s, 14.1, 3.9), face.pt(s+.7, 12.5, 3.9), face.pt(s+.7, 10.3, 2.2)]
            for tint, q in ((blue, p), (red, p[::-1])):
                m.quad(*q, tint)


def north_corner(m):
    face = m.wall(N1, N2)
    s = face.length/2
    base(m, face, 0, face.length, 1, 6)
    # The upright sign keeps its frame and stays blank.
    face.box(s, 10.6, 3.5, .35, 9.6, SHADE, .15)
    face.panel(s, 10.95, 2.9, 8.9, RUST, .36)
    ledge(face, 0, face.length, 20.7, .6, .75, PALE)
    parapet(m, face, 0, face.length, 25.2, 1)
    face.box(s, 22, 2.6, .35, 2.4, PALE, .2)
    for t in (.6, face.length-.6):
        strand(face, t, 10.4, t, 24.8, .4)
    for u in (-1.6, 1.6):
        x, y = face.xy(s+u, -3.4)
        m.box(x, y, 25.2, 1.9, 1.9, 5.6, CLAY, face.angle)
        m.box(x, y, 30.8, 2.3, 2.3, .4, PALE, face.angle)
        strand(face, s+u, 26, s+u, 30.8, -2.35)


def hans_road(m):
    face = m.wall(W, S)
    base(m, face, 4.2, 12, 2, 7)
    upper(m, face, 4.2, 12, 2, 7)
    parapet(m, face, 4.2, 12.6, 25.2, 2)
    dormer(m, face, 8.3, 25.2, 7)
    # Canted window bays beneath attic gables.
    base(m, face, 12.6, 30.5, 3, 8)
    upper(m, face, 12.6, 30.5, 3, 8, attic=False)
    for i in range(3):
        s = 12.6+17.9*(i+.5)/3
        if m.detail:
            for z in (13.6, 16.95):
                ledge(face, s-2, s+2, z, .32, .8, PALE, True)
        dormer(m, face, s, 21.3, 8, 2.9)
    # Former flats entrance.
    base(m, face, 30.5, 46.5, 3, 9)
    upper(m, face, 30.5, 46.5, 3, 9, pilasters=False)
    pediment(m, face, 38.5, 7.4, 22.4, 3.5, .35)
    # Low range with broad bowed windows.
    base(m, face, 46.5, 62.5, 2, 10)
    for i in range(2):
        s = 50.5+8*i
        x, y = face.xy(s, -1.6)
        a = face.angle
        bow = [(x+3.1*cos(a+t), y+3.1*sin(a+t)) for t in (-pi*k/6 for k in range(6, -1, -1))]
        m.prism(bow, 10.1, 17.2, CLAY, LEAD)
        for j, wall in enumerate(m.walls(bow)[1:5]):
            for f in range(2):
                wall.panel(wall.length/2, 10.8+f*3.3, 1.2, 2.2, ROOM if occupied(10, i, j, f) < 17 else PANE, .06)
    parapet(m, face, 46.5, 62.5, 18.1, 4)
    # Coronation Tower and its open steel water tank.
    x, y = face.xy(70.75, .1)
    m.box(x, y, 0, 16.1, 1.1, 28.4, SHADE, face.angle)
    tower = m.wall(face.pt(0, 0, .66)[:2], face.pt(100, 0, .66)[:2])
    tower.panel(70.75, 0, 9.2, 8.7, SHOP, .08)
    if m.detail:
        for u in (-3, 0, 3):
            tower.panel(70.75+u, 0, .22, 8.7, metal("8fb097"), .13)
        tower.panel(70.75, 4.2, 9.2, .3, metal("8fb097"), .14)
    for u in (-5.8, 5.8):
        for v in (-.55, .55) if m.detail else ():
            m.column(*tower.xy(70.75+u+v, .35), .3, .42, 8.6, PALE, 6, cap=False)
    ledge(tower, 62.7, 78.8, 8.9, 1.2, .9, PALE)
    strand(tower, 62.7, 9.9, 78.8, 9.9, .95)
    for u in (-3.6, 0, 3.6):
        sash(tower, 70.75+u, 12.5, 1.9, 3.1, 11)
        tower.arch(70.75+u, 19.2, 2.6, 7.3, PALE, .06, 8 if m.detail else 4)
        tower.arch(70.75+u, 19.4, 1.8, 6.6, SHOP, .12, 8 if m.detail else 4)
    ledge(tower, 64.7, 76.8, 17.7, 1.1, .9, PALE)
    ledge(tower, 62.7, 78.8, 27.9, .5, .4, PALE)
    x, y = face.xy(70.75, -6)
    m.box(x, y, 28.4, 14.2, 9.6, 4.5, TANK, face.angle)
    side = m.walls(rectangle(x, y, 14.2, 9.6, face.angle))
    if m.detail:
        for wall in side:
            n = round(wall.length/2.4)
            for i in range(n+1):
                wall.panel(min(max(wall.length*i/n, .1), wall.length-.1), 28.4, .16, 4.5, metal("2f373b"), .08)
            wall.panel(wall.length/2, 30.5, wall.length, .14, metal("2f373b"), .09)
    for wall in side:
        m.wire(wall.pt(0, 33.9), wall.pt(wall.length, 33.9), .045, LEAD)
    # Regular range back to Basil Street.
    base(m, face, 79, 104.4, 4, 12)
    w = 25.4/4
    for i in range(4):
        for f in range(3):
            sash(face, 79+w*(i+.5), 11.05+f*3.1, 2.9, 2.15, 12)
        sash(face, 79+w*(i+.5), 20.75, 2.9, 1.25, 12, sill=False)
    ledge(face, 79, 104.4, 19.65, .4, .5, PALE)
    parapet(m, face, 79, 104.4, 23.5)
    # Plain masonry folds around the turret above the same granite band.
    for a, b, s0 in ((W, S, 104.4), (S, SITE[4], 0), (SITE[4], SITE[5], 0), (SITE[5], SITE[6], 0)):
        fold = m.wall(a, b)
        s1 = 1.6 if b == SITE[6] else fold.length
        fold.panel((s0+s1)/2, 0, s1-s0, 5.15, STONE, .06)
        if b != SITE[6]:
            for z, h in ((9.6, .5), (19.65, .4)):
                ledge(fold, s0, s1-(.9 if b == SITE[5] else 0), z, h, .5, PALE)


def hans_crescent(m):
    face = m.wall(NE, N1)
    end = face.length
    base(m, face, 0, end, 10, 13)
    upper(m, face, 0, 18, 3, 13)
    pediment(m, face, 9, 6.5, 22.6, 2.9, .3)
    upper(m, face, 18, 46.4, 5, 14, attic=False)
    for i in range(5):
        s = 18+28.4*(i+.5)/5
        if m.detail:
            for z in (13.6, 16.95):
                ledge(face, s-2, s+2, z, .32, .8, PALE, True)
        dormer(m, face, s, 21.3, 14, 2.7)
    upper(m, face, 46.4, end, 2, 15)
    parapet(m, face, 46.4, end, 25.2, 2)
    for i in (0, 1):
        dormer(m, face, 46.4+(end-46.4)*(.25+.5*i), 25.2, 15)


def giant_order(m, a, b, bays, key, s0=0, s1=None):
    """Basil Street rebuilding: metal windows between full-height pilasters."""
    face = m.wall(a, b)
    s1 = s1 or face.length
    base(m, face, s0, s1, bays, key, arches=False)
    w = (s1-s0)/bays
    face.panel((s0+s1)/2, 5.4, s1-s0, 16, BRONZE, .05)
    for i in range(bays):
        s = s0+w*(i+.5)
        for f in range(4):
            z = 5.9+f*3.9
            face.panel(s, z, w-1.75, 2.75, ROOM if occupied(key, s, z) < 17 else PANE, .1)
            if m.detail:
                for u in (-(w-1.75)/6, (w-1.75)/6):
                    face.panel(s+u, z, .11, 2.75, BRONZE, .14)
                face.panel(s, z+1.85, w-1.75, .1, BRONZE, .15)
    for i in range(bays+1):
        s = min(max(s0+w*i, s0+.55), s1-.55)
        third = i % 3 == 0
        pier(face, s, 5.4, 1.5 if third else 1.05, .72, 15.9, ashlar("a7654d") if third else ashlar("bd8a63"))
        if m.detail:
            pier(face, s, 19.6, 1.8 if third else 1.3, .95, 1.7, RUST)
    ledge(face, s0, s1, 21.3, 1.4, 1.35, RUST)
    strand(face, s0, 22.55, s1, 22.55, 1.36)


def basil(m):
    giant_order(m, SITE[5], SITE[6], 6, 16, 1.6)
    giant_order(m, SITE[6], SITE[7], 1, 17)
    giant_order(m, SE, E, 15, 18)
    giant_order(m, E, SITE[9], 1, 19)
    giant_order(m, SITE[9], SITE[10], 3, 20)
    giant_order(m, SITE[10], NE, 7, 21)
    # Set-back attic behind the deep cornice.
    shape = Polygon(OUTLINE).buffer(-2.6, join_style="mitre")
    for cut in (edge(SITE[5], SITE[6], 5, 40, 12.8), edge(SE, E, -5, 82, 12.8),
                area(-75, -1.5, -54, 44)):
        p = shape.intersection(cut)
        shape = shape.difference(cut)
        for q in getattr(p, "geoms", [p]):
            if q.area > 1:
                m.prism([(round(x, 2), round(y, 2)) for x, y in orient(q).exterior.coords[:-1]], 22.7, 25.6, CLAY, FLAT)


# Towers and roof -------------------------------------------------------

def west_tower(m):
    x, y = 73.6, -58.6
    m.prism(octagon(x, y, 5.1), 0, 5.15, STONE)
    m.prism(octagon(x, y, 5), 5.15, 25.2, CLAY)
    outward = [w for w in m.walls(octagon(x, y, 5))
               if w.sn+w.cs > .3]
    for j, wall in enumerate(outward):
        s = wall.length/2
        shopfront(wall, s, wall.length, 22+j, awning=False)
        showroom(wall, s, wall.length, 22+j)
        for f in range(3):
            sash(wall, s, 11.05+f*3.35, 1.9, 2.15, 22+j)
        sash(wall, s, 21.95, 1.8, 1.75, 22+j, sill=False)
        for z in (9.85, 21, 25):
            strand(wall, 0, z, wall.length, z, .5)
        for z, h in ((9.6, .5), (20.7, .6), (24.8, .5)):
            ledge(wall, -.15, wall.length+.15, z, h, .5, PALE)
    # Open upper stage, belvedere and spirelet.
    m.prism(octagon(x, y, 4.35), 25.2, 31.4, CLAY)
    for i, wall in enumerate(m.walls(octagon(x, y, 4.35))):
        sash(wall, wall.length/2, 27, 1.7, 2.5, 30+i, sill=False, rate=40)
    for r, z, h in ((4.8, 25.2, .5), (4.95, 31.4, .7)):
        m.prism(octagon(x, y, r), z, z+h, PALE)
    ring_strand(m, x, y, 5, 31.75)
    m.prism(octagon(x, y, 4.5), 32.1, 33.7, SHADE, roof=octagon(x, y, 2.75))
    m.prism(octagon(x, y, 2.45), 33.7, 37.6, CLAY)
    for wall in m.walls(octagon(x, y, 2.45)):
        wall.panel(wall.length/2, 34.3, .85, 2.6, warm("a57849"), .06)
    m.prism(octagon(x, y, 2.85), 37.6, 38.1, PALE)
    ring_strand(m, x, y, 2.9, 37.85, 1.1)
    m.prism(octagon(x, y, 2.3), 38.1, 39.8, SHADE, roof=octagon(x, y, .95))
    m.prism(octagon(x, y, .8), 39.8, 41, CLAY, roof=octagon(x, y, .55))
    m.column(x, y, 41, .5, 1.2, PALE, 6, 0)
    if m.detail:
        for px, py in octagon(x, y, 4.7):
            m.column(px, py, 32.1, .32, 1.3, PALE, 4, .1)
        for px, py in octagon(x, y, 2.6):
            m.column(px, py, 38.1, .22, .9, PALE, 4, .05)


def south_turret(m):
    x, y = 48.2, 48.4
    m.prism(octagon(x, y, 4.5), 0, 5.15, STONE)
    m.prism(octagon(x, y, 4.4), 5.15, 26.7, CLAY)
    for j, wall in enumerate(m.walls(octagon(x, y, 4.4))):
        s = wall.length/2
        nx, ny = wall.sn, -wall.cs
        if nx*.85+ny*.53 > .3:
            shopfront(wall, s, wall.length, 40+j, awning=False)
            showroom(wall, s, wall.length, 40+j)
            for z in (11.1, 14.6, 18.2):
                sash(wall, s, z, 1.5, 2.4, 40+j)
            for z, h in ((5.1, .3), (9.6, .5), (21.5, .5)):
                ledge(wall, -.1, wall.length+.1, z, h, .4, PALE)
        if nx*.85+ny*.53 > -.8:
            wall.arch(s, 23.2, 1.5, 2.5, SHOP, .06, 6 if m.detail else 3)
    m.prism(octagon(x, y, 4.85), 26.7, 27.3, PALE)
    m.prism(octagon(x, y, 4.4), 27.3, 30, LEAD, roof=octagon(x, y, .5))


def dome(m):
    x, y = MIDDLE, -52.6
    m.prism(octagon(x, y, 9.1), 24, 28.7, CLAY)
    m.prism(octagon(x, y, 9.5), 28.7, 29.3, PALE)
    ring_strand(m, x, y, 9.6, 29.1)
    steps = 7 if m.detail else 4
    prof = [(8.7*cos(pi/2*i/steps*.86), 29.3+11.5*sin(pi/2*i/steps*.86)/sin(pi/2*.86)) for i in range(steps+1)]
    rings = [[(*p, z) for p in octagon(x, y, r)] for r, z in prof]
    for low, high in zip(rings, rings[1:]):
        for i in range(8):
            j = (i+1) % 8
            m.quad(low[i], low[j], high[j], high[i], SHADE)
            if m.detail:
                m.beam(low[i], high[i], .32, PALE, 4)
    for i in range(8):
        a = pi/8+tau*i/8
        out = cos(a), sin(a)
        for low, high in zip(rings, rings[1:]):
            bulbs(m, tuple(v+w*.42 for v, w in zip(low[i], (*out, .3))),
                  tuple(v+w*.42 for v, w in zip(high[i], (*out, .3))), out)
    # Pedimented windows on the drum with round lights above.
    for i in range(8):
        a = tau*i/8
        c, s = cos(a), sin(a)
        wall = m.wall((x+8.75*c+s*2, y+8.75*s-c*2), (x+8.75*c-s*2, y+8.75*s+c*2))
        wall.box(2, 28.4, 3.4, 2.2, 3.9, CLAY, -.7)
        wall.panel(2, 29.5, 2, 1.7, ROOM if i in (1, 4, 6) else PANE, .45)
        half = 2.05
        p, q, t = wall.pt(2-half, 32.3, .5), wall.pt(2+half, 32.3, .5), wall.pt(2, 33.7, .5)
        back = [wall.pt(u, z, -2.4) for u, z in ((2-half, 32.3), (2+half, 32.3), (2, 33.7))]
        m.tri(p, q, t, PALE)
        m.quad(q, back[1], back[2], t, SHADE)
        m.quad(back[0], p, t, back[2], SHADE)
        if m.detail:
            wall.box(2, 35.3, 1.9, 2.2, 1.9, PALE, -2.6)
            wall.panel(2, 35.7, 1, 1, SHOP, -1.42)
    r = prof[-1][0]
    m.cap(octagon(x, y, r), 40.8, PALE)
    m.prism(octagon(x, y, 2.35), 40.8, 41.3, PALE)
    m.prism(octagon(x, y, 1.65), 41.3, 44.5, CLAY)
    for wall in m.walls(octagon(x, y, 1.65)):
        wall.panel(wall.length/2, 41.7, .6, 2.3, warm("9b7046"), .05)
    m.prism(octagon(x, y, 2.05), 44.5, 44.9, PALE)
    ring_strand(m, x, y, 2.1, 44.7, 1)
    m.prism(octagon(x, y, 1.8), 44.9, 46.4, SHADE, roof=octagon(x, y, .45))
    m.column(x, y, 46.4, .32, 1.1, PALE, 6, 0)


def roofscape(m):
    """Principal roof forms. Their exact plan positions are estimates."""
    mansard(m, PAV_W, 25.2, 3)
    mansard(m, PAV_N, 25.2, 3)
    roof = 20.6
    # Long rooflights over the former light wells.
    for x, y, w, d in ((-26, -30, 9, 24), (30, -30, 9, 24), (4, 47, 24, 9)):
        m.box(x, y, roof, w+1.2, d+1.2, .9, PALE)
        a, b = rectangle(x, y, w, d), rectangle(x, y, .2 if w < d else w-3, d-3 if w < d else .2)
        m.prism(a, roof+.9, roof+3.3, glass("80999d"), roof=b)
        if m.detail:
            n = 6
            for i in range(1, n):
                t = i/n-.5
                if w < d:
                    for q in (-1, 1):
                        m.wire((x+q*w/2, y+t*d, roof+.95), (x+q*.1, y+t*(d-3), roof+3.35), .06, LEAD)
                else:
                    for q in (-1, 1):
                        m.wire((x+t*w, y+q*d/2, roof+.95), (x+t*(w-3), y+q*.1, roof+3.35), .06, LEAD)
    # Shallow glass dome over the Hans Crescent escalator hall.
    m.column(-43, -18, roof, 5.6, 1.1, PALE, 20 if m.detail else 10)
    m.dome(-43, -18, roof+1.1, 5.2, 2, glass("8fa8ab"), 20 if m.detail else 10, 3 if m.detail else 2)
    # Low ducts between the plant rooms.
    if m.detail:
        for x, y, w, d in ((19, -8, 1.4, 14), (20.5, 26, 1.4, 8), (-27, 7, 9, 1.2), (-6, -9, 1.4, 11), (13, -33, 18, 1.2)):
            m.box(x, y, roof, w, d, 1.1, metal("9aa1a2"), bottom=False)
    # Plant rooms and air handling.
    for x, y, w, d, h, tint in ((2, -21, 26, 13, 4, PLANT), (36, 8, 16, 21, 3.7, LEAD), (-14, 4, 17, 11, 3.2, PLANT),
                                (14, 9, 13, 16, 4.6, LEAD), (-40, 7, 11, 17, 3.4, PLANT), (24, 34, 15, 9, 3, LEAD)):
        m.box(x, y, roof, w, d, h, tint, bottom=False)
        if m.detail:
            for i in range(3):
                for j in (-.25, .25):
                    px, py = x+w*(i-1)*.3, y+d*j
                    m.box(px, py, roof+h, w*.2, d*.3, 1.1, metal("8f979a"), bottom=False)
                    m.column(px, py, roof+h+1.1, min(w*.08, d*.12), .15, TANK, 8)
    # Fan-shaped glazed pavilion and terrace.
    cx, cy = -34, 47
    m.box(-34, 36, roof, 30, 23, .5, ashlar("a98964"))
    fan = [(cx+r*cos(a), cy+r*sin(a)) for r, a in
           [(17, -pi/2+t) for t in (-.5, -.3, -.1, .1, .3, .5)]+[(6, -pi/2+t) for t in (.5, 0, -.5)]]
    m.prism(fan, roof+.5, roof+4.1, glass("6f8586"), False)
    big = scale(fan, 1.06, cx, cy-11)
    m.prism(big, roof+4.1, roof+4.6, metal("8d6f50"))
    for wall in m.walls(fan)[:5]:
        wall.panel(wall.length/2, roof+.7, wall.length*.34, 2.6, warm("b08b5e"), .05)
        if m.detail:
            m.beam(wall.pt(0, roof+.5, .3), wall.pt(0, roof+4.1, .3), .13, BRONZE, 4)
    # Capped octagonal roof shaft.
    x, y = 25, 48
    m.prism(octagon(x, y, 2.1), roof, 29, SHADE)
    m.prism(octagon(x, y, 2.55), 29, 29.6, PALE)
    m.prism(octagon(x, y, 2), 29.6, 32, TANK)
    if m.detail:
        for u in (-1, 1):
            m.wire((x+u, y, 32), (x+u, y, 34.2), .04, TANK)


def build(m):
    masses(m)
    brompton(m)
    north_corner(m)
    hans_road(m)
    hans_crescent(m)
    basil(m)
    west_tower(m)
    south_turret(m)
    dome(m)
    roofscape(m)
    for a, b, n in ((SITE[0], SITE[1], 9), (W, S, 7), (SITE[5], SITE[6], 2), (SE, E, 5), (E, SITE[10], 1), (NE, N1, 5)):
        wall = m.wall(a, b)
        for i in range(n):
            m.light(*wall.xy(wall.length*(i+.5)/n, 3), 1.2, 6.5, "ffcf92")
