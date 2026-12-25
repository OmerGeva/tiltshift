"""Caltech Hall, the former Millikan Library.

Local metres sit on the survey axes. White window walls face north and south.
Black granite faces east and west, each split by a concave gray granite core.
"""
from math import cos, sin, pi, tau
from zlib import crc32
from art import circle, edges, glass, lit, metal, rectangle, warm, water

PLACE = dict(name="Caltech Hall", at=[-118.12612755, 34.1368641], angle=0,
             group="tower", view=[6, 0, 17, 18.7, 62, -42], detail=52, replace=[])

WHITE = "ece8dd"
SHADE = "d9d4c7"
CONCRETE = "bdb7aa"
GRANITE = "a3a29d"
JOINT = "8a8a87"
BLACK = glass("28333b")
SEAM = "45515a"
LOBBY = "23292d"
PANE = glass("34434c")
ROOM = warm("3f4849")

# Survey extents. Heights are above the ground at the origin.
X0, X1, Y0, Y1 = -11.2, 12.0, -10.5, 11.5
FLOOR, SLAB, STOREY = .43, 5.54, 4.27
DECK, TOP, CROWN = 39.7, 44.3, 44.7
MID = (Y0+Y1)/2
PIER, INSET = .92, .5


def rect(a, b, c, d):
    return [(a, c), (b, c), (b, d), (a, d)]


def upstand(m, ring, inner, z, floor, top, paint, roof):
    """Outer wall, coping, inner face and sunken roof share their edges."""
    m.sides(ring, z, ring, top, paint)
    m.cap(ring, top, paint, [inner[::-1]])
    back = inner[::-1]
    m.sides(back, floor, back, top, SHADE)
    m.cap(inner, floor, roof)


def pane(m, wall, s, z, w, h, paint, out, arched=False):
    """A pane with rounded corners, or a round head for the roof screen."""
    if not m.detail:
        wall.panel(s, z, w, h, paint, out)
        return
    r = w/2 if arched else .24
    shape = [(-w/2, 0), (w/2, 0)] if arched else \
        [(-w/2, r), (-w/2+r*.3, r*.3), (-w/2+r, 0), (w/2-r, 0), (w/2-r*.3, r*.3), (w/2, r)]
    if arched:
        shape += [(r*cos(pi*i/6), h-r+r*sin(pi*i/6)) for i in range(7)]
    else:
        shape += [(w/2, h-r), (w/2-r*.3, h-r*.3), (w/2-r, h), (-w/2+r, h),
                  (-w/2+r*.3, h-r*.3), (-w/2, h-r)]
    p = [wall.pt(s+u, z+v, out) for u, v in shape]
    for i in range(1, len(p)-1):
        m.tri(p[0], p[i], p[i+1], paint)


def window_wall(m, wall, side):
    """Three bays of five windows over three broad arches."""
    n = wall.length
    span = (n-4*PIER)/3
    for i in (1, 2):
        wall.box(PIER/2+i*(span+PIER), FLOOR, PIER, 1.2, TOP-.8-FLOOR, WHITE, -.6, False)
    wall.box(n/2, TOP-.8, n, INSET+.3, .8, WHITE, -(INSET+.3)/2)
    for bay in range(3):
        a = PIER+bay*(span+PIER)
        steps = 8 if m.detail else 5
        def arch(j):
            t = 2*j/steps-1
            return a+span*j/steps, 4.5-1.05*t*t
        for j in range(steps):
            (s, z), (t, w) = arch(j), arch(j+1)
            m.quad(wall.pt(s, z), wall.pt(t, w), wall.pt(t, 6.35), wall.pt(s, 6.35), WHITE)
            m.quad(wall.pt(s, z, -1.2), wall.pt(t, w, -1.2), wall.pt(t, w), wall.pt(s, z), SHADE)
        m.quad(wall.pt(a, 6.35), wall.pt(a+span, 6.35),
               wall.pt(a+span, 6.35, -INSET), wall.pt(a, 6.35, -INSET), WHITE)
        pitch = span/5
        for i in range(1, 5):
            wall.box(a+i*pitch, 6.35, .2, .3, TOP-.8-6.35, WHITE, -INSET+.15, False)
        for i in range(5):
            s = a+(i+.5)*pitch
            for floor in range(8):
                seed = crc32(f"{side}/{bay}/{floor}/{i}".encode()) % 100
                paint = ROOM if seed < 19 else PANE
                pane(m, wall, s, SLAB+1.0+floor*STOREY, .82, 2.4, paint, -INSET+.05)
            pane(m, wall, s, DECK+.35, .82, 3.2, "596063", -INSET+.05, True)


def granite_wall(m, wall, core):
    """Polished granite in a white frame, with a pale band over the entry level."""
    n = wall.length
    side = (n-core)/2-PIER
    wall.box(n/2, TOP-.55, n, .5, .55, WHITE, -.25)
    for a in (PIER, n-PIER-side):
        s = a+side/2
        wall.panel(s, 7, side, TOP-.55-7, BLACK, -.25)
        wall.box(s, 4.35, side, .5, 2.65, WHITE, -.25)
        # The narrow dark slot beside the projecting core.
        near = a+side-.4 if a == PIER else a+.4
        wall.panel(near, 7, .8, TOP-.55-7, LOBBY, -.2)
        if m.detail:
            for i in range(1, 4):
                wall.panel(a+side*i/4, 7, .045, TOP-7.6, SEAM, -.19)
            for i in range(1, 26):
                wall.panel(s, 7+i*1.42, side, .045, SEAM, -.18)


def core(m, sign, x, back, width, sag, floor):
    """The outer face bows inward. Its raised edge hides a sunken roof."""
    steps = 6
    def curve(inset=0):
        return [(sign*(x-inset-sag*(1-(2*i/steps-1)**2)),
                 MID+(2*i/steps-1)*(width/2-inset)) for i in range(steps+1)]
    def ring(inset):
        p = curve(inset)
        q = [(sign*(back+inset), MID+width/2-inset), (sign*(back+inset), MID-width/2+inset)]
        r = p+q
        return r if sign > 0 else r[::-1]
    upstand(m, ring(0), ring(.38), -.2, floor, CROWN, GRANITE, CONCRETE)
    face = curve() if sign > 0 else curve()[::-1]
    pieces = [m.wall(a, b) for a, b in zip(face, face[1:])]
    if m.detail:
        for w in pieces:
            for i in range(1, 31):
                w.panel(w.length/2, .43+i*1.42, w.length, .04, JOINT, .025)
        for w in pieces[1:]:
            w.panel(0, .43, .045, CROWN-.5, JOINT, .035)
    # Perforated vents climb both return walls, one group to a storey.
    for north in (False, True):
        y = MID+(width/2 if north else -width/2)
        a, b = (sign*back, y), (sign*x, y)
        w = m.wall(a, b) if (sign > 0) != north else m.wall(b, a)
        s = w.length-.72 if w.b == b else .72
        for k in range(10):
            z = 1.25+k*STOREY
            w.panel(s, z, .9, 2.55, "b9b8b2", .03)
            if m.detail:
                for i in range(3):
                    for j in range(7):
                        w.panel(s+(i-1)*.27, z+.2+j*.34, .13, .16, "4b5051", .05)
    # Plain cylindrical downlights below the crown wall.
    for i in range(4):
        y = MID+(i-1.5)*width*.265
        u = sign*(x-sag*(1-(2*(y-MID)/width)**2)+.32)
        m.column(u, y, 5.95, .18, 1.25, metal("b9bcbd"), 8 if m.detail else 5)
        m.box(u, y, 5.9, .24, .24, .05, lit("ffd39a"))
        m.light(u+sign*.2, y, 4.2, 2.6, "ffb877")


def roof(m):
    for a, b, c, d, z in ((-.5, 10.4, 6.5, 9.6, 43.35), (-9.4, 10.4, 4.6, 6.5, 43.45),
                          (-6.5, 3, -3.5, 4.6, 43.6), (3, 10.4, -3.5, 4.6, 43.0),
                          (0, 10.4, -5.5, -3.5, 43.4), (-9.4, -8.2, -4, 4.6, 43.05),
                          (-4.6, 0, -8.3, -6.6, 43.2)):
        m.prism(rect(a, b, c, d), DECK, z, "c9c3b5", "d6d0c2")
    if m.detail:
        for x, y, w, d, h in ((-4, 1.6, 2.6, 1.8, .4), (-1, -1.4, 1.4, 1.4, .4), (1.4, 2.4, 1.8, 1, .3)):
            m.box(x, y, 43.6, w, d, h, metal("aeb2b0"), bottom=False)
        for y in (-1.6, .6, 2.8):
            m.box(6.5, y, 43.0, 4.6, .7, .5, metal("dcdedb"), bottom=False)
    # Four corner masts carry an outward arm. The lidar tops set the maximum height.
    steel = metal("8e979b")
    for x, y, top in ((-11.0, 11.1, 48.05), (-11.0, -10.1, 48.15),
                      (11.8, 11.1, 48.05), (11.8, -10.1, 48.05)):
        out = 1 if y > 0 else -1
        m.beam((x, y, TOP), (x, y, 46.6), .07, steel, 4)
        m.beam((x, y, 45.9), (x, y+out*1.1, top), .05, steel, 3)
        m.box(x, y, 45.75, .3, .3, .35, "d8dad7")
    m.beam((-10.5, -.3, TOP-1.2), (-10.5, -.3, 47.7), .06, steel, 4)
    m.beam((-10.6, -3.5, TOP-1.2), (-10.6, -3.5, 46.1), .05, steel, 4)


def tower(m):
    shell = rect(X0+.35, X1-.35, Y0+INSET, Y1-INSET)
    inner = rect(X0+.75, X1-.75, Y0+INSET+.4, Y1-INSET-.4)
    upstand(m, shell, inner, 4.4, DECK, TOP-.02, WHITE, "c5bfb1")
    m.quad(*[(*p, 4.4) for p in shell[::-1]], SHADE)
    for x in (X0+PIER/2, X1-PIER/2):
        for y in (Y0+PIER/2, Y1-PIER/2):
            m.box(x, y, FLOOR, PIER, PIER, TOP-FLOOR, WHITE, bottom=False)
    south, east, north, west = m.walls(rect(X0, X1, Y0, Y1))
    window_wall(m, south, 0)
    window_wall(m, north, 1)
    granite_wall(m, east, 7.8)
    granite_wall(m, west, 9)
    # The enclosed entry sits behind the arcade.
    lobby = rect(-9.7, 10.5, -6.8, 7.8)
    m.prism(lobby, FLOOR, 4.4, glass(LOBBY), cap=False)
    for w in (m.wall(lobby[0], lobby[1]), m.wall(lobby[2], lobby[3])):
        for i in range(6):
            s = 2.4+i*3.08
            w.panel(s, FLOOR+.05, 2.7, 3.1, ROOM if i in (2, 4) else PANE, .05)
        if m.detail:
            for i in range(7):
                w.box(.86+i*3.08, FLOOR, .12, .16, 3.3, metal("a9a69c"), .06)
    core(m, 1, 14.65, 11.7, 7.8, .4, DECK)
    core(m, -1, 15.85, 10.9, 9.0, .55, 43.05)
    roof(m)


def stairs(m, x, y, width, run, sign, low):
    n = 5
    for i in range(n):
        z = FLOOR-(i+1)*(FLOOR-low)/(n+1)
        m.box(x+sign*run*(i+.5)/n, y, low-.4, run/n, width, z-low+.4, CONCRETE, bottom=False)
    if m.detail:
        for side in (-1, 1):
            v = y+side*(width/2-.12)
            m.rail([(x, v, FLOOR+.95), (x+sign*run, v, low+.95)], .035, metal("b4b8b9"), 4)
            for u, z in ((x, FLOOR), (x+sign*run, low)):
                m.beam((u, v, z), (u, v, z+.95), .03, metal("b4b8b9"), 4)


def terrace(m):
    m.prism(rect(-21.5, 12.4, -11.0, 12.3), -1.1, FLOOR, CONCRETE, "cbc5b8")
    m.prism(rect(12.4, 16, -4.4, 5.4), -.4, FLOOR-.01, CONCRETE, "cbc5b8")
    stairs(m, 12.4, 10.6, 3, 2.1, 1, -.15)
    stairs(m, 12.4, -9.3, 3, 2.1, 1, -.15)
    stairs(m, -21.5, -7.6, 2.4, 1.6, -1, -.3)
    for y in (9, 4.8, 0, -4.2):
        m.column(-20.9, y, FLOOR, .8, 1.0, "f0eee7", 14 if m.detail else 8)
        m.ellipsoid(-20.9, y, FLOOR+1.38, 1.05, 1.05, .55, "4d6a3a",
                    10 if m.detail else 6, 5 if m.detail else 4)


def octagon(x, y, apothem):
    return circle(x, y, apothem/cos(pi/8), 8, pi/8)


def pavilion(m):
    x, y = 24.35, .37
    # A shallow flared base above the water.
    base = octagon(x, y, 6.9)
    foot = octagon(x, y, 6.2)
    m.sides(foot, -.1, base, .28, CONCRETE)
    m.prism(base, .28, FLOOR, "c6c1b5")
    m.box(14.6, .5, FLOOR, 7.0, 5, 3.82, LOBBY, top="cfcabd", bottom=False)

    n = 6 if m.detail else 4
    glassline = octagon(x, y, 6.15)
    eave = octagon(x, y, 7.45)
    hub = (x, y, 5.42)
    for k, ((a, b), (c, d)) in enumerate(zip(edges(eave), edges(glassline))):
        def rim(j, lift=0):
            t = j/n
            return (a[0]+(b[0]-a[0])*t, a[1]+(b[1]-a[1])*t, 5.12+.24*sin(pi*t)+lift)
        def head(j):
            t = j/n
            return (c[0]+(d[0]-c[0])*t, c[1]+(d[1]-c[1])*t, 4.15+.42*sin(pi*t))
        for j in range(n):
            m.tri(hub, rim(j), rim(j+1), "f3f1ea")
            m.quad(rim(j, -.24), rim(j+1, -.24), rim(j+1), rim(j), "f5f3ed")
            m.quad(head(j), head(j+1), rim(j+1, -.24), rim(j, -.24), WHITE)
        w = m.wall(c, d)
        if k != 3:  # This side meets the link.
            for i in range(3):
                bay = w.length/3
                paint = ROOM if (k, i) in ((0, 1), (6, 0), (7, 2), (1, 0)) else PANE
                def z(s):
                    return 4.15+.42*sin(pi*s/w.length)
                s, t = i*bay, (i+1)*bay
                m.quad(w.pt(s, FLOOR), w.pt(t, FLOOR), w.pt(t, z(t)), w.pt(s, z(s)), paint)
                if i == 1:
                    q = w.length/2
                    m.tri(w.pt(s, z(s)), w.pt(t, z(t)), w.pt(q, z(q)), paint)
            if m.detail:
                bronze = metal("766b5d")
                for s in (w.length/3, 2*w.length/3):
                    w.box(s, FLOOR, .09, .1, z(s)-FLOOR, bronze, .05, False)
                w.box(w.length/2, 3.05, w.length, .1, .09, bronze, .05)
                w.box(w.length/2, FLOOR, w.length, .12, .1, bronze, .06)
    # Eight outward-leaning white ribs meet the corners of the canopy.
    for i in range(8):
        a = pi/8+tau*i/8
        def foot_at(r, z):
            return [(p, q, z) for p, q in rectangle(x+r*cos(a), y+r*sin(a), .42 if z < 1 else .75, .42, a)]
        low, high = foot_at(6.75, FLOOR), foot_at(7.2, 4.88)
        for j in range(4):
            q = (j+1) % 4
            m.quad(low[j], low[q], high[q], high[j], "f5f3ed")


def pool(m):
    a, b, c, d = 16, 41.2, -6.8, 7.5
    m.quad((a-3.6, c, .17), (b, c, .17), (b, d, .17), (a-3.6, d, .17), water("467174"))
    for y in (c-.2, d+.2):
        m.box((a+b-3.6)/2, y, -.5, b-a+3.6, .4, .8, "bcb6a9", bottom=False)
    # The low arched footbridge closes the near basin.
    n = 8 if m.detail else 4
    def z(j):
        return .2+.25*sin(pi*j/n)
    for j in range(n):
        u, v = c-.4+(d-c+.8)*j/n, c-.4+(d-c+.8)*(j+1)/n
        p, q = z(j), z(j+1)
        m.quad((41, u, p), (45, u, p), (45, v, q), (41, v, q), "cbc5b8")
        for x, r in ((41, -1), (45, 1)):
            e = [(x, u, p-.35), (x, v, q-.35), (x, v, q), (x, u, p)]
            m.quad(*(e if r > 0 else e[::-1]), CONCRETE)


def build(m):
    terrace(m)
    pool(m)
    tower(m)
    pavilion(m)
