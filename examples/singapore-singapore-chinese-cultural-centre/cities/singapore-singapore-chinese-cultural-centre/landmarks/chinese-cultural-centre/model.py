"""Singapore Chinese Cultural Centre, 1 Straits Boulevard.

Local -Y is the glazed southwest front. Local -X faces the Conference Hall.
Heights and plan are estimates from storey counts and general views.
"""
from math import cos, sin, tau
from art import (brass, edges, glass, metal,
                 pavers, standing_seam, turf, warm, washed, window)

W, D = 29, 30                      # podium half width and half depth
BASE, SPLIT, SHELF, LIP, DECK = 6, 12.3, 22.5, 25.6, 28
GX0, GX1, GY0, GY1 = -19, 24, -26, 27   # glass crown
GLASS0, GARDEN, TOP = 32, 49.6, 54

PLACE = dict(name="Singapore Chinese Cultural Centre", at=[103.8495, 1.275881], angle=-31.7,
             group="attraction", view=[0, 0, 24, 18.75, 62, 68], detail=80,
             replace=[[(-W, -D), (W, -D), (W, D), (-W, D)]],
             lot=dict(ground=[-29.3, -33.4, 29.3, 30.3], surface="plaza"))

RED = standing_seam("9a402b")
RED_LIT = standing_seam("ab4b30")
FIN = metal("74301f")
INNER = metal("5d2a22")
WHITE = "dcdcd6"
SOFFIT = washed("d9d6cc")
CONCRETE = "a9aaa6"
PRECAST = "c2c6c7"
JOINT = metal("949b9f")
DARK = metal("26313b")
PANE = glass("34699f")
PANE2 = glass("3a71a8")
SLOT = glass("26394a")
TEAL = glass("5f9aa3")
FROST = glass("b4d6cd")
PAVE = pavers("a5a7a5")
PLANTER = metal("34383a")


def low(z):
    """Inset of the lower blocks, which taper upward."""
    return .08*(z-BASE)


def high(z):
    """Inset of the upper blocks, which taper downward."""
    return .1*(DECK-z)


def ring(x0, y0, x1, y1, inset, sides):
    """A rectangle with only its exposed sides (w s e n) moved in."""
    return [(x, y) for x, y in rectangle_of(x0+inset*("w" in sides), y0+inset*("s" in sides),
                                           x1-inset*("e" in sides), y1-inset*("n" in sides))]


def rectangle_of(x0, y0, x1, y1):
    return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]


def block(m, x0, y0, x1, y1, z0, z1, lean, sides, tint=RED, seams=(), under=SOFFIT):
    a, b = ring(x0, y0, x1, y1, lean(z0), sides), ring(x0, y0, x1, y1, lean(z1), sides)
    m.prism(a, z0, z1, tint, roof=b, cap=INNER)
    m.cap([p for p in a[::-1]], z0, under)
    if not m.detail:
        return
    for i, name in enumerate("senw"):
        if name not in sides:
            continue
        lo = m.wall(a[i], a[(i+1) % 4])
        hi = m.wall(b[i], b[(i+1) % 4])

        def at(s, z, out=.06):
            t = (z-z0)/(z1-z0)
            p, q = lo.pt(s*lo.length, z, out), hi.pt(s*hi.length, z, out)
            return tuple(u+(v-u)*t for u, v in zip(p, q))
        n = max(2, round(lo.length/1.1))
        for k in range(n):
            s, h = (k+.5)/n, .1/lo.length
            m.quad(at(s-h, z0), at(s+h, z0), at(s+h, z1), at(s-h, z1), FIN)
        for z in seams:
            m.quad(at(0, z-.06, .09), at(1, z-.06, .09), at(1, z+.06, .09), at(0, z+.06, .09), FIN)


def base(m):
    # Two open storeys: service walls to the northwest, glass hall to the southeast.
    m.box(-15, 2.5, 0, 18, 46, 10, CONCRETE, top=False, bottom=False)
    m.box(8, 3, 0, 27, 44, 9.7, SLOT, top=False, bottom=False)
    m.box(-4, -21, 0, 4, 2, 9, INNER, top=False, bottom=False)
    for x in (-23.5, -14.5):       # bearing walls below the west corner
        m.box(x, -24, 0, .9, 8, BASE+.2, CONCRETE, top=False, bottom=False)
    for x in (-5, 3, 11, 19, 26):
        m.column(x, -26, 0, .75, 9.8, CONCRETE, 12 if m.detail else 6, cap=False)
    for y in (-15, -4, 7, 17, 26):
        m.column(26, y, 0, .75, 9.8, CONCRETE, 12 if m.detail else 6, cap=False)
    # Suspended glazed room at the front.
    m.box(13, -22.8, 4.7, 17, 7.6, .5, WHITE)
    m.box(13, -22.8, 5.2, 16.6, 7.2, 4.6, TEAL, top=False, bottom=False)
    front, east = m.wall((-5.5, -19), (21.5, -19)), m.wall((21.5, -19), (21.5, 25))
    for wall, rooms in ((front, (1, 2, 5)), (east, (0, 3, 4, 9))):
        n = 7 if wall is front else 12
        for i in rooms:
            wall.panel((i+.5)*wall.length/n, .5, 2.7, 3.7, warm("c99b63"), .1)
        if m.detail:
            for i in range(n+1):
                wall.panel(i*wall.length/n, 0, .18, 9.7, DARK, .16)
            wall.panel(wall.length/2, 4.5, wall.length, .35, DARK, .18)
    room = m.wall((4.7, -26.4), (21.3, -26.4))
    for i in (1, 4, 5):
        room.panel((i+.5)*room.length/8, 5.9, 1.7, 3.1, window("a88f68"), .06)
    if m.detail:
        for i in range(9):
            room.panel(i*room.length/8, 5.2, .12, 4.5, WHITE, .1)


def podium(m):
    # Dark working floors behind the split shell.
    m.box(0, 1.5, 10, 48, 47, LIP-10, INNER, top=False, bottom=False)
    # The lower shell wraps the west corner, then rises along the other sides.
    block(m, -W, -D, -7, 3, BASE, SPLIT, low, "ws", seams=(9.2,))
    block(m, -7, -D, 4.5, 11, BASE, 9.7, low, "s")
    lower = ring(-7, -D, W, 11, low(9.7), "se")
    upper = ring(-7, -D, W, 11, low(SHELF), "se")
    m.prism(lower, 9.7, SHELF, RED, roof=upper, cap=INNER)
    m.cap(lower[::-1], 9.7, SOFFIT)
    block(m, -W, 11.2, W, D, BASE, SHELF, low, "wne", seams=(9.2, 14.6, 18.5))
    if m.detail:
        for i, n in ((0, 33), (1, 43)):
            a, b = m.wall(*lower[i:i+2]), m.wall(*upper[i:i+2])
            for k in range(n):
                s = (k+.5)/n
                p, q = a.pt(s*a.length, 9.7, .06), a.pt(s*a.length+.2, 9.7, .06)
                r, t = b.pt(s*b.length+.2, SHELF, .06), b.pt(s*b.length, SHELF, .06)
                m.quad(p, q, r, t, FIN)
    # The hanging west corner and one smaller, brighter leaning block.
    block(m, -W, -D, -19.2, -3, 13.3, LIP, high, "ws", seams=(17.4, 21.5))
    block(m, -W, 3.8, -18, 10.8, 9.2, SHELF, high, "w", RED_LIT, seams=(14.6,))
    # Continuous band and its pale, sloping underside.
    outer, inner = ring(-W, -D, W, D, high(LIP), "wsen"), ring(-W, -D, W, D, 5, "wsen")
    top = rectangle_of(-W, -D, W, D)
    m.sides(outer, LIP, top, DECK+.9, RED)
    for (a, b), (c, d) in zip(edges(outer), edges(inner)):
        m.quad((*d, LIP-.7), (*b, LIP), (*a, LIP), (*c, LIP-.7), SOFFIT)
    lip = ring(-W, -D, W, D, .55, "wsen")
    m.cap(top, DECK+.9, RED, [lip[::-1]])
    for a, b in edges(lip):
        m.quad((*b, DECK), (*a, DECK), (*a, DECK+.9), (*b, DECK+.9), INNER)
    m.cap(lip, DECK, PAVE)
    if m.detail:
        for a, b, c, d in zip(outer, outer[1:]+outer[:1], top, top[1:]+top[:1]):
            lo, hi = m.wall(a, b), m.wall(c, d)
            n = round(lo.length/1.1)
            for k in range(n):
                s = (k+.5)/n
                m.quad(lo.pt(s*lo.length, LIP, .06), lo.pt(s*lo.length+.2, LIP, .06),
                       hi.pt(s*hi.length+.2, DECK+.9, .06), hi.pt(s*hi.length, DECK+.9, .06), FIN)
    # Sky terrace in the front recess, and its small projecting room.
    m.box(-13, -26.4, SPLIT, 12, 4, .25, PAVE)
    m.box(-8.4, -25.6, 19.4, 2.8, 7, 3.3, WHITE)
    # Lit rooms seen through the splits.
    shelf = m.wall((-24, -22), (24, -22))
    for s in (15.5, 21, 33.5, 39):
        shelf.panel(s, SHELF+.1, 3.2, 2.1, warm("b98f60"), .08)
    split = m.wall((-24, 25), (-24, -22))
    for s in (23.3, 26):
        split.panel(s, 14, 1.8, 8, warm("a67f55"), .08)
    for y in (-20, -15, -9):
        m.box(-25.5, y, SPLIT, 1.8, 2.2, 1.05, warm("a98a63"), top=False, bottom=False)
    if m.detail:
        for x in range(-16, 27, 6):
            m.box(x, -26.2, SHELF, .35, .35, 2.7, DARK, top=False, bottom=False)
        # Escalator in the tall side opening.
        m.beam((-26.4, -2, 12.6), (-26.4, 3.2, 17.4), .45, DARK, 4)
        m.box(-13, -28.4, SPLIT+.25, 11, .7, .6, PLANTER)
    for x, h in ((-16.8, 5), (-11.4, 4.2)):
        m.tree(x, -26.8, SPLIT+.3, h)


def crown(m):
    # Recessed foyer on the podium roof.
    m.box(2.5, .8, DECK, 37, 47, 4.1, SLOT, top=False, bottom=False)
    m.box(-12, -22.2, DECK, 9, 3, 4.1, CONCRETE, top=False, bottom=False)
    foyer = m.wall((-16, -22.8), (21, -22.8))
    for s in (14, 22, 25, 33):
        foyer.panel(s, DECK+.4, 2.3, 3.1, warm("bd935f"), .1)
    for x in (-4, 5, 14, 22):
        m.column(x, -24.4, DECK, .6, 4.1, CONCRETE, 10 if m.detail else 5, cap=False)
    body = rectangle_of(GX0, GY0, GX1, GY1)
    m.cap(body[::-1], GLASS0, DARK)
    # The top row is an open screen around the garden.
    t = .5
    deck = ring(GX0, GY0, GX1, GY1, t, "wsen")
    m.cap(deck, GARDEN, PAVE)
    m.cap(body, TOP, DARK, [deck[::-1]])
    for a, b in edges(deck):
        m.quad((*b, GARDEN), (*a, GARDEN), (*a, TOP), (*b, TOP), SLOT)
    levels = [GLASS0, 36.4, 40.8, 45.2, GARDEN, TOP]
    walls = m.walls(body)
    glazed = ((walls[0], 0, 43, 30, 5), (walls[1], 0, 53, 36, 11), (walls[2], 0, 43, 30, 17))
    for wall, a, b, n, seed in glazed:
        for j, (z0, z1) in enumerate(zip(levels, levels[1:])):
            wall.panel((a+b)/2, z0, b-a, z1-z0, PANE if j % 2 else PANE2, 0)
        # Four-storey foyer: scattered occupied bays, never a complete row.
        for j in range(4):
            for i in range(n//2):
                if (i*7+j*11+seed+i*j*3) % 9 < 2:
                    wall.panel((i+.5)*2*(b-a)/n, levels[j]+.55, 1.9*(b-a)/n, 3.4,
                               window("5385ad" if (i+j) % 2 else "6791ae"), .05)
        for z in levels[1:-1]:
            wall.panel((a+b)/2, z-.14, b-a, .28, DARK, .12)
        if m.detail:
            for i in range(n+1):
                wall.panel(min(b-.06, max(.06, i*(b-a)/n)), GLASS0, .12, TOP-GLASS0, DARK, .2)
    # Quiet precast wall toward the Conference Hall, with glass at both ends.
    west = walls[3]
    west.panel(26.5, GLASS0, 53, TOP-GLASS0, SLOT, 0)
    west.panel(2, GLASS0, 4, TOP-GLASS0, PANE, .05)
    west.panel(50, GLASS0, 6, TOP-GLASS0, PANE, .05)
    s = 4.6
    for width, gap in ((4.2, 1), (6.2, .8), (4.6, 1.3), (7.4, 1), (5.4, 1.5), (4.6, .9), (4, 0)):
        west.box(s+width/2, GLASS0, width, .5, TOP-GLASS0, PRECAST, .1)
        if m.detail:
            for z in levels[1:-1]:
                west.panel(s+width/2, z-.05, width, .1, JOINT, .39)
            if width > 5:
                west.panel(s+width/2, GLASS0, .1, TOP-GLASS0, JOINT, .4)
        s += width+gap
    for s, z in ((9.3, 41.3), (16.4, 36.8), (22.05, 45.6), (30.6, 33), (37.25, 41.3), (43.05, 36.8)):
        west.panel(s, z, .8, 3, window("63798a"), .08)
    if m.detail:
        for z in levels[1:-1]:
            west.panel(50, z-.14, 6, .28, DARK, .12)
            west.panel(2, z-.14, 4, .28, DARK, .12)


def garden(m):
    z = GARDEN
    # Square pavilion with a round opening through it.
    x, y, h, r = -5, -11, 4.1, 1.55
    for side in (-1, 1):
        yy = y+side*2.1
        n = 20 if m.detail else 8
        hole = [(r*cos(tau*i/n), r*sin(tau*i/n)+h/2) for i in range(n)]
        square = []
        for u, v in hole:
            k = 2.05/max(abs(u), abs(v-h/2))
            square.append((u*k, (v-h/2)*k+h/2))
        for (a, b), (c, d) in zip(edges(square), edges(hole)):
            p = [(x+u, yy, z+v) for u, v in (a, b, d, c)]
            m.quad(*(p if side < 0 else p[::-1]), WHITE)
        if m.detail:
            m.rail([(x+u, yy+side*.05, z+v) for u, v in hole], .13, brass("b98a3a"), 4, True)
    m.box(x, y, z+h-.1, 4.1, 4.2, .1, WHITE)
    for side in (-1, 1):
        m.box(x+side*1.95, y, z, .2, 4.2, h, WHITE, top=False, bottom=False)
    # Translucent stair and plant enclosures.
    m.box(13, 2, z, 12, 9, 2.9, FROST, top="c6d0cc", bottom=False)
    m.box(-9, 17, z, 13, 8, 2.9, FROST, top="c6d0cc", bottom=False)
    m.box(12, 18.5, z, 11, 8, 3.3, metal("8c959b"), bottom=False)
    if m.detail:
        for i in range(4):
            m.column(9.2+i*1.9, 18.5, z+3.3, .7, .25, DARK, 10)
    beds = ((-13.5, 1, 5, 16), (3, -19, 20, 5), (3, 9, 4, 12), (17, -9, 6, 9), (-13, -20, 6, 5))
    for bx, by, w, d in beds:
        m.box(bx, by, z, w, d, .6, PLANTER, top=turf("668447"), bottom=False)
    for tx, ty, h in ((-13.5, -4, 5), (-13.5, 3, 4.6), (-13, 7, 5), (-3, -19, 4.7), (4, -19, 5.1),
                      (11, -19, 4.6), (3, 5, 5), (3, 13, 4.7), (17, -11, 5), (17, -6, 4.6), (-13, -20, 4.7)):
        m.tree(tx, ty, z+.6, h)


def terrace(m):
    # Planted ledges between the red podium and the crown.
    m.box(1, -27.9, DECK, 48, 1.8, .7, PLANTER, top=turf("5d7c40"), bottom=False)
    m.box(-26.6, 0, DECK, 1.8, 50, .7, PLANTER, top=turf("5d7c40"), bottom=False)
    for x, h in ((-20, 4.6), (-13, 5), (-6, 4.9), (4.5, 3.7), (13.5, 4.3), (18.5, 3.6), (22.5, 4.7)):
        m.tree(x, -27.8, DECK+.6, h)
    for y, h in ((-21, 3.8), (-7, 3.4), (8, 3.6), (21, 3.7)):
        m.tree(-26.6, y, DECK+.6, h)


def grounds(m):
    m.quad((-29.3, -33.4, .05), (29.3, -33.4, .05), (29.3, 30.3, .05), (-29.3, 30.3, .05), PAVE)
    for x in (-25, -15, -5, 5, 15, 25):
        m.box(x, -32.3, .05, 6, 1.6, .55, PLANTER, top=turf("5d7c40"), bottom=False)
        m.tree(x, -32.3, .5, 5.2 if x % 2 else 4.8)
    if m.detail:
        # Blank freestanding sign panel near the entrance.
        m.box(-27.5, -32.6, 0, 1.2, .35, 1.9, WHITE)
    for x in (-19, 0, 19):
        m.light(x, -24, 5.4, 9, "ffcf94")


def build(m):
    grounds(m)
    base(m)
    podium(m)
    terrace(m)
    crown(m)
    garden(m)
