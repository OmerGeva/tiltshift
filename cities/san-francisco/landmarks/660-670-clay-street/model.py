"""660-670 Clay Street, a three-storey hotel over shops. Metres, see source.json.

+X runs east along Clay Street and +Y runs north to Merchant Street. Zero is
street level mid-block. Both streets fall about 1.2 m from west to east.
"""
from math import hypot
from art import brick, glass, lit, metal, window

S, N, E = -17.3, 16.2, 11.5
SW, W, NW = (-11.3, S), (-11.65, 3.5), (-11.85, N)
RING = [SW, (E, S), (E, N), NW, W]
PLACE = dict(name="660–670 Clay Street", at=[-122.404265, 37.79475], angle=8.62,
             group="building", order=98, anchor=[0, 0, 13],
             view=[0, -7, 5, 19.85, 49, -23], detail=52,
             replace=[[(-11.0, -16.6), (11.1, -16.6), (10.8, 16.3), (-11.5, 16.2),
                       (-11.4, 3.5)]])

ROOF, BASE = 10.8, -1.1
GREY = brick("bdbeb8")
PLAIN = "a9aaa6"
REVEAL = "85867f"
WHITE = "e6e5df"
SIDE = brick("a39f98")
DECK = "a4a6a3"
COVER = "c3c5c1"
IRON = "b9b9b3"
INK = "2b2f33"
PANE = glass("4b5a63")
SHADE = "a7aca9"                      # drawn blinds, unlit
DARK = glass("29323a")
ROOM = window("6b6a60")
FLOORS = ((4.95, 5.12, 6.98), (7.95, 8.08, 9.94))     # skin base, sill, head

# Bay centre from the west end of the wall, then width.
CLAY = ((2.7, 1.3), (5.55, 1.25), (7.4, 1.25), (9.75, 1.25), (12.0, .95),
        (14.2, 1.2), (17.0, 1.2), (18.75, 1.2), (21.1, 1.2))
MERCHANT = ((1.9, 1.2), (4.3, 1.2), (6.7, 1.2), (9.1, 1.2), (11.5, 1.0),
            (13.9, 1.2), (16.3, 1.2), (18.7, 1.2), (21.3, 1.2))
CLAY_LIT, CLAY_SHADE = {(0, 5), (1, 1), (1, 7)}, {(0, 0), (0, 2), (1, 2), (0, 6)}
MERCHANT_LIT, MERCHANT_SHADE = {(0, 2), (1, 6)}, {(0, 7), (1, 0), (1, 3)}


def grade(x):
    return -.052*x


def recessed(m, w, bays, lights, shades):
    """Upper brick skin with real window reveals, shared by both street fronts."""
    deep = .24
    # Spandrels and head course.
    for a, b in ((BASE, FLOORS[0][1]), (FLOORS[0][2], FLOORS[1][1]), (FLOORS[1][2], ROOF)):
        w.panel(w.length/2, a, w.length, b-a, GREY, 0)
    for f, (_, sill, head) in enumerate(FLOORS):
        left = 0
        for b, (s, wide) in enumerate(bays):
            l, r, h = s-wide/2, s+wide/2, head-sill
            w.panel((left+l)/2, sill, l-left, h, GREY, 0)
            left = r
            tint = ROOM if (f, b) in lights else PANE
            w.panel(s, sill, wide, h, tint, -deep)
            m.quad(w.pt(l, sill), w.pt(l, sill, -deep), w.pt(l, head, -deep), w.pt(l, head), REVEAL)
            m.quad(w.pt(r, sill, -deep), w.pt(r, sill), w.pt(r, head), w.pt(r, head, -deep), REVEAL)
            m.quad(w.pt(l, sill), w.pt(r, sill), w.pt(r, sill, -deep), w.pt(l, sill, -deep), WHITE)
            if m.detail:
                m.quad(w.pt(l, head, -deep), w.pt(r, head, -deep), w.pt(r, head), w.pt(l, head), REVEAL)
                if (f, b) in shades:
                    w.panel(s, sill+h*.42, wide-.14, h*.5, SHADE, .03-deep)
                for q in (l+.05, r-.05):
                    w.panel(q, sill, .1, h, WHITE, .05-deep)
                for z in (sill, sill+h*.47, head-.11):
                    w.panel(s, z, wide-.2, .11, WHITE, .05-deep)
                w.box(s, sill-.13, wide+.3, .16, .12, WHITE, .06)
        w.panel((left+w.length)/2, sill, w.length-left, head-sill, GREY, 0)


def cornice(m, w):
    mid, full = w.length/2, w.length
    w.box(mid, 10.12, full, .12, .2, WHITE, .04)
    w.box(mid, 10.95, full+.3, .9, .18, WHITE, .42)
    w.box(mid, 11.13, full+.5, 1.02, .27, WHITE, .46)
    w.box(mid, 4.2, full+.1, .3, .16, WHITE, .12)
    w.box(mid, 4.36, full+.2, .46, .32, WHITE, .2)
    if m.detail:
        w.box(mid, 10.72, full, .24, .23, WHITE, .1)
        w.panel(mid, 4.68, full, .24, WHITE, .03)
        for i in range(26):
            w.box(.5+i*(full-1)/25, 10.72, .24, .5, .23, WHITE, .47)


def clay_shops(m, w):
    at = lambda s: grade(s-11.3)
    def pane(s0, s1, z0, z1, tint, out=.05):
        w.panel((s0+s1)/2, z0, s1-s0, z1-z0, tint, out)
    # West shop: six transoms, dark glass, a recessed orange door, pale stone base.
    pane(.95, 8.75, 3.0, 3.75, WHITE)
    pane(.95, 8.75, at(5)+.55, 2.95, DARK)
    pane(.95, 8.75, BASE, at(5)+.55, "bdb9b1")
    pane(4.9, 5.95, at(5.4), 2.35, "c95a36", .1)
    pane(5.08, 5.77, at(5.4)+.3, 2.15, DARK, .13)
    # Hotel entrance and service panel.
    pane(9.5, 12.65, at(11), 2.75, PLAIN)
    pane(9.6, 11.1, at(10.3), 2.6, "303337", .09)
    pane(11.45, 12.5, 2.0, 2.5, DARK, .09)
    # Later smooth wall with three louvres, a plain door and glass block.
    pane(13.3, 17.75, BASE, 3.7, PLAIN)
    # East shop with white frames.
    pane(17.95, 22.1, at(20)-.1, 3.75, WHITE)
    pane(18.1, 21.95, 2.9, 3.6, DARK, .09)
    pane(18.2, 19.0, at(18.6)+.1, 2.45, DARK, .09)
    pane(19.3, 21.05, .55, 2.4, window("9a9384"), .09)
    pane(19.2, 22.1, at(20.5)-.2, .45, "6c7176", .1)
    pane(21.15, 22.1, .45, 2.45, "6c7176", .1)
    # Every shop zone keeps a blank fascia: no names or lettering.
    pane(9.5, 12.65, 3.0, 3.65, WHITE)
    pane(11.2, 12.5, 3.08, 3.57, DARK, .09)
    if m.detail:
        for a, b in ((1.05, 1.75), (1.85, 3.3), (3.4, 4.8), (4.9, 6.3), (6.4, 7.8), (7.9, 8.65)):
            pane(a, b, 3.09, 3.66, DARK, .09)
        w.box(4.85, 2.88, 7.9, .24, .13, WHITE, .1)
        for s in (.98, 3.95, 4.85, 6.0, 8.72):
            w.box(s, at(s), .09, .12, 2.9-at(s), INK, .08)
        for s in (18.9, 19.7, 20.5, 21.25):
            pane(s-.05, s+.05, 2.9, 3.6, WHITE, .12)
        for s in (14.3, 15.55, 16.8):
            pane(s-.4, s+.4, 2.45, 3.25, "777a78", .08)
            for j in range(4):
                w.box(s, 2.52+j*.19, .8, .09, .06, "c3c4bf", .1)
        pane(13.6, 14.55, at(14), 1.95, "bbbcb7", .09)
        pane(16.4, 17.2, .85, 1.85, "c4d1d0", .09)
        for s in (16.6, 16.8, 17.0):
            pane(s-.015, s+.015, .85, 1.85, PLAIN, .11)
        for z in (1.1, 1.35, 1.6):
            pane(16.4, 17.2, z-.015, z+.015, PLAIN, .11)
        for s in (10.35,):
            pane(s-.04, s+.04, at(s), 2.6, "7b7e7e", .12)
        w.box(11.2, 2.78, .3, .2, .12, lit("ffd49a"), .15)
        for j in range(5):
            pane(21.25, 22.0, 1.75+j*.14, 1.8+j*.14, "9ba0a2", .13)
    m.light(-.9, S-1.0, 2.5, 3.6, "ffc98c")


def merchant_ground(m, w):
    """Estimated openings under the surveyed sloping canopy."""
    at = lambda s: grade(E-s)
    for s, wide in ((2.4, 2.6), (5.9, 2.6), (9.4, 1.4), (12.6, 2.6), (16.2, 2.4)):
        w.panel(s, at(s)+.05, wide, 2.55-at(s), DARK, .05)
        if m.detail:
            for q in (-.5, 0, .5):
                w.box(s+q*wide, at(s), .1, .14, 2.65-at(s), WHITE, .07)
            w.box(s, 2.55, wide+.15, .14, .13, WHITE, .07)
    w.panel(20.6, at(20.6), 1.3, 2.3, "6c7176", .05)
    # Canopy, highest against the wall. The deck level steps to the west bays.
    for s0, s1, hi, lo in ((.45, 8.4, 4.05, 3.35), (8.4, 14.0, 4.1, 3.8), (14.0, 17.5, 4.05, 3.6)):
        a, b = w.pt(s0, hi, .02), w.pt(s1, hi, .02)
        c, d = w.pt(s1, lo, 1.15), w.pt(s0, lo, 1.15)
        a2, b2, c2, d2 = [(p[0], p[1], p[2]-.14) for p in (a, b, c, d)]
        paint = metal("7f8583")
        m.quad(d, c, b, a, paint)
        m.quad(a2, b2, c2, d2, paint)
        m.quad(d2, c2, c, d, paint)
        m.quad(b2, b, c, c2, paint)
        m.quad(a2, d2, d, a, paint)


def fire_escape(m, w, s0, s1, levels, out, stair=None):
    wide, mid = s1-s0, (s0+s1)/2
    for z in levels:
        w.box(mid, z, wide, out, .1, IRON, out/2+.02)
        if not m.detail:
            w.panel(mid, z+.9, wide, .07, IRON, out)
            continue
        for h in (.5, .95):
            m.rail([w.pt(s0, z+h, 0), w.pt(s0, z+h, out), w.pt(s1, z+h, out), w.pt(s1, z+h, 0)],
                   .025, IRON, 3)
        n = round(wide/.3)
        for i in range(n+1):
            s = s0+wide*i/n
            w.panel(s, z+.1, .03, .85, IRON, out)
        for s in (s0+.25, mid, s1-.25):
            m.beam(w.pt(s, z, out-.1), w.pt(s, z-.75, .03), .05, IRON, 4)
    if stair and m.detail:
        a, b = stair
        lo, hi = levels[0]+.1, levels[1]
        for q in (.45, .95):
            m.beam(w.pt(a, hi, q), w.pt(b, lo, q), .045, IRON, 4)
            m.beam(w.pt(a, hi+.8, q), w.pt(b, lo+.8, q), .02, IRON, 3)
        for i in range(1, 11):
            t = i/11
            w.box(a+(b-a)*t, hi+(lo-hi)*t, .2, .5, .04, IRON, .7)


def roof(m):
    m.cap(RING, ROOF, DECK)
    # Parapets: raised front, slightly lower rear and side walls.
    walls = m.walls(RING)
    for w, top, tint in ((walls[0], 12.2, GREY), (walls[1], 11.7, SIDE), (walls[2], 11.7, GREY),
                         (walls[3], 11.8, SIDE), (walls[4], 12.1, SIDE)):
        w.box(w.length/2, ROOF, w.length, .34, top-ROOF, tint, -.17, top=COVER)
    # Three pairs of raised light-well covers leave the central walk open.
    for y, d in ((7.45, 2.8), (-.75, 2.8), (-9.05, 2.6)):
        for x0, x1 in ((-11.15 if y < 0 else -11.4, -1.1), (2.3, E-.35)):
            x, wide = (x0+x1)/2, x1-x0
            m.box(x, y, ROOF, wide, d, 1.2, "a9aca9", top=COVER, bottom=False)
            if m.detail:
                n = 6
                for i in range(1, n):
                    m.box(x0+wide*i/n, y, 12.0, .07, d, .05, "b2b5b2", bottom=False)
    # Sloped stair hatch beside the walk.
    x, y0, y1 = 1.85, 4.1, 5.95
    for side in (-1, 1):
        p = [(x+side*.65, y0, ROOF), (x+side*.65, y1, ROOF), (x+side*.65, y1, 12.7), (x+side*.65, y0, 12.05)]
        m.quad(*(p if side > 0 else p[::-1]), "9da19f")
    m.quad((x-.65, y0, ROOF), (x+.65, y0, ROOF), (x+.65, y0, 12.05), (x-.65, y0, 12.05), "777d7d")
    m.quad((x+.65, y1, ROOF), (x-.65, y1, ROOF), (x-.65, y1, 12.7), (x+.65, y1, 12.7), "9da19f")
    m.quad((x-.65, y0, 12.05), (x+.65, y0, 12.05), (x+.65, y1, 12.7), (x-.65, y1, 12.7), COVER)
    # Slim surveyed mast just behind the front parapet.
    m.column(.65, -16.2, ROOF, .13, 7.5, metal("8e9493"), 8 if m.detail else 5)
    if m.detail:
        m.column(.65, -16.2, ROOF, .3, .25, "8d918f", 8)
        m.beam((-9.1, 3.1, 11.3), (-7.5, 2.7, 11.55), .1, metal("9da2a1"), 5)
        m.beam((-7.5, 2.7, 11.55), (-8.3, .8, 11.9), .1, metal("9da2a1"), 5)
        for x, y in ((-10.4, 12), (10.4, 12), (-10.4, 3.9), (10.4, 3.9), (10.5, -4.3), (-10.4, -13), (10.5, -13)):
            m.box(x, y, ROOF+.02, .4, .4, .03, "4d5355", bottom=False)
        for x, y in ((-5.2, 11.8), (6.1, 12.6), (-4.3, -5.2), (5.4, -5.6), (-6.4, -13.2), (6.8, -13.8)):
            m.column(x, y, ROOF, .09, .55, "8d918f", 6)


def build(m):
    clay = m.wall(SW, (E, S))
    merchant = m.wall((E, N), NW)
    for a, b in (((E, S), (E, N)), (NW, W), (W, SW)):
        w = m.wall(a, b)
        w.panel(w.length/2, BASE, w.length, ROOF-BASE, SIDE, 0)
    recessed(m, clay, CLAY, CLAY_LIT, CLAY_SHADE)
    recessed(m, merchant, MERCHANT, MERCHANT_LIT, MERCHANT_SHADE)
    cornice(m, clay)
    merchant.box(merchant.length/2, 11.45, merchant.length, .3, .25, WHITE, .1)
    if m.detail:
        merchant.box(merchant.length/2, 10.12, merchant.length, .1, .18, WHITE, .04)
    clay_shops(m, clay)
    merchant_ground(m, merchant)
    fire_escape(m, clay, 8.4, 15.5, (4.72, 7.72), 1.0, stair=(10.55, 12.35))
    fire_escape(m, merchant, 9.5, 12.8, (7.75,), 1.0)
    roof(m)
    if m.detail:
        # Ladder from the upper landing over the cornice.
        for q in (13.0, 13.45):
            m.rail([clay.pt(q, 7.8, .35), clay.pt(q, 10.6, .35), clay.pt(q, 10.95, 1.05),
                    clay.pt(q, 12.7, 1.05), clay.pt(q, 12.75, -.2)], .025, IRON, 3)
        for i in range(11):
            m.beam(clay.pt(13.0, 8.1+i*.24, .35), clay.pt(13.45, 8.1+i*.24, .35), .018, IRON, 3)
