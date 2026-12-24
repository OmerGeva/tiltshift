"""Parking garage and street-level retail beside The Monarch · Austin, Texas."""
from art import curtain, glass, lit, metal, warm

PLACE = dict(name="The Monarch Garage", at=[-97.7515352, 30.2690539], angle=-12,
             group="building", view=[-14, 9, 8, 18.95, 48, 146], detail=52,
             replace=[[0, 0, 3, 3]], anchor=[0, 0, 21])

# Metres on the garage's own axes. The street elevations run along X and Y.
W, E, N, S = -31.5, 30.4, 26.75, -29.2
SOFFIT, LEDGE, RIM = 5.2, 7.85, 8.9
CONCRETE, COPING, DECK = "c9b89e", "ddd2bf", "aaa698"
DARK, FRAME = "35322f", metal("d6d7d2")
RED, ORANGE, AMBER, COAL, RUST = "d84a32", "e8792d", "e9ab35", "373339", "a63a2c"
TUBE = lit("fff0d2")
LOUVER = metal("bfc0ba")


def strip(w, a, b, z, top, paint=CONCRETE, depth=.42):
    """One solid piece of the thick outer wall."""
    if b-a > .05 and top-z > .03:
        w.box((a+b)/2, z, b-a, depth, top-z, paint, -depth/2)


def ribbons(m, a, b, base, top, rows, *, key=0):
    """Concrete wall with recessed parking openings and staggered blank ends.

    Each row gives the sill, the head, and openings as fractions of the wall.
    """
    w = m.wall(a, b)
    z = base
    for j, (low, high, spans) in enumerate(rows):
        strip(w, 0, w.length, z, low)
        s = 0
        for i, (u, v) in enumerate(spans):
            u, v = u*w.length, v*w.length
            strip(w, s, u, low, high)
            s = v
            n = max(1, round((v-u)/8.2))
            for k in range(n):
                c = u+(v-u)*(k+.5)/n
                if (k*2+j*3+i+key) % 5 < 2:
                    w.panel(c, high-.78, 1.9, .14, TUBE, -.36)
                if m.detail and k:
                    w.box(u+(v-u)*k/n, low, .42, .2, high-low, "a79a86", -.3)
            if m.detail:
                w.panel((u+v)/2, low+.02, v-u, .1, COPING, .02)
        strip(w, s, w.length, low, high)
        z = high
    strip(w, 0, w.length, z, top)
    if m.detail:
        w.box(w.length/2, top, w.length, .5, .09, COPING, -.21)
        for q in range(1, round(w.length/8.2)):
            w.panel(q*8.2, base, .045, rows[0][0]-base, "a5967f", .015)


def curb(m, a, b, z, top):
    """A free-standing guard wall between split parking decks."""
    w = m.wall(a, b)
    w.box(w.length/2, z, w.length, .3, top-z, COPING)


def band(m, a, b, colors, z=SOFFIT, top=RIM, step=3.4):
    """Framed warm panels above the shopfronts, with a lit lower channel."""
    w = m.wall(a, b)
    n = max(1, round(w.length/step))
    d = w.length/n
    mid = z+1.12
    w.box(w.length/2, z, w.length, .24, .16, FRAME, -.04)
    w.box(w.length/2, top-.12, w.length, .24, .12, FRAME, -.04)
    for i in range(n):
        s = d*(i+.5)
        w.box(s, z+.16, d, .16, mid-z-.16, RED if i % 5 else ORANGE, -.08)
        paint = colors[(i*3+i//4) % len(colors)]
        w.box(s, mid, d, .16, top-.12-mid, paint, -.08)
        if m.detail:
            w.panel(d*i+.06, z, .12, top-z, FRAME, .035)
            w.panel(s, mid-.05, d, .1, FRAME, .03)
            if paint == LOUVER:
                for q in range(5):
                    w.panel(s, mid+.25+q*.42, d-.2, .1, "8f918e", .02)
        if i % 3 == 1:
            w.panel(s, z-.02, d*.7, .1, TUBE, .1)





def screen(m, a, b, widths, shift):
    """Open corner frame. Colour fields leave horizontal slots between them."""
    w = m.wall(a, b)
    total = sum(widths)
    z0, z1 = SOFFIT, 18.9
    fields = [(5.36, 6.45), (6.55, 8.75), (9.75, 11.0), (11.1, 12.2),
              (12.95, 14.75), (15.5, 16.9), (17.0, 18.75)]
    paints = [[RED, COAL, ORANGE], [AMBER, COAL, AMBER], [ORANGE, RUST, RED],
              [AMBER, ORANGE, AMBER], [RED, RED, LOUVER], [COAL, RED, RUST],
              [ORANGE, COAL, RUST]]
    x = 0
    for i, share in enumerate(widths):
        d = w.length*share/total
        for j, (low, high) in enumerate(fields):
            w.box(x+d/2, low, d-.12, .12, high-low, paints[j][(i+shift) % 3], -.08)
        w.box(x+.07, z0, .14, .2, z1-z0, FRAME, -.02)
        x += d
    w.box(w.length-.07, z0, .14, .2, z1-z0, FRAME, -.02)
    for z in (z0, z1-.15):
        w.box(w.length/2, z, w.length, .22, .15, FRAME, -.02)
    for z in (9.6, 12.8, 15.2):
        w.panel(w.length/2, z, w.length*.72, .12, TUBE, .1)
    if m.detail:
        for z in (6.5, 8.8, 9.67, 11.05, 12.25, 12.87, 14.8, 15.27, 16.4):
            w.box(w.length/2, z-.04, w.length, .16, .08, FRAME, -.03)


def shopfront(m, a, b, z, top, *, lit_bays=(1, 4), bay=3.1):
    """Recessed glazing. Only a few individual shop bays glow at night."""
    w = m.wall(a, b)
    n = max(1, round(w.length/bay))
    d = w.length/n
    w.panel(w.length/2, z, w.length, top-z, glass("3d5054"), .04)
    for i in range(n):
        if i % 6 in lit_bays:
            w.panel(d*(i+.5), z+.35, d*.8, top-z-1.25, curtain("876c4e"), .08)
        if m.detail:
            w.box(d*i, z, .1, .18, top-z, metal("595a57"), .1)
    if m.detail:
        w.box(w.length/2, top-.9, w.length, .15, .09, metal("595a57"), .1)


def car(m, x, y, z, paint, turn=False):
    a, b = (4.4, 1.8) if turn else (1.8, 4.4)
    m.box(x, y, z+.28, a, b, .62, paint, bottom=False)
    m.box(x, y, z+.9, a*(.52 if turn else .86), b*(.86 if turn else .52), .52,
          glass("34424a"), top=paint, bottom=False)


def stalls(m, x0, x1, y0, y1, z, step=2.75):
    n = round((x1-x0)/step)
    for i in range(n+1):
        x = x0+(x1-x0)*i/n
        m.quad((x-.07, y0, z), (x+.07, y0, z), (x+.07, y1, z), (x-.07, y1, z), "e0ddd2")


def decks(m):
    """Dark parking interior and four surveyed roof levels."""
    i = .4
    upper = [(W+i, -8), (-20, -8), (-20, -10), (4.3, -10), (4.3, 8.5), (E-i, 8.5),
             (E-i, N-i), (W+i, N-i)]
    m.prism(upper, SOFFIT, 16.7, DARK, DECK)
    m.prism([(4.3, -9.5), (E-i, -9.5), (E-i, 8.5), (4.3, 8.5)], SOFFIT, 13.75, DARK, "a29e91")
    lower = [(W+i, S+i), (28.9-i, S+i), (28.9-i, -23.5), (E-i, -23.5), (E-i, -9.5),
             (4.3, -9.5), (4.3, -10), (-20, -10), (-20, -8), (W+i, -8)]
    m.prism(lower, -2.2, 15.25, DARK, "a6a295")
    # Shallow drive ramp from the south deck to the upper deck.
    a, b, c = W+i, -20, .02
    m.quad((a, -15, 15.25+c), (b, -15, 15.25+c), (b, -8, 16.7+c), (a, -8, 16.7+c), "b0ac9e")
    m.quad((b, -15, 15.25), (b, -8, 15.25), (b, -8, 16.7+c), (b, -15, 15.25+c), CONCRETE)
    # Guard walls facing the drops.
    curb(m, (4.3, -10), (4.3, 8.5), 13.75, 17.75)
    curb(m, (4.3, 8.5), (E, 8.5), 13.75, 17.75)
    curb(m, (-20, -10), (4.3, -10), 15.25, 17.7)
    curb(m, (4.3, -9.36), (E-.4, -9.36), 13.75, 16.3)
    curb(m, (-20, -14.5), (-20, -8), 15.25, 17.45)


def build(m):
    decks(m)

    # Ground floor sits behind the projecting coloured band on the streets.
    plan = [(W+1.4, -8), (29, -8), (31.1, 5), (33, 24.9), (W+1.4, 24.9)]
    m.prism(plan, -2.2, SOFFIT, "998c7a", False)
    g = m.walls(plan)
    shopfront(m, plan[3], plan[4], .15, SOFFIT-.2)
    shopfront(m, plan[2], plan[3], -.35, SOFFIT-.2, lit_bays=(0, 3))
    shopfront(m, (W+1.4, 24.9), (W+1.4, 9), .4, SOFFIT-.2, lit_bays=(2,))
    # Vehicle opening on the tower court, estimated.
    g[4].panel(28.4, .8, 7.2, 3.6, DARK, .06)
    g[4].panel(28.4, 4.1, 2.2, .13, TUBE, .09)

    # Broad concrete upper walls. Rows follow the split floor levels.
    rows = [(8.85, 10.15, [(.05, .27), (.33, .61), (.69, .9)]),
            (11.85, 13.15, [(.04, .38), (.45, .74), (.8, .91)]),
            (14.85, 16.1, [(.05, .3), (.36, .67), (.74, .9)])]
    ribbons(m, (E, N), (W, N), SOFFIT, 17.72, rows)
    west = [(8.85, 10.15, [(.31, .58), (.68, .95)]),
            (11.85, 13.15, [(.31, .74)]), (14.85, 16.1, [(.31, .82)])]
    ribbons(m, (W, N), (W, -9.5), SOFFIT, 17.72, west, key=1)
    south = [(3.9, 5.2, [(.06, .34), (.4, .66), (.72, .87)]),
             (7.35, 8.65, [(.05, .46), (.53, .87)]),
             (10.35, 11.65, [(.05, .3), (.37, .87)]),
             (13.35, 14.6, [(.05, .54), (.61, .87)])]
    ribbons(m, (W, S), (28.9, S), -2.2, 16.4, south, key=2)
    ribbons(m, (W, -9.5), (W, S), -2.2, 16.4,
            [(7.35, 8.65, [(.1, .55)]), (10.35, 11.65, [(.1, .55)]),
             (13.35, 14.6, [(.1, .55)])], key=1)
    ribbons(m, (28.9, S), (28.9, -23.5), -2.2, 16.4,
            [(7.35, 8.65, []), (10.35, 11.65, [])])
    m.box(29.65, -23.3, -2.2, 1.5, .4, 18.6, CONCRETE)
    ribbons(m, (E, -23.5), (E, -9.5), 5.7, 16.4,
            [(7.35, 8.65, [(.1, .9)]), (10.35, 11.65, [(.1, .9)]),
             (13.35, 14.6, [(.1, .9)])], key=1)
    ribbons(m, (E, -9.5), (E, 8.5), 5.7, 14.8,
            [(8.85, 10.15, [(.08, .92)]), (11.85, 13.15, [(.08, .92)])])
    ribbons(m, (E, 8.5), (E, N), 5.7, 17.72,
            [(9.05, 10.3, [(.08, .84)]), (11.85, 13.15, [(.08, .84)]),
             (14.85, 16.1, [(.08, .84)])], key=2)

    # The two low retail roofs flare toward West Avenue.
    front = [(E, 5), (33.15, 5), (35.25, 25), (35.5, 27.25), (W, 27.25), (W, N), (E, N)]
    m.prism(front, SOFFIT, LEDGE, "8f8372", "d9d6cc", bottom=True)
    colors = [AMBER, COAL, ORANGE, LOUVER, RED, AMBER, RUST]
    band(m, (35.5, 27.25), (-25.4, 27.25), colors)
    band(m, (33.15, 5), (35.5, 27.25), colors[2:]+colors[:2])
    band(m, (E, 5), (33.15, 5), [ORANGE])
    band(m, (W-.12, 17.3), (W-.12, 6), colors[1:])
    south_shop = [(E-.3, -23.5), (31.5, -23.5), (33.6, -.8), (33.15, 5), (E-.3, 5)]
    m.prism(south_shop, -2.2, 5.45, "998c7a", "d9d6cc")
    shopfront(m, south_shop[1], south_shop[2], -.65, 4.75, lit_bays=(2, 5))
    shopfront(m, south_shop[2], south_shop[3], -.5, 4.75, lit_bays=())
    for a, b in zip(south_shop[1:3], south_shop[2:4]):
        w = m.wall(a, b)
        w.box(w.length/2, 4.75, w.length+.1, .4, 1.1, COPING, .08)

    # Red and orange corner screen, open at the top and between fields.
    m.quad((-32.15, 17.3, SOFFIT), (-32.15, 27.25, SOFFIT), (-25.4, 27.25, SOFFIT),
           (-25.4, 17.3, SOFFIT), "c9b89e")
    screen(m, (-32.15, 27.25), (-32.15, 17.3), [2.2, 5.1, 2.6], 0)
    screen(m, (-25.4, 27.25), (-32.15, 27.25), [2.5, 3.2], 1)
    m.wall((-32.15, 17.3), (W, 17.3)).box(.32, SOFFIT, .6, .12, 13.7, FRAME)
    m.column(-30.6, 26.3, -.6, .42, SOFFIT+.6, "b8aa94", 12)
    for x in range(-22, 34, 9):
        m.column(x, 26.5, -1, .3, SOFFIT+1, "b8aa94", 10 if m.detail else 6)

    # Elevator tower, its deck canopy and the southwest stair tower.
    m.box(-20.55, 11.95, 16.7, 6, 6.6, 3.55, CONCRETE, top="d8d5cb", bottom=False)
    for x, y, w, d in ((-20.55, 8.75, 6, .25), (-20.55, 15.15, 6, .25),
                       (-23.45, 11.95, .25, 6.15), (-17.65, 11.95, .25, 6.15)):
        m.box(x, y, 20.25, w, d, .3, COPING, bottom=False)
    m.box(-21.45, 6.65, 19.65, 7.5, 3.75, .4, "e0ddd3")
    for x in (-24.7, -18.2):
        m.box(x, 5.2, 16.7, .35, .35, 2.95, COPING, bottom=False)
    m.box(-20.55, 8.6, 16.75, 2.7, .08, 2.3, warm("ab9264"), bottom=False)
    m.box(-20.4, 7, 20.05, 3.1, 1, .9, metal("858985"), bottom=False)
    m.box(-29.55, -25.5, -2.2, 4.1, 7.8, 22.4, CONCRETE, top="d8d5cb", bottom=False)
    for x, y, w, d in ((-29.55, -29.27, 4.1, .25), (-29.55, -21.73, 4.1, .25),
                       (-31.47, -25.5, .25, 7.3), (-27.63, -25.5, .25, 7.3)):
        m.box(x, y, 20.2, w, d, .32, COPING, bottom=False)
    # Three-storey link to the apartment tower. Its underside is estimated.
    m.box(-36.7, -23.35, 8.35, 10.4, 3.35, 7.1, CONCRETE, top="d8d5cb")
    for side in ((-41.95, -25.03), (-31.6, -25.03)), ((-31.6, -21.67), (-41.95, -21.67)):
        w = m.wall(*side)
        for j in range(3):
            w.panel(w.length/2, 9.15+j*2.25, w.length-1.2, 1.1, glass("46585c"), .05)
        w.panel(w.length*.35, 11.4, 1.8, 1.1, curtain("876c4e"), .08)
        w.box(w.length/2, 15.45, w.length, .22, .35, COPING, -.11)

    if m.detail:
        # Guard rail on the shop terrace and parking marks on every level.
        stalls(m, -26, 26, 21.8, 26.7, 16.73)
        stalls(m, -13.5, -2.7, 6, 15, 16.73)
        stalls(m, -18.5, 3.2, -9.7, -4.8, 16.73)
        stalls(m, 8, 27, 3, 8, 13.78)
        stalls(m, 7, 27, -9.3, -4.4, 13.78)
        stalls(m, -18.5, 27, -15, -10.3, 15.28)
        stalls(m, -26, 27.5, -28, -23.2, 15.28)
        for x, y, z, c in ((-9.5, 24.3, 16.7, "e4e2dc"), (6.5, 24.2, 16.7, "58636b"),
                           (-14.8, -7.2, 16.7, "aa3c35"), (9.4, 5.6, 13.75, "bdc5c8"),
                           (12.1, 5.7, 13.75, "e4e2dc"), (8.4, -6.8, 13.75, "d5d5cf"),
                           (-24.7, -25.6, 15.25, "e9e7e0"), (-22, -25.7, 15.25, "3e4549"),
                           (-16.5, -25.6, 15.25, "777d80"), (-5.8, -25.7, 15.25, "a9b4b9"),
                           (9.5, -12.6, 15.25, "e6e4dd")):
            car(m, x, y, z, c)
        for x in range(-25, 34, 7):
            m.light(x, 26.9, SOFFIT-.25, 5, "ffd3a0", False)
        for y in (9, 17):
            m.light(33.4, y, SOFFIT-.25, 4.5, "ffd3a0", False)
