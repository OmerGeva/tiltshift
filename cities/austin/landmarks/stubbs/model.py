"""Stubb’s Waller Creek Amphitheater · Austin, Texas."""
from math import cos, pi, sin
from art import along, ashlar, brick, glass, lit, metal, standing_seam, warm

# Local axes follow the Red River Street front. The street is west (-X) and
# about three metres above the stage yard, which steps down east to the creek.
PLACE = {'name': 'Stubb’s Waller Creek Amphitheater',
 'at': [-97.73618263, 30.26869126],
 'angle': -18.24,
 'group': 'attraction',
 'order': 33,
 'view': [12, -14.5, 1.6, 19.4, 50, -145],
 'detail': 67,
 'replace': [[-1.11, -1.33, 3, 3], [6.21, -21.82, 3, 3], [31.14, -0.11, 3, 3]],
 'anchor': [17, -17, 9.4],
 'clear': [[12, -2.6, 34.5, 30], [16, -21, 17, 18]]}

RUBBLE = ashlar("cbb898")
STONES = ("ddd0b6", "bba687", "c3b191", "b09c80", "d5c4a2", "bcae97")
BRICK = brick("ab9276")
CAP = "b7a88e"
GALV = standing_seam("b3b9bb")
CEDAR = "8a6242"
TIMBER = "7a4b34"
BARN = "8d3f31"
TEAL = "3f5b54"
STEEL = metal("aab0b4")
DARK = "24252a"

# Top of the scalloped Red River parapet at one metre steps, south to north.
CREST = (5.85, 5.75, 5.95, 6.2, 6.2, 5.8, 5.7, 5.88, 5.6, 5.12, 5.05, 5.15,
         5.65, 5.9, 5.92, 5.75, 5.3, 5.08, 5.1, 5.4, 5.5)
WEST, SOUTH, NORTH, EAST = -5.5, -32.1, -12.1, 12.9
FLOOR = 1.32


def window(m, wall, s, z, w, h, lights, on=False, frame=TEAL):
    """Painted sash in a deep stone reveal. Only occupied rooms glow."""
    wall.panel(s, z, w, h, frame, .05)
    wall.panel(s, z+.11, w-.24, h-.22, warm("705c43") if on else glass("38474a"), .09)
    if m.detail:
        for j in range(1, lights):
            wall.panel(s-w/2+w*j/lights, z+.11, .07, h-.22, frame, .115)
        wall.panel(s, z+h*.5, w-.2, .08, frame, .12)
        wall.box(s, z-.13, w+.24, .2, .13, CAP, .08)


def street_front(m):
    """Rubble wall with a wavy crest under a cedar porch."""
    wall = m.wall((WEST, NORTH), (WEST, SOUTH))
    n = len(CREST)-1
    crest = CREST[::-1]
    step = 1 if m.detail else 2
    for i in range(0, n, step):
        a, b = wall.length*i/n, wall.length*(i+step)/n
        p, q = crest[i], crest[i+step]
        m.quad(wall.pt(a, -1), wall.pt(b, -1), wall.pt(b, q), wall.pt(a, p), RUBBLE)
        m.quad(wall.pt(b, 4.5, -.48), wall.pt(a, 4.5, -.48),
               wall.pt(a, p, -.48), wall.pt(b, q, -.48), RUBBLE)
        m.quad(wall.pt(a, p), wall.pt(b, q), wall.pt(b, q, -.48), wall.pt(a, p, -.48), CAP)
    for s in (0, wall.length):
        z = crest[0] if s == 0 else crest[-1]
        ring = [wall.pt(s, 4.5), wall.pt(s, 4.5, -.48), wall.pt(s, z, -.48), wall.pt(s, z)]
        m.quad(*(ring if s else ring[::-1]), RUBBLE)
    # Irregular field stones above the porch and between its openings.
    if m.detail:
        for i in range(230):
            s = .4+(i*7.3917) % (wall.length-.8)
            roof = i % 5 < 3
            top = min(crest[int(s*n/wall.length)], crest[min(n, int(s*n/wall.length)+1)])
            z = 4.55+(i*.317) % max(.12, top-5.0) if roof else 1.45+(i*.731) % 2.1
            if not roof and any(abs(s-c) < w/2+.45 for c, w in BAYS):
                continue
            w, h = .36+(i*.13) % .26, .24+(i*.071) % .15
            corners = [wall.pt(s+w*u, z+h*v, .03) for u, v in
                       ((-.5, .3), (-.2, 0), (.38, .08), (.5, .62), (.1, 1), (-.4, .85))]
            for a, b in zip(corners[1:], corners[2:]):
                m.tri(corners[0], a, b, STONES[i % 6])
    for k, (s, w) in enumerate(BAYS):
        if k in (0, 3, 6):
            wall.panel(s, FLOOR, w, 2.35, TIMBER, .05)
            wall.panel(s, FLOOR+.95, w*.6, 1.05, warm("705c43") if k == 3 else glass("2f3533"), .09)
        else:
            window(m, wall, s, FLOOR+.72, w, 1.62, 3 if w > 1.7 else 2, k in (2, 5))
    # Shallow metal roof on rough cedar posts, with a raised walk below.
    y, d = (SOUTH+NORTH)/2, NORTH-SOUTH
    m.box(-7.5, y, .1, 3.95, d, FLOOR-.1, "b9aa93")
    a, b, lo, hi = SOUTH-.1, NORTH+.1, 4.08, 4.36
    m.quad((-9.45, b, lo), (-9.45, a, lo), (WEST, a, hi), (WEST, b, hi), GALV)
    m.quad((-9.45, a, lo-.09), (-9.45, b, lo-.09), (WEST, b, hi-.09), (WEST, a, hi-.09), "a5754b")
    m.box(-9.45, y, lo-.2, .08, d+.2, .21, metal("8f9699"))
    m.box(-9.1, y, lo-.36, .2, d-.1, .24, CEDAR)
    count = 9
    for j in range(count):
        v = SOUTH+.35+(d-.7)*j/(count-1)
        m.column(-9.1, v, FLOOR, .15, lo-FLOOR-.3, CEDAR, 6 if m.detail else 4, .12, cap=False)
        if m.detail:
            m.beam((-9.35, v, lo-.17), (WEST, v, hi-.17), .07, CEDAR, 4)
    if m.detail:
        # Stock tanks with yucca stand between alternate posts.
        for v in (-29.4, -24.6, -19.8, -15.0):
            m.column(-9.0, v, FLOOR, .5, .62, STEEL, 10, cap="6a563f")
            for j in range(9):
                a = j*2.4
                m.tri((-9+.09*sin(a), v-.09*cos(a), FLOOR+.6), (-9-.09*sin(a), v+.09*cos(a), FLOOR+.6),
                      (-9+.62*cos(a), v+.62*sin(a), FLOOR+1.15+.25*(j % 3)), "7f9a63")
                m.tri((-9-.09*sin(a), v+.09*cos(a), FLOOR+.6), (-9+.09*sin(a), v-.09*cos(a), FLOOR+.6),
                      (-9+.62*cos(a), v+.62*sin(a), FLOOR+1.15+.25*(j % 3)), "7f9a63")
    for v in (-30, -26, -22, -18, -14):
        m.light(-7.6, v, 2.1, 1.85, "ffbe73")


# Centre along the wall from the north corner, and width.
BAYS = ((1.9, 1.25), (4.4, 1.2), (6.9, 1.3), (9.3, 1.25), (12.2, 2.1), (15.0, 1.3), (17.0, 1.2), (18.9, 1.15))


def restaurant(m):
    y, d = (SOUTH+NORTH)/2, NORTH-SOUTH
    # Closed block and its white membrane roof. The east side is an open deck.
    x0, x1 = WEST+.03, 7.5
    ring = [(x0, SOUTH), (x1, SOUTH), (x1, NORTH), (x0, NORTH)]
    m.prism(ring, -5, 1.0, RUBBLE, cap=False)
    m.prism(ring, 1.0, 4.72, BRICK, cap=False)
    m.cap(ring, 4.72, "dedbd2")
    # Long gable, white toward the street and bare metal toward the creek.
    a, b, l, p, r, e, top = -28.3, NORTH-.05, .5, 3.4, 7.1, 4.8, 6.85
    m.quad((l, b, e), (l, a, e), (p, a, top), (p, b, top), standing_seam("d8d7d0"))
    m.quad((r, a, e), (r, b, e), (p, b, top), (p, a, top), standing_seam("8f979b"))
    m.tri((l, a, e), (r, a, e), (p, a, top), "b9aa93")
    m.tri((r, b, e), (l, b, e), (p, b, top), BRICK)
    # Eighth Street wall. Brick piers stand on a rubble lower storey.
    south = m.wall((WEST, SOUTH), (EAST, SOUTH))
    south.box(south.length/2, 1.0, south.length, .34, 4.3, BRICK, -.17, top=CAP)
    south.box(south.length/2, -5, south.length, .34, 6, RUBBLE, -.17)
    south.box(south.length/2, .92, south.length, .16, .18, CAP, .06)
    for s, z in ((.45, 6.1), (3.4, 5.8), (6.4, 5.5), (9.4, 5.45), (12.6, 5.5), (15.4, 5.35), (18.1, 5.5)):
        south.box(s, 1.0, .58, .2, z-1.0, BRICK, .1, top=CAP)
    for i, s in enumerate((4.9, 7.9, 11.0, 14.0, 16.8)):
        if i < 3:
            south.panel(s, 2.75, .95, .85, "5b2b29", .04)
        else:
            window(m, south, s, 2.0, .95, 1.75, 2, i == 4)
        if i:
            south.panel(s, -1.2, 1.15, 1.6, "5b2b29", .04)
    # Tapered masonry vent and two chimneys.
    m.box(7.4, SOUTH-.02, 4.9, .8, .7, .95, "b9a78c")
    m.column(7.4, SOUTH-.02, 5.85, .52, .85, "c9bda6", 4, .1, phase=pi/4)
    m.box(3.9, NORTH-.75, 5.4, 1.1, .8, 2.5, brick("93573f"), top=DARK)
    m.box(-4.4, SOUTH+1.0, 4.7, .75, .75, 1.75, brick("93573f"), top=DARK)
    # Rooftop plant recorded behind the parapet.
    for u, v, w, h, k in ((-2.4, -26.2, 3.0, 2.0, 1.7), (-1.2, -19.6, 1.7, 1.7, 1.35), (6.2, -29.6, 1.4, 1.2, .8)):
        m.box(u, v, 4.72, w, h, k, "b4b8b5", top="8f9593")
        if m.detail:
            m.column(u, v, 4.72+k, .45, .12, DARK, 8)
    north = m.wall((x1, NORTH), (x0, NORTH))
    for i, s in enumerate((2.6, 5.4, 8.6, 11.2)):
        window(m, north, s, 2.0, 1.1, 1.75, 2, i == 1)
    # Blank red blade sign above the Eighth Street stair.
    m.box(EAST-.1, SOUTH-1.05, 2.5, .2, .62, 3.3, "b5282b")
    m.box(EAST-.1, SOUTH-1.05, 4.75, .24, 2.0, .62, "b5282b")
    m.beam((EAST-.1, SOUTH, 5.05), (EAST-.1, SOUTH-.2, 5.05), .05, DARK, 4)


def decks(m):
    """Two covered levels overlook the stage from the restaurant side."""
    x0, x1, a, b = 7.5, EAST-.1, SOUTH+.34, NORTH-.9
    cx, cy, w, d = (x0+x1)/2, (a+b)/2, x1-x0, b-a
    m.box(cx, cy, 1.0, w, d, .3, TIMBER, top="9a8468")
    m.box(cx, cy, -5, w, d, 3.3, "8e8172", top="a8977d")
    m.box(cx+.15, cy, 4.62, w+.5, d+.3, .2, TIMBER, top=standing_seam("a9b0b2"))
    wall = m.wall((x0, a), (x0, b))
    for i in range(5):
        s = 2+i*3.6
        if i == 2:
            wall.panel(s, 1.3, 1.1, 2.4, TIMBER, .05)
            wall.panel(s, 2.3, .7, 1.1, warm("705c43"), .09)
        else:
            window(m, wall, s, 2.0, 1.1, 1.9, 2, i in (0, 3))
    for j in range(6):
        v = a+.12+(d-.24)*j/5
        m.box(x1-.1, v, -1.9, .2, .2, 6.6, "6f3f33")
    rails(m, [(x1, a, 1.3), (x1, b, 1.3)])
    rails(m, [(x1-1.7, b, 1.3), (x0, b, 1.3)])
    # Stair from the north end down into the yard.
    n = 14 if m.detail else 5
    for j in range(n):
        z = 1.3-3.1*(j+1)/n
        m.box(x1-.85, b+4.6*(j+.5)/n, z-.16, 1.5, 4.6/n+.04, .18, TIMBER, top="a8855f")
    for x in (x1-1.62, x1-.08):
        m.beam((x, b, 1.05), (x, b+4.6, -1.95), .13, "6f3f33", 4)
        rails(m, [(x, b, 1.3), (x, b+4.6, -1.8)])
    if m.detail:
        for v in (-29, -25.6, -22.2, -18.8, -15.4):
            m.box(cx-.2, v, 2.0, 3.1, .85, .08, "c0915b")
            for s in (-1.2, 1.2):
                m.box(cx-.2+s, v, 1.3, .1, .6, .7, TIMBER)
            for s in (-.75, .75):
                m.box(cx-.2, v+s, 1.7, 2.7, .3, .07, DARK)
    for v in (-27, -20, -15):
        m.light(cx, v, 2.2, 2.2, "ffb769")


def rails(m, path):
    (x, y, z), (u, v, w) = path
    m.beam((x, y, z+1.05), (u, v, w+1.05), .05, "6f3f33", 4)
    if m.detail:
        n = max(2, round(((x-u)**2+(y-v)**2)**.5/.36))
        for j in range(n+1):
            a, b, c = along(*path, j/n)
            m.wire((a, b, c), (a, b, c+1.05), .022, "6f3f33")


def shell(m):
    """Cream fabric between two leaning arches that share their feet."""
    def at(i, j, n, k, inside=0.):
        t = pi*i/n
        up, f = sin(t), j/k
        rise = up**1.6
        front, rear = -21.5+7.2*up**2.2, -21.5-11.3*up**2.2
        z = 1.8+rise*(5.35*(1-f)+3.65*f)-3.6*f*(1-f)*up
        r = 6.35-inside
        return 19.6-r*cos(t), front+(rear-front)*f, z-inside
    n, k = (18, 7) if m.detail else (10, 3)
    for i in range(n):
        for j in range(k):
            a, b, c, d = at(i, j, n, k), at(i, j+1, n, k), at(i+1, j+1, n, k), at(i+1, j, n, k)
            m.quad(a, d, c, b, "efe9da")
            a, b, c, d = (at(*q, n, k, .1) for q in ((i, j), (i, j+1), (i+1, j+1), (i+1, j)))
            m.quad(a, b, c, d, "cdb98f")
        for j, r in ((0, .15), (k, .11)):
            m.beam(at(i, j, n, k), at(i+1, j, n, k), r, STEEL, 5 if m.detail else 3)
    # Raised stage, black surround and the masts under the arch feet.
    deck = [(14.1, -20.2), (14.6, -24.5), (16.5, -29), (18, -31), (21.2, -31),
            (22.7, -29), (24.6, -24.5), (25.1, -20.2), (23.2, -18.9), (16, -18.9)]
    m.prism(deck, -6.6, -.75, "39322e", cap="4b4038")
    back = deck[1:7]
    tops = (2.9, 4.2, 4.75, 4.75, 4.2, 2.9)
    for (p, q), h, g in zip(zip(back, back[1:]), tops, tops[1:]):
        m.quad((*p, -.75), (*q, -.75), (*q, g), (*p, h), "2b2c31")
        m.quad((*q, -.75), (*p, -.75), (*p, h), (*q, g), "1d1d22")
    for x in (13.25, 25.95):
        m.beam((x, -21.5, -3.5), (x, -21.5, 1.9), .16, STEEL, 6)
    # Front towers and the upstage goalpost, simplified as lattice trusses.
    for x in (15.4, 23.8):
        truss(m, (x, -18.4, -2.6), (x, -18.4, 3.1))
        m.box(x, -18.3, 1.0, .75, .6, 2.0, DARK)
    for x in (17.0, 22.2):
        truss(m, (x, -25.6, -.75), (x, -25.6, 3.0))
    truss(m, (16.8, -25.6, 3.0), (22.4, -25.6, 3.0))
    # Low crowd barrier.
    m.box(19.6, -17.2, -2.4, 9.4, .1, 1.5, metal("4a4d52"))
    if m.detail:
        for i in (4, 5, 6, 7, 11, 12, 13, 14):
            x, y, z = at(i, 0, n, k, .35)
            m.box(x, y-.1, z-.2, .3, .3, .34, DARK)
        for j in range(5):
            x = 17.4+j*1.1
            m.box(x, -25.5, 2.55, .24, .24, .3, lit(("ff9a55", "8fb6ff", "ffd08a")[j % 3]))
        for y in (-22.4, -27):
            m.wire((13.25, -21.5, 1.9), (12.9, y, 4.6), .03, "8d9294")
            m.wire((25.95, -21.5, 1.9), (28.2, y+1.5, -3.5), .03, "8d9294")
    m.light(17.5, -23, .6, 4.2, "ff9d5c")
    m.light(21.7, -23, .6, 4.2, "9c8dff")


def truss(m, a, b, w=.2):
    if not m.detail:
        m.beam(a, b, .15, STEEL, 4)
        return
    flat = abs(a[2]-b[2]) < .1
    def corner(p, i):
        s, t = ((-w, -w), (w, -w), (w, w), (-w, w))[i]
        return (p[0], p[1]+s, p[2]+t) if flat else (p[0]+s, p[1]+t, p[2])
    n = 8
    for i in range(4):
        m.beam(corner(a, i), corner(b, i), .04, STEEL, 3)
        for j in range(n):
            m.wire(corner(along(a, b, j/n), (i+j) % 4), corner(along(a, b, (j+1)/n), (i+j+1) % 4), .02, "aab0b4")


def planks(m, a, b, z, h, step=1.1):
    """Fence of salvaged boards. A single tint carries the distant view."""
    tones = ("6d5748", "8b7763", "5b4a40", "9b8b78", "7c3f33", "77858a")
    wall = m.wall(a, b)
    if not m.detail:
        wall.box(wall.length/2, z, wall.length, .16, h, tones[0])
        return
    n = round(wall.length/step)
    for i in range(n):
        wall.box((i+.5)*wall.length/n, z, wall.length/n, .16, h, tones[(i*5+i//3) % 6])


def yard(m):
    with m.drape():
        m.cap([(-1.8, 23.6), (-1.8, 13), (-5.2, 13), (-5.2, 8.4), (.6, 8.4), (.6, -1), (6, -1), (6, -7.7),
               (-5.3, -7.7), (-5.3, -12), (6.2, -12),
               (13, -12.6), (13.4, -19), (25.8, -19), (28.2, -14), (28.4, 8), (23.6, 8), (23.6, 13.2),
               (17.4, 13.4), (15.4, 23.6)], .22, "c9a97e")
    # Red River service building and its lean-to beside the entry gate.
    m.prism([(-5.5, -7.9), (.2, -7.9), (.2, 8), (-5.5, 8)], -2.2, 4.3, BARN, cap=False)
    m.quad((-5.8, 8.2, 5.05), (-5.8, .4, 5.05), (.5, .4, 4.7), (.5, 8.2, 4.7), standing_seam("a9afae"))
    m.quad((-5.8, .4, 4.55), (-5.8, -8.1, 4.55), (.5, -8.1, 4.2), (.5, .4, 4.2), standing_seam("9ba2a2"))
    # Fill the wedge under each slope with one board per side.
    for a, b, hi, lo in (((.4), 8, 5.0, 4.68), (-7.9, .4, 4.52, 4.22)):
        m.quad((-5.5, b, 4.2), (-5.5, a, 4.2), (-5.5, a, hi), (-5.5, b, hi), BARN)
        m.quad((.2, a, 4.2), (.2, b, 4.2), (.2, b, lo), (.2, a, lo), BARN)
        m.quad((-5.5, a, 4.2), (.2, a, 4.2), (.2, a, lo), (-5.5, a, hi), BARN)
        m.quad((.2, b, 4.2), (-5.5, b, 4.2), (-5.5, b, hi), (.2, b, lo), BARN)
    m.box(3.1, -4.6, -2.2, 5.7, 6.6, 4.2, "77543f", top=False)
    m.box(3.2, -4.6, 2.0, 6.2, 7.1, .28, TIMBER, top=standing_seam("99a19f"))
    front = m.wall((-5.5, 8), (-5.5, -7.9))
    for i, s in enumerate((2.4, 6.2, 10.0, 13.6)):
        window(m, front, s, 1.7, 1.25, 1.4, 2, i == 1, "583029")
    bar = m.wall((5.95, -7.9), (5.95, -1.3))
    bar.panel(3.3, -.55, 4.8, 1.5, "34302d", .03)
    for i in (0, 2):
        bar.panel(1.7+i*1.6, -.45, 1.2, 1.25, warm("7a6246"), .06)
    bar.box(3.3, -.75, 5.1, .6, .14, "b98a57", .25)
    # Red fence along the sidewalk between the two buildings.
    planks_red = m.wall((-5.5, -7.9), (-5.5, NORTH))
    planks_red.box(planks_red.length/2, .2, planks_red.length, .14, 3.1, BARN)
    # Creek-side bar with a single metal roof rising away from the yard.
    m.prism([(28.9, -8.6), (31.8, -8.6), (33.6, -5.6), (33.6, 7.9), (28.9, 7.9)], -5.5, .2, "6b5445", cap=False)
    m.quad((28.2, 8.2, .12), (28.2, -8.9, .12), (31.2, -8.9, 1.42), (31.2, 8.2, 1.42), standing_seam("a4a9a5"))
    m.quad((31.2, 8.2, 1.42), (31.2, -8.9, 1.42), (34, -5.7, .95), (34, 8.2, .95), standing_seam("8c9391"))
    for y, turn in ((-8.6, 1), (7.9, -1)):
        far = 31.8 if turn > 0 else 33.6
        pts = [(28.9, y, .2), (far, y, .2), (far, y, 1.05), (31.2, y, 1.4), (28.9, y, .4)]
        for i in range(1, 4):
            tri = (pts[0], pts[i], pts[i+1])
            m.tri(*(tri if turn > 0 else tri[::-1]), "6b5445")
    m.quad((33.6, -5.6, .2), (33.6, 7.9, .2), (33.6, 7.9, 1.0), (33.6, -5.6, 1.0), "6b5445")
    m.tri((31.8, -8.6, .2), (33.6, -5.6, .2), (33.6, -5.6, 1.0), "6b5445")
    m.tri((31.8, -8.6, .2), (33.6, -5.6, 1.0), (31.8, -8.6, 1.3), "6b5445")
    serve = m.wall((28.9, 7.9), (28.9, -8.6))
    for i in range(5):
        s = 2.1+i*3.1
        serve.panel(s, -1.45, 2.5, 1.35, warm("7a6246") if i in (1, 3) else "34302d", .05)
        serve.box(s+1.55, -2.7, .16, .16, 2.8, CEDAR, .5)
    serve.box(8.25, -1.62, 16, .6, .14, "b98a57", .26)
    planks(m, (30.2, -8.8), (27.0, -20), -4.2, 4.6)
    planks(m, (28.4, 13.2), (28.9, 8), -3.2, 3.4)
    # Low mix platform facing the stage.
    m.box(21.2, 2.4, -2.9, 4.0, 7.0, 1.4, TIMBER, top="8f7860")
    # Gate with a sunburst arch on the Red River side.
    g = m.wall((-5.5, 13.6), (-5.5, 8.1))
    for s in (0, g.length):
        g.box(s, .3, .2, .2, 3.0, "7e3d2e")
    for z in (.6, 2.0, 3.1):
        g.box(g.length/2, z, g.length, .1, .1, "7e3d2e")
    if m.detail:
        c = g.length/2
        path = [g.pt(c+c*cos(pi*i/10), 2.05+1.0*sin(pi*i/10)) for i in range(11)]
        m.rail(path, .045, "7e3d2e", 4)
        for q in path[1:-1]:
            m.wire(g.pt(c, 2.05), q, .02, "7e3d2e")
    # Oaks and pecans measured over the yard and between the buildings.
    for x, y, z, h in ((3.4, 2.6, -.4, 11.2), (12.2, -8.4, -1.6, 9.6), (24.8, 4.6, -2, 11.8), (25.6, -3.4, -2.2, 11.4)):
        m.tree(x, y, z, h, "Quercus virginiana")
    if m.detail:
        for y in (-9.6, -2.2, 4.8):
            m.column(27.6, y, -3.3, .08, 6.2, CEDAR, 6)
        for a, b in (((6.3, -7.2, 2.6), (27.6, -9.6, 2.8)), ((6.3, -2, 2.6), (27.6, -2.2, 2.8)),
                     ((.5, 6.8, 3.4), (27.6, 4.8, 2.8))):
            festoon(m, a, b, .9, 18)
    m.light(27.6, 0, -.6, 5.5, "ffb769")
    m.light(7.4, -4.6, .5, 4.5, "ffb769")


def festoon(m, a, b, sag, n, tint="ffe0a3"):
    """A slight catenary with individual bulbs on the near mesh."""
    def point(i):
        x, y, z = along(a, b, i/n)
        return x, y, z-sag*4*(i/n)*(1-i/n)
    for i in range(n):
        x, y, z = point(i)
        m.wire((x, y, z), point(i+1), .02, "584337")
        if i:
            m.box(x, y, z-.15, .11, .11, .14, lit(tint))


def build(m):
    street_front(m)
    restaurant(m)
    decks(m)
    shell(m)
    yard(m)
