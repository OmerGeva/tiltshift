"""Peter T. Flawn Academic Center · Austin, Texas."""
from art import ashlar, glass, metal, pavers, rectangle, window

PLACE = {'name': 'Flawn Academic Center',
 'at': [-97.7403072, 30.286281],
 'angle': -5.1,
 'group': 'building',
 'view': [-4, -8, 8, 18.25, 58, 33],
 'detail': 67,
 'replace': [[2.05, 1.7, 5, 5]],
 'anchor': [0, 0, 25]}

BAYS = 7                    # tall screens on each face
TERRACE, SOFFIT, PARAPET = 1.17, 4.8, 14.4
WALL = 61.1
STEP = WALL/BAYS


def screen(m, f, s, stone, trim, dark):
    """A tall recessed light well behind an original zigzag stone grille."""
    z, h, w = 5.75, 7.55, 2.25
    f.panel(s, z, w, h, dark, .05)
    for side in (-1, 1):
        f.panel(s+side*(w/2+.13), z-.26, .26, h+.52, trim, .16)
    for level in (z-.26, z+h):
        f.panel(s, level, w, .26, trim, .16)
    if not m.detail:
        # The same pale-to-dark balance, without lattice shimmer far away.
        for i in (1, 2, 3):
            f.panel(s, z+h*i/4-.12, w, .24, stone, .1)
        return
    rows = 6
    rise = h/rows
    def strip(u0, z0, u1, z1, t=.085):
        # A mitred flat bar, vertical offset only, so neighbours share ends.
        m.quad(f.pt(s+u0, z0-t, .12), f.pt(s+u1, z1-t, .12),
               f.pt(s+u1, z1+t, .12), f.pt(s+u0, z0+t, .12), stone)
    e = w/2
    for j in range(rows):
        low = z+j*rise
        a, b = low+.1, low+rise-.1
        strip(-e, a, e, b)
        strip(-e, b, e, a)
        f.panel(s, low+rise/2-.07, w, .14, stone, .135)
    for u in (-e/2, e/2):
        f.panel(s+u, z, .11, h, stone, .145)


def occupied(face, bay, pane):
    """Deterministic evening rooms, the same ones at both detail levels."""
    return (face*5+bay*7+pane*3+bay*pane) % 8 in (0, 3)


def ground_floor(m, stone, bronze, dark, room):
    """Glazing set well back beneath the stone box, with piers at its edge."""
    inner = rectangle(0, 0, 53, 53)
    m.prism(inner, TERRACE, SOFFIT, dark, cap=False)
    for k, f in enumerate(m.walls(inner)):
        step = f.length/BAYS
        pane = step/3
        for i in range(BAYS):
            for j in range(3):
                if occupied(k, i, j):
                    f.panel((i+(j+.5)/3)*step, TERRACE+.42, pane-.2, 2.72, room, .06)
        if m.detail:
            for i in range(BAYS*3+1):
                f.panel(i*pane, TERRACE, .11, SOFFIT-TERRACE, bronze, .1)
            f.panel(f.length/2, TERRACE+2.45, f.length, .1, bronze, .12)
    for k, f in enumerate(m.walls(rectangle(0, 0, WALL-1.3, WALL-1.3))):
        for i in range(BAYS):
            x, y = f.xy(i*f.length/BAYS)
            m.box(x, y, TERRACE, .92, .92, SOFFIT-TERRACE, stone, top=False, bottom=False)
        if m.detail:
            for i in range(0, BAYS, 2):
                m.light(*f.pt((i+.5)*f.length/BAYS, SOFFIT-.3, -.9), 4.4, "ffd9a0")


def top_floor(m, bronze, dark, room):
    """A dark recessed storey, paired posts and the broad flat eave."""
    shell = rectangle(0, 0, 55.4, 55.4)
    m.prism(shell, PARAPET, 17.7, dark, cap=False)
    n = BAYS*2
    for k, f in enumerate(m.walls(shell)):
        step = f.length/n
        for i in range(n):
            if (k*3+i*5) % 11 in (1, 4):
                f.panel((i+.5)*step, PARAPET+.3, step-.7, 2.5, room, .06)
        if m.detail:
            for i in range(n):
                f.panel((i+.5)*step, PARAPET, .11, 3.3, bronze, .09)
    for f in m.walls(rectangle(0, 0, 57.8, 57.8)):
        for i in range(n):
            x, y = f.xy(i*f.length/n)
            m.box(x, y, PARAPET, .62, .62, 3.3, bronze, top=False, bottom=False)


def vaulted_bar(m, y, white, edge):
    """Shallow concrete vaults on the long pale penthouse bars."""
    m.box(0, y, 19.4, 24.6, 3.9, 2.82, white, top=False, bottom=False)
    for side in (-1, 1):
        m.box(side*14.85, y, 19.4, 5.1, 3.9, 2.8, white, bottom=False)
    count, width = 7, 24.6/7
    parts = 5 if m.detail else 2
    def z(t):
        return 22.22+.5*(1-(2*t-1)**2)
    for i in range(count):
        left = -12.3+i*width
        for j in range(parts):
            p, q = j/parts, (j+1)/parts
            a, b = left+p*width, left+q*width
            m.quad((a, y-1.95, z(p)), (b, y-1.95, z(q)),
                   (b, y+1.95, z(q)), (a, y+1.95, z(p)), white)
            for sign in (-1, 1):
                v = y+sign*1.95
                ends = [(a, v, 22.22), (b, v, 22.22), (b, v, z(q)), (a, v, z(p))]
                m.quad(*(ends if sign < 0 else ends[::-1]), edge)


def roof(m, gravel, concrete, membrane, white):
    # The dropped outer eave and the raised roof edge are distinct steps.
    m.prism(rectangle(0, 0, 64.8, 65), 17.7, 18.7, concrete, cap="c3bdb1")
    m.prism(rectangle(0, 0, 60.8, 61), 18.7, 19.4, concrete, cap=gravel)
    for f in m.walls(rectangle(0, 0, 60.4, 60.6)):
        f.box(f.length/2, 19.4, f.length+.4, .4, .55, concrete)
    for side in (-1, 1):
        x = side*17
        m.box(x, -.2, 19.4, 9.6, 26.6, 4.08, concrete, top=gravel, bottom=False)
        if m.detail:
            for f in m.walls(rectangle(x, -.2, 9.6, 26.6)):
                f.panel(f.length/2, 23.2, f.length, .28, "d5cec0", .06)
        # Three glazed runs rise slightly above the central court on each side.
        for y in (-7.9, .1, 8):
            m.box(side*9.2, y, 21.8, 2.5, 6.9, .58, "8b918e",
                  top=glass("71858b"), bottom=False)
            if m.detail:
                for i in range(1, 5):
                    m.box(side*9.2, y-3.45+i*1.38, 22.38, 2.5, .1, .06, "a3a9a6", bottom=False)
    m.cap(rectangle(0, -.2, 24.4, 24.6), 21.8, membrane)
    for y in (-15, 14.7):
        vaulted_bar(m, y, white, "d0c9bc")
    # Small hatches and vents.
    for x, y, w, h, tint in ((26.2, 4.9, 1.9, .5, white), (-25.3, -6, 1.5, .5, white),
                             (12.2, -22.3, 1.9, .8, "77766f")):
        m.box(x, y, 19.4, w, w, h, tint, bottom=False)
    if m.detail:
        for x, y in ((-17, 6.8), (-15.7, 5.6), (-15.5, 7)):
            m.column(x, y, 23.48, .42, .85, metal("c4c8c4"), 8)


def grounds(m, plinth, paving, hedge):
    # One terrace continues past the box and masks the drop on the west.
    m.prism([(-33.6, -35.6), (31.6, -35.6), (31.6, 32.8), (-33.6, 32.8)],
            -3.6, TERRACE, plinth, cap=paving)
    for x in (-6.1, 6.1):
        for i in range(5):
            m.box(x, -35.8-i*.4, -1.2, 3.1, .4, 2.2-i*.2, plinth, bottom=False)
    # Flat glazed panels in the south terrace.
    for x in (-1.75, 1.75):
        m.box(x, -34.1, TERRACE, 3.1, 2.1, .12, metal("b8bfbd"), top=glass("7793a0"), bottom=False)
    for x, w in ((-20.7, 25), (19.7, 23.2)):
        m.box(x, -34.85, TERRACE, w, .95, .85, hedge, bottom=False)
    if m.detail:
        # Slim guard at the high western terrace edge.
        f = m.wall((-33.35, 32.5), (-33.35, -35.3))
        for z in (TERRACE+.5, TERRACE+1):
            f.box(f.length/2, z, f.length, .06, .06, "45443f")
        for i in range(24):
            f.box(i*f.length/23, TERRACE, .07, .07, 1, "45443f")


def build(m):
    stone = ashlar("e4dac5")
    trim = "eee6d5"
    bronze = metal("4a443d")
    dark = glass("35434a")
    room = window("566468")
    grounds(m, "c4baa7", pavers("c9bfad"), "587344")
    ground_floor(m, "5c554c", bronze, dark, room)
    m.prism(rectangle(0, 0, WALL, WALL), SOFFIT, PARAPET, stone, cap="b7ae9e")
    for f in m.walls(rectangle(0, 0, WALL, WALL)):
        for i in range(BAYS):
            screen(m, f, (i+.5)*STEP, trim, trim, glass("3d4545"))
        f.panel(f.length/2, SOFFIT, f.length, .3, trim, .07)
        f.panel(f.length/2, PARAPET-.32, f.length, .32, trim, .07)
    top_floor(m, bronze, dark, room)
    roof(m, "aaa092", "d8d0c1", "696a69", "e9e6de")
