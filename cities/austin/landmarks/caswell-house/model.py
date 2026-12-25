"""Caswell House · Austin, Texas."""
from math import cos, pi, sin, sqrt, tau
from art import ashlar, circle, glass, leaf, lit_stone, rectangle, shingle, warm
from details import archway, sash

PLACE = {'name': 'Caswell House',
 'at': [-97.74771269, 30.27897955],
 'angle': -16.51,
 'group': 'attraction',
 'order': 68,
 'view': [0, -0.22, 6.03, 20.28, 51, -53.49],
 'detail': 67,
 'replace': [[0.27, -0.31, 3, 3]],
 'anchor': [6.9, 3.9, 17.58],
 'clear': [[14.63, 7.62, 2.29, 2.61]]}

STONE = ashlar("e6dcc5")
DRESS = "e9e1cf"
TRIM = "f1ead9"
PORCH = lit_stone("eee6d4")
SLATE = shingle("6d7887")
CAPS = "b9bfc0"
ROOFING = "77797a"
RED = "a4573f"


def flowerbed(m,x,y,z,rx,ry,bloom,seed=0,*,mulch="638644",curb="c8ad86"):
    """An oval bed with clusters of color raised above the leaf plane."""
    n=16 if m.detail else 9
    ring=[(x+rx*cos(i*tau/n),y+ry*sin(i*tau/n)) for i in range(n)]
    m.prism(ring,z-.21,z+.19,curb,mulch)
    if m.detail:
        for j in range(min(19,round(rx*ry*2)+2)):
            a=j*2.39996+seed
            r=.85*sqrt((j+1)/(min(19,round(rx*ry*2)+2)))
            u,v=x+r*rx*cos(a),y+r*ry*sin(a)
            w=.24+.16*abs(sin(a*3))
            m.dome(u,v,z+.16,w,.39,leaf(mulch),5,2)
            m.dome(u+w*.13,v,z+.45,w*.8,.22,bloom if j%3 else "ffd889",5,2)


def bay(m, wall, s, z, w, h, lit=False, *, double=False):
    """Pale sash inside the thin red outer frame. Occupied rooms stay fixed."""
    pane = warm("56666a") if lit else glass("3f5158")
    if m.detail:
        edge = min(.155, w*.14)
        wall.panel(s, z, w+2*edge+.13, h+edge+.065, RED, .04)
    sash(wall, s, z, w, h, pane, TRIM, arched=False)
    if m.detail and double:
        wall.panel(s, z+.1, .2, h-.1, TRIM, .165)


def eaves(m, a, b, z, brackets=True, h=.27):
    """Gutter board and the small blocks beneath it, along the roof edge."""
    f = m.wall(a, b)
    f.box(f.length/2, z-h, f.length, .24, h, TRIM, -.12)
    f.box(f.length/2, z-h-.12, f.length, .5, .12, DRESS, -.36)
    if m.detail and brackets:
        n = max(1, round(f.length/.72))
        for i in range(n):
            f.box((i+.5)*f.length/n, z-h-.27, .15, .42, .15, DRESS, -.36)


def gable(m, x, front, back, z, half, rise, wall):
    """Slate pitches ending in a coped stone gable. Front may face either way."""
    way = 1 if front > back else -1
    face = front-way*.38
    for s in (-1, 1):
        m.quad((x, front, z+rise), (x, back, z+rise), (x+s*half, back, z), (x+s*half, front, z), SLATE)
        m.beam((x, front, z+rise-.03), (x+s*half, front, z-.03), .13, TRIM, 4)
    m.tri((x-half+.5, face, z), (x+half-.5, face, z), (x, face, z+rise-.42), wall)
    m.beam((x, front, z+rise), (x, back, z+rise), .1, CAPS, 4)


def pier(m, wall, s, z, h, out=0):
    """Square porch pier in rusticated courses under a flared cap."""
    wall.box(s, z, .4, .4, h, PORCH, out)
    if m.detail:
        n = round((h-.38)/.42)
        step = (h-.38)/n
        for i in range(n):
            wall.box(s, z+i*step+.025, .5, .5, step-.05, PORCH, out)
    wall.box(s, z+h-.36, .58, .58, .15, PORCH, out)
    wall.box(s, z+h-.21, .7, .7, .21, PORCH, out)


def haunch(m, wall, s, way, z, r=.52):
    """Curved corner between a pier and the porch beam."""
    n = 4 if m.detail else 1
    def at(i, d):
        a = pi/2*i/n
        return wall.pt(s+way*r*(1-sin(a)), z-r*(1-cos(a)), d)
    for i in range(n):
        m.tri(wall.pt(s, z, .16), at(i, .16), at(i+1, .16), PORCH)
        m.quad(at(i, .16), at(i+1, .16), at(i+1, -.16), at(i, -.16), PORCH)


def balustrade(m, wall, a, b, z, h=.82):
    s = (a+b)/2
    w = b-a
    wall.box(s, z+.06, w, .22, .13, PORCH)
    wall.box(s, z+h-.13, w, .27, .13, PORCH)
    n = max(2, round(w/(.29 if m.detail else .78)))
    for i in range(n):
        x, y = wall.xy(a+(i+.5)*w/n)
        m.box(x, y, z+.19, .13, .13, h-.32, PORCH, wall.angle, top=False, bottom=False)


def gallery(m, line, edge, z, h, skip=None):
    """One porch storey: piers, rounded openings, dentils, brackets and cornice."""
    walls = [m.wall(a, b) for a, b in zip(line, line[1:])]
    counts = (2, 1, 2)
    beam = z+h
    for k, (f, n) in enumerate(zip(walls, counts)):
        step = f.length/n
        f.box(f.length/2, beam, f.length+.16, .34, .34, PORCH)
        for j in range(n+1):
            if j < n or k == 2:
                pier(m, f, j*step, z, h)
            if j < n:
                haunch(m, f, j*step+.25, 1, beam)
                haunch(m, f, (j+1)*step-.25, -1, beam)
                if (k, j) != skip:
                    balustrade(m, f, j*step+.24, (j+1)*step-.24, z)
        if m.detail:
            f.box(f.length/2, beam+.2, f.length+.2, .1, .07, "cfc5b1", .2)
            n = round(f.length/.52)
            for j in range(n):
                f.box((j+.5)*f.length/n, beam+.29, .15, .46, .13, "cbbda5", .4)
    m.prism(edge, beam+.34, beam+.5, TRIM, bottom=True)


def chimney(m, x, y, z, top, w=.84, d=.84):
    m.box(x, y, z, w, d, top-z-.32, STONE, top=False)
    m.box(x, y, top-.46, w+.22, d+.22, .2, DRESS)
    m.box(x, y, top-.26, w+.06, d+.06, .26, DRESS, top="5c5a57")


def dormer(m):
    """Hipped attic dormer over the entrance, with paired corner colonnettes."""
    y = -1.45
    m.box(4.5, y, 9, 2.4, 3.2, 1.8, DRESS)
    m.box(5.75, y, 8.8, 1.1, 1.7, 2, DRESS)
    f = m.wall((6.3, y-.85), (6.3, y+.85))
    for s in (.47, 1.23):
        bay(m, f, s, 9.45, .52, 1.12, s < 1)
    for side in (-1, 1):
        m.box(6.05, y+side*1.28, 8.7, .74, .74, .86, TRIM)
        for d in (-.18, .18):
            m.column(6.18, y+side*1.28+d, 9.56, .1, 1.2, TRIM, 8 if m.detail else 5, .085)
    m.box(5, y, 10.72, 3.9, 4, .13, DRESS)
    if m.detail:
        g = m.wall((6.95, y-2), (6.95, y+2))
        for i in range(7):
            g.box(.35+i*.55, 10.6, .15, .5, .13, "cbbda5", -.25)
    m.box(5.05, y, 10.85, 4.25, 4.3, .16, TRIM)
    a, b, c, d = [(*p, 11.01) for p in ((2.95, y-2.15), (7.18, y-2.15), (7.18, y+2.15), (2.95, y+2.15))]
    p, q = (2.7, y, 12.58), (5.35, y, 12.58)
    m.quad(a, b, q, p, SLATE)
    m.tri(b, c, q, SLATE)
    m.quad(c, d, p, q, SLATE)
    for u, v in ((p, q), (q, b), (q, c)):
        m.beam(u, v, .09, CAPS, 4)


def turret(m):
    """Round stair tower. The slender cone stands inside a broad cornice ledge."""
    x, y, r = 6.9, 3.9, 2.45
    n = 24
    m.column(x, y, -1.2, r+.1, 2.2, STONE, n, cap=DRESS)
    drum = circle(x, y, r, n, pi/n)
    m.prism(drum, 1, 8.5, STONE, cap=False)
    m.column(x, y, 7.92, r+.05, .34, "c9b79c", n, phase=pi/n)
    m.lathe(x, y, [(r+.03, 8.26), (r+.16, 8.42), (r+.42, 8.62), (r+.42, 8.74),
                   (r+.52, 8.8), (r+.52, 9.02), (r+.38, 9.1), (1.9, 9.14)], TRIM, n)
    m.column(x, y, 9.12, 1.98, 7, SLATE, n, .1)
    m.lathe(x, y, [(.17, 15.72), (.2, 15.95), (.1, 16.12), (.17, 16.3), (.1, 16.45), (.03, 16.92)],
            TRIM, 8 if m.detail else 5)
    # Sides toward the avenue, the northern street and the porch.
    for i, lit in ((2, True), (6, False), (18, False)):
        a, b = drum[i-1], drum[(i+1) % n]
        f = m.wall(a, b)
        for z, h in ((1.75, 2.3), (5.35, 2.05)):
            f.box(f.length/2, z-.12, 1.13, .3, h+.36, DRESS, -.03)
            # The frame clears the curved stone at the outer panes.
            g = m.wall(f.xy(0, .13), f.xy(f.length, .13))
            bay(m, g, g.length/2, z, .72, h, lit and z > 4)


def build(m):
    # Two-storey stone body. The southeast corner is cut back behind the porch.
    m.prism([(-5.3, -6.6), (4.4, -6.6), (6.6, -4.4), (6.6, 4.2), (-5.3, 4.2)], -1.9, 7.9, STONE, cap=False)
    m.prism(rectangle(.65, -1.2, 11.9, 10.8), 7.8, 8.3, STONE, cap=False)
    m.box(-7.7, -4.05, -1.9, 5.6, 5.9, 10.2, STONE, top=False)
    m.box(-2.95, 5.4, -1.9, 4.7, 2.9, 10.2, STONE, top=False)
    m.box(-1.3, -7.6, -1.9, 5.2, 2.7, 10.2, STONE, top=False)
    m.box(-7.75, 1.1, -1.9, 5.1, 4.4, 9.1, STONE, top=ROOFING)

    # Main hip rises to a railed-off flat crest rather than a ridge.
    base = [(-5.9, -7.2), (7.2, -7.2), (7.2, 4.8), (-5.9, 4.8)]
    crest = [(-1.35, -2.6), (2.65, -2.6), (2.65, .2), (-1.35, .2)]
    m.sides(base, 8.3, crest, 12.85, SLATE)
    m.prism(crest, 12.7, 13.8, DRESS, cap=ROOFING)
    for a, b in zip(crest, crest[1:]+crest[:1]):
        f = m.wall(a, b)
        f.box(f.length/2, 13.62, f.length+.2, .26, .22, TRIM)
    for a, b in zip(base, crest):
        # The two western hips emerge above the adjoining wing and gable.
        t = .63 if a[0] < 0 else 0
        m.beam((a[0]+t*(b[0]-a[0]), a[1]+t*(b[1]-a[1]), 8.3+4.55*t), (*b, 12.85), .1, CAPS, 4)
    eaves(m, (7.2, 4.8), (.2, 4.8), 8.32)
    eaves(m, (1.8, -7.2), (7.2, -7.2), 8.32, False)
    eaves(m, (7.2, -7.2), (7.2, 1.5), 8.32, False)

    # West wing: a hip against the main roof.
    a, b, c, d = (-11.05, -7.5, 8.3), (-4, -7.5, 8.3), (-4, -.6, 8.3), (-11.05, -.6, 8.3)
    p, q = (-8.1, -4.05, 11.1), (-3.1, -4.05, 11.1)
    m.quad(a, b, q, p, SLATE)
    m.quad(c, d, p, q, SLATE)
    m.tri(d, a, p, SLATE)
    for u, v in ((a, p), (d, p), (p, q)):
        m.beam(u, v, .1, CAPS, 4)
    eaves(m, (-11.05, -7.5), (-4.4, -7.5), 8.32)
    eaves(m, (-11.05, -.6), (-11.05, -7.5), 8.32)

    # Projecting north and south gables.
    gable(m, -3, 7.2, 1.4, 8.3, 2.95, 2.68, STONE)
    gable(m, -1.35, -9.4, -3.6, 8.3, 3.2, 3.12, STONE)
    for front, x0, x1 in ((7.2, -5.95, -.05), (-9.4, -4.55, 1.85)):
        # Side eaves, with short returns at the foot of each gable.
        s = 1 if front > 0 else -1
        inner = 4.8 if s > 0 else -7.2
        ends = ((x0, inner), (x0, front)), ((x1, front), (x1, inner))
        for u, v in ends:
            eaves(m, *((u, v) if s < 0 else (v, u)), 8.32, False)
        for x in (x0+.42, x1-.42):
            m.box(x, front-s*.26, 7.92, .84, .52, .38, TRIM)

    # Northwest service roofs: a cornice around two raised flat decks.
    for x, y, w, d in ((-10.4, 1.25, .75, 5), (-8, 3.45, 5.5, .75)):
        m.box(x, y, 7.72, w, d, .34, TRIM)
    m.box(-7.98, .7, 7.1, 2.45, 2.8, 1.8, ROOFING, top="8a8a87")
    m.box(-7.98, .7, 8.82, 2.6, 2.95, .13, DRESS, top="8a8a87")
    m.box(-4.8, 1.75, 8, 2.8, 2.1, 2.8, SLATE)
    m.box(-4.8, 1.75, 10.76, 2.95, 2.25, .16, DRESS, top="85807a")

    for x, y, z, top in ((4.1, 4.25, -1, 11.7), (-5.35, 3.45, 6, 12.45), (-9.75, -3.25, 8.5, 11.5),
                         (-3.75, -5.1, 8.5, 12.88), (3.6, -6.75, 7.6, 13.38)):
        chimney(m, x, y, z, top)
    dormer(m)
    turret(m)

    # South front, from the west wing to the gabled dining bay.
    f = m.wall((-10.5, -7), (-3.9, -7))
    for s, lit in ((2.1, False), (4.9, True)):
        bay(m, f, s, 1.75, .82, 2.25, lit)
        bay(m, f, s, 5.3, .82, 2.05)
    f = m.wall((-3.9, -8.95), (1.3, -8.95))
    bay(m, f, 3.1, 5.3, 1.05, 2.05, True)
    f.arch(3.1, 2.35, 2, 1.12, TRIM, .06, 14 if m.detail else 6)
    f.arch(3.1, 2.44, 1.78, .95, glass("6a5a55"), .11, 14 if m.detail else 6)
    if m.detail:
        archway(f, 3.1, 2.47, 1, .34, .1, DRESS, TRIM, .13, 11)
        for a in (.25, .5, .75):
            m.beam(f.pt(3.1, 2.46, .14), f.pt(3.1+.86*cos(pi*a), 2.46+.86*sin(pi*a), .14), .025, TRIM, 4)
        f.box(3.1, 2.2, 2.4, .3, .16, DRESS, .05)
    f = m.wall((-3.95, -9.02), (1.25, -9.02))
    bay(m, f, 2.6, 8.75, .7, 1.15)
    # Remaining sides follow the same upright sash rhythm.
    f = m.wall((-10.5, 3.3), (-10.5, -7))
    for i, s in enumerate((2.2, 5.6, 8.8)):
        bay(m, f, s, 1.75, .95, 2.2, i == 2)
        bay(m, f, s, 5.2, .95, 1.95, i == 1)
    f = m.wall((-.6, 6.85), (-5.3, 6.85))
    for i, s in enumerate((1.35, 3.35)):
        bay(m, f, s, 1.75, 1, 2.3, i == 0)
        bay(m, f, s, 5.3, 1, 2.05)
    bay(m, f, 2.4, 8.7, .7, 1.05, True)
    f = m.wall((-5.3, 3.3), (-10.3, 3.3))
    for i, s in enumerate((1.5, 3.6)):
        bay(m, f, s, 1.75, .85, 2.1)
        bay(m, f, s, 5.2, .85, 1.9, i == 1)
    f = m.wall((3.5, 4.2), (-.6, 4.2))
    for i, s in enumerate((1, 2.9)):
        bay(m, f, s, 1.75, .95, 2.3, i == 1)
        bay(m, f, s, 5.3, .95, 2.05)

    # Rooms behind the porch.
    f = m.wall((1.3, -6.6), (4.4, -6.6))
    bay(m, f, 1.55, 1.6, 1.1, 2.4)
    bay(m, f, 1.55, 5.15, 1.05, 2.05, True)
    f = m.wall((4.4, -6.6), (6.6, -4.4))
    bay(m, f, f.length/2, 1.6, 1.25, 2.4, True)
    bay(m, f, f.length/2, 5.02, 1.3, 2.15, double=True)
    f = m.wall((6.6, -4.4), (6.6, 1.5))
    for s, lit in ((.85, False), (2.1, True)):
        bay(m, f, s, 1.6, .92, 2.4, lit)
        bay(m, f, s, 5.15, .92, 2)
    bay(m, f, 3.45, 5.15, .72, 2)
    bay(m, f, 4.75, 5.02, 1.2, 2.15, True, double=True)
    # Paneled front door, transom and flanking lights.
    f.panel(4.05, 1.25, 1.9, 2.85, TRIM, .05)
    f.panel(4.05, 1.25, 1, 2.2, "70402f", .1)
    f.panel(4.05, 3.52, 1.66, .42, warm("8a7a5c"), .1)
    for s in (3.34, 4.76):
        f.panel(s, 1.9, .24, 1.5, warm("8a7a5c"), .1)

    # Two-level wraparound porch. Pale piers and turned rails on every open side.
    line = [(1.55, -9.31), (6.16, -9.31), (9.85, -6.15), (9.85, 1.5)]
    edge = [(1.2, -10.06), (6.44, -10.06), (10.6, -6.5), (10.6, 2.15), (6.4, 2.15),
            (6.4, -4.4), (4.4, -6.4), (1.2, -6.4)]
    plinth = [(1.25, -9.64), (6.28, -9.64), (10.18, -6.3), (10.18, 1.85), (6.4, 1.85),
              (6.4, -4.4), (4.4, -6.4), (1.25, -6.4)]
    m.prism(plinth, -1.2, 1.12, STONE, cap=False)
    m.prism(plinth, 1.12, 1.25, DRESS, cap="cfc4ae")
    gallery(m, line, edge, 1.25, 3.25, skip=(2, 1))
    gallery(m, line, edge, 5, 2.35)
    m.cap(edge, 7.87, SLATE)
    # Front steps between low stone cheeks.
    for i in range(6):
        m.box(10.32+i*.33, -.42, -.4, .34, 2.5, 1.5-.155*i, STONE, top=DRESS)
    for y in (-1.95, 1.11):
        m.box(10.75, y, -.6, 1.15, .5, 1.95, STONE, top=DRESS)
    m.light(8.6, -.4, 3.9, 4.2, "ffcc89", True)
    m.light(8.81, 6.44, 2.5, 4.13, "ffd597")
    with m.drape():
        if m.detail:
            for u, v, rx, ry in [(4.1, -11.1, 2.6, .72), (4.03, 8.13, 3.08, 1.19), (-3, 9.34, 3.17, .79)]:
                flowerbed(m, u, v, .18, rx, ry, "bb6257", int(u*3))
