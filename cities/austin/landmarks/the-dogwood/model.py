"""The Dogwood · 715 West Sixth Street, Austin, Texas.

Local +X runs east along Sixth Street and +Y faces the street.
"""
from math import hypot
from art import ashlar, edges, glass, lit, metal, pavers, standing_seam, warm, washed, window
from architecture import mechanical

PLACE = {'name': 'The Dogwood',
 'at': [-97.7503108, 30.2698821],
 'angle': -18.05,
 'group': 'building',
 'view': [1.8, 6.5, 2.2, 20.15, 52, 168],
 'detail': 52,
 'replace': [[-.5, 0, 9, 24], [5.8, 17.9, 4.2, 3.6]],
 'anchor': [-.5, 19.4, 6.6]}

STONE = ashlar("eadcc0")
STUCCO = "cfc0a4"
BRICK = "ddd6c6"
ROOF = "dedbd1"
COPING = "a99b85"
BRONZE = metal("5a4941")
BLACK = metal("35322f")
TIMBER = "a96f43"
PALE_TIMBER = "bd8854"
HEDGE = "5c8740"
DARK = glass("37434a")


def inset(ring, t):
    """Mitred offset toward the inside of a counterclockwise ring."""
    out = []
    for i, (x, y) in enumerate(ring):
        a, b = ring[i-1], ring[(i+1) % len(ring)]
        u = ((x-a[0])/hypot(x-a[0], y-a[1]), (y-a[1])/hypot(x-a[0], y-a[1]))
        v = ((b[0]-x)/hypot(b[0]-x, b[1]-y), (b[1]-y)/hypot(b[0]-x, b[1]-y))
        turn = u[0]*v[1]-u[1]*v[0]
        out.append((x+t*(v[0]-u[0])/turn, y+t*(v[1]-u[1])/turn))
    return out


def parapet(m, ring, base, roof, top, wall, thick=.26):
    """Exterior walls around a recessed white membrane roof."""
    inner = inset(ring, thick)
    m.sides(ring, base, ring, top, wall)
    m.cap(ring, top, COPING, (inner[::-1],))
    for a, b in edges(inner):
        m.quad((*b, roof), (*a, roof), (*a, top), (*b, top), ROOF)
    m.cap(inner, roof, ROOF)


def pennant(m, a, b, color):
    """A plain cloth on an angled pole. No emblem."""
    m.beam(a, b, .035, "d9d4c8", 4)
    def at(t, drop, sway):
        return (a[0]+(b[0]-a[0])*t+sway, a[1]+(b[1]-a[1])*t, a[2]+(b[2]-a[2])*t-drop)
    p = [at(.98, 0, 0), at(.42, 0, 0), at(.36, .78, .16), at(.92, .9, .24)]
    m.quad(*p, color)
    m.quad(*p[::-1], color)


def spine(m):
    """Long masonry hall, parallel to the west property line."""
    hall = [(-7.43, -17.2), (.38, -17.2), (.38, 19.57), (-7.43, 19.57)]
    parapet(m, hall, -2, 4.3, 4.75, STUCCO)
    south, east, north, west = m.walls(hall)
    # Low metal shed on the alley.
    a, b = (-7.43, -20.02), (.5, -20.02)
    m.sides([a, b, (.5, -17.21), (-7.43, -17.21)], -2,
            [a, b, (.5, -17.21), (-7.43, -17.21)], 2.35, "b5a88f")
    m.quad((-7.6, -20.2, 2.36), (.66, -20.2, 2.36), (.66, -17.21, 2.95),
           (-7.6, -17.21, 2.95), standing_seam("a7afb1"))
    for x in (-7.43, .5):
        p = [(x, -20.02, 2.35), (x, -17.21, 2.35), (x, -17.21, 2.93)]
        m.tri(*(p if x > 0 else p[::-1]), "b5a88f")
    rear = m.wall(a, b)
    rear.panel(2.1, -.75, 1.1, 2.2, metal("6b655b"), .05)
    rear.panel(5.2, -.75, 1.9, 2.2, metal("77736a"), .05)
    # White painted brick where the hall faces the open patio.
    east.panel(33.6, 0, 6.2, 4.42, BRICK, .04)
    # Street front, measured west from the pylon.
    north.panel(3.22, .78, 1.95, 1.92, window("4d4a41"), .05)
    north.panel(5.18, .05, 1.08, 2.2, "80532f", .07)
    north.panel(5.18, 2.34, 1.08, .42, DARK, .07)
    north.panel(6.82, .05, 1.25, 2.62, "85735c", .05)
    north.box(3.22, .06, 2.1, .58, .68, metal("6b5143"), .36)
    north.box(3.22, .74, 1.9, .42, .3, HEDGE, .36)
    m.box(-3.1, 20.2, 3, 8.95, 1.72, .24, BRONZE, top="6f6257")
    if m.detail:
        north.panel(3.22, 1.72, 1.95, .07, BLACK, .08)
        for s in (2.24, 3.22, 4.2):
            north.panel(s, .78, .08, 1.92, BLACK, .09)
        for j in range(4):
            north.panel(4.79+.26*j, .1, .025, 2.1, "5f3d25", .09)
        north.box(5.52, 1, .05, .1, .5, metal("c0ae83"), .13)
        north.panel(6.02, 1.35, .3, .34, BLACK, .06)
        north.panel(4.55, 0, .13, 3, "bcae92", .1)
        north.panel(5.81, 0, .13, 3, "bcae92", .1)
        # Rail around the front step.
        for x in (-2.7, -6.9):
            m.beam((x, 19.8, .98), (x, 21.15, .98), .035, BLACK, 4)
        for x0, x1 in ((-6.9, -5.3), (-4.2, -2.7)):
            m.beam((x0, 21.15, .98), (x1, 21.15, .98), .035, BLACK, 4)
            m.beam((x0, 21.15, .16), (x1, 21.15, .16), .025, BLACK, 4)
            for j in range(9):
                x = x0+(x1-x0)*j/8
                m.wire((x, 21.15, .05), (x, 21.15, .98), .018, BLACK)
        # Scuppers and downpipes on the blind west wall.
        for s in (4.5, 12.2, 19.9, 27.6, 34.2):
            west.box(s, 3.94, .32, .2, .28, COPING, .09)
            west.box(s, -1.2, .11, .11, 5.14, "b3a58a", .07)
        for s in (8.3, 16, 23.7, 31.3):
            west.panel(s, -1.4, .05, 5.9, "bbad92", .025)
        south.panel(3.9, 3.35, 2.4, .5, "9f9382", .04)
    for s in (2.6, 4.15, 5.7, 7.1):
        north.box(s, 3.62, .17, .2, .44, lit("ffd09a"), .13)
        if m.detail:
            north.box(s, 4.06, .21, .24, .05, BLACK, .14)
            north.box(s, 3.57, .21, .24, .05, BLACK, .14)
    m.light(-4.3, 20.7, .75, 2.1, "ffc27d")
    # Stone pylon with a deliberately blank blade sign.
    m.box(-.46, 19.2, -1, 2.16, 2.46, 7.12, STONE, top=COPING)
    m.box(-.46, 19.2, 6.12, 2.28, 2.58, .08, COPING)
    m.box(-1.05, 20.67, 3.42, .92, .46, 2.55, BLACK)
    face = m.wall((-.59, 20.9), (-1.51, 20.9))
    for s in (.1, .82):
        face.panel(s, 3.56, .045, 2.27, lit("efe4cf"), .03)
    if m.detail:
        for z in (3.56, 5.785):
            face.panel(.46, z, .675, .045, lit("efe4cf"), .03)


def roof(m):
    """Packaged units, curbs and conduit on the hall and rear rooms."""
    for x, y, w, d, h in ((-3.7, 11.2, 2.2, 1.5, 1.12), (-2.1, 4, 1.75, 1.6, 1.15),
                          (-3.6, -.4, 1.6, 1.4, 1)):
        m.box(x, y, 4.3, w+.2, d+.2, .18, "9b9c96", bottom=False)
        mechanical(m, x, y, 4.48, w, d, h, metal("b3b7b5"), "8f9693", vents=2 if w > 2 else 1)
        if m.detail:
            m.box(x-w/2-.42, y, 4.3, .68, .62, .62, "c3c5c0", bottom=False)
            m.box(x+w/2+.35, y+.2, 4.38, .7, .1, .1, "8b8d88")
    for x, y in ((3.2, -8.8), (5.2, -5.9), (6.5, -6.6)):
        m.box(x, y, 3.3, .85, .72, .74, metal("a6aba8"), bottom=False)
        if m.detail:
            m.column(x, y, 4.04, .27, .07, "596066", 10)
    if m.detail:
        # Laps in the membrane, vent stacks and a conduit run.
        for y in range(-15, 19, 4):
            m.box(-3.52, y, 4.3, 7.2, .07, .025, "c9c6bb", bottom=False)
        for y in (5.4, 7.9, 10.4):
            m.box(5, y, 3.52, 8.6, .07, .025, "c9c6bb", bottom=False)
        m.box(-5.5, 4, 4.36, .09, 26, .09, "92928b", bottom=False)
        for x, y in ((-5.9, 15.2), (-1.3, 14.6), (-4.8, 7.5), (-6.1, -5.6),
                     (-1.7, -7.2), (-4.3, -12.4), (-2.2, -14.9)):
            m.column(x, y, 4.3, .13, .55, "a7a9a4", 7)
            m.column(x, y, 4.85, .21, .08, "7f837f", 7)
        for x, y in ((8.6, -9.4), (7.4, -1.4)):
            m.column(x, y, 3.3, .11, .5, "a7a9a4", 7)


def rooms(m):
    """Rear service rooms wrap an L-shaped open court."""
    plan = [(.44, -11.27), (11.29, -11.27), (11.29, -3.46), (9.2, -3.46),
            (9.2, .42), (2.93, .42), (2.93, -3.56), (.44, -3.56)]
    parapet(m, plan, -2, 3.3, 3.62, "d3c6ad", .22)
    walls = m.walls(plan)
    walls[4].panel(3.4, .1, 1, 2.1, metal("6c5846"), .05)
    walls[4].panel(1.5, 1.05, 1.15, 1, window("57574b"), .05)
    walls[5].panel(2, .1, .95, 2.1, metal("6c5846"), .05)
    walls[1].panel(2.5, .7, 1.2, 1.1, DARK, .05)
    walls[1].panel(5.4, .7, 1.2, 1.1, DARK, .05)
    walls[0].panel(3, -.7, 1.1, 2.15, metal("77705f"), .05)
    walls[0].panel(7.7, .7, 1.4, 1, DARK, .05)
    # Board fence between court and driveway.
    m.box(9.12, 1.63, -.4, .12, 2.36, 2.5, "805739")
    if m.detail:
        for j in range(8):
            m.box(9.2, .6+.294*j, -.3, .04, .24, 2.34, PALE_TIMBER if j % 2 else TIMBER)
        for w, s, z, a, h in ((walls[1], 2.5, .7, 1.2, 1.1), (walls[1], 5.4, .7, 1.2, 1.1),
                              (walls[0], 7.7, .7, 1.4, 1), (walls[4], 1.5, 1.05, 1.15, 1)):
            w.box(s, z-.1, a+.2, .16, .1, COPING, .05)
            w.panel(s, z, .06, h, BLACK, .08)
        m.box(1.7, -.6, .15, .5, 2.2, .45, "76543c")
        m.box(1.7, -.6, .6, .42, 2, .35, HEDGE)


def bar(m):
    """Open pavilion with a stone counter below rolling shutters."""
    x0, x1, y0, y1 = .46, 8.95, 2.88, 12.72
    m.box((x0+7.1)/2, (y0+11.05)/2, -1, 7.1-x0, 11.05-y0, 4.1, "6b5747", top=False)
    m.box(5.05, 8.01, 3.1, 9.02, 10.3, .42, BRONZE, top=ROOF)
    back = m.wall((x0, 2.86), (x1, 2.86))
    back.panel(4.25, -.6, 8.49, 3.7, STUCCO, .02)
    # Substantial plaster piers and the beam above each opening.
    for x, y in ((.92, 12.3), (8.5, 12.3), (8.5, 7.6), (8.5, 3.3)):
        m.box(x, y, -.6, .84, .84, 3.7, STUCCO, top=False)
    m.box(4.71, 12.3, 2.54, 6.74, .7, .56, STUCCO, top=False)
    m.box(8.5, 9.95, 2.54, .7, 3.86, .56, STUCCO, top=False)
    m.box(8.5, 5.45, 2.54, .7, 3.46, .56, STUCCO, top=False)
    # Counters.
    for x, y, w, d in ((4.71, 12.32, 6.74, .55), (8.52, 9.95, .55, 3.86), (8.52, 5.45, .55, 3.46)):
        m.box(x, y, -.6, w, d, 1.63, ashlar("9c7f63"), top=False)
        m.box(x, y, 1.03, w, d+.28 if w > d else d, .09, "4c3a2e")
    # A few back-bar panels stay lit. Displays are blank and dark.
    north, east = m.wall((7.1, 11.05), (x0, 11.05)), m.wall((7.1, y0), (7.1, 11.05))
    for s in (1.4, 3.9):
        north.panel(s, .95, 1.35, .72, warm("9c6c3b"), .05)
    east.panel(6.4, .95, 1.5, .72, warm("9c6c3b"), .05)
    m.light(4.7, 13, .9, 2.1, "ffb667")
    m.light(9.2, 9.8, .9, 2, "ffb667")
    if m.detail:
        for s in (.85, 2.6, 4.35, 5.8):
            north.panel(s, 1.85, 1.2, .67, DARK, .07)
        for s in (4.9, 6.6):
            east.panel(s, 1.85, 1.2, .67, DARK, .07)
        # Rolled shutters and paired timber brackets under the eave.
        m.beam((1.5, 12.72, 2.44), (7.9, 12.72, 2.44), .14, metal("a4a49c"), 7)
        for y, a in ((9.95, 1.8), (5.45, 1.6)):
            m.beam((8.92, y-a, 2.44), (8.92, y+a, 2.44), .14, metal("a4a49c"), 7)
        for x in (.92, 8.5):
            m.box(x, 12.93, 2.72, .3, .48, .36, "ddcfb2")
        for y in (3.3, 7.6, 12.3):
            m.box(9.18, y, 2.72, .54, .3, .36, "ddcfb2")
        for j in range(7):
            x = 1.9+.93*j
            m.box(x, 13.35, .72, .34, .34, .06, "77808a")
            m.column(x, 13.35, .06, .2, .66, "545a5e", 4, .13, cap=False)
        for x in (2, 4.7, 7.4):
            m.box(x, 13.2, 3.16, .8, .05, .22, "45413c")


def entry(m):
    """Hedged street wall and the freestanding timber gate canopy."""
    for a, b in ((.63, 3.5), (8.35, 11.1)):
        x, w = (a+b)/2, b-a
        m.box(x, 19.95, -.8, w, .86, 1.72, STONE, top=False)
        m.box(x, 19.95, .92, w+.04, .96, .09, "999384")
        m.box(x, 19.95, 1.01, w-.24, .58, .42, HEDGE)
    # Patio side return.
    m.box(10.98, 16.55, -.8, .24, 5.92, 2.4, STUCCO, top=COPING)
    # Roof falls gently away from the street.
    x0, x1, y0, y1 = 3.3, 8.3, 15.7, 20.1
    top = [(x0, y0, 2.86), (x1, y0, 2.86), (x1, y1, 3.18), (x0, y1, 3.18)]
    low = [(x, y, z-.24) for x, y, z in top]
    m.quad(*top, metal("998e7c"))
    m.quad(*low[::-1], PALE_TIMBER)
    for (a, b), (c, d) in zip(edges(low), edges(top)):
        m.quad(a, b, d, c, BRONZE)
    posts = [(3.75, 16.2), (7.85, 16.2), (3.75, 19.45), (7.85, 19.45)]
    for x, y in posts:
        m.box(x, y, -.4, .16, .16, 3.05, BRONZE, top=False)
    m.box(4.25, 18.15, -.3, 1, .24, 2, STUCCO, top=COPING)
    m.box(7.35, 18.15, -.3, 1, .24, 2, STUCCO, top=COPING)
    m.box(5.8, 18.15, .1, 2.06, .1, 1.95, TIMBER)
    m.light(5.8, 19.1, .7, 1.9, "ffc07a")
    if m.detail:
        for j in range(9):
            m.box(5.8, 18.22, .16+.21*j, 2, .05, .14, "854b2f" if j % 3 else PALE_TIMBER)
        for x, y in posts:
            s = 1 if x < 5 else -1
            m.beam((x, y, 1.95), (x+.62*s, y, 2.66), .05, BRONZE, 4)
        for j in range(6):
            x = 3.7+.84*j
            m.beam((x, 15.8, 2.58), (x, 20, 2.89), .055, TIMBER, 4)
        for x in (4.7, 6.9):
            m.box(x, 18.8, 2.7, .16, .16, .03, lit("ffe0aa"))
    pennant(m, (3.6, 19.98, 3.1), (2.35, 20.75, 4.7), "ce6b2c")
    pennant(m, (8, 19.98, 3.1), (9.25, 20.75, 4.6), "b03a3a")
    # Shade cloth over the pocket between hall and gate.
    p = [(.62, 13.7, 3.75), (3.02, 13.7, 3.4), (3.02, 17.7, 3.7), (.62, 17.7, 4.15)]
    m.quad(*p, "2f7a56")
    m.quad(*p[::-1], "2a6a4b")
    for x, y, z in p[1:3]:
        m.column(x, y, -.2, .06, z+.25, BRONZE, 5)


def patio(m):
    # Pecan and oak crowns along the driveway side. Heights are estimates.
    for x, y, h in ((12.3, 14.3, 7.2), (11.4, 7.8, 6.3), (12.7, 1.6, 6.8)):
        m.tree(x, y, .1, h, "oak")
    with m.drape():
        m.cap([(.4, 13.3), (10.86, 13.3), (10.86, 19.5), (.4, 19.5)], .05, pavers("b3967c"))
        m.cap([(.4, -3.5), (2.92, -3.5), (2.92, .45), (9.05, .45), (9.05, 2.85), (.4, 2.85)],
              .05, pavers("aaa08f"))
    if not m.detail:
        return
    for x, y in ((1.8, 15.2), (1.8, 17.5), (4.9, 14.9), (6.9, 14.9), (9.5, 15.2), (9.5, 17.4)):
        m.box(x, y, .98, .72, .72, .06, "7c5638")
        m.column(x, y, .05, .06, .93, BLACK, 5)
        for u, v in ((.58, 0), (-.58, 0), (0, .58), (0, -.58)):
            m.column(x+u, y+v, .05, .17, .66, "59616a", 4, .13)


def build(m):
    spine(m)
    roof(m)
    rooms(m)
    bar(m)
    entry(m)
    patio(m)
