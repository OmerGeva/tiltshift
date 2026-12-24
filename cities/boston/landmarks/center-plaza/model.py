"""Center Plaza, 1-3 Center Plaza. A nine-storey brick and concrete crescent.

Both long walls are arcs about one centre. Everything is set out in bays of
one arcade pier spacing, three windows to a bay. The survey fixes the radii,
the ends and all roof levels. Floors and openings are estimated.
"""
from math import cos, sin, radians
from art import brick, glass, warm, metal, pavers, lit

CENTRE = (-169.7, -52.0)
OUTER, INNER = 186.9, 158.0
SOUTH, NORTH = -18.55, 63.1
BAYS = 29
STEP = (NORTH-SOUTH)/BAYS
PORTALS = (6, 21)            # first of two bays, from the south end
BASE, FLOOR, STOREYS = 6.7, 3.84, 7
SPRING = BASE+FLOOR*STOREYS  # underside of the deep top fascia
EAVE, PENTHOUSE, UPPER, NORTH_BOX = 36.0, 41.4, 44.8, 45.4


def P(r, deg):
    return (CENTRE[0]+r*cos(radians(deg)), CENTRE[1]+r*sin(radians(deg)))


def sector(r0, r1, a0, a1, n):
    turn = [a0+(a1-a0)*i/n for i in range(n+1)]
    return [P(r1, a) for a in turn]+[P(r0, a) for a in reversed(turn)]


PLACE = dict(name="Center Plaza", group="building", at=[-71.06012934, 42.35969538],
             angle=0, view=[-6, 4, 15, 17.45, 57, -112], detail=65,
             replace=[sector(INNER-.4, OUTER+.4, SOUTH-.15, NORTH+.15, 20),
                      # The crescent's centroid falls beside its inner wall.
                      [-23, 8, 7, 7]])

BRICK = brick("ae6856")
STONE = "e4dac8"
TRIM = "e9e0cf"
FASCIA = "e6dfd2"
PIER = "77757a"
HEADER = "66656b"
SIGN = "38383d"
JOINT = "6d4a42"
GLASS = glass("55646e")
ROOMS = (warm("6b6a5c"), warm("5d6468"))
SHOP = glass("37424a")
SHOPLIT = warm("8a7350")
WOOD = "7d5a43"
ROOF = "a0a3a2"
DECK = "8d9091"
SCREEN = "cfcac0"
STEEL = metal("aeb6b9")
DARK = "3b3f42"


def rooms(side, bay, floor, col):
    """Small tenancies stay late. The same rooms are lit at every distance."""
    n = (side*7919+bay*104729+floor*1299709+(col//2)*15485863+bay*floor*389) % 1009
    if n % 100 < 15 and (n//7+col) % 4:
        return ROOMS[n % 2]
    return GLASS


def grid(m, w, side, bay, first=0, cols=3):
    """One structural bay of brick, precast window frames and floor bands."""
    pitch = w.length/cols
    pane = min(1.45, pitch*.485)
    low, high = BASE+first*FLOOR, SPRING
    w.panel(w.length/2, low, w.length, high-low, BRICK, 0)
    for c in range(cols):
        s = pitch*(c+.5)
        wide = pane+.58
        if m.detail:
            # Side cheeks give the projecting frames their relief.
            a, b = s-wide/2, s+wide/2
            m.quad(w.pt(a, low, .2), w.pt(b, low, .2), w.pt(b, high, .2), w.pt(a, high, .2), STONE)
            m.quad(w.pt(a, low), w.pt(a, low, .2), w.pt(a, high, .2), w.pt(a, high), STONE)
            m.quad(w.pt(b, low, .2), w.pt(b, low), w.pt(b, high), w.pt(b, high, .2), STONE)
        else:
            w.panel(s, low, wide, high-low, STONE, .2)
        if not m.detail:
            w.panel(s, low, pane, high-low, GLASS, .25)
        for f in range(first, STOREYS):
            paint = rooms(side, bay, f, c)
            if m.detail or paint is not GLASS:
                w.panel(s, BASE+f*FLOOR+.68, pane, 2.5, paint, .25 if m.detail else .29)
    for f in range(first, STOREYS):
        z = BASE+f*FLOOR
        # Far away, one spandrel band divides a merged column of dark panes.
        w.panel(w.length/2, z-(0 if m.detail else .3), w.length, .3 if m.detail else .95, TRIM, .32)
        if m.detail:
            m.quad(w.pt(0, z+.3, .32), w.pt(w.length, z+.3, .32),
                   w.pt(w.length, z+.3), w.pt(0, z+.3), TRIM)
    if m.detail:
        w.panel(.05, low, .1, high-low, JOINT, .34)


def fascia(m, w, wrap=0):
    w.panel(w.length/2, SPRING, w.length+wrap, EAVE-SPRING, FASCIA, .36)
    if m.detail:
        m.quad(w.pt(0, SPRING, 0), w.pt(w.length, SPRING, 0),
               w.pt(w.length, SPRING, .36), w.pt(0, SPRING, .36), FASCIA)
    m.quad(w.pt(-wrap/2, EAVE, .36), w.pt(w.length+wrap/2, EAVE, .36),
           w.pt(w.length, EAVE, -.42), w.pt(0, EAVE, -.42), TRIM)
    m.quad(w.pt(w.length, EAVE-.9, -.42), w.pt(0, EAVE-.9, -.42),
           w.pt(0, EAVE, -.42), w.pt(w.length, EAVE, -.42), FASCIA)


def pier(m, w, s, top, width=1.5):
    if m.detail:
        w.box(s, 0, width, 1.35, top, PIER, -.5)
    else:
        w.panel(s, 0, width, top, PIER, .17)


def arcade(m, a0, a1, bay):
    """Covered walk along the street, with shops set back behind it."""
    front, back = m.wall(P(OUTER, a0), P(OUTER, a1)), m.wall(P(OUTER-5, a0), P(OUTER-5, a1))
    n = back.length
    pier(m, front, 0, 5.75)
    front.panel(front.length/2, 5.55, front.length, BASE-5.55, HEADER, .14)
    front.panel(front.length/2, 4.65, front.length-1.5, .95, SIGN, -.15)
    m.quad(P(OUTER-5, a0)+(5.55,), P(OUTER-5, a1)+(5.55,),
           P(OUTER, a1)+(5.55,), P(OUTER, a0)+(5.55,), "b9b4aa")
    back.panel(n/2, 0, n, 5.55, SIGN, 0)
    lights = bay % 5 in (0, 2, 3)
    if m.detail:
        for i in range(3):
            on = lights and (bay+i) % 3 != 1
            back.panel(n*(i+.5)/3, .55, n/3-.35, 3.7, SHOPLIT if on else SHOP, .08)
        if bay % 2:
            m.light(*front.xy(front.length/2, -2.4), 5.2, 7, "ffc98c")
    else:
        back.panel(n/2, .55, n*.62, 3.7, SHOPLIT if lights else SHOP, .08)


def portal(m, k):
    """A two-bay passage to Pemberton Square, cutting into the second floor."""
    a0, a1 = SOUTH+k*STEP, SOUTH+(k+2)*STEP
    top, head, depth = BASE+FLOOR, 8.7, 13
    mid = (a0+a1)/2
    for x, y in ((a0, mid), (mid, a1)):
        w = m.wall(P(OUTER, x), P(OUTER, y))
        w.panel(w.length/2, head, w.length, top-head, HEADER, .5)
        m.quad(w.pt(0, top, .5), w.pt(w.length, top, .5), w.pt(w.length, top), w.pt(0, top), PIER)
        m.quad(P(OUTER-depth, x)+(head,), P(OUTER-depth, y)+(head,),
               w.pt(w.length, head, .5), w.pt(0, head, .5), "aaa397")
        b = m.wall(P(OUTER-depth, x), P(OUTER-depth, y))
        b.panel(b.length/2, 0, b.length, head, DARK, 0)
        # Stairs climb to the higher square. A glazed screen closes the view.
        for i in range(7 if m.detail else 1):
            h = 3.2*(i+1)/7 if m.detail else 1.6
            b.box(b.length/2, 0, b.length-1.6, .55 if m.detail else 3.8, h, "a49b8e", 4-i*.55)
        for i in range(3):
            b.panel(b.length*(i+.5)/3, 3.6, b.length/3-.3, 4.3, SHOPLIT if i == 1 else SHOP, .07)
    for a, face in ((a0, 1), (a1, -1)):
        p, q = P(OUTER, a), P(OUTER-depth, a)
        s = m.wall(p, q) if face < 0 else m.wall(q, p)
        s.panel(depth/2, 0, depth, head, WOOD, -.02)
        o = m.wall(P(OUTER, a-.3), P(OUTER, a+.3))
        o.box(o.length/2, 0, 1.75, 1.6, top, PIER, -.15)
    if m.detail:
        w = m.wall(P(OUTER-5, a0), P(OUTER-5, a1))
        for s in (.3, .7):
            w.box(w.length*s, head-.1, 4.8, .24, .07, lit("ffd9a2"))
        m.light(*P(OUTER-4, mid), 6, 12, "ffc583")


def rear(m, w, bay):
    """The square stands higher, so only a low glazed base shows."""
    w.panel(w.length/2, 0, w.length, 5.3, DARK, -.45)
    w.panel(w.length/2, 5.2, w.length, BASE-5.2, STONE, .3)
    m.quad(w.pt(0, 5.2, -.45), w.pt(w.length, 5.2, -.45),
           w.pt(w.length, 5.2, .3), w.pt(0, 5.2, .3), STONE)
    if m.detail:
        w.box(0, 0, 1.1, .9, 5.2, STONE, -.15)
    else:
        w.panel(.55, 0, 1.1, 5.2, STONE, .3)
    on = bay % 6 == 1 or bay in PORTALS
    w.panel(w.length/2, 1.6, w.length-1.7, 3.4, SHOPLIT if on else SHOP, -.38)


def roof(m):
    m.cap(sector(INNER+.42, OUTER-.42, SOUTH+.14, NORTH-.14, BAYS), EAVE-.9, DECK)
    n = 28
    a0, a1 = -16.6, 61.1
    ring = sector(162.6, 182.3, a0, a1, n)
    m.prism(ring, EAVE-.9, PENTHOUSE, FASCIA, cap=False)
    # A pit behind the north box holds cooling plant below the roof.
    pit = [(-48.5, 58.1), (-40.7, 48.8), (-27.2, 59.4), (-35.8, 69.8)]
    m.cap(ring, PENTHOUSE, ROOF, [pit[::-1]])
    m.sides(pit[::-1], 37.2, pit[::-1], PENTHOUSE, SCREEN)
    m.cap(pit, 37.2, DECK)
    upper = ((-12.45, 2.8, [[(-5.5, -88.1), (5.1, -90.2), (6.5, -82.4), (-4., -80.7)],
                            [(-1.6, -51.6), (9.3, -51.8), (8.9, -43.9), (-2., -44.5)]]),
             (14.65, 29.8, [[(-9.1, -1.8), (-7.1, -9.1), (3.1, -6.3), (1., 1.1)],
                            [(-20.1, 25.), (-10.7, 29.8), (-14.2, 36.4), (-23.6, 31.4)]]))
    for b0, b1, wells in upper:
        deck = sector(167.8, 179.4, b0, b1, 6)
        m.prism(deck, PENTHOUSE, UPPER, SCREEN, cap=False)
        m.cap(deck, UPPER, ROOF, [q[::-1] for q in wells])
        for q in wells:
            m.sides(q[::-1], 42.2, q[::-1], UPPER, SCREEN)
            m.cap(q, 42.2, DECK)
    m.prism([(-66.6, 80), (-54.9, 70.3), (-47.2, 79), (-58.9, 89)], PENTHOUSE, NORTH_BOX, SCREEN, cap=ROOF)
    # Plant positions and tops from the survey. Fans are illustrative.
    for x, y, w, d, top, a, z in ((-2.7, -21.9+16, 3.2, 1.9, 44.2, .28, 42.2),
                                  (-3.6, -3.1, 2.9, 2.2, 44.2, .28, 42.2),
                                  (-.4, -86.7, 3.1, 1.6, 44.5, -.12, 42.2),
                                  (.2, -84., 3.1, 1.6, 44.5, -.12, 42.2),
                                  (-17., 30.8, 7, 3, 44.2, .47, 42.2),
                                  (-33.8, 62.8, 7.2, 2.4, 42.9, -.87, 37.2),
                                  (-50.4, 66.7, 1.7, 2.4, 42.5, -.78, PENTHOUSE),
                                  (-45.5, 71.5, 1.7, 2.4, 42.5, -.78, PENTHOUSE)):
        m.box(x, y, z, w, d, top-z, STEEL, a, bottom=False)
        if m.detail:
            for s in (-.25, .25):
                m.column(x+w*s*cos(a), y+w*s*sin(a), top, min(w*.2, d*.4), .14, DARK, 8)
    if m.detail:
        # The pale tent-like cover and a pair of small cylinders seen from above.
        m.box(-41, 55.6, 37.2, 6, 6.4, 3.2, SCREEN, .75, bottom=False)
        for x, y in ((8.2, -28), (6, -28), (8.1, -31), (5.9, -31)):
            m.column(x, y, PENTHOUSE, .9, 1.3, TRIM, 8, .55)
        m.box(-89.3, 98, EAVE-.9, 2.8, 3.3, 1.9, STEEL, .46, bottom=False)


def build(m):
    open_bays = {k+i for k in PORTALS for i in (0, 1)}
    for i in range(BAYS):
        a0, a1 = SOUTH+i*STEP, SOUTH+(i+1)*STEP
        front = m.wall(P(OUTER, a0), P(OUTER, a1))
        back = m.wall(P(INNER, a1), P(INNER, a0))
        grid(m, front, 0, i, 1 if i in open_bays else 0)
        grid(m, back, 1, i)
        fascia(m, front)
        fascia(m, back)
        rear(m, back, i)
        if i not in open_bays:
            arcade(m, a0, a1, i)
    for k in PORTALS:
        portal(m, k)
    for side, (p, q) in enumerate(((P(INNER, SOUTH), P(OUTER, SOUTH)),
                                   (P(OUTER, NORTH), P(INNER, NORTH))), 2):
        w = m.wall(p, q)
        w.panel(w.length/2, 0, w.length, BASE, PIER, 0)
        for j in range(3):
            a, b = w.xy(w.length*j/3), w.xy(w.length*(j+1)/3)
            v = m.wall(a, b)
            grid(m, v, side, j)
            v.panel(v.length/2, .5, v.length-1.7, 4.6, SHOP, .06)
        fascia(m, w, .72)
    with m.drape():
        for i in range(BAYS):
            a0, a1 = SOUTH+i*STEP, SOUTH+(i+1)*STEP
            d = 13 if i in open_bays else 5
            m.quad(P(OUTER, a0)+(.2,), P(OUTER, a1)+(.2,),
                   P(OUTER-d, a1)+(.2,), P(OUTER-d, a0)+(.2,), pavers("a98d7f"))
    roof(m)
