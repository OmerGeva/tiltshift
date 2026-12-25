"""St. Thomas Cathedral, Fort, Mumbai. West tower, castellated nave, buttressed chancel."""
from math import cos, pi, sin, sqrt, tau
from art import ashlar, glass, metal, rectangle, warm


PLACE = dict(name="St. Thomas Cathedral", at=[72.83372283, 18.93186737],
             group="attraction", angle=-.96, view=[-2, 0, 15, 19.15, 58, 140],
             detail=60,
             replace=[[-28.5, -11.8, 19.6, 11.8], [19.6, -9.2, 32.1, 9.2]],
             lot=dict(ground=[-33.8, -12.8, 33.3, 12.8], surface="plaza"))

STUCCO = "f1ebdc"
SHADE = "d9d1be"
REVEAL = "c9c1ae"
GOLD = "d6ac4b"
BASALT = ashlar("67645f")
STONE = ashlar("d8c49d")
STONE_TRIM = ashlar("e4d5b4")
WEATHERED = ashlar("a3937a")
TILE = "a4604b"
RIDGE = "874b3c"
TIMBER = "70392a"
SLAT = "8a4a36"
LEAD = "8f8d86"
ROOF = "a9a59a"
PANE = glass("38404a")
GLOW = warm("6b6057")
IRON = metal("55534f")

W, E = -27.4, 19.6          # nave body
SIDE = 11.25                # aisle wall, buttresses reach 11.8
TX, TW = -24.2, 8.6         # tower centre and width
AX, R = 27.2, 4.9           # apse centre and radius
EAVE, TOP = 13.5, 17.2


def slab(m, pts, tint):
    """Close a thin panel between two matching 3D loops."""
    left, right = pts
    n = len(left)
    for i in range(1, n-1):
        m.tri(left[0], left[i], left[i+1], tint)
        m.tri(right[0], right[i+1], right[i], tint)
    for i in range(n):
        j = (i+1) % n
        m.quad(left[j], left[i], right[i], right[j], tint)


def pointed(w, h, n):
    """Equilateral pointed arch, counterclockwise from the lower right."""
    spring = h-w*sqrt(3)/2
    right = [(-w/2+w*cos(pi/3*i/n), spring+w*sin(pi/3*i/n)) for i in range(n+1)]
    return [(w/2, 0)]+right+[(-s, z) for s, z in right[-2::-1]]+[(-w/2, 0)]


def lancet(m, face, s, z, w, h, tint, out, n=None):
    path = pointed(w, h, n or (5 if m.detail else 2))
    mid = face.pt(s, z+h*.45, out)
    for (a, b), (c, d) in zip(path, path[1:]+path[:1]):
        m.tri(mid, face.pt(s+a, z+b, out), face.pt(s+c, z+d, out), tint)


def disc(m, face, s, z, r, tint, out, n):
    for i in range(n):
        a, b = tau*i/n, tau*(i+1)/n
        m.tri(face.pt(s, z, out), face.pt(s+r*cos(a), z+r*sin(a), out),
              face.pt(s+r*cos(b), z+r*sin(b), out), tint)


def band(m, x, y, z, w, d, h, tint=GOLD):
    """Gilded fascia with a pale weathering on top."""
    m.box(x, y, z, w, d, h, tint, top=STUCCO)


def merlons(m, face, z, pitch, size, h, depth=.42, margin=0.):
    n = max(2, round((face.length-2*margin)/pitch))
    for i in range(n):
        s = margin+(face.length-2*margin)*(i+.5)/n
        x, y = face.xy(s, -depth/2)
        m.box(x, y, z, size, depth, h, STUCCO, face.angle, bottom=False)


def shutter(m, face, s, z, w, h, lit=False, out=.07):
    """Round-headed louvred timber opening with a small glazed head."""
    n = 10 if m.detail else 5
    face.arch(s, z, w, h, TIMBER, out, n)
    face.arch(s, z+h-w*.5-.35, w-.5, w*.5+.1, GLOW if lit else PANE, out+.05, n)
    if m.detail:
        face.box(s, z-.22, w+.5, .3, .22, SHADE, .1)
        for t in (-w*.24, w*.24):
            for k in range(3):
                zz = z+.2+k*(h-w*.5-.75)/3
                face.panel(s+t, zz, w*.38, (h-w*.5-.75)/3-.18, SLAT, out+.05)
        face.panel(s, z, .09, h-w*.5-.4, "4f281e", out+.09)


def spire(m, x, y, z, half, shaft, tip):
    """Square pinnacle: shaft, gilded gablets, tapering cap and finial."""
    m.box(x, y, z, 2*half, 2*half, shaft, STUCCO, top=False, bottom=False)
    m.box(x, y, z+shaft, 2*half+.24, 2*half+.24, .34, GOLD)
    m.prism(rectangle(x, y, 2*half*.92, 2*half*.92), z+shaft+.34, tip-.12, STUCCO, cap=False,
            roof=rectangle(x, y, .12, .12))
    if m.detail:
        for face in m.walls(rectangle(x, y, 2*half+.24, 2*half+.24)):
            c, q = face.length/2, z+shaft+.3
            m.tri(face.pt(0, q, .02), face.pt(2*c, q, .02), face.pt(c, q+.62, -.12), GOLD)
        m.column(x, y, tip-.5, .16, .14, GOLD, 6)
        m.column(x, y, tip-.16, .07, .16, GOLD, 5)


def nave(m):
    m.box((W+E)/2, 0, 0, E-W, 2*SIDE, 9.45, STUCCO, top=ROOF, bottom=False)
    # Clerestory block with the flat roof behind a plain parapet.
    x0 = TX+TW/2
    m.box((x0+E)/2, 0, 9.4, E-x0, 12.8, 3.05, SHADE, top=False, bottom=False)
    m.box((x0+E)/2, 0, 12.45, E-x0, 13.1, .5, STUCCO, top=ROOF)
    for side in (-1, 1):
        wall = m.wall((W, -SIDE), (E, -SIDE)) if side < 0 else m.wall((E, SIDE), (W, SIDE))
        clear = m.wall((x0, -6.4), (E, -6.4)) if side < 0 else m.wall((E, 6.4), (x0, 6.4))
        for i in range(8):
            face_s = clear.length*(i+.5)/8
            clear.panel(face_s, 10.5, 3.1, 1.45, WEATHERED, .06)
            if m.detail:
                for t in (-.8, .8):
                    clear.panel(face_s+t, 10.62, 1.1, 1.18, PANE, .11)
        for i in range(7):
            s = wall.length*(i+.5)/7
            west = i if side < 0 else 6-i
            door = west == 2
            shutter(m, wall, s, .15 if door else 1.05, 2.75, 5.3 if door else 5.55,
                    lit=(west*3+side) % 7 in (1, 5))
            wall.box(s, 7.25, 3.7, .32, .3, GOLD, .12)
        for i in range(8):
            s = min(max(wall.length*i/7, .55), wall.length-.55)
            wall.box(s, 0, 1.1, .56, 7.5, STUCCO, .27)
            if m.detail:
                a, b = wall.pt(s-.55, 7.5, .55), wall.pt(s+.55, 7.5, .55)
                m.quad(a, b, wall.pt(s+.55, 8.3, .01), wall.pt(s-.55, 8.3, .01), STUCCO)
                wall.box(s, 0, 1.24, .62, .55, SHADE, .31)
        wall.box(wall.length/2, 8.62, wall.length+.36, .36, .28, GOLD, .16)
        merlons(m, wall, 9.45, 1.72, .98, .72)
    ends = [(m.wall((E, -SIDE), (E, -5.1)), -1), (m.wall((E, 5.1), (E, SIDE)), 1),
            (m.wall((W, SIDE), (W, TW/2)), 1), (m.wall((W, -TW/2), (W, -SIDE)), -1)]
    for i, (wall, _) in enumerate(ends):
        c = wall.length/2
        shutter(m, wall, c, .75, 2.9 if i > 1 else 2.2, 6., lit=i == 2)
        wall.box(c, 7.2, 4.1, .34, .32, GOLD, .12)
        wall.box(c, 8.62, wall.length, .36, .28, GOLD, .16)
        merlons(m, wall, 9.45, 1.6, .95, .72)
    # Splayed corner buttresses on the west front.
    for side in (-1, 1):
        foot = [(W, side*SIDE), (W+1.5, side*SIDE), (W+1.5, side*12.55), (W, side*12.55)]
        head = [(W, side*SIDE), (W+1.5, side*SIDE), (W+1.5, side*11.5), (W, side*11.5)]
        if side < 0:
            foot, head = foot[::-1], head[::-1]
        m.prism(foot, 0, 8.4, STUCCO, roof=head)
    # Louvred plant screen and low, ballasted solar rows on the nave roof.
    m.box(3.5, .6, 12.95, 5.8, 3.4, 1.65, LEAD, top="77756f", bottom=False)
    if m.detail:
        for face in m.walls(rectangle(3.5, .6, 5.8, 3.4)):
            for i in range(round(face.length/.58)):
                face.panel(.3+i*.58, 13.05, .2, 1.45, "5f5e5a", .03)
    for i in range(5):
        x = -15.5+i*2.4
        a, b = 3.9, -3.9
        m.quad((x-.75, a, 13.12), (x-.75, b, 13.12), (x+.75, b, 13.48), (x+.75, a, 13.48),
               glass("343a45"))
        if m.detail:
            m.quad((x+.75, b, 12.96), (x+.75, a, 12.96), (x+.75, a, 13.48), (x+.75, b, 13.48), LEAD)


def rose(m, face, s, z, lit):
    n = 28 if m.detail else 12
    disc(m, face, s, z, 1.95, GOLD, .05, n)
    disc(m, face, s, z, 1.76, REVEAL, .10, n)
    disc(m, face, s, z-.08, 1.38, PANE, .15, n)
    if lit:
        for k in (1, 4, 6, 9):
            a = tau*(k+.5)/12
            p = face.pt
            m.tri(p(s, z-.08, .19), p(s+1.3*cos(a-.24), z-.08+1.3*sin(a-.24), .19),
                  p(s+1.3*cos(a+.24), z-.08+1.3*sin(a+.24), .19), GLOW)
    if m.detail:
        for i in range(12):
            a = tau*i/12
            m.beam(face.pt(s+.25*cos(a), z-.08+.25*sin(a), .2),
                   face.pt(s+1.36*cos(a), z-.08+1.36*sin(a), .2), .045, TIMBER, 4)
        for r in (.3, .92):
            ring = [face.pt(s+r*cos(tau*i/12), z-.08+r*sin(tau*i/12), .2) for i in range(12)]
            m.rail(ring, .05, TIMBER, 4, True)


def belfry(m, face, s, z, w, h, lit=False):
    lancet(m, face, s, z, w+.95, h+.95, GOLD, .05)
    lancet(m, face, s, z-.02, w+.55, h+.52, REVEAL, .10)
    lancet(m, face, s, z+.1, w, h, PANE, .15)
    if lit:
        lancet(m, face, s, z+.1, w, h, GLOW, .19)
    # Ogee point above the gilded hood.
    q = z+h+.8
    m.tri(face.pt(s-.32, q, .08), face.pt(s+.32, q, .08), face.pt(s, q+1.05, .08), GOLD)
    if m.detail:
        x, y = face.xy(s, .1)
        m.column(x, y, q+.65, .17, .18, GOLD, 6)
        for t in (-w/6, w/6):
            face.panel(s+t, z+.1, .08, h*.78, TIMBER, .22)
        for k in range(1, 5):
            face.panel(s, z+.1+k*h*.15, w-.05, .07, TIMBER, .21)
        for side in (-1, 1):
            face.box(s+side*(w/2+.5), z+h*.45, .42, .26, .3, GOLD, .14)


def corners(half, size):
    k = half-size/2
    return [(TX+a*k, b*k) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))]


def frame(m, face, s, z, w, h):
    """Gilded inset moulding on a tower corner pilaster."""
    for t in (-w/2, w/2):
        face.panel(s+t, z, .11, h, GOLD, .05)
    face.panel(s, z+h-.11, w, .11, GOLD, .055)


def tower(m):
    core = TW-.5
    m.box(TX, 0, 0, core, core, 28.8, STUCCO, top=ROOF, bottom=False)
    for x, y in corners(TW/2, 1.75):
        m.box(x, y, 0, 1.95, 1.95, 9.9, BASALT, top=False, bottom=False)
        m.box(x, y, 10.6, 1.75, 1.75, 18.2, STUCCO, top=False, bottom=False)
        m.box(x, y, 9.9, 2.3, 2.3, .75, GOLD, top=STUCCO)
    band(m, TX, 0, 10.05, TW-.12, TW-.12, .5)
    for z, over, h in ((18.5, .75, .34), (28.55, .7, .36)):
        band(m, TX, 0, z-.32, TW+over*.45, TW+over*.45, .32, STUCCO)
        band(m, TX, 0, z, TW+over, TW+over, h)
    ring = rectangle(TX, 0, core, core)
    outer = m.walls(rectangle(TX, 0, TW, TW))
    for j, face in enumerate(m.walls(ring)):
        c = face.length/2
        rose(m, face, c, 14.35, j in (0, 3))
        belfry(m, face, c, 20.3, 2.05, 5.2, j in (2, 3))
        if m.detail:
            for z in (17.75, 27.8):
                for i in range(13):
                    face.box(c-2.4+i*.4, z, .17, .16, .38, GOLD if z > 20 else SHADE, .08)
        for s in (.875, TW-.875):
            if m.detail:
                frame(m, outer[j], s, 11.1, 1.02, 6.7)
                frame(m, outer[j], s, 19.3, 1.02, 8.6)
    # West door surround above the porch.
    west = m.wall((TX-core/2, core/2), (TX-core/2, -core/2))
    west.box(core/2, 6.85, 5.1, .5, .75, GOLD, .22)
    west.arch(core/2, 0, 2.7, 3.7, TIMBER, .08, 8)
    # Parapet and four outer pinnacles.
    for face in outer:
        x, y = face.xy(TW/2, -.2)
        m.box(x, y, 28.91, TW, .36, .5, STUCCO, face.angle, bottom=False)
        merlons(m, face, 29.41, 1.05, .62, .48, .36, 1.2)
    for x, y in corners(TW/2, 1.25):
        spire(m, x, y, 28.9, .52, 2.35, 34.1)
    lantern(m)


def lantern(m):
    w = 4.6
    m.box(TX, 0, 28.8, w, w, 10.2, STUCCO, top=ROOF, bottom=False)
    band(m, TX, 0, 32.35, w+.95, w+.95, .34)
    faces = m.walls(rectangle(TX, 0, w, w))
    for j, face in enumerate(faces):
        c = w/2
        if m.detail:
            face.clock(c, 30.85, 1.02, .1, face="f4f0e4", hour=10, minute=10)
        else:
            disc(m, face, c, 30.85, 1.08, "4c5057", .06, 10)
            disc(m, face, c, 30.85, .92, "f4f0e4", .11, 10)
        belfry(m, face, c, 33.05, 1.05, 2.55)
        # Pierced gilded parapet.
        face.panel(c, 37.95, w-.7, .95, GOLD, .06)
        if m.detail:
            for i in range(4):
                s = .85+i*.97
                for a, b in ((-.4, .4), (.4, -.4)):
                    m.beam(face.pt(s+a, 38.08, .13), face.pt(s+b, 38.78, .13), .06, STUCCO, 4)
            for z in (37.84, 38.86):
                face.box(c, z, w-.6, .2, .12, GOLD, .1)
        merlons(m, face, 39., .92, .52, .5, .3, .5)
    for x, y in corners(w/2+.18, 1.0):
        m.box(x, y, 28.8, 1., 1., 11.1, STUCCO, top=False, bottom=False)
        spire(m, x, y, 39.9, .5, .25, 44.5)
    m.column(TX, 0, 39., .1, 9.4, IRON, 6, .05)
    m.box(TX, 0, 46.2, .13, 1.35, .13, "eee9dc")
    if m.detail:
        for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1)):
            m.wire((TX+a*1.9, b*1.9, 39.6), (TX, 0, 45.6), .025, IRON)


def porch(m):
    x0, x1, y = -33.2, TX-TW/2-.1, 3.35
    eave, top = 3.75, 5.75
    for px in (x0+.4, x0+2.2):
        for py in (-2.8, 2.8):
            m.box(px, py, 0, .26, .26, eave, TIMBER, top=False, bottom=False)
    a, b, c, d = (x0, -y), (x1, -y), (x1, y), (x0, y)
    r0, r1 = (x0+2.5, 0, top), (x1, 0, top)
    m.quad((*a, eave), (*b, eave), r1, r0, TILE)
    m.quad((*c, eave), (*d, eave), r0, r1, TILE)
    m.tri((*d, eave), (*a, eave), r0, TILE)
    m.cap([a, d, c, b], eave-.02, "5a3328")
    for p, q in ((a, b), (c, d), (d, a)):
        m.beam((*p, eave), (*q, eave), .11, TIMBER, 4)
    if m.detail:
        m.beam(r0, r1, .13, RIDGE, 5)
        for p in (a, d):
            m.beam((*p, eave), r0, .11, RIDGE, 5)
        for s in (-1, 1):
            m.box((x0+x1)/2, s*2.8, 0, x1-x0-1.2, .18, .75, SHADE)
    m.light(x0+2.2, 0, 3.2, 5.5, "ffc583")


def fly(m, x, side):
    """Pier with a gabled cap and a half arch carrying thrust to the chancel."""
    y, t = side*8.35, .5
    m.box(x, y, 0, 1.3, 1.65, 7.4, WEATHERED, top=False, bottom=False)
    m.box(x, y, 0, 1.6, 2.0, 1.1, WEATHERED, bottom=False)
    m.box(x, y, 7.4, 1.5, 1.85, .28, STONE_TRIM)
    m.box(x, y, 7.68, 1.15, 1.35, 1.5, STONE, top=False, bottom=False)
    # Gable faces outward and sheds rain to both sides.
    for dx in (-1, 1):
        p = [(x+dx*.75, y-.85, 9.05), (x+dx*.75, y+.85, 9.05), (x, y+.85, 10.35), (x, y-.85, 10.35)]
        m.quad(*(p if dx > 0 else p[::-1]), WEATHERED)
    for dy in (-1, 1):
        g = [(x-.72, y+dy*.72, 9.05), (x+.72, y+dy*.72, 9.05), (x, y+dy*.72, 10.3)]
        m.tri(*(g if dy < 0 else (g[1], g[0], g[2])), STONE)
    inner, outer = side*(R-.05), side*7.6
    steps = 6 if m.detail else 3
    arch = [(outer+(inner-outer)*(1-cos(pi/2*i/steps)), 3.4+4.1*sin(pi/2*i/steps))
            for i in range(steps+1)]
    for (ya, za), (yb, zb) in zip(arch, arch[1:]):
        def head(yy): return 7.35+1.55*(yy-outer)/(inner-outer)
        loop = [(ya, za), (yb, zb), (yb, head(yb)), (ya, head(ya))]
        if side < 0:
            loop = loop[::-1]
        slab(m, ([(x+t, p, q) for p, q in loop[::-1]], [(x-t, p, q) for p, q in loop[::-1]]), WEATHERED)
    if m.detail:
        m.box(x, y, 10.2, .13, .13, .75, STONE_TRIM)
        m.box(x, y, 10.55, .13, .46, .13, STONE_TRIM)
        face = m.wall((x-.575, y-.675), (x+.575, y-.675)) if side < 0 else \
            m.wall((x+.575, y+.675), (x-.575, y+.675))
        lancet(m, face, .575, 7.8, .5, 1.15, WEATHERED, .04, 3)


def chancel(m):
    n = 12
    arc = [(AX+R*cos(-pi/2+pi*i/n), R*sin(-pi/2+pi*i/n)) for i in range(n+1)]
    ring = [(E-.1, -R)]+arc+[(E-.1, R)]
    def grow(k): return [(E-.1, -R-k)]+[(AX+(x-AX)*(R+k)/R, y*(R+k)/R) for x, y in arc]+[(E-.1, R+k)]
    m.prism(ring, 0, EAVE, STONE, cap=False)
    m.prism(grow(.22), 0, 1.0, STONE_TRIM)
    m.prism(grow(.16), 7.95, 8.25, STONE_TRIM, bottom=True)
    m.prism(grow(.14), 12.55, 12.8, STONE_TRIM, bottom=True)
    m.prism(grow(.34), EAVE-.4, EAVE, STONE_TRIM, bottom=True)
    if m.detail:
        for face in m.walls(grow(.14))[:-1]:
            k = max(2, round(face.length/.43))
            for i in range(k):
                face.box(face.length*(i+.5)/k, 12.8, .2, .18, .3, STONE_TRIM, .08)
    # Clay tile roof, gabled against the nave and conical over the apse.
    eaves, apex, back = grow(.12), (AX, 0, TOP), (E-.1, 0, TOP)
    z = EAVE+.03
    m.quad((*eaves[0], z), (*eaves[1], z), apex, back, TILE)
    m.quad((*eaves[-2], z), (*eaves[-1], z), back, apex, TILE)
    for a, b in zip(eaves[1:-2], eaves[2:-1]):
        m.tri((*a, z), (*b, z), apex, TILE)
    m.tri((*eaves[-1], z), (*eaves[0], z), back, STUCCO)
    if m.detail:
        m.beam(back, apex, .14, RIDGE, 5)
        for i in range(1, n+2, 3):
            m.beam((*eaves[i], z), apex, .09, RIDGE, 4)
    m.column(AX, 0, TOP-.1, .09, 1.0, IRON, 5)
    # Paired bays on the choir, five closely set lights around the apse.
    for side in (-1, 1):
        wall = m.wall((E, -R), (AX, -R)) if side < 0 else m.wall((AX, R), (E, R))
        for i in range(2):
            s = wall.length*(i+.5)/2
            for t in ((-.75, .75) if m.detail else (0,)):
                w = 1.05 if m.detail else 2.5
                lancet(m, wall, s+t, 8.75, w+.36, 3.45, STONE_TRIM, .05)
                lancet(m, wall, s+t, 8.85, w, 3.1, PANE, .10)
            if (i+side) % 2:
                lancet(m, wall, s-.75, 8.85, 1.05, 3.1, GLOW, .15)
            lancet(m, wall, s, 1.6, 1.5, 5.4, STONE_TRIM, .05)
            lancet(m, wall, s, 1.75, 1.1, 4.95, PANE, .10)
        for x in (E+3.65, AX-.15):
            fly(m, x, side)
    for i in range(5):
        a = pi*(i-2)/5.6
        q = R*cos(pi/n/2)+.06
        mid = (AX+q*cos(a), q*sin(a))
        ux, uy = -sin(a), cos(a)
        face = m.wall((mid[0]-ux*.9, mid[1]-uy*.9), (mid[0]+ux*.9, mid[1]+uy*.9))
        lancet(m, face, .9, 8.75, 1.5, 3.5, STONE_TRIM, .06)
        lancet(m, face, .9, 8.85, 1.08, 3.12, PANE, .12)
        lancet(m, face, .9, 1.6, 1.2, 5.4, STONE_TRIM, .06)
        lancet(m, face, .9, 1.75, .85, 4.95, PANE, .12)
        if i in (1, 4):
            lancet(m, face, .9, 8.85, 1.08, 3.12, GLOW, .17)
        if m.detail:
            for t in (-.88, .88):
                x, y = face.xy(.9+t, .12)
                m.column(x, y, 8.4, .11, 2.35, "7b7468", 6)
    # Apse buttresses between the lower lights.
    for i in range(4):
        a = pi*(i-1.5)/5.6
        x, y = AX+(R+.3)*cos(a), (R+.3)*sin(a)
        m.box(x, y, 0, 1.15, .8, 5.6, WEATHERED, a, bottom=False)
        m.box(x, y, 5.6, .9, .72, 2.9, STONE, a, top=False, bottom=False)
        m.prism(rectangle(x, y, 1.0, .86, a), 8.5, 9.9, WEATHERED, cap=False,
                roof=rectangle(x, y, .9, .05, a))
        if m.detail:
            m.box(x, y, 9.8, .12, .12, .6, STONE_TRIM, a)
            m.box(x, y, 10.1, .12, .36, .12, STONE_TRIM, a)


def build(m):
    nave(m)
    tower(m)
    porch(m)
    chancel(m)
    # Soft floodlighting on the tower stages, nave flanks and apse.
    for x, y in ((TX-5.6, 0), (TX, 5.6), (TX, -5.6)):
        m.light(x, y, 12.5, 7.5, "ffd6a0")
        m.light(x, y, 21.5, 7, "ffd6a0")
    for x in (-12, 0, 12):
        for s in (-1, 1):
            m.light(x, s*12.2, 3, 5, "ffc98f")
    m.light(33, 0, 4, 6, "ffcf98")
