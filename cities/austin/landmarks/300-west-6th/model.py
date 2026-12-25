"""300 West 6th Street · Austin, Texas."""
from math import sqrt
from art import ashlar, glass, metal, pavers, rectangle, standing_seam, warm, window

PLACE = {'name': '300 West 6th',
 'at': [-97.7456227, 30.2693476],
 'angle': -17.88,
 'group': 'building',
 'view': [3, -14, 50, 18.02, 50, -40],
 'detail': 67,
 'replace': [[1.1, 1.3, 3, 3]],
 'anchor': [3, -18.9, 100]}

# Metres above the terrain at the anchor. Sixth Street lies about 2 m lower
# and Seventh Street about 2 m higher.
FOOT, DECK, PODIUM, SHOULDER = -4.2, 23.15, 26.55, 27.85
GLASS_TOP, TERRACE, SPRING = 82.25, 86.75, 92.0
WEST, EAST, SOUTH, NORTH = -34.6, 40.7, -37.5, -.2
MID, NOTCH = 3.05, 4.6
AXIS, HALF, RADIUS, CENTRE, SLOT = -18.9, 13.45, 17.2, 81.33, 3.6

STONE = ashlar("f0dfc2")
COPING = "f3e9d5"
JOINT = "d2bb96"
SAGE = "a3ad9b"
PANE = glass("2f5877")
OFFICE = window("4f6f80")
FRAME = metal("c9d0cd")
SLATE = metal("63737b")
VOID = "292d30"
LOUVER = "85877f"


def occupied(face, floor, bay):
    """A fixed scatter of rooms in use, shared by both detail levels."""
    return (face*37+floor*53+bay*29+floor*bay*17+face*bay*11) % 23 < 4


def offices(m, wall, face, n, first=PODIUM):
    """Two-storey stone frames around paired windows and a sage spandrel."""
    levels = 15
    rise = (TERRACE-PODIUM)/levels
    step = wall.length/n
    wide = step-1.52
    for k in range(n):
        s = (k+.5)*step
        for j in range(levels):
            z = PODIUM+j*rise+1.18
            wall.panel(s, z, wide, 2.02, PANE, .05)
            if occupied(face, j, k):
                part = (1, .5, .5)[(j+k) % 3]
                wall.panel(s+(1-part)*wide*(.5 if j % 2 else -.5), z,
                           wide*part, 2.02, OFFICE, .085)
            if j % 2:
                wall.panel(s, z+2.02, wide, rise-2.02, SAGE, .05)
            if m.detail and (j % 2 or j == 0):
                wall.panel(s, z-.24, wide, .24, JOINT, .06)
        if m.detail:
            for j in range(1, levels, 2):
                z = PODIUM+j*rise+1.18
                for q in (-.22, .22):
                    wall.panel(s+q*wide, z, .11, rise+2.02, FRAME, .12)
    if m.detail:
        for k in range(n+1):
            s = min(max(k*step, .5), wall.length-.5)
            wall.box(s, PODIUM, .8, .3, TERRACE+1.25-PODIUM, STONE, .13)
        for j in range(1, 8):
            wall.panel(wall.length/2, PODIUM+(2*j-1)*rise+.12, wall.length, .1, JOINT, .03)
    wall.box(wall.length/2, TERRACE, wall.length, .42, .62, STONE, -.2, COPING)
    if m.detail:
        wall.panel(wall.length/2, TERRACE+1.08, wall.length, .08, FRAME, -.1)


def glazed(m, wall, face, z, top, floors):
    """Continuous ribbons at the recessed corners and the central bay."""
    rise = (top-z)/floors
    c = wall.length/2
    for j in range(floors):
        low = z+j*rise+.62
        wall.panel(c, low, wall.length, rise-1.38, PANE, .05)
        if occupied(face, j, 1):
            wall.panel(c*(.5 if j % 2 else 1.5), low+.04, c*.92, rise-1.46, OFFICE, .085)
        if m.detail:
            wall.panel(c, low+.72, wall.length, .08, FRAME, .12)
    if m.detail:
        count = max(2, round(wall.length/1.7))
        for k in range(count+1):
            s = min(max(k*wall.length/count, .06), wall.length-.06)
            wall.panel(s, z, .1, top-z, FRAME, .13)


def tower(m):
    a, b, c, d = WEST+NOTCH, EAST-NOTCH, SOUTH+NOTCH, NORTH-NOTCH
    left, right = MID-3.3, MID+3.3
    plan = [(a, SOUTH), (left, SOUTH), (left, SOUTH+1), (right, SOUTH+1), (right, SOUTH),
            (b, SOUTH), (b, c), (EAST, c), (EAST, d), (b, d), (b, NORTH), (right, NORTH),
            (right, NORTH-1), (left, NORTH-1), (left, NORTH), (a, NORTH), (a, d),
            (WEST, d), (WEST, c), (a, c)]
    m.prism(plan, PODIUM, TERRACE, STONE, pavers("b7aea0"))
    walls = m.walls(plan)
    for i, n in ((0, 5), (4, 5), (7, 5), (10, 5), (14, 5), (17, 5)):
        offices(m, walls[i], i, n)
    for i in (2, 12):
        m.prism([walls[i].xy(0, 0), walls[i].xy(walls[i].length, 0),
                 walls[i].xy(walls[i].length, .12), walls[i].xy(0, .12)][::-1],
                PODIUM, TERRACE, SAGE, cap=False)
        w = m.wall(walls[i].xy(0, .12), walls[i].xy(walls[i].length, .12))
        glazed(m, w, i, PODIUM, TERRACE, 15)
        w.box(w.length/2, TERRACE, w.length, .3, .62, STONE, -.2, COPING)
    gap = 1.2
    for i, (x0, x1, y0, y1) in enumerate(((WEST+gap, a, SOUTH+gap, c), (b, EAST-gap, SOUTH+gap, c),
                                          (b, EAST-gap, d, NORTH-gap), (WEST+gap, a, d, NORTH-gap))):
        ring = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
        m.prism(ring, PODIUM, GLASS_TOP, SAGE, "a59d91")
        ws = m.walls(ring)
        for k in ((0, 3), (0, 1), (1, 2), (2, 3))[i]:
            glazed(m, ws[k], 20+i*3+k, PODIUM, GLASS_TOP, 14)
            if m.detail:
                ws[k].panel(ws[k].length/2, GLASS_TOP, ws[k].length, .95, glass("7d9aa0"), .02)


def crown(d, extra=0):
    return CENTRE+sqrt((RADIUS+extra)**2-d*d)


def gable(m, x, side, windows):
    """A full stone arch at the end of a split barrel roof."""
    n = 16 if m.detail else 8
    w = HALF+.25
    ds = [w*(2*i/n-1) for i in range(n+1)]
    for sign in (-1, 1):
        u = x+sign*.32
        for p, q in zip(ds, ds[1:]):
            if sign > 0:
                m.quad((u, AXIS+p, TERRACE), (u, AXIS+q, TERRACE),
                       (u, AXIS+q, crown(q, .5)), (u, AXIS+p, crown(p, .5)), STONE)
            else:
                m.quad((u, AXIS+q, TERRACE), (u, AXIS+p, TERRACE),
                       (u, AXIS+p, crown(p, .5)), (u, AXIS+q, crown(q, .5)), STONE)
    for p, q in zip(ds, ds[1:]):
        m.quad((x-.32, AXIS+q, crown(q, .5)), (x-.32, AXIS+p, crown(p, .5)),
               (x+.32, AXIS+p, crown(p, .5)), (x+.32, AXIS+q, crown(q, .5)), COPING)
    for sign in (-1, 1):
        m.wall((x-.32*sign, AXIS+sign*-w), (x+.32*sign, AXIS+sign*-w)).panel(
            .32, TERRACE, .64, crown(w, .5)-TERRACE, STONE, 0)
    if not windows:
        return
    wall = m.wall((x+side*.32, AXIS-side*w), (x+side*.32, AXIS+side*w))
    sill = SPRING-.55
    spans = [(-2.5, 2.5), (-6.7, -3.4), (3.4, 6.7), (-10.8, -7.6), (7.6, 10.8)]
    for i, (p, q) in enumerate(spans):
        paint = glass("34444f") if i == 0 else warm("70818a") if i == 2 else PANE
        parts = 4 if m.detail else 2
        for j in range(parts):
            e, f = p+(q-p)*j/parts, p+(q-p)*(j+1)/parts
            m.quad(wall.pt(w+e, sill, .06), wall.pt(w+f, sill, .06),
                   wall.pt(w+f, crown(f)-.75, .06), wall.pt(w+e, crown(e)-.75, .06), paint)
        if m.detail:
            for j in range(1, 4):
                e = p+(q-p)*j/4
                wall.panel(w+e, sill, .12, crown(e)-.75-sill, COPING, .12)
            wall.panel(w+(p+q)/2, sill+1.9, q-p, .12, COPING, .12)
    for i in range(5):
        wall.panel(w+(i-2)*5.1, TERRACE+1, 3.6, 2.3, PANE if i != 1 else OFFICE, .05)


def vault(m, x0, x1, well, windows):
    """Two curved metal slopes with an open strip of plant between them."""
    roof = standing_seam("c4ced3")
    n = 7 if m.detail else 4
    base = m.wall((x0, AXIS-HALF), (x1, AXIS-HALF)), m.wall((x1, AXIS+HALF), (x0, AXIS+HALF))
    for i, w in enumerate(base):
        w.panel(w.length/2, TERRACE, w.length, SPRING-TERRACE, STONE, 0)
        for k in range(5):
            s = (k+.5)*w.length/5
            w.panel(s, TERRACE+.9, 4.15, 2.6, OFFICE if (k+i+int(x0)) % 4 == 0 else PANE, .05)
            if m.detail:
                for q in (-.7, .7):
                    w.panel(s+q, TERRACE+.9, .1, 2.6, FRAME, .1)
        w.box(w.length/2, SPRING-.25, w.length, .5, .3, COPING, .1)
    ds = [SLOT+(HALF-SLOT)*i/n for i in range(n+1)]
    for p, q in zip(ds, ds[1:]):
        m.quad((x0, AXIS-q, crown(q)), (x1, AXIS-q, crown(q)),
               (x1, AXIS-p, crown(p)), (x0, AXIS-p, crown(p)), roof)
        m.quad((x1, AXIS+q, crown(q)), (x0, AXIS+q, crown(q)),
               (x0, AXIS+p, crown(p)), (x1, AXIS+p, crown(p)), roof)
    # Service floor and the lower chiller court.
    w0, w1 = well
    flat, low = 97.05, 91.05
    for a, b, z in ((x0, w0, flat), (w0, w1, low), (w1, x1, flat)):
        if b-a < .1:
            continue
        m.cap([(a, AXIS-SLOT), (b, AXIS-SLOT), (b, AXIS+SLOT), (a, AXIS+SLOT)], z,
              "bdb9ae" if z == flat else "6b6e6e")
        m.quad((b, AXIS-SLOT, z), (a, AXIS-SLOT, z), (a, AXIS-SLOT, crown(SLOT)),
               (b, AXIS-SLOT, crown(SLOT)), "a9aaa4")
        m.quad((a, AXIS+SLOT, z), (b, AXIS+SLOT, z), (b, AXIS+SLOT, crown(SLOT)),
               (a, AXIS+SLOT, crown(SLOT)), "a9aaa4")
    if w0-x0 > .1:
        m.quad((w0, AXIS-SLOT, low), (w0, AXIS+SLOT, low), (w0, AXIS+SLOT, flat),
               (w0, AXIS-SLOT, flat), "a9aaa4")
    if x1-w1 > .1:
        m.quad((w1, AXIS+SLOT, low), (w1, AXIS-SLOT, low), (w1, AXIS-SLOT, flat),
               (w1, AXIS+SLOT, flat), "a9aaa4")
    gable(m, x0, -1, windows < 0)
    gable(m, x1, 1, windows > 0)


def rooftop(m):
    steel, dark = metal("a8b0b0"), "596265"
    vault(m, -30, -1.25, (-29.68, -20.6), -1)
    vault(m, 7.35, 36.1, (20, 35.78), 1)
    m.prism(rectangle(MID, AXIS, 7.96, 23), TERRACE, 91.05, STONE, "aaa79e")
    m.prism(rectangle(MID, AXIS-.1, 7.96, 8), 91.05, 94.25, "c9c1b2", "c6c1b4")
    m.box(27.6, AXIS-.4, 91.05, 10.8, 3.2, 6.6, steel, top=dark)
    m.box(-26, AXIS-.2, 91.05, 4.4, 3.8, 5.2, steel, top=dark)
    if m.detail:
        for i in range(6):
            m.column(23.1+1.8*i, AXIS-.4, 97.65, .72, .4, steel, 10, cap="3c4447")
        for x, y in ((-27.1, -1.1), (-24.9, -1.1), (-27.1, .8), (-24.9, .8)):
            m.column(x, AXIS+y-.2, 96.25, .78, .4, steel, 10, cap="3c4447")
        for x, y, w, d, h in ((-17.6, 1.4, 1.7, 1.5, 1.2), (-11.2, 1.7, 1.2, 1.2, .9),
                              (-5, -1.4, 1.8, 1.7, 1.3), (-12.8, -2.1, 2.2, 1, .7),
                              (10.2, 1.5, 1.8, 2.3, .8), (17.4, -1.8, 2.3, 2, 1.3)):
            m.box(x, AXIS+y, 97.05, w, d, h, steel)
        for x, y, w, d, h in ((1.2, -9.4, 2.4, 1.6, 1.1), (4.7, -8.6, 1.7, 2.1, 1.4),
                              (1.6, 7.6, 3.5, 1.1, 1.5), (5, 9.2, 1.5, 1.5, 1.2)):
            m.box(x, AXIS+y, 91.05, w, d, h, steel)


def parking(m, wall, n, rows, first, margin=.5):
    """Louvre between two shadowed openings in the stone podium."""
    step = (wall.length-2*margin)/n
    for k in range(n):
        s = margin+(k+.5)*step
        width = min(3.9, step-1.3)
        for j in range(rows):
            z = first+3.2*j
            wall.panel(s, z, width, 1.75, VOID, .05)
            if m.detail:
                wall.panel(s, z, width*.5, 1.75, LOUVER, .085)
                for q in (-.25, .25):
                    wall.panel(s+q*width, z, .1, 1.75, FRAME, .12)


def shops(m, wall, n, face, margin=.5, low=-2.6):
    """Tall ground-floor glazing under shallow awnings."""
    step = (wall.length-2*margin)/n
    for k in range(n):
        s = margin+(k+.5)*step
        wide = step-1.45
        wall.panel(s, low, wide, 5.7-low-1.0, PANE, .05)
        if (k*3+face) % 5 < 2:
            wall.panel(s-wide*.24, low+.5, wide*.46, 3.4, warm("a18a69"), .085)
        a, b = s-wide/2-.1, s+wide/2+.1
        m.quad(wall.pt(a, 1.75, 1.5), wall.pt(b, 1.75, 1.5),
               wall.pt(b, 2.7, .1), wall.pt(a, 2.7, .1), "5c6258")
        if m.detail:
            m.quad(wall.pt(b, 1.72, 1.5), wall.pt(a, 1.72, 1.5),
                   wall.pt(a, 2.67, .1), wall.pt(b, 2.67, .1), "494e47")
            for q in (-.5, -.17, .17, .5):
                wall.panel(s+q*(wide-.1), low, .1, 5.7-low-1, FRAME, .12)
            m.light(*wall.xy(s, 1.1), 1.4, 4.2, "ffc98a")
    wall.box(wall.length/2, 5.35, wall.length, .3, .5, COPING, .1)


def podium(m):
    plan = [(-39, -32.8), (-34.4, -32.8), (-34.4, -37.9), (40.5, -37.9), (40.5, -32.8),
            (45.2, -32.8), (45.2, .1), (-39, .1)]
    m.prism(plan, FOOT, PODIUM, STONE, "b5ac9d")
    walls = m.walls(plan)
    front = walls[2]
    for a, b in ((-34.4, MID-3.6), (MID+3.6, 40.5)):
        w = m.wall((a, -37.9), (b, -37.9))
        parking(m, w, 6, 6, 6.7, .2)
        shops(m, w, 6, int(a) % 4, .2)
        w.box(w.length/2, PODIUM, w.length, .5, .95, STONE, -.24, COPING)
    for i in (1, 3):
        parking(m, walls[i], 1, 6, 6.7)
        walls[i].box(walls[i].length/2, PODIUM, walls[i].length, .5, .95, STONE, -.24, COPING)
    for i in (0, 4):
        parking(m, walls[i], 1, 6, 6.7)
    for i, face in ((5, 1), (7, 3)):
        parking(m, walls[i], 5, 6, 6.7)
        shops(m, walls[i], 5, face, low=-2.6 if i == 7 else -1.8)
    # Higher side shoulders, with plant along the Lavaca edge.
    for x in (-36.75, 42.9):
        ring = rectangle(x, -12.5, 4.5, 25.1)
        m.prism(ring, PODIUM, SHOULDER, STONE, "bdb4a5")
        south = rectangle(x, -28.95, 4.5, 7.6)
        for w in (m.walls(south)[0], m.walls(south)[1 if x > 0 else 3]):
            w.box(w.length/2, PODIUM, w.length, .3, .95, STONE, -.15, COPING)
    if m.detail:
        for y in (-29.6, -27, -21, -17.4):
            m.box(43, y, PODIUM if y < -25 else SHOULDER, 2, 1.8, 1.25, metal("9ba3a3"), top="525a5c")
        for y in (-19, -12.6, -6):
            m.box(-36.9, y, SHOULDER, 1.6, 2.2, .8, metal("9ba3a3"), top="6c7273")
    # Glazed entrance bay on Sixth and its projecting canopy.
    front.panel(MID+34.4, 6.2, 5.2, 19.2, SAGE, .05)
    for j in range(6):
        front.panel(MID+34.4, 6.7+3.2*j, 5.2, 1.95, PANE, .085)
    front.panel(MID+34.4, -2.6, 6, 8, glass("41657a"), .05)
    front.panel(MID+34.4, -2.4, 3.6, 4.3, warm("b59a72"), .085)
    front.box(MID+34.4, 2, 8.9, 3.3, .45, metal("b7b5aa"), 1.65, "c9c5b9")
    if m.detail:
        for q in (-1.5, 0, 1.5):
            front.panel(MID+34.4+q, -2.6, .12, 28, FRAME, .13)
        for q in (-3, 0, 3):
            m.light(*front.xy(MID+34.4+q, 2.6), -.2, 2.1, "ffc98a")


def garage(m):
    plan = [(-35.6, .1), (41.5, .1), (41.5, 3.2), (45.4, 3.2), (45.4, 23.4), (13.5, 23.4),
            (13.5, 42.8), (-39.2, 42.8), (-39.2, 2.7), (-35.6, 2.7)]
    m.prism(plan, FOOT, DECK, SLATE, cap=False)
    x0, x1, y0, y1, low = -20.3, 28, 3, 20.8, 20.45
    tar = "a29f98"
    m.cap(plan, DECK, tar, holes=[[(x0, y0), (x0, y1), (x1, y1), (x1, y0)]])
    m.quad((x0, y0, low), (x1, y0, DECK), (x1, y1, DECK), (x0, y1, low), "98958f")
    m.quad((x0, y0, low), (x0, y1, low), (x0, y1, DECK), (x0, y0, DECK), "bab4a8")
    m.tri((x1, y0, DECK), (x0, y0, low), (x0, y0, DECK), "bab4a8")
    m.tri((x0, y1, low), (x1, y1, DECK), (x0, y1, DECK), "bab4a8")
    walls = m.walls(plan)
    for i, n in ((3, 3), (4, 4), (5, 2), (6, 7), (7, 5)):
        w = walls[i]
        step = (w.length-1.5)/n
        w.box(w.length/2, DECK, w.length, .3, 1.15, SLATE, -.15, "8d999c")
        w.panel(w.length/2, FOOT, w.length, 10, STONE, .04)
        w.box(w.length/2, 5.6, w.length, .35, .4, COPING, .12)
        for k in range(n):
            s = .75+(k+.5)*step
            for j in range(5):
                z = 7.6+3.2*j
                w.panel(s, z, step-1.5, 1.45, VOID, .05)
                if (i*7+j*5+k*3) % 11 == 0:
                    w.panel(s+step*.18, z+.5, step*.3, .8, warm("6e675a"), .085)
            drive = (i == 3 and k == 0) or (i == 6 and k == 3) or (i == 7 and k == 2)
            ground = {3: 1.4, 4: 2.8, 5: 2.8, 6: 1.9, 7: -.6}[i]
            w.panel(s, ground-1.5, step-2.2, 5, VOID if drive else PANE, .085)
            if m.detail:
                for q in (-.17, .17):
                    w.panel(s+q*(step-1.5), 6, .1, DECK+1.1-6, "87959a", .12)
        for k in range(n+1):
            w.box(.75+k*step, FOOT, 1.5, .55, 25-FOOT, STONE, .16, COPING)
    # Measured service blocks, stair heads and fan housing around the deck.
    for x, y, w, d, h in ((-16, 1, 9, 1.8, 4.7), (21.7, 1, 6.6, 1.8, 4.7),
                          (-37.6, 38, 2.4, 8.8, 5), (11.6, 39.2, 3, 6.6, 4.9),
                          (-22.2, 5.8, 3.4, 5.4, 2)):
        m.box(x, y, DECK, w, d, h, STONE if h > 3 else metal("9ba3a3"), top="b9b1a3", bottom=False)
    if m.detail:
        for x in (-23.1, -21.3):
            m.column(x, 5.8, DECK+2, .7, .3, metal("9ba3a3"), 10, cap="3c4447")
        line = "d2cfc6"
        for y in (25.6, 37.4):
            for i in range(17):
                m.box(-34.6+2.7*i, y, DECK, .1, 4.8, .03, line, bottom=False)
        for i in range(7):
            m.box(34.2, 4+2.7*i, DECK, 4.8, .1, .03, line, bottom=False)
            m.box(-33, 5+2.7*i, DECK, 4.8, .1, .03, line, bottom=False)
    for x, y in ((-25, 31.5), (2, 31.5), (31, 12), (-28, 12)):
        if m.detail:
            m.column(x, y, DECK, .11, 5, metal("737c7e"), 5)
            m.box(x, y, DECK+5, 1.1, .35, .16, metal("737c7e"))
        m.light(x, y, DECK+4.8, 9, "ffe0b0", m.detail)


def build(m):
    podium(m)
    garage(m)
    tower(m)
    rooftop(m)
