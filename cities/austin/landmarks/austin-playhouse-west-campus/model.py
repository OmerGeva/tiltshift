"""Austin Playhouse West Campus, the 1949 student building of University Baptist Church."""
from art import brick, clay, glass, metal, warm

PLACE = {'name': 'Austin Playhouse West Campus',
 'at': [-97.7426116, 30.2848],
 'angle': -4.25,
 'group': 'attraction',
 'view': [-1, 4, 4.5, 19.25, 56, -152],
 'detail': 67,
 'replace': [[0, 0, 3, 3]],
 'anchor': [0, 9, 14]}

BRICK = brick("c98d63")
WHITE = "efede4"
ROOF = "dfded6"
COPING = "8d8378"
FRAME = "6d6259"
TILE = clay("b9694a")
DARK = glass("34424c")
LIT = warm("ffd08c")
FOOT = -2.4


def mass(m, x0, y0, x1, y1, top, z=FOOT, roof=ROOF, wall=BRICK):
    """Flat-roofed volume. The coping stands above the membrane."""
    x, y, w, d = (x0+x1)/2, (y0+y1)/2, x1-x0, y1-y0
    m.box(x, y, z, w, d, top-z, wall, top=roof, bottom=z > 0)
    for u, v, a, b in ((x, y0+.13, w, .26), (x, y1-.13, w, .26),
                       (x0+.13, y, .26, d-.52), (x1-.13, y, .26, d-.52)):
        m.box(u, v, top, a, b, .28, COPING, bottom=False)


def slope(m, x0, y0, x1, y1, z0, z1, wall=BRICK):
    """Tiled shed rising from y0 to y1, with closed ends."""
    m.quad((x0, y0, z0), (x1, y0, z0), (x1, y1, z1), (x0, y1, z1), TILE)
    for x, s in ((x0, -1), (x1, 1)):
        a, b, c = (x, y0, z0), (x, y1, z0), (x, y1, z1)
        m.tri(*((a, b, c) if s > 0 else (a, c, b)), wall)


def pane(m, f, s, z, w, h, on=False, bars=1):
    """Steel sash. The same few rooms are occupied at both detail levels."""
    if m.detail:
        f.panel(s, z-.1, w+.2, h+.2, FRAME, .03)
    f.panel(s, z, w, h, LIT if on else DARK, .06)
    if m.detail:
        for i in range(bars):
            f.panel(s-w/2+w*(i+1)/(bars+1), z, .07, h, FRAME, .085)
        f.panel(s, z+h*.52, w, .07, FRAME, .085)
        f.box(s, z-.2, w+.3, .2, .12, "a5704e", .06)


def screen(m):
    """Dark stone panel with twelve slender arched lights in five groups."""
    f = m.wall((9.4, 17.9), (-9.6, 17.9))
    base, top, width = 4.8, 10.6, 18.8
    f.box(9.5, base, width, .5, top-base, "4d484c", .1, top=COPING)
    out = .35
    if m.detail:
        tints = ("565056", "464247", "5d5354", "4d4950")
        n, slab = 12, width/12
        for i in range(n):
            for j, (z, h) in enumerate(((4.84, .98), (9.46, 1.1))):
                f.panel(.1+slab*(i+.5), z, slab-.05, h, tints[(i*3+j*2+i//4) % 4], out+.02)
        for s, w in ((.88, 1.5), (18.5, .72)):
            for j, z in enumerate((5.86, 7.66)):
                f.panel(s, z, w, 1.75, tints[(j+int(s)) % 4], out+.02)
    # Pale surround, with blue only in the upper gaps between groups.
    left, right = 1.75, 18.0
    f.panel((left+right)/2, 5.86, right-left, 3.56, "d9dad3", out+.03)
    pitch, gap = 1.08, 1.72
    s, k, groups = 2.55, 0, (1, 3, 3, 3, 2)
    for g, count in enumerate(groups):
        for i in range(count):
            on = k in (2, 6, 7, 10)
            if m.detail:
                f.arch(s, 5.98, .86, 3.28, WHITE, out+.09, 8)
                f.arch(s, 6.08, .56, 3.03, LIT if on else DARK, out+.12, 8)
                f.panel(s, 6.08, .05, 2.95, WHITE, out+.14)
                for z in (6.8, 7.5, 8.2):
                    f.panel(s, z, .56, .07, WHITE, out+.14)
            else:
                f.panel(s, 6.08, .56, 2.95, LIT if on else DARK, out+.12)
            k += 1
            s += pitch
        if g < len(groups)-1:
            c = s-pitch+gap/2
            f.panel(c, 7.55, .5, 1.75, "78a9b8", out+.06)
            if m.detail:
                f.panel(c, 8.7, .8, .6, "78a9b8", out+.075)
                f.box(c, 7.35, .56, .12, .2, WHITE, out+.09)
        s += gap-pitch
    # Continuous shelf below the stone.
    f.box(9.0, 4.52, 20.2, 1.0, .27, WHITE, .42)


def porch(m):
    """Open northeast corner. Its painted wall is left as plain plaster."""
    m.box(12.2, 16.75, FOOT, 5.6, 2.3, 2.45, "b7afa2")
    back = m.wall((15, 15.6), (9.4, 15.6))
    back.panel(2.8, .05, 5.5, 3.85, "b5b3a5", .03)
    back.panel(2.8, .05, 5.5, .95, "293139", .05)
    back.box(2.8, .05, 1.35, .14, 2.45, "754a2d", .06)
    m.wall((9.4, 15.6), (9.4, 17.9)).panel(1.15, .05, 2.25, 3.85, "8d4835", .03)
    m.box(11.3, 17.05, 3.93, 8.0, 2.9, .3, WHITE)
    for x in (14.8, 9.75):
        m.box(x, 18.05, FOOT, .5, .5, 3.93-FOOT, WHITE, top=False, bottom=False)
    for z in (.55, 1.35, 2.15, 2.95):
        m.box(15.0, 16.7, z, .3, 2.2, .16, WHITE)
    m.light(12.2, 17.2, 3.5, 4.2, "ffc98a", True)


def street(m):
    """The lower 22nd Street frontage and west stair."""
    f = m.wall((9.4, 17.9), (-20, 17.9))
    for i, (s, w) in enumerate(((4.4, 2.35), (8.0, 2.35), (11.6, 2.35), (14.5, 1.4))):
        pane(m, f, s, 1.55, w, 1.65, i == 1, 2 if w > 2 else 1)
    entry = 17.7
    f.box(entry, .5, 1.75, .12, 2.65, "3b2f2b", .03)
    f.panel(entry, .75, .7, 2.05, LIT, .11)
    for s, w in ((4.4, 2.75), (8.0, 2.75), (11.6, 2.75), (14.5, 1.75), (entry, 2.2)):
        a, b = s-w/2, s+w/2
        hi, lo = 4.25, 3.15
        p, q, r, t = f.pt(a, lo, 1.25), f.pt(b, lo, 1.25), f.pt(b, hi, .08), f.pt(a, hi, .08)
        m.quad(p, q, r, t, "303238")
        m.quad(t, r, q, p, "26282d")
        m.tri(p, t, f.pt(a, lo, .08), "26282d")
        m.tri(q, f.pt(b, lo, .08), r, "26282d")
    for z, on in ((1.75, False), (5.65, True)):
        pane(m, f, 27.1, z, 1.75, 1.7, on)
    # Planter follows the climb toward San Antonio Street in two steps.
    m.box(4.2, 18.95, FOOT, 9.6, 1.7, FOOT*-1+.95, WHITE, top="59483a", bottom=False)
    m.box(-3.9, 18.95, FOOT, 6.6, 1.7, FOOT*-1+1.3, WHITE, top="59483a", bottom=False)
    m.box(-3.9, 18.95, 1.3, 6.2, 1.05, .75, "4e6b37", bottom=False)
    if m.detail:
        for i in range(7):
            m.ellipsoid(8.1-i*1.25, 18.95, 1.15, .62, .55, .45, ("587a40", "49683a")[i % 2], 7, 4)
        for i in range(3):
            m.box(-8.3, 18.45+i*.32, FOOT, 2.3, .34, FOOT*-1+1.02-i*.15, "aaa69d", bottom=False)
        for x in (-9.4, -7.2):
            m.beam((x, 18.1, 1.95), (x, 19.3, 1.6), .035, "d6d7d3", 4)
            m.beam((x, 19.3, .6), (x, 19.3, 1.6), .035, "d6d7d3", 4)
    m.light(-8.3, 19.1, 3.0, 3.8, "ffc98a")


def side_walls(m):
    alley = m.wall((15, 2.4), (15, 15.6))
    alley.box(6.6, FOOT, 13.2, .12, 2.75, "a49b8b", .06)
    for i, s in enumerate((2.2, 5.2, 7.1, 9.0, 10.9)):
        pane(m, alley, s, 1.45 if i else .5, 1.1, 1.75 if i else 2.7, i == 3)
    back = m.wall((14.6, -1.7), (14.6, 2.4))
    for i, z in enumerate((1.4, 4.6, 7.0)):
        pane(m, back, 2.0, z, 1.25, 1.55, i == 1)
    # San Antonio Street details not visible in the photo are quiet estimates.
    west = m.wall((-20, 17.9), (-20, 9))
    for j, z in enumerate((1.75, 5.65)):
        for i, s in enumerate((1.7, 4.45, 7.2)):
            pane(m, west, s, z, 1.55, 1.7, (i+2*j) % 5 == 1)
    lift = m.wall((-20.4, 9), (-20.4, 2.6))
    lift.box(3.2, .55, 1.9, .12, 2.5, "3a3432", .03)
    lift.panel(3.2, .75, .7, 2.05, LIT, .11)
    lift.box(3.2, 3.3, 3.1, 1.6, .22, WHITE, .75)
    pane(m, lift, 3.2, 5.65, 1.55, 1.7)
    south = m.wall((-11.5, -1.6), (-3.4, -1.6))
    for i in range(3):
        pane(m, south, 1.5+i*2.55, 6.1, 1.45, 1.75, i == 0)
    south = m.wall((5.9, -1.7), (14.6, -1.7))
    for j, z in enumerate((4.2, 7.0)):
        for i in range(3):
            pane(m, south, 1.6+i*2.75, z, 1.45, 1.55, i == 2 and j == 0)


def cloister(m):
    """Tiled gallery and low flat wing around the rear court."""
    x0, x1, y0, y1 = -14.7, 5.9, -10.2, -6.5
    mid = (y0+y1)/2
    m.box((x0+x1)/2, mid, FOOT, x1-x0, y1-y0, 3.1-FOOT, BRICK, top=False, bottom=False)
    for s, e in ((-1, y0-.3), (1, y1+.3)):
        a, b = (x0-.25, e, 3.0), (x1, e, 3.0)
        c, d = (x1, mid, 4.35), (x0-.25, mid, 4.35)
        m.quad(*((a, b, c, d) if s < 0 else (b, a, d, c)), TILE)
    m.tri((x0, y1, 3.1), (x0, y0, 3.1), (x0, mid, 4.3), BRICK)
    m.tri((x1, y0, 3.1), (x1, y1, 3.1), (x1, mid, 4.3), BRICK)
    f = m.wall((x0, y0), (-2, y0))
    for i in range(5):
        s = 1.35+i*2.45
        if m.detail:
            f.arch(s, .15, 1.75, 2.55, WHITE, .04, 8)
            f.arch(s, .15, 1.45, 2.38, LIT if i == 2 else DARK, .07, 8)
        else:
            f.panel(s, .15, 1.45, 2.3, LIT if i == 2 else DARK, .07)

    ring = [(-2, -25.7), (14.6, -25.7), (14.6, -3.8), (5.9, -3.8), (5.9, -10.2), (-2, -10.2)]
    m.prism(ring, FOOT, 3.0, BRICK, cap="aaa9a2")
    for x, y, w, d in ((14.47, -16.1, .26, 13.4), (-1.87, -16.5, .26, 12.6),
                       (6.3, -22.8, 16.6, .26)):
        m.box(x, y, 3.0, w, d, .45, COPING, bottom=False)
    slope(m, -2, -25.95, 10.6, -22.93, 3.02, 3.4)
    # North edge of the wing continues the red tile line to the alley.
    slope(m, 5.9, -4.05, 14.75, -4.0, 2.75, 2.76)
    m.quad((14.75, -4.0, 2.76), (5.9, -4.0, 2.76), (5.9, -6.6, 3.55), (14.75, -6.6, 3.55), TILE)
    m.quad((5.9, -6.6, 3.0), (14.75, -6.6, 3.0), (14.75, -6.6, 3.55), (5.9, -6.6, 3.55), BRICK)
    m.tri((14.62, -6.6, 2.9), (14.62, -4.0, 2.75), (14.62, -6.6, 3.55), BRICK)
    east = m.wall((14.6, -25.7), (14.6, -3.8))
    for i in range(7):
        pane(m, east, 2.2+i*2.92, .35, 1.6, 1.55, i in (1, 5))
    court = m.wall((-2, -10.2), (-2, -25.7))
    for i in range(4):
        pane(m, court, 2.3+i*3.6, .75, 1.7, 1.55, i == 2)
    south = m.wall((-2, -25.7), (14.6, -25.7))
    for i in range(4):
        pane(m, south, 2.6+i*3.8, .75, 1.6, 1.5, i == 1)


def rooftop(m):
    steel = metal("a9adad")
    for x, y, z, w, d, h in ((11.3, -15.0, 3.0, 2.0, 1.5, 1.0),
                             (11.3, -17.9, 3.0, 1.8, 1.5, .9),
                             (12.4, -24.2, 3.0, 2.1, 1.9, 1.15),
                             (8.1, .5, 9.2, 1.9, 1.3, .95),
                             (11.6, .4, 9.2, 1.7, 1.3, .85)):
        m.box(x, y, z, w, d, h, steel, bottom=False)
        if m.detail:
            m.column(x, y, z+h, .5, .1, "50575a", 10)
    if m.detail:
        for x, y in ((-5.5, 6.2), (1.2, 9.8), (5.8, 4.8)):
            m.column(x, y, 10.2, .16, .55, "bcbcb7", 7)
        # Downpipe on the blank alley face.
        m.beam((15.13, 2.75, .5), (15.13, 2.75, 10.9), .07, "765a49", 5)


def build(m):
    # Stage end, high above the corner porch.
    m.box(12.2, 9, FOOT, 5.6, 13.2, 3.95-FOOT, BRICK, top=False, bottom=False)
    mass(m, 9.4, 2.4, 15, 17.9, 11.2, z=3.95)
    # Auditorium, west rooms, elevator and stair.
    mass(m, -9.6, 1.6, 9.4, 17.9, 10.2)
    mass(m, -20, 9, -9.6, 17.9, 9.0)
    mass(m, -20.4, 2.6, -13.6, 9, 10.0)
    mass(m, -13.6, 1.8, -8.2, 9, 12.1)
    mass(m, -11.5, -1.6, -3.4, 1.8, 10.35)
    mass(m, -14.3, -1.6, -11.5, 2.6, 7.2)
    mass(m, -3.4, -.5, 5.9, 1.6, 9.2)
    mass(m, 5.9, -1.7, 14.6, 2.4, 9.2)
    # Low lobby at the court.
    m.box(-8.85, -3.3, FOOT, 10.9, 3.4, 3.2-FOOT, BRICK, top=False, bottom=False)
    slope(m, -14.3, -5.2, -3.4, -1.6, 3.15, 5.0)
    screen(m)
    porch(m)
    street(m)
    side_walls(m)
    cloister(m)
    rooftop(m)
