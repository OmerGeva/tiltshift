"""Stratford Arms · 500 West Sixth Street, Austin, Texas.

Local +X follows Sixth Street eastwards, +Y follows San Antonio Street north.
Zero is the pavement, about 146.1 m in the 2017 lidar.
"""
from art import brick, glass, metal, standing_seam, warm, window

PLACE = {'name': 'Stratford Arms',
 'at': [-97.7474647, 30.2696154],
 'angle': -17.0,
 'group': 'building',
 'order': 95,
 'view': [-1, -1, 5.6, 19.6, 56, 330],
 'detail': 60,
 'replace': [[-0.5, 0, 5, 5]],
 'anchor': [0, -3, 14.6]}

BRICK = brick("b8a675")
PALE = brick("c6b991")
STONE = "ded3b8"
BLACK = metal("2b302f")
FRAME = "41352e"
DARK = glass("394a50")
ROOF = "e2e0d8"

LOW = -2.2
SHELF = 11.2          # top of the wide timber eave
DECK = 11.6
PARAPET = 12.38

PLAN = [(-6.1, -13.9), (6.4, -13.9), (6.4, 7.5), (2.3, 7.5), (2.3, 10.9),
        (-4.6, 10.9), (-4.6, 7.7), (-9.4, 7.7), (-9.4, .4), (-6.1, .4)]
INNER = [(-5.8, -13.6), (6.1, -13.6), (6.1, 7.2), (2.0, 7.2), (2.0, 10.6),
         (-4.3, 10.6), (-4.3, 7.4), (-9.1, 7.4), (-9.1, .7), (-5.8, .7)]


def opening(m, wall, s, z, w, h, seed, mullions=0, rail=True):
    """A dark sash with a pale sill. A few fixed rooms stay lit at both scales."""
    lit = seed in (5, 9, 11, 4, 16, 21, 29, 33, 10, 18, 24, 34, 41)
    if m.detail:
        wall.panel(s, z-.05, w+.2, h+.15, FRAME, .03)
        wall.box(s, z-.2, w+.42, .2, .17, STONE, .09)
    wall.panel(s, z, w, h, window("54666a") if lit else DARK, .06)
    if m.detail:
        if rail:
            wall.panel(s, z+h*.36, w, .08, FRAME, .085)
        for i in range(mullions):
            wall.panel(s+w*((i+1)/(mullions+1)-.5), z, .1, h, FRAME, .085)


def awning(m, wall, s, top, w, drop=.62, out=.85):
    """Sloping black canvas with a short valance and closed cheeks."""
    a, b = s-w/2, s+w/2
    p, q = wall.pt(a, top, .07), wall.pt(b, top, .07)
    r, t = wall.pt(b, top-drop, out), wall.pt(a, top-drop, out)
    u, v = wall.pt(b, top-drop-.2, out), wall.pt(a, top-drop-.2, out)
    m.quad(t, r, q, p, BLACK)
    m.quad(v, u, r, t, BLACK)
    m.tri(wall.pt(a, top-drop, .07), t, p, BLACK)
    m.tri(r, wall.pt(b, top-drop, .07), q, BLACK)


def diamond(m, wall, s, z, r, tint, out=.1):
    m.quad(wall.pt(s, z-r, out), wall.pt(s+r, z, out), wall.pt(s, z+r, out),
           wall.pt(s-r, z, out), tint)


def shell(m):
    m.sides(PLAN, LOW, PLAN, PARAPET, BRICK)
    m.cap(PLAN, PARAPET, STONE, holes=[INNER[::-1]])
    m.sides(INNER[::-1], DECK, INNER[::-1], PARAPET, PALE)
    m.cap(INNER, DECK, ROOF)
    # A continuous projecting eave below the parapet, wrapping the west corner.
    eave = [(-7, -14.8), (7.4, -14.8), (7.4, 7.45), (6.4, 7.45), (6.4, -13.9),
            (-6.1, -13.9), (-6.1, .4), (-9.4, .4), (-9.4, 3), (-10.3, 3),
            (-10.3, -.5), (-7, -.5)]
    m.prism(eave, SHELF-.34, SHELF, BLACK, metal("424744"))
    for x, y, u, v in [(-7, -14.8, 7.4, -13.9), (6.4, -13.9, 7.4, 7.45),
                       (-7, -13.9, -6.1, -.5), (-10.3, -.5, -6.1, .4),
                       (-10.3, .4, -9.4, 3)]:
        z = SHELF-.34
        m.quad((x, y, z), (x, v, z), (u, v, z), (u, y, z), "343836")


def brackets(m, wall, places):
    for s in places:
        wall.box(s, 10.42, .24, .72, .44, BLACK, .36)
        wall.box(s, 9.88, .28, .28, .54, BLACK, .14)


def belts(m, wall):
    """Pale string course, water table and the red band below the timber eave."""
    s, n = wall.length/2, wall.length
    wall.panel(s, 4.28, n, .27, STONE, .07)
    wall.panel(s, LOW, n, .42-LOW, STONE, .06)
    if m.detail:
        wall.panel(s, 3.98, n, .14, "978456", .05)


def front(m, w):
    belts(m, w)
    c = w.length/2
    # Shallow centre bay up to the eave.
    for side in (-1, 1):
        w.box(c+side*1.62, .42, .72, .22, 9.76, BRICK, .1)
        w.panel(c+side*1.62, 9.62, .86, .16, STONE, .24)
        w.panel(c+side*1.62, 4.28, .72, .32, STONE, .24)
    for j, (z, h) in enumerate([(2.05, 1.95), (5.35, 1.9), (8.5, 1.85)]):
        for k, side in enumerate((-1, 1)):
            s = c+side*4.02
            opening(m, w, s, z, 3.05, h, 2+j*4+k*3, 2)
            awning(m, w, s, z+h+.08, 3.25)
    opening(m, w, c, 4.95, 1.95, 1.75, 4, 2, False)
    opening(m, w, c, 7.9, 1.95, 2.6, 11, 2, False)
    # Paired timber doors beneath a shallow arch and glazed transom.
    w.panel(c, .05, 2.16, 2.6, FRAME, .08)
    w.panel(c, .08, 1.86, 2.02, "873d21", .11)
    w.panel(c, 2.2, 1.86, .52, warm("d9b57c"), .11)
    w.panel(c, 2.72, 1.55, .17, BLACK, .11)
    if m.detail:
        w.panel(c, .08, .07, 2.02, FRAME, .13)
        for q in (-.47, .47):
            for z in (.28, 1.2):
                w.panel(c+q, z, .56, .72, "a04d2c", .13)
        w.panel(c, 2.94, 2.3, .16, STONE, .13)
        for q in (-1.62, 1.62):
            w.box(c+q, 2.72, .28, .28, .56, BLACK, .4)
        # Small abstract coloured tile inlays.
        for z in (3.62, 7.24):
            w.panel(c, z-.18, 1.55, .36, "829b75", .09)
            w.panel(c, z-.11, 1.41, .22, "b8a675", .105)
            diamond(m, w, c, z, .25, "a94f35", .12)
        for q in (-1.62, 1.62):
            w.model.tri(w.pt(c+q-.15, 9.32, .23), w.pt(c+q, 8.8, .23),
                        w.pt(c+q+.15, 9.32, .23), "a94f35")
        for q in (-4, 4):
            w.panel(c+q, .75, .9, .5, DARK, .08)
    for q in (-1.62, 1.62):
        m.light(*w.pt(c+q, 2.95, .55), 3.2, "ffbd76", True)
    brackets(m, w, [.42, c-1.62, c+1.62, w.length-.42])
    # Low central rise in the parapet, over a small tile inset.
    a, b = c-1.95, c+1.95
    face = [(a, PARAPET-.02), (b, PARAPET-.02), (b, PARAPET+.12),
            (c+.8, PARAPET+.34), (c-.8, PARAPET+.34), (a, PARAPET+.12)]
    for out, sign in ((0.06, 1), (-.3, -1)):
        pts = [w.pt(s, z, out) for s, z in face][::sign]
        for i in range(1, 5):
            m.tri(pts[0], pts[i], pts[i+1], BRICK)
    for (s, z), (t, y) in zip(face[1:], face[2:]+face[:1]):
        m.quad(w.pt(s, z, .06), w.pt(s, z, -.3), w.pt(t, y, -.3), w.pt(t, y, .06), STONE)
    if m.detail:
        diamond(m, w, c, 11.98, .27, "829b75", .09)
        diamond(m, w, c, 11.98, .15, "a94f35", .11)
        for s in (.45, c-1.5, c+1.5, w.length-.45):
            diamond(m, w, s, 11.98, .13, "829b75", .09)


def east(m, w):
    belts(m, w)
    bays = [(1.85, 1.75), (5.25, 1.25), (7.85, 1), (10.55, .92), (12.1, .92),
            (14.35, .92), (15.9, .92), (18.25, .92), (19.8, .92)]
    for j, (z, h) in enumerate([(1.75, 2.15), (5.3, 1.9), (8.45, 1.85)]):
        for i, (s, width) in enumerate(bays):
            opening(m, w, s, z, width, h, 3+i+j*11)
    if m.detail:
        for s, width in bays:
            w.panel(s, .5, width, .58, DARK, .08)
        for s in (12.4, 13.6, 14.8, 16, 17.2):
            w.box(s, .74, .82, .24, .68, "858b87", .13)
    brackets(m, w, [.42, 3.55, 6.7, 9.2, 11.32, 13.25, 15.12, 17.1, 19.02, 21])


def west(m, wing_south, wing_west, main):
    for w in (wing_south, wing_west, main):
        belts(m, w)
    # Main face, listed as distance from the inner corner toward Sixth Street.
    bays = [(1.35, .85), (3.0, .85), (5.8, 1.0), (8.9, 1.1), (12.1, 1.75)]
    for j, (z, h) in enumerate([(1.75, 2.15), (5.6, 1.65), (8.45, 1.85)]):
        for i, (s, width) in enumerate(bays):
            if j or i > 3:
                opening(m, main, s, z, width, h, 8+i+j*7)
        if j:
            opening(m, wing_south, 1.65, z, 1.0, h, 31+j)
        for i, s in enumerate((1.75, 5.35)):
            opening(m, wing_west, s, z, 1.05, h, 23+i+j*5)
    brackets(m, main, [.8, 4.45, 7.3, 10.5, 13.9])
    brackets(m, wing_south, [.35, 2.45])
    # The rust-coloured flue runs up the outside of the northwest wing.
    wing_west.box(2.75, 0, .42, .4, 12.62, "a45e37", .23)


def atrium(m):
    """Glazed 1980s stair hall against the brick rear wing, with a sloping top."""
    a, b, y, n = -4.6, 2.3, 10.9, 13.2
    hi, lo = 11.15, 10.0
    pane = glass("425964")
    m.quad((b, n, LOW), (a, n, LOW), (a, n, lo), (b, n, lo), pane)
    m.quad((b, y, LOW), (b, n, LOW), (b, n, lo), (b, y, hi), pane)
    m.quad((a, n, LOW), (a, y, LOW), (a, y, hi), (a, n, lo), pane)
    m.quad((a, y, hi), (b, y, hi), (b, n, lo), (a, n, lo), glass("6c8188"))
    north = m.wall((b, n), (a, n))
    # Edge frame remains in the overview.
    north.box(north.length/2, lo-.12, north.length+.16, .18, .24, BLACK)
    for s in (0, north.length):
        north.box(s, LOW, .18, .18, lo-LOW, BLACK)
    for i, z in [(1, 3.45), (4, 6.75), (2, .3)]:
        north.panel(north.length*(i+.5)/6, z, .92, 1.8, window("766e58"), .04)
    if m.detail:
        for i in range(1, 6):
            north.box(north.length*i/6, LOW, .1, .14, lo-LOW, BLACK, .05)
            x = b-(b-a)*i/6
            m.beam((x, y, hi+.04), (x, n, lo+.04), .055, BLACK, 4)
        for z in (3.05, 6.35):
            north.box(north.length/2, z, north.length, .16, .18, BLACK, .05)
        for q in (b, a):
            for z in (3.05, 6.35):
                m.box(q, (y+n)/2, z, .12, n-y, .18, BLACK)
            m.box(q, (y+n)/2, LOW, .12, .1, 10.55-LOW, BLACK)


def rear(m, w, side):
    for j, (z, h) in enumerate([(1.95, 1.5), (5.3, 1.85), (8.45, 1.85)]):
        opening(m, w, w.length*.5, z, .85, h, 40+j)
    # Raised brick planter at the San Antonio Street corner.
    x, y, wide, deep = 4.3, 10.85, 3.9, 6.6
    m.box(x, y, LOW, wide, deep, 1.3-LOW, PALE, top="a9a493", bottom=False)
    m.box(x, y+deep/2-.18, 1.3, wide, .32, .42, PALE, top=STONE, bottom=False)
    m.box(x+wide/2-.18, y-.18, 1.3, .32, deep-.38, .42, PALE, top=STONE, bottom=False)
    m.ellipsoid(4.1, 12.7, 1.85, 1.2, .9, .75, "53683f", 7, 4)


def pavilion(m):
    """Twin hipped patio roofs over dark screens, west of the main block."""
    x0, x1 = -12, -6.95
    podium = [(x0, -8.35), (-6.1, -8.35), (-6.1, .3), (x0, .3)]
    m.prism(podium, LOW, 1.45, BRICK, "a39679")
    m.box(-9.15, -4.03, 1.45, 5.5, 8.4, 3.2, metal("343c42"), top=False, bottom=False)
    for y0, y1 in ((-8.4, -4.08), (-4.08, .28)):
        c = (y0+y1)/2
        ring = [(x0-.2, y0), (x1+.6, y0), (x1+.6, y1), (x0-.2, y1)]
        top = [(-9.9, c-.55), (-8.4, c-.55), (-8.4, c+.55), (-9.9, c+.55)]
        m.prism(ring, 4.45, 4.7, "d5cfbd", cap=False, bottom=True)
        m.prism(ring, 4.7, 5.85, standing_seam("d8d3c5"), cap=False, roof=top)
        m.box(-9.15, c, 5.8, 1.9, 1.5, .28, "eee8d8")
    if m.detail:
        w = m.wall((x0+.1, .2), (x0+.1, -8.25))
        for i in range(7):
            w.box(w.length*i/6, 1.45, .13, .14, 3.05, BLACK, .06)
        w = m.wall((-11.9, -8.23), (-6.4, -8.23))
        for i in range(5):
            w.box(w.length*i/4, 1.45, .15, .16, 3.05, STONE, .1)
    # Restaurant entry canopy, without its lettering.
    x, y, wide, deep = -8.35, -11.65, 1.9, 5.3
    for side in (-1, 1):
        for end in (-1, 1):
            m.box(x+side*(wide/2-.08), y+end*(deep/2-.1), LOW, .1, .1, 2.35-LOW, BLACK)
    m.box(x, y, 2.3, wide, deep, .45, BLACK)
    e = deep/2
    a, b = x-wide/2, x+wide/2
    m.quad((a, y-e, 2.75), (x, y-e, 3.1), (x, y+e, 3.1), (a, y+e, 2.75), BLACK)
    m.quad((x, y-e, 3.1), (b, y-e, 2.75), (b, y+e, 2.75), (x, y+e, 3.1), BLACK)
    m.tri((a, y-e, 2.75), (b, y-e, 2.75), (x, y-e, 3.1), BLACK)
    m.tri((b, y+e, 2.75), (a, y+e, 2.75), (x, y+e, 3.1), BLACK)
    m.light(x, y, 2.15, 3.5, "ffbd76")
    # Low garden wall with an open metal rail.
    m.box(-11.0, -13.25, LOW, 2.7, .34, .95-LOW, BRICK, top=STONE, bottom=False)
    m.box(-12.18, -10.9, LOW, .34, 4.4, .95-LOW, BRICK, top=STONE, bottom=False)
    if m.detail:
        for i in range(9):
            m.box(-12.2+i*.31, -13.25, .95, .05, .05, .85, BLACK)
        m.box(-11.0, -13.25, 1.8, 2.6, .07, .07, BLACK)


def roof(m):
    """Chimney stacks on both long walls and low plant seen in lidar."""
    def stack(x, y, w, d, top):
        m.box(x, y, DECK, w, d, top-DECK-.16, BRICK, top=False)
        m.box(x, y, top-.16, w+.12, d+.12, .16, PALE)
    for y in (-10.7, -5.05, -1.4, 2.45):
        stack(6.05, y, .82, 1.25, 13.32)
    for y in (-10.35, -4.8, -1.35):
        stack(-5.72, y, .8, 1.15, 13.3)
    for x, y in ((-9.0, 2.0), (-8.98, 7.2), (-5.35, 7.3)):
        stack(x, y, .9, .9, 13.36)
    stack(2.35, 7.35, .8, .5, 13.2)
    # Flue elbow, the highest measured return.
    m.box(-8.75, 5.0, 12.2, 1.5, .4, .4, "a45e37")
    m.box(-7.45, 5.3, DECK, 1.15, 1.2, 13.72-DECK, "b87a56")
    m.box(.65, 9, DECK, 2.6, 2.2, .72, "d8d4c8", bottom=False)
    for x, y, w, d, h in [(-1.2, 3.55, 1.25, 1.1, 1.15), (.35, 3.9, 1.1, 1.05, 1.05),
                          (1.65, 3.35, 1.1, 1.1, 1.3), (3.9, -8.95, .8, .9, .95)]:
        m.box(x, y, DECK, w, d, h, "8b9492", bottom=False)
        if m.detail:
            m.column(x, y, DECK+h, .36, .07, "505b5c", 10)
    m.box(-.45, -8.5, DECK, 1.35, 1.35, .42, "aba89e", top="9a5a47", bottom=False)
    if m.detail:
        m.beam((-.9, 3.1, DECK+.13), (-.9, -7.7, DECK+.13), .07, "b7b8b1", 4)
        m.beam((1.7, 2.8, DECK+.13), (5.7, 6.6, DECK+.13), .07, "b7b8b1", 4)


def build(m):
    shell(m)
    w = m.walls(PLAN)
    front(m, w[0])
    east(m, w[1])
    rear(m, w[2], w[3])
    west(m, w[8], w[7], w[9])
    atrium(m)
    pavilion(m)
    roof(m)
