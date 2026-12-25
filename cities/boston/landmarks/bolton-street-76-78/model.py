"""Paired wood-frame houses at 76 and 78 Bolton Street, South Boston.

Local X runs along the street, Y toward the rear yard. The survey gives the
plan and top. Lidar heights set the mansard, dormers, porch and rear deck.
Openings, trim and colours are simplified estimates.
"""
from art import glass, metal, shingle, warm, window

PLACE = dict(name="76–78 Bolton Street", group="building",
             at=[-71.0518697, 42.3414327], angle=-40.87,
             view=[0, -.8, 4.2, 21.05, 57, 343], detail=70,
             replace=[[(-6.06, -3.38), (6.1, -3.38), (6.1, 2.72), (4.12, 2.72),
                       (4.12, 3.62), (-3.57, 3.62), (-3.57, 2.98), (-6.06, 2.98)]])

FRONT, SLOPE = -4.0, -3.35      # wall face, and the mansard's upper edge
EAVE, ROOF, TOP = 6.12, 9.28, 9.38
BODY = [(-6.06, FRONT), (6.1, FRONT), (6.1, 2.72), (4.12, 2.72),
        (4.12, 3.62), (-3.57, 3.62), (-3.57, 2.98), (-6.06, 2.98)]
CROWN = [(-6.06, SLOPE), (6.1, SLOPE)] + BODY[2:]
BAYS = (-4.45, -1.5, 1.5, 4.45)

SIDING, COURSE = "aab6ba", "a2aeb3"
TRIM, TRIM_LOW = "eeeee8", "d2d5d2"
SLATE = shingle("87939a")
FLAT = "5c6267"
DECK = "b39472"
FOUNDATION = "8d8c87"
PANE = glass("4b6272")
LAMP = window("ffd49a")
SOFT = window("e8b980")


def opening(m, wall, s, z, w, h, pane=PANE, out=.0):
    """One sash. Every pane survives in the overview, trim does not."""
    if m.detail:
        wall.box(s, z-.1, w+.24, .1, h+.2, TRIM, out=out+.03)
        wall.panel(s, z, w, h, pane, out+.1)
        wall.box(s, z+h*.5-.03, w, .03, .06, TRIM, out=out+.115)
        wall.box(s, z-.17, w+.36, .2, .08, TRIM_LOW, out=out+.07)
    else:
        wall.panel(s, z-.08, w+.2, h+.16, TRIM, out+.05)
        wall.panel(s, z, w, h, pane, out+.1)


def shell(m):
    m.prism(BODY, -.6, .34, FOUNDATION, cap=False)
    # Continuous clapboard bands. The overview has one wall face per side.
    n = 20 if m.detail else 1
    for i in range(n):
        a, b = (.34+(EAVE-.34)*(i+j)/n for j in (0, 1))
        m.prism(BODY, a, b, COURSE if i % 2 else SIDING, cap=False)
    n = 10 if m.detail else 1

    def ring(t):
        return [(x, y+(q-y)*t) for (x, y), (_, q) in zip(BODY, CROWN)]
    for i in range(n):
        t, u = i/n, (i+1)/n
        a, b = ring(t), ring(u)
        z, top = (EAVE+(ROOF-EAVE)*q for q in (t, u))
        for k in range(1, len(BODY)):
            j = (k+1) % len(BODY)
            m.quad((*a[k], z), (*a[j], z), (*b[j], top), (*b[k], top),
                   COURSE if i % 2 else SIDING)
    a, b = BODY[:2]
    c, d = CROWN[:2]
    m.quad((*a, EAVE), (*b, EAVE), (*d, ROOF), (*c, ROOF), SLATE)
    m.cap(CROWN, ROOF, FLAT)

    # Pale metal edge visible around the whole flat roof.
    for wall in m.walls(CROWN):
        wall.box(wall.length/2, ROOF-.16, wall.length+.1, .16, TOP-ROOF+.16, TRIM, out=-.01)
    front = m.wall(*BODY[:2])
    front.box(front.length/2, EAVE-.14, front.length+.16, .3, .2, TRIM, out=.1)
    if m.detail:
        for x, y in BODY[:2]:
            m.box(x, y, .34, .2, .2, EAVE-.48, TRIM, top=False, bottom=False)
        for x, y in (BODY[2], BODY[4], BODY[5], BODY[7]):
            m.box(x, y, .34, .2, .2, ROOF-.5, TRIM, top=False, bottom=False)
        for x in (-5.94, 6.0):
            m.beam((x, FRONT-.02, EAVE), (x, SLOPE-.02, ROOF-.08), .08, TRIM, 4)
        front.box(front.length/2, .28, front.length, .08, .14, TRIM_LOW, out=.03)
        front.box(front.length/2, 3.62, front.length, .06, .12, TRIM, out=.03)


def dormers(m):
    for i, x in enumerate(BAYS):
        w = 1.38
        m.box(x, -3.66, 6.42, w, .76, 2.4, TRIM_LOW, bottom=False, top=False)
        m.box(x, -3.7, 8.8, w+.22, 1., .16, TRIM)
        wall = m.wall((x-w/2, -4.04), (x+w/2, -4.04))
        opening(m, wall, w/2, 6.82, .86, 1.62, LAMP if i == 2 else PANE)


def street(m):
    front = m.wall(*BODY[:2])
    for i, x in enumerate(BAYS):
        opening(m, front, x+6.06, 4.02, .94, 1.58, SOFT if i == 0 else PANE)

    # Shallow ground-floor bays either side of the shared porch.
    for x in (-4.45, 4.45):
        ring = [(x-.98, FRONT), (x-.7, -4.5), (x+.7, -4.5), (x+.98, FRONT)]
        m.prism(ring, .62, 3.06, TRIM, cap=False, bottom=True)
        over = [(x-1.08, FRONT), (x-.77, -4.6), (x+.77, -4.6), (x+1.08, FRONT)]
        back = [(x-1.08, FRONT), (x-.62, -4.16), (x+.62, -4.16), (x+1.08, FRONT)]
        m.prism(over, 3.06, 3.16, TRIM, cap=False, bottom=True)
        m.sides(over, 3.16, back, 3.4, SLATE)
        m.cap(back, 3.4, SLATE)
        for j, (a, b) in enumerate(zip(ring, ring[1:])):
            wall = m.wall(a, b)
            w = wall.length-.2 if j != 1 else 1.12
            pane = LAMP if x > 0 and j == 1 else PANE
            wall.panel(wall.length/2, 1.14, w, 1.62, pane, .03)
            if m.detail and j == 1:
                wall.box(wall.length/2, 1.14, .07, .04, 1.62, TRIM, out=.05)
                wall.box(wall.length/2, 1.93, 1.12, .04, .06, TRIM, out=.05)

    # Two front doors share a landing and a gently falling porch roof.
    m.box(0, -4.28, -.4, 5., .56, .72, "aaa69c", bottom=False)
    m.box(0, -4.7, -.4, 4.86, .3, .56, "b9b5aa", bottom=False)
    for x, tint in ((-.72, "6e3c38"), (.72, "36495a")):
        front.panel(x+6.06, .36, 1.2, 2.46, TRIM, .04)
        front.panel(x+6.06, .36, .92, 2.02, tint, .07)
        front.panel(x+6.06, 2.46, .92, .24, warm("ffd9a0"), .07)
        if m.detail:
            for z in (.62, 1.42):
                front.box(x+6.06, z, .6, .03, .6, tint, out=.085)
            m.column(x+(.34 if x < 0 else -.34), -4.12, 1.32, .035, .08, metal("c7b27c"), 6)
    for x in (-1.92, 1.92):
        opening(m, front, x+6.06, 1.12, .74, 1.5)
    a, b = -2.55, 2.55
    lo, hi = -4.95, FRONT+.01
    eave = [(a, lo), (b, lo), (b, hi), (a, hi)]
    under = [(*p, z) for p, z in zip(eave, (3.12, 3.12, 3.34, 3.34))]
    over = [(*p, z) for p, z in zip(eave, (3.34, 3.34, 3.58, 3.58))]
    m.quad(*over, SLATE)
    m.quad(*under[::-1], TRIM_LOW)
    for i in (0, 1, 3):
        j = (i+1) % 4
        m.quad(under[i], under[j], over[j], over[i], TRIM)
    for x in (-2.42, 0, 2.42):
        m.box(x, -4.84, -.3, .15, .15, 3.45, TRIM, top=False, bottom=False)
    for x in (-2.42, 2.42):
        m.box(x, -4.42, 1.04, .09, .76, .09, TRIM)
        if m.detail:
            for i in range(6):
                m.box(x, -4.13-i*.12, .3, .04, .04, .76, TRIM, top=False, bottom=False)
        else:
            m.box(x, -4.42, .42, .04, .76, .5, TRIM, bottom=False)
    if m.detail:
        m.box(0, -4.3, 3.02, .2, .2, .14, warm("ffd59a"))
    m.light(0, -4.45, 2.9, 3.2, "ffc27e")


def sides(m):
    right = m.wall(BODY[1], BODY[2])
    left = m.wall(BODY[7], BODY[0])
    for wall, base, lights in ((right, 1.15, {(1, 1)}), (left, 1.15, {(0, 2)})):
        spots = (1.65, 4.95) if wall is right else (2.0, 5.25)
        for col, s in enumerate(spots):
            for row, z in enumerate((base, 4.1, 7.0)):
                opening(m, wall, s, z, .8, 1.4, SOFT if (col, row) in lights else PANE)
    if m.detail:
        for x in (-6.15, 6.19):
            m.box(x, FRONT+.3, .1, .09, .09, EAVE-.1, TRIM_LOW, top=False)


def deck(m, ring, rails, posts):
    m.prism(ring, 3.2, 3.42, TRIM_LOW, cap=DECK, bottom=True)
    for x, y in posts:
        m.box(x, y, -.5, .14, .14, 4.93, TRIM, bottom=False)
    for a, b in rails:
        wall = m.wall(a, b)
        s = wall.length/2
        wall.box(s, 4.34, wall.length, .08, .09, TRIM)
        wall.box(s, 3.52, wall.length, .06, .07, TRIM_LOW)
        if m.detail:
            n = max(2, round(wall.length/.17))
            for i in range(1, n):
                wall.box(wall.length*i/n, 3.59, .035, .035, .75, TRIM, top=False)
        else:
            wall.box(s, 3.75, wall.length, .04, .36, TRIM_LOW)


def rear(m):
    wall = m.wall(BODY[4], BODY[5])
    for col, x in enumerate((2.9, .95, -.95, -2.75)):
        for row, z in enumerate((1.1, 4.1, 7.0)):
            if col == 3 and row == 1:
                continue
            opening(m, wall, 4.12-x, z, .86, 1.45, LAMP if (col, row) == (1, 1) else PANE)
    # The surveyed notches give each house a door to its raised deck.
    for a, b, x0 in ((BODY[6], BODY[7], 1.24), (BODY[2], BODY[3], .99)):
        notch = m.wall(a, b)
        for z in (.4, 3.45):
            opening(m, notch, x0, z+.05, 1.15, 2.08)
        opening(m, notch, x0, 7.0, .86, 1.45)
    L = [(-5.6, 5.4), (-5.6, 2.99), (-3.56, 2.99), (-3.56, 3.63), (-2.3, 3.63), (-2.3, 5.4)]
    deck(m, L, [((-2.34, 3.7), (-2.34, 5.36)), ((-2.34, 5.36), (-5.56, 5.36)),
                ((-5.56, 5.36), (-5.56, 3.06))],
         [(-2.36, 5.34), (-5.54, 5.34), (-3.95, 5.34)])
    R = [(4.13, 2.73), (6.02, 2.73), (6.02, 3.75), (4.13, 3.75)]
    deck(m, R, [((5.98, 2.8), (5.98, 3.71)), ((5.98, 3.71), (4.17, 3.71))],
         [(5.96, 3.69), (4.19, 3.69)])


def build(m):
    shell(m)
    dormers(m)
    street(m)
    sides(m)
    rear(m)
    # Two small vent pipes near the party wall.
    for x in (-.45, .45):
        m.column(x, 1.95, ROOF, .09, .26, metal("c9cdcc"), 8 if m.detail else 5)
