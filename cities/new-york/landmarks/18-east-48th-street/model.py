"""18 East 48th Street. A 1928 brick loft tower stepped back to a copper roof."""
from art import brick, glass, metal, standing_seam, window, warm

PLACE = dict(name="18 East 48th Street", at=[-73.9770405, 40.7565769],
             angle=-29, group="building", view=[0, 2, 52, 19, 38, 226],
             detail=95, replace=[[0, 0, 12, 16]])

W = 11.67                 # half the lot. The street front faces local +Y.
FRONT, BACK = 14.4, -14.4
BASE, FLOOR = 14.1, 3.43
BRICK = brick("cbbca4")
STONE = "cbc2b1"
TRIM = "ded5c3"
CORNICE = "a09a83"
DECK = "8b8378"
COPPER = standing_seam("659783")
COPING = metal("6c9b89")
FRAME = "4d4740"
DARK = glass("4c5d68")
STAIR = 8.3               # west face of the narrow stair wing
BAYS = [-8.25, -2.75, 2.75, 8.25]
COLUMNS = [b+d for b in BAYS for d in (-1.33, 1.33)]
OUTER = [x for x in COLUMNS if abs(x) > 6]


def level(k):
    return BASE + FLOOR*k


def lit(side, floor, bay):
    n = (side*7919 + floor*613 + bay*97 + 11)*2654435761 & 0xffffffff
    n ^= n >> 15
    return n % 100 < 15


def opening(m, wall, s, k, side, bay, w=1.72, h=2.12, z=None):
    """One steel sash with a stone sill."""
    z = level(k)+.78 if z is None else z
    pane = window("8d9189" if bay % 2 else "79868a") if lit(side, k, bay) else DARK
    wall.panel(s, z, w, h, pane, .06)
    if m.detail:
        wall.panel(s, z+h*.46, w, .1, FRAME, .1)
        for x in (-w/6, w/6):
            wall.panel(s+x, z, .06, h, FRAME, .1)
        wall.panel(s, z-.17, w+.24, .17, TRIM, .1)
        wall.panel(s, z+h, w+.1, .1, FRAME, .1)


def north(m, y, xs, k, side, half=W):
    wall = m.wall((half, y), (-half, y))
    for i, x in enumerate(xs):
        opening(m, wall, half-x, k, side, i)


def plan(rear, front, inner=0, tip=0, shoulder=0, wing=None):
    """A setback floor, optionally with the projecting centre bay."""
    out = [(-W, rear), (STAIR, rear)]
    if wing is not None:
        out += [(STAIR, wing), (W, wing)]
    else:
        out += [(W, rear)]
    out += [(W, front)]
    if tip:
        out += [(shoulder, front), (inner, tip), (-inner, tip), (-shoulder, front)]
    return out + [(-W, front)]


def parapet(m, a, b, z, h=1.1):
    """Solid brick piers under pointed stone caps, joined by a coping."""
    wall = m.wall(a, b)
    wall.box(wall.length/2, z, wall.length, .3, h, BRICK, -.17, top=TRIM)
    if m.detail and wall.length > 3:
        n = max(2, round(wall.length/2.75)+1)
        for i in range(n):
            s = .35+(wall.length-.7)*i/(n-1)
            x, y = wall.xy(s, -.17)
            m.box(x, y, z+h, .62, .44, .16, TRIM, wall.angle, bottom=False)
            m.column(x, y, z+h+.16, .4, .28, TRIM, 4, 0, phase=wall.angle+.785)


def base(m):
    m.prism([(-W, BACK), (W, BACK), (W, FRONT), (-W, FRONT)], -.8, 7.8, STONE, DECK)
    m.prism([(-W, -12.7), (W, -12.7), (W, FRONT), (-W, FRONT)], 7.8, BASE, STONE, DECK)
    wall = m.wall((W, FRONT), (-W, FRONT))
    # Two tall loft storeys above the shops, three lights to every bay.
    for row, z in enumerate((5.45, 9.65)):
        for i, x in enumerate(BAYS):
            s = W-x
            for j, (dx, w) in enumerate(((-1.68, .92), (0, 2.28), (1.68, .92))):
                on = lit(3, row, i)
                wall.panel(s+dx, z, w, 2.85,
                           window("90958d") if on else DARK, .06)
                if m.detail and j != 1:
                    wall.panel(s+dx, z+1.62, w, .07, TRIM, .1)
            if m.detail:
                for dx in (-1.18, 1.18):
                    wall.box(s+dx, z, .14, .18, 2.85, TRIM, .08)
                wall.box(s, z-.2, 4.5, .24, .2, TRIM, .1)
    # The entrance bay and its tapered stone relief.
    door = W+2.75
    for x in (-8.25, 2.75, 8.25):
        s = W-x
        wall.panel(s, .65, 4.25, 3.15, window("827e72") if x == 2.75 else DARK, .07)
        if m.detail:
            wall.box(s, 3.8, 4.55, .3, .28, FRAME, .13)
            for dx in (-1.42, 0, 1.42):
                wall.panel(s+dx, .65, .1, 3.15, metal("8b7750"), .12)
    wall.panel(door, 0, 3.3, 2.75, warm("b7864b"), .08)
    if m.detail:
        gold = metal("bb965a")
        wall.panel(door, 2.05, 3.3, .2, gold, .13)
        for dx in (-1.62, -.8, 0, .8, 1.62):
            wall.panel(door+dx, 0, .1, 2.75, gold, .14)
        m.quad(wall.pt(door-1.7, 2.95, .09), wall.pt(door+1.7, 2.95, .09),
               wall.pt(door+1.02, 5.0, .09), wall.pt(door-1.02, 5.0, .09), "b9ae9c")
        for s, w in ((W-8.25, 4.9), (W+8.25, 4.9)):
            wall.panel(s, 0, w, .6, "8c8780", .05)
        m.light(*wall.xy(door, 1.2), 2.6, 4, "ffd49a", True)
    # Bracketed cornice where limestone changes to brick.
    wall.box(W, 13.32, 2*W, .55, .34, CORNICE, .2)
    wall.box(W, 13.66, 2*W, .95, .44, CORNICE, .4, top="77806b")
    if m.detail:
        for x in (-11.3, -5.9, -5.1, -.4, .4, 5.1, 5.9, 11.3):
            wall.box(W-x, 12.88, .4, .62, .5, STONE, .3)
        for i in range(56):
            wall.panel(.4+i*(2*W-.8)/55, 13.4, .19, .2, STONE, .5)
    # Plant and ducts on the low roof behind.
    m.box(4.6, -10.1, BASE, 3.6, 2.4, 4.1, metal("a1a49f"), top="b8bab5", bottom=False)
    if m.detail:
        for x in (-8.3, -5.4, -2.5):
            m.box(x, -11, BASE, 1.9, 1.7, 1.2, metal("aeb1ac"), bottom=False)
        for x in (3.7, 5.5):
            m.column(x, -10.1, 18.2, .65, .2, FRAME, 12)


def shaft(m):
    z = level
    centre = dict(inner=4.0, tip=FRONT, shoulder=5.8)
    upper = dict(inner=4.1, tip=10.9, shoulder=5.6)
    dormer = dict(inner=4.3, tip=9.15, shoulder=4.31)
    tiers = [
        (BASE, z(11), -8.4, FRONT, {}, -12.7),
        (z(11), z(12), -6.9, FRONT, {}, -12.7),
        (z(12), z(13), -6.9, 12.7, centre, -12.7),
        (z(13), z(14), -5.4, 12.7, centre, -12.7),
        (z(14), z(15), -5.4, 10.9, {}, -12.7),
        (z(15), z(16), -4.4, 10.9, {}, -12.7),
        (z(16), z(17), -4.4, 9.3, upper, -12.7),
        (z(17), z(18), -3.3, 9.3, upper, None),
        (z(18), z(19), -3.3, 8.35, dormer, None),
        (z(19), 80.5, -2.35, 8.35, dormer, -3.3),
        (80.5, 82.8, -2.35, 7.8, dormer, -3.3),
    ]
    for low, top, rear, front, bay, wing in tiers:
        m.prism(plan(rear, front, wing=wing, **bay), low, top, BRICK, DECK)

    # Street windows. Four pairs become a chamfered centre with side terraces.
    for k in range(20):
        if k < 12:
            north(m, FRONT, COLUMNS, k, 0)
        elif k < 14:
            north(m, 12.7, OUTER, k, 0)
            north(m, FRONT, (-1.35, 1.35), k, 4)
        elif k < 16:
            north(m, 10.9, COLUMNS, k, 0)
        elif k < 18:
            north(m, 9.3, OUTER, k, 0)
            north(m, 10.9, (-1.35, 1.35), k, 4)
        elif k == 18:
            north(m, 8.35, OUTER, k, 0)
        if k >= 18:
            north(m, 9.15, (-1.35, 1.35), k, 4)
        if 12 <= k < 14 or 16 <= k < 18:
            a, b, tip, back = (4.0, 5.8, FRONT, 12.7) if k < 14 else (4.1, 5.6, 10.9, 9.3)
            for i, wall in enumerate((m.wall((b, back), (a, tip)), m.wall((-a, tip), (-b, back)))):
                opening(m, wall, wall.length/2, k, 5, i, 1.15, 2)

    # Rear terraces step every second floor. The west wall clears its neighbour.
    for k in range(20):
        rear = -8.4 if k < 11 else -6.9 if k < 13 else -5.4 if k < 15 else -4.4 if k < 17 else -3.3 if k < 19 else -2.35
        front = 14.4 if k < 12 else 12.7 if k < 14 else 10.9 if k < 16 else 9.3 if k < 18 else 8.35
        wall = m.wall((-W, rear), (STAIR, rear))
        for i in range(6):
            opening(m, wall, 1.75+i*2.95, k, 1, i)
        if 4 <= k < 19:
            wall = m.wall((-W, front), (-W, rear))
            for i, y in enumerate((10.1, 7.5, 3.9, 1.3, -2.1, -4.7)):
                if rear+1.1 < y < front-1.2:
                    opening(m, wall, front-y, k, 2, i, 1.45)
        if k < 16:
            wall = m.wall((STAIR, -12.7), (W, -12.7))
            opening(m, wall, wall.length/2, k, 6, 0, 1.1, 1.7)

    # Terrace walls, bent around each projecting bay.
    for y, tip, a, b, k in ((FRONT, FRONT, 4.0, 5.8, 12), (10.9, 10.9, 4.1, 5.6, 16)):
        inner = 12.7 if k == 12 else 9.3
        for sign in (1, -1):
            # Stop where the angled bay meets the outer wall.
            ends = [(W, y), (a+.15, y)] if sign > 0 else [(-a-.15, y), (-W, y)]
            parapet(m, *ends, level(k))
            x = sign*W
            side = ((x, inner), (x, y-.34)) if sign > 0 else ((x, y-.34), (x, inner))
            parapet(m, *side, level(k))
    parapet(m, (W, 12.7), (5.8, 12.7), level(14))
    parapet(m, (-5.8, 12.7), (-W, 12.7), level(14))
    for k, a, b, tip, back in ((14, 4.0, 5.8, FRONT, 12.7), (18, 4.1, 5.6, 10.9, 9.3)):
        parapet(m, (b, back), (a, tip), level(k))
        parapet(m, (a, tip), (-a, tip), level(k), 1.25)
        parapet(m, (-a, tip), (-b, back), level(k))
    for y, k in ((-8.4, 11), (-6.9, 13), (-5.4, 15), (-4.4, 17), (-3.3, 19)):
        wall = m.wall((-W, y), (STAIR-1.1 if k < 17 else STAIR, y))
        wall.box(wall.length/2, level(k), wall.length, .25, .32, TRIM, -.13)


def stair_wing(m):
    """The rear wing ends in one long incline beside the main roof."""
    a, b = STAIR, W
    low, high = level(17), 86.1
    foot, head = -12.7, -4.5
    m.quad((a, foot, low), (b, foot, low), (b, head, high), (a, head, high), metal("b3b2aa"))
    for x, order in ((b, 1), (a, -1)):
        ring = [(x, foot, low), (x, -3.3, low), (x, -3.3, high), (x, head, high)][::order]
        m.quad(*ring, BRICK)
    m.quad((a, head, high), (b, head, high), (b, -3.3, high), (a, -3.3, high), DECK)
    m.box((a+b)/2, -2.15, 82.8, b-a, 2.3, high-82.8, BRICK, top=DECK, bottom=False)
    # Dark bays alternate with pale roofing on the incline.
    slope = (high-low)/(head-foot)
    for i in range(4):
        y0 = foot+.55+i*1.95
        y1 = y0+.85
        m.quad(*[(x, y, low+(y-foot)*slope+.09)
                 for x, y in ((a+.45, y0), (b-.4, y0), (b-.4, y1), (a+.45, y1))], glass("414b4f"))
    m.box(a+.5, -2.55, high, 1, 3.3, .8, BRICK, top=TRIM, bottom=False)
    m.box(a-.55, -6, BASE, 1.1, 4.6, 75.6-BASE, BRICK, top=DECK, bottom=False)


def crown(m):
    eave, ridge = 82.8, 90.9
    n0, n1, s1, s0 = 7.8, 3.1, 1.95, -2.35
    x = 11.3
    m.quad((x, n0, eave), (-x, n0, eave), (-x, n1, ridge), (x, n1, ridge), COPPER)
    m.quad((-x, s0, eave), (x, s0, eave), (x, s1, ridge), (-x, s1, ridge), COPPER)
    m.quad((-x, s1, ridge), (x, s1, ridge), (x, n1, ridge), (-x, n1, ridge), COPING)
    m.quad((x, s0, eave), (x, n0, eave), (x, n1, ridge), (x, s1, ridge), BRICK)
    m.quad((-x, n0, eave), (-x, s0, eave), (-x, s1, ridge), (-x, n1, ridge), BRICK)
    # Broad masonry ends rise just above the copper ridge.
    top = 92.35
    m.box(-10.45, 2.6, eave, 2.1, 3, top-eave, BRICK, top=TRIM, bottom=False)
    m.box(10.48, 2.6, eave, .8, 3, top-eave, BRICK, top=TRIM, bottom=False)
    m.box(11.25, .95, eave, .74, 6.3, top-.1-eave, BRICK, top=TRIM, bottom=False)
    # A gable carries the centre bay into the north slope.
    h, tip, back, eave2, peak = 4.3, 9.15, 5.2, 83.2, 86.9
    m.quad((h, tip, eave), (-h, tip, eave), (-h, tip, eave2), (h, tip, eave2), BRICK)
    m.tri((h, tip, eave2), (-h, tip, eave2), (0, tip, peak), BRICK)
    m.quad((h, back, eave), (h, tip, eave), (h, tip, eave2), (h, back, eave2), BRICK)
    m.quad((-h, tip, eave), (-h, back, eave), (-h, back, eave2), (-h, tip, eave2), BRICK)
    m.quad((h, back, eave2), (h, tip, eave2), (0, tip, peak), (0, back, peak), COPPER)
    m.quad((-h, tip, eave2), (-h, back, eave2), (0, back, peak), (0, tip, peak), COPPER)
    # Small housings on the south slope.
    m.box(-7.4, .45, 86.6, 1.3, 1.5, 3.4, COPING, bottom=False)
    for x in (-1.9, 2.1):
        m.box(x, -1, 84.2, 1.2, .9, 3, COPING, bottom=False)
    if m.detail:
        gable = m.wall((h, tip), (-h, tip))
        gable.panel(h, 83.5, 1.1, 1.45, DARK, .06)
        for a, b in (((h, tip, eave2), (0, tip, peak)), ((0, tip, peak), (-h, tip, eave2))):
            m.beam(a, b, .13, TRIM, 4)
        for y in (n1, s1):
            m.beam((-9.3, y, ridge+.05), (10, y, ridge+.05), .1, COPING, 4)
        for a, b in ((W, 4.4), (-4.4, -W)):
            m.beam((a, n0, eave+.02), (b, n0, eave+.02), .12, COPING, 4)


def build(m):
    base(m)
    shaft(m)
    stair_wing(m)
    crown(m)
