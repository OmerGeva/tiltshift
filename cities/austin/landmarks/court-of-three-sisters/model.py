"""Court of Three Sisters · 504 West 24th Street, Austin."""
from math import cos, pi, sin

from art import glass, metal, pavers, shingle, warm

PLACE = dict(name="Court of Three Sisters", at=[-97.7426402, 30.2879634], angle=-4.3,
             group="attraction", view=[0, -1, 3.6, 19.9, 52, 58], detail=48,
             replace=[[0, 0, 3, 3]], anchor=[0, 0, 10.4])

SIDING = "ead9a0"
WHITE = "f4f1e6"
SHADE = "dcd8ca"
IRON = metal("2c302f")
SHUTTER = "343a38"
DECK = "8d8579"
LIT = warm("56666a")
DARK = glass("394b52")

# Levels above the 24th Street sidewalk. Floor, gallery and eave.
FLOOR, UNDER, GALLERY, SOFFIT, EAVE, RIDGE = 1.25, 3.68, 4.14, 6.36, 6.88, 9.12
W, E, S, N = -9.7, 9.7, -13.1, 12.3          # outer edge of roof and galleries
BW, BE, BS, BN = -7.7, 7.2, -11.2, 13.1      # enclosed rooms


def edge_path(n, k=0):
    """North-west corner, round both street corners, to the north-east corner."""
    r = 2.35
    arc = [(W+r-(r-k)*cos(pi/2*i/n), S+r-(r-k)*sin(pi/2*i/n)) for i in range(n+1)]
    arc += [(E-r+(r-k)*sin(pi/2*i/n), S+r-(r-k)*cos(pi/2*i/n)) for i in range(n+1)]
    return [(W+k, N)] + arc + [(E-k, N)]


def march(path, step):
    """Evenly spaced points along an open path."""
    runs = [((b[0]-a[0])**2+(b[1]-a[1])**2)**.5 for a, b in zip(path, path[1:])]
    n = round(sum(runs)/step)
    points = []
    for j in range(n+1):
        t = sum(runs)*j/n
        for (a, b), q in zip(zip(path, path[1:]), runs):
            if t <= q+1e-6:
                points.append((a[0]+(b[0]-a[0])*t/q, a[1]+(b[1]-a[1])*t/q))
                break
            t -= q
    return points


def band(m, path, z, h, depth, tint):
    for a, b in zip(path, path[1:]):
        w = m.wall(a, b)
        w.box(w.length/2, z, w.length+.02, depth, h, tint)


def railing(m, path, z, step=.24):
    band(m, path, z+.9, .06, .06, IRON)
    if m.detail:
        band(m, path, z+.1, .035, .035, IRON)
        for x, y in march(path, step):
            m.wire((x, y, z+.1), (x, y, z+.92), .013, "2c302f")
    else:
        for x, y in march(path, 1.8):
            m.wire((x, y, z), (x, y, z+.92), .03, "2c302f")


def lace(m, path, top):
    """Repeating cast-iron frieze, simplified to crossed bars."""
    if not m.detail:
        band(m, path, top-.25, .15, .035, IRON)
        return
    band(m, path, top-.36, .045, .045, IRON)
    points = march(path, .4)
    for a, b in zip(points, points[1:]):
        m.wire((*a, top-.34), (*b, top), .018, "2c302f")
        m.wire((*b, top-.34), (*a, top), .018, "2c302f")


def french(m, w, s, z, lit, shutters):
    w.panel(s, z, 1.56, 2.02, WHITE, .05)
    pane = LIT if lit else DARK
    if m.detail:
        for k in (-1, 1):
            w.panel(s+.36*k, z+.32, .52, 1.55, pane, .075)
            w.panel(s+.36*k, z+1.04, .52, .05, WHITE, .1)
    else:
        w.panel(s, z+.32, 1.2, 1.55, pane, .09)
    if shutters:
        for k in (-1, 1):
            w.panel(s+1.02*k, z, .4, 2.02, SHUTTER, .07)


def shopfront(m, w, s, lit):
    w.panel(s, FLOOR+.42, 1.92, 1.56, WHITE, .05)
    w.panel(s, FLOOR+.5, 1.72, 1.4, LIT if lit else DARK, .09)


def pilaster(m, w, s, z, top):
    w.box(s, z, .44, .12, top-z, WHITE, .06)
    if m.detail:
        w.box(s, z, .47, .15, .2, SHUTTER, .07)
        w.panel(s, z+.42, .05, top-z-.62, "a9a79d", .135)


def shell(m):
    body = [(BW, BS), (BE, BS), (BE, BN), (BW, BN)]
    m.prism(body, -1.2, FLOOR-.12, "e6d8ab", cap=False)
    m.prism(body, FLOOR-.12, SOFFIT, SIDING, cap=False)
    south, east, north, west = m.walls(body)

    # Five south bays around the raised 24th Street entrance.
    for i in range(5):
        s = south.length*(i+.5)/5
        if i != 2:
            shopfront(m, south, s, i in (1, 3, 4))
        french(m, south, s, GALLERY, i == 3, False)
    door = south.length/2
    south.box(door, FLOOR, 2.0, .2, 2.26, WHITE, .1)
    south.panel(door, FLOOR, 1.1, 1.92, LIT, .23)
    if m.detail:
        south.panel(door, FLOOR, .07, 1.92, SHUTTER, .26)
        south.box(door, FLOOR+2.06, 2.3, .34, .16, WHITE, .16)
    for i in range(6):
        s = min(max(south.length*i/5, .28), south.length-.28)
        pilaster(m, south, s, FLOOR, UNDER)
        pilaster(m, south, s, GALLERY, SOFFIT)

    # Seven bays along each side gallery.
    for w, low, high in ((west, (1, 5), (4,)), (east, (0, 3, 4), (1, 5))):
        for i in range(7):
            s = 1.55+(w.length-3.1)*i/6
            french(m, w, s, FLOOR, i in low, False)
            french(m, w, s, GALLERY, i in high, True)
            if i:
                p = s-(w.length-3.1)/12
                pilaster(m, w, p, FLOOR, UNDER)
                if m.detail:
                    pilaster(m, w, p, GALLERY, SOFFIT)
    for i in (1, 3):
        north.panel(north.length*(i+.5)/5, GALLERY+.8, 1.1, 1.1, DARK, .05)
        north.panel(north.length*(i+.5)/5, FLOOR+.8, 1.1, 1.1, DARK, .05)


def galleries(m):
    n = 7 if m.detail else 4
    rim = edge_path(n)
    slab = rim+[(BE, N), (BE, BS), (BW, BS), (BW, N)]
    m.prism(slab, UNDER, GALLERY-.06, WHITE, cap=DECK, bottom=True)
    # A projecting white nosing catches the light on the rounded corners.
    band(m, rim, GALLERY-.17, .13, .16, WHITE)
    if m.detail:
        band(m, rim, UNDER+.02, .07, .1, SHADE)

    line = edge_path(n, .16)
    railing(m, line, GALLERY-.04)
    lace(m, line, UNDER)
    lace(m, line, SOFFIT)

    posts = [(W+.16, 12.0-3.55*i) for i in range(7)]
    posts += [(-7.35+2.94*i, S+.16) for i in range(6)]
    posts += [(E-.16, 12.0-3.55*i) for i in range(7)]
    for x, y in posts:
        front = y < S+1
        base = FLOOR if x < -9 and not front else -.5
        m.box(x, y, base, .11, .11, UNDER-base, IRON, top=False, bottom=False)
        if m.detail:
            # Paired uprights and a diagonal lattice make the upper supports.
            dx, dy = (.17, 0) if front else (0, .17)
            for k in (-1, 1):
                m.box(x+dx*k, y+dy*k, GALLERY-.06, .045, .045, SOFFIT-GALLERY+.06,
                      IRON, top=False, bottom=False)
            for j in range(5):
                z, k = GALLERY+.44*j, 1 if j % 2 else -1
                m.wire((x-dx*k, y-dy*k, z), (x+dx*k, y+dy*k, z+.44), .02, "2c302f")
        else:
            m.box(x, y, GALLERY-.06, .2, .2, SOFFIT-GALLERY+.06, IRON,
                  top=False, bottom=False)

    # Exterior stair at the north-west end of the upper gallery.
    count = 14 if m.detail else 5
    for i in range(count):
        z = GALLERY-.1-(GALLERY-.1)*(i+1)/(count+1)
        m.box(-8.75, N+(i+.5)*4.2/count, z-.12, 1.2, 4.2/count+.03, .16, "566258")
    for x in (-9.35, -8.15):
        m.beam((x, N, GALLERY-.2), (x, N+4.2, .05), .07, "566258", 4)
        m.beam((x, N, GALLERY+.8), (x, N+4.2, 1.02), .035, IRON, 4)
        m.box(x, N+4.2, -.3, .07, .07, 1.35, IRON)


def roof(m):
    n = 7 if m.detail else 4
    rim = edge_path(n)
    crown = rim+[(BE, N), (BE, BN), (BW, BN), (BW, N)]
    m.prism(crown, SOFFIT, EAVE, WHITE, cap=False, bottom=True)
    band(m, rim, EAVE-.2, .17, .18, WHITE)
    tile = shingle("736a63")
    south, north = (0.1, -4.9, RIDGE), (0.1, 5.1, RIDGE)
    p = [(x, y, EAVE) for x, y in crown]
    last = len(rim)-1
    m.quad(p[0], p[1], south, north, tile)
    for i in range(1, last-1):
        m.tri(p[i], p[i+1], south, tile)
    m.quad(p[last-1], p[last], north, south, tile)
    for i in range(last, len(p)):
        m.tri(p[i], p[(i+1) % len(p)], north, tile)
    if m.detail:
        # Six small vent caps, all below the ridge line.
        for x, y in ((-5.9, -2), (-.7, -7), (-.8, 3.3), (.8, 8.4), (-1.1, 9.8), (2, 9.6)):
            slope = min((9.7-abs(x))/9.8, (y+13.1)/8.2, (13.1-y)/8)
            z = EAVE+(RIDGE-EAVE)*min(slope, 1)
            m.column(x, y, z-.05, .13, .3, "d6d3ca", 6)


def terraces(m):
    # Raised west terrace, with its pale lattice skirt.
    m.box((-13.2+BW)/2, -1, -1, BW+13.2, 20.8, FLOOR+.96, "c9c3b2", top=DECK, bottom=False)
    edge = [(-13.1, 9.3), (-13.1, -11.3), (-10.9, -11.3)]
    railing(m, edge, FLOOR-.04, .3)
    if m.detail:
        for a, b in zip(edge, edge[1:]):
            w = m.wall(a, b)
            count = round(w.length/.55)
            step = w.length/count
            w.panel(w.length/2, .05, w.length, 1.05, "6f6d62", .13)
            for i in range(count):
                m.wire(w.pt(i*step, .08, .16), w.pt((i+1)*step, 1.08, .16), .03, WHITE)
                m.wire(w.pt((i+1)*step, .08, .16), w.pt(i*step, 1.08, .16), .03, WHITE)
    for i in range(5):
        m.box(-9.3, -11.55-.29*i, -.3, 2.6, .31, FLOOR+.02-.22*i, "a79f91", bottom=False)

    # Two-sided stoop below the south gallery.
    m.box(-.25, BS-.62, -.5, 2.1, 1.24, FLOOR+.48, "d9cda8", top="b5aa95", bottom=False)
    count = 5
    for k in (-1, 1):
        for i in range(count):
            m.box(-.25+k*(1.05+.31*(i+.5)), BS-.62, -.5, .31, 1.24,
                  .5+(FLOOR-.02)*(count-i)/(count+1), "d9cda8", top="b5aa95", bottom=False)
        a, b = (-.25+.9*k, BS-1.18), (-.25+2.65*k, BS-1.18)
        m.beam((*a, FLOOR+.9), (*b, 1.0), .03, IRON, 4)
        for x, y, z, t in ((*a, FLOOR-.05, FLOOR+.9), (*b, 0, 1.0)):
            m.box(x, y, z, .05, .05, t-z, IRON)

    # East patio, with parasols just beyond the gallery.
    m.box(10.0, -3.6, -.6, 5.6, 15.6, .74, pavers("aaa295"), bottom=False)
    fence = [(9.8, -11.35), (12.75, -11.35), (12.75, 4.1)]
    railing(m, fence, .14, .3)
    for i in range(5):
        x, y = 11.35, -9.7+2.95*i
        m.box(x, y, .14, .06, .06, 2.4, IRON, top=False, bottom=False)
        m.column(x, y, 2.1, 1.25, .55, "24594b", 8, upper=0)
        if m.detail:
            m.column(x, y, .86, .4, .05, "3a4543", 8)
            for k in (-1, 1):
                m.box(x, y+.72*k, .14, .4, .4, .46, "3a4543")
    if m.detail:
        for i in range(4):
            y = -8.6+4.7*i
            m.box(-11.8, y, FLOOR+.66, .8, 1.9, .06, "ded9cb")
            m.box(-11.8, y, FLOOR-.04, .12, 1.4, .7, IRON)
            for k in (-1, 1):
                m.box(-11.8+.68*k, y, FLOOR+.34, .28, 1.9, .06, "ded9cb")


def build(m):
    shell(m)
    galleries(m)
    roof(m)
    terraces(m)
    # Blank sign boards. No lettering or marks.
    south = m.wall((-7.35, S), (7.35, S))
    south.box(2.75, 3.62, 4.9, .08, .74, "d9713e", .16)
    south.box(11.9, 4.02, 3.5, .07, .34, "383d3a", .16)
    # Restrained downlights beneath the gallery at the doors.
    m.light(-.25, BS-1.1, 3.4, 4.2, "ffcf91")
    m.light(E-1.2, -6, 3.4, 4.2, "ffcf91")
    m.light(W+1.2, -4, 3.4, 4.2, "ffcf91")
