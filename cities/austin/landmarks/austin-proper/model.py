"""Austin Proper Hotel and Residences · Austin, Texas.

A folded residential slab with a precast spine and crown stands on the Nueces
side. A lower hotel wing fills only the north half of the creek side, leaving
the level five pool deck open to the south.
"""
from math import cos, pi, sin
from art import (
    brass, clear_glass, curtain, glass, lit_stone, metal, pavers, rectangle, turf, warm, water,
)

PLACE = {'name': 'Austin Proper Hotel and Residences',
 'at': [-97.75009104, 30.26627761],
 'angle': -18.05,
 'group': 'building',
 'order': 88,
 'view': [2.13, 0, 53.67, 18.032, 41, 78.05],
 'detail': 67,
 'replace': [[0.0, -0.0, 3, 3]],
 'anchor': [9, 2, 121.28]}

BASE, DECK, CROWN, TOP = 9.17, 17.92, 113.12, 121.17
FLOORS = 28
RISE = (CROWN-DECK)/FLOORS
WING = DECK+7*RISE            # level twelve
WEST, EAST = 5, 21.2          # precast spine and crown
STEPS = ((0, 19, 0), (19, 24, 2.1), (24, 28, 4.1))

PRECAST = lit_stone("dcd3c1")
RIDGE = "c9bea9"
SLAB = "ddd8cc"
GRAPHITE = metal("3f4144")
PANE = glass("3d586b")
ROOM = warm("66737a")
RAIL = glass("5f8296")
BLUE = curtain("4f7186")
WOOD = "ad6c40"
PAVING = pavers("cdbfa6")


def occupied(face, floor, bay):
    """The same scattered rooms are lit at both scales."""
    return (face*31+floor*17+bay*bay*7+floor*bay*5) % 23 < 3


def precast(m, wall, a, b, z, rows, rise, pitch, key, *, ridges=False, shift=0):
    """Tall windows punched in pale panels, staggered on alternate floors."""
    n = max(1, round((b-a)/pitch))
    step = (b-a)/n
    sill, high = rise*.13, rise*.76
    if not m.detail:
        # Dark strips crossed by floor bands read the same with few faces.
        for i in range(n):
            wall.panel(a+(i+.5)*step, z+sill, step*.54, rows*rise-2*sill, PANE, .1)
        for j in range(1, rows):
            wall.panel((a+b)/2, z+j*rise-rise*.11, b-a, rise*.24, PRECAST, .22)
    for j in range(rows):
        for i in range(n):
            on = occupied(key, j, i)
            s = a+(i+.5)*step+(shift*(1 if j % 2 else -1) if m.detail else 0)
            if m.detail or on:
                wall.panel(s, z+j*rise+sill, step*.54, high, ROOM if on else PANE,
                           .1 if m.detail else .3)
    if ridges and m.detail:
        # A shallow canted pier catches the sun between each pair of windows.
        for j in range(rows):
            low, top = z+j*rise+.12, z+(j+1)*rise-.12
            for i in range(n+1):
                s = min(b-.2, max(a+.2, a+i*step))
                for u, v, tint in ((-.42, 0, PRECAST), (0, .42, RIDGE)):
                    p, q = max(a, s+u), min(b, s+v)
                    m.quad(wall.pt(p, low, .28 if u == 0 else .04),
                           wall.pt(q, low, .28 if v == 0 else .04),
                           wall.pt(q, top, .28 if v == 0 else .04),
                           wall.pt(p, top, .28 if u == 0 else .04), tint)


def slab(m, ring, z, open_edges):
    """One projecting floor plate and the glass guard on its open edges."""
    m.prism(ring, z-.17, z+.2, SLAB, bottom=m.detail)
    if m.detail:
        for i, w in enumerate(m.walls(ring)):
            if i in open_edges:
                w.panel(w.length/2, z+.2, w.length, .92, RAIL, -.06)


def guard(m, ring, z, sides):
    for i, w in enumerate(m.walls(ring)):
        if i in sides:
            w.panel(w.length/2, z, w.length, 1.25, clear_glass("b5d3dc"), -.12)


def plate(s, out):
    """Folded plan. s is the creek setback and out moves from glass to slab edge."""
    west = [(-1.2+s-1.7*out, 19.3), (-.9+s-1.5*out, 6.2), (1.2+s*.8-.8*out, .4),
            (-1.9+s*.7-.7*out, -7.6), (-1.1+s*.6-1.8*out, -19.3)]
    east = [(23.7+2.4*out, -19.3), (23.2+1.4*out, -11.3), (24+1.7*out, -4.1),
            (22.9+1.6*out, 3.2), (23.9+1.8*out, 10.6), (23.3+1.9*out, 19.3)]
    return west+east


def pool(m, x, y, z, w, d):
    m.box(x, y, z, w+1.1, d+1.1, .3, "efe8d8", top="efe8d8", bottom=False)
    m.box(x, y, z+.3, w, d, .06, "57baca", top=water("57baca"), bottom=False)


def loungers(m, x, y, z, n, dx, dy, angle):
    if m.detail:
        for i in range(n):
            a, b = x+i*dx, y+i*dy
            m.box(a, b, z, .8, 1.95, .36, "f4eedf", angle, bottom=False)
            m.box(a-.7*sin(angle), b+.7*cos(angle), z+.36, .8, .5, .34, "fff8e4",
                  angle, bottom=False)


def planter(m, x, y, z, w, d, trees):
    m.box(x, y, z, w, d, .7, "b8b1a3", top=turf("729754"), bottom=False)
    for i in range(trees):
        q = (i+.5)/trees-.5
        m.tree(x+(q*w if w > d else 0), y+(q*d if d >= w else 0), z+.65,
               2.5+(i*7) % 4*.4, "oak")


def trellis(m, x, y, z, w, d, h, tint):
    for u in (-1, 1):
        for v in (-1, 1):
            m.box(x+u*(w/2-.15), y+v*(d/2-.15), z, .2, .2, h, tint, top=False, bottom=False)
    if m.detail:
        for v in (-1, 1):
            m.box(x, y+v*(d/2-.15), z+h, w, .2, .25, tint)
        n = round(w/.75)
        for i in range(n):
            m.box(x+w*((i+.5)/n-.5), y, z+h+.25, .32, d, .14, tint)
    else:
        m.box(x, y, z+h, w, d, .39, tint)


def shopfront(m, wall, a, b, key):
    """Two recessed graphite storeys: tall shop glass below, smaller panes above."""
    n = max(1, round((b-a)/3.4))
    step = (b-a)/n
    for i in range(n):
        s = a+(i+.5)*step
        lit = (i*5+key) % 7 in (0, 3)
        wall.panel(s, .35, step-.36, 4.25, ROOM if lit else PANE, .08)
        wall.panel(s, 5.45, step-.36, 2.95, ROOM if (i+key) % 6 == 1 else PANE, .08)
        if m.detail:
            wall.panel(s, .35, .1, 4.25, GRAPHITE, .15)
            wall.panel(s+step*.2, 5.45, .1, 2.95, GRAPHITE, .15)
            wall.panel(s, 3.45, step-.36, .1, GRAPHITE, .17)
    if m.detail:
        for i in range(n+1):
            wall.box(a+i*step, -.5, .34, .4, 9.6, GRAPHITE, .15)
    wall.box((a+b)/2, 4.75, b-a, .7, .5, GRAPHITE, .3)


def street_base(m):
    ring = [(-24.7, -18.5), (24.7, -18.5), (24.7, 19.8), (-24.7, 19.8)]
    m.prism(ring, -3.63, BASE, GRAPHITE, cap=False)
    south, east, _, west = m.walls(ring)
    shopfront(m, south, .3, 16.6, 1)
    shopfront(m, south, 38, 49.1, 4)
    shopfront(m, east, .3, 31.5, 2)
    shopfront(m, west, .3, 38, 5)
    # Charred timber screen around the Second Street hotel entrance.
    south.box(27.3, -.5, 21, .5, BASE+.45, "70442b", .28)
    if m.detail:
        for i in range(42):
            s = 17+i*.5
            if not 31.2 < s < 34.8:
                south.panel(s, -.3, .27, BASE+.2, WOOD, .62)
    south.box(33, -.4, 3.5, .5, 6.2, GRAPHITE, .5)
    south.panel(33, .1, 2.3, 3.3, ROOM, .8)
    south.box(33, 3.6, 3.7, 2.1, .25, GRAPHITE, 1.1)
    if m.detail:
        south.panel(33, .1, .1, 3.3, GRAPHITE, .86)
        for u in (-.2, .2):
            south.box(33+u, 1, .06, .1, .8, brass("cfb974"), .92)
    # Nueces canopy, then the plain garage opening beside the north neighbor.
    east.box(14, 3.9, 9.5, 2, .22, metal("44738a"), 1)
    east.panel(35, .1, 5.2, 4, "26292c", .1)
    for s in (20, 24, 28, 36):
        m.light(*south.xy(s, 1.1), 7.6, 5.5, "ffb06a", m.detail)
    for s in (5, 14, 23):
        m.light(*east.xy(s, 1.1), 4, 5, "ffbd76", False)


def street_trees(m):
    # Young shade trees line the Second Street walk west of the corner.
    with m.drape():
        for i in range(7):
            m.tree(-23.5+i*5.6, -23.1, 0, 5.3+(i*3) % 4*.35, "oak")


def podium(m):
    """Levels three and four overhang the street and fold in along the creek."""
    ring = [(-26.2, -20.2), (26.2, -20.2), (26.2, 20.2), (-26.2, 20.2), (-23.9, 1.5)]
    m.prism(ring, BASE, DECK, PRECAST, PAVING)
    m.tri(*[(*ring[i], BASE) for i in (4, 1, 0)], "b9a88d")
    m.tri(*[(*ring[i], BASE) for i in (4, 2, 1)], "b9a88d")
    m.tri(*[(*ring[i], BASE) for i in (4, 3, 2)], "b9a88d")
    rise = (DECK-BASE)/2
    walls = m.walls(ring)
    for k in (0, 1, 2, 4):
        w = walls[k]
        precast(m, w, .25, w.length-.25, BASE, 2, rise, 1.9, k+1, ridges=k != 2)
    # The north half has one precast row above a tall glazed ballroom.
    w = walls[3]
    precast(m, w, .25, w.length-.25, BASE+rise, 1, rise, 1.9, 9, ridges=True)
    w.panel(w.length/2, BASE, w.length-.5, rise-.1, BLUE, .1)
    if m.detail:
        for i in range(8):
            w.panel(.3+i*(w.length-.6)/7, BASE, .16, rise-.1, GRAPHITE, .18)
    guard(m, ring, DECK, (0, 3, 4))


def hotel_wing(m):
    ring = [(-17.4, 5.4), (1, -.9), (1, 19.3), (-17.4, 19.3)]
    m.prism(ring, DECK, WING, BLUE, PAVING)
    edge = [(-18.3, 4.8), (1, -1.8), (1, 19.7), (-18.3, 19.7)]
    for j in range(1, 8):
        m.prism(edge, DECK+j*RISE-.2, DECK+j*RISE+.16, SLAB, PAVING if j == 7 else None,
                bottom=m.detail)
    if m.detail:
        for k in (0, 3):
            w = m.wall(ring[k], ring[(k+1) % 4])
            n = round(w.length/1.7)
            for i in range(n+1):
                w.panel(.06+i*(w.length-.12)/n, DECK, .11, WING-DECK, metal("7e8d94"), .07)
    z = WING+.16
    guard(m, edge, z, (0, 2, 3))
    pool(m, -12.3, 11.7, z, 3.7, 7.3)
    loungers(m, -8.8, 8.8, z, 4, 0, 1.8, -pi/2)
    planter(m, -16.9, 12.5, z, 1, 11, 4)
    trellis(m, -5.9, 17, z, 5, 3.4, 2.8, "d9d2c2")
    m.light(-12.3, 11.7, z+.9, 5.5, "76d5e1")


def tower(m):
    spine = rectangle((WEST+EAST)/2, 0, EAST-WEST, 40.2)
    m.prism(spine, DECK, CROWN, PRECAST, cap=False)
    for low, high, s in STEPS:
        a, b = DECK+low*RISE, DECK+high*RISE
        m.prism(plate(s, 0), a, b, BLUE, cap=False)
        # The top plate of each step is the terrace left by the next setback.
        for j in range(low+1, high+1):
            slab(m, plate(s, 1), DECK+j*RISE, (0, 1, 2, 3, 5, 6, 7, 8, 9))
    south, _, north, _ = m.walls(spine)
    for k, w in ((11, south), (12, north)):
        precast(m, w, .3, w.length-.3, DECK, FLOORS, RISE, 1.95, k, shift=.24)
    for z, x in ((DECK+19*RISE, -1.3), (DECK+24*RISE, .8)):
        planter(m, x, 12.6, z+.2, .9, 9, 3)


def crown(m):
    """Two rows of openings screen the plant in an open roof well."""
    ring = rectangle((WEST+EAST)/2, 0, EAST-WEST, 40.2)
    inner = rectangle((WEST+EAST)/2, 0, EAST-WEST-1.3, 38.9)
    floor = TOP-3.4
    m.sides(ring, CROWN, ring, TOP, PRECAST)
    m.cap(ring, TOP, PRECAST, holes=[inner])
    m.sides(inner[::-1], floor, inner[::-1], TOP, "bdb5a5")
    m.cap(inner, floor, "a9a8a2")
    for k, w in enumerate(m.walls(ring)):
        precast(m, w, .3, w.length-.3, CROWN, 1, (TOP-CROWN)/2, 1.95, 20+k)
        n = round((w.length-.6)/1.95)
        step = (w.length-.6)/n
        for i in range(n):
            w.panel(.3+(i+.5)*step, CROWN+4.5, step*.54, 2.85, "34383b", .1)
    x = (WEST+EAST)/2
    # Pale air handlers, a louvered yard to the south and two dark fan bays north.
    for u, v, w, d, h in ((-2.7, 3.2, 6.2, 8.2, 2.7), (4.3, 5.2, 4, 5.2, 2.1),
                          (-3.4, -4.6, 5.4, 4.5, 2.3), (3.3, -3.6, 5.2, 5.2, 2.5)):
        m.box(x+u, v, floor, w, d, h, "d8dad6", bottom=False)
    m.box(x, -13, floor, 13.2, 9.4, 1.9, metal("8b9192"), bottom=False)
    for u in (-3.6, 2.9):
        m.box(x+u, 14, floor, 4.8, 6, 2, metal("70777a"), bottom=False)
        m.column(x+u, 14, floor+2, 1.75, .3, "2f3538", 12 if m.detail else 6)
    if m.detail:
        for i in range(10):
            m.box(x-5.9+i*1.31, -13, floor+1.9, .34, 9.2, .22, "b9bebd", bottom=False)


def decks(m):
    z = DECK+.02
    pool(m, -15.6, -12.4, z, 11, 5.4)
    loungers(m, -20.3, -17, z, 6, 1.85, 0, pi)
    trellis(m, -14.6, -4.7, z, 11.6, 3.6, 3, "a77a50")
    planter(m, -22.9, -11, z, 1, 11, 4)
    planter(m, -22.7, 13, z, 1, 10, 4)
    loungers(m, -20.4, 8.8, z, 5, 0, 1.9, -pi/2)
    m.light(-15.6, -12.4, z+.9, 7.5, "76d5e1")


def build(m):
    street_base(m)
    street_trees(m)
    podium(m)
    decks(m)
    hotel_wing(m)
    tower(m)
    crown(m)
