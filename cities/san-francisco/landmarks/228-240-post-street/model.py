"""228-240 Post Street, a 1909 store building off Union Square.

Local metres, +X along Post Street toward Grant Avenue, -Y toward Post Street.
Heights H are above the Post Street sidewalk. See source.json.
"""
from art import ashlar, glass, metal, window

PLACE = dict(
    name="228–240 Post Street", at=[-122.405941, 37.7888782], angle=8.83,
    group="building", order=99, view=[0, -6, 7, 19.2, 47, -35], detail=54,
    replace=[[[-9.9, -18.2], [9.9, -18.2], [9.9, 18.2], [-9.9, 18.2]]])

STREET = -.45           # the map's sidewalk relative to its ground at `at`
W, S, N = 10.42, -19.3, 18.1
BAY = 2*W/6
CREAM = ashlar("dfd3bb")
TRIM = "e8dec9"
SHADE = "cfc5b2"
SIDE = "cbc3b4"
BLACK = metal("2c2e31")
DARK = glass("38474f")
ROOF = "85827c"
GREY = "a9aba8"
# Occupied rooms: (upper storey, bay, sash)
LIT = {(0, 1, 0), (0, 1, 1), (0, 4, 2), (1, 3, 1), (1, 5, 0)}
SHOPS_LIT = {(0, 1), (1, 2), (1, 3)}


def build(m):
    def box(x0, x1, y0, y1, z0, z1, paint, top=None, bottom=True):
        m.box((x0+x1)/2, (y0+y1)/2, z0+STREET, x1-x0, y1-y0, z1-z0, paint,
              top=top, bottom=bottom)

    def pane(x0, x1, y, z0, z1, paint, north=False):
        a, b = (x1, x0) if north else (x0, x1)
        z0, z1 = z0+STREET, z1+STREET
        m.quad((a, y, z0), (b, y, z0), (b, y, z1), (a, y, z1), paint)

    def P(x, y, z):
        return x, y, z+STREET

    # Roof falls gently to the rear and to the street from a ridge.
    falls = [(-18.8, 15.6), (-8, 15.8), (3, 15.4), (17.65, 14.9)]
    for (a, p), (b, q) in zip(falls, falls[1:]):
        m.quad(P(-W+.4, a, p), P(W-.4, a, p), P(W-.4, b, q), P(-W+.4, b, q), ROOF)

    # Party walls with sloping parapets.
    tops = {-1: [(-18.8, 16.45), (-9, 16.5), (3, 16.3), (N, 15.65)],
            1: [(-18.8, 16.85), (-9, 16.45), (3, 16.35), (N, 15.75)]}
    for side, line in tops.items():
        out, inn = side*W, side*(W-.4)
        for (a, p), (b, q) in zip(line, line[1:]):
            if side < 0:
                a, b, p, q = b, a, q, p
            m.quad(P(out, a, -2.5), P(out, b, -2.5), P(out, b, q), P(out, a, p), SIDE)
            m.quad(P(inn, b, 14.7), P(inn, a, 14.7), P(inn, a, p), P(inn, b, q), SIDE)
            m.quad(P(out, a, p), P(out, b, q), P(inn, b, q), P(inn, a, p), TRIM)

    # Campton Place wall. Plain, with a few openings filled in.
    m.quad(P(W, N, -2.5), P(-W, N, -2.5), P(-W, N, 15.65), P(W, N, 15.75), SIDE)
    box(-W+.4, W-.4, N-.45, N-.01, 14.7, 15.65, SIDE, TRIM, False)
    for f, (z, h) in enumerate(((5.2, 2.0), (8.5, 2.1), (11.8, 2.1))):
        for i in range(6):
            if (f, i) in {(0, 1), (0, 4), (1, 4), (2, 0)}:
                continue
            x = -W+BAY*(i+.5)
            pane(x-.85, x+.85, N+.05, z, z+h,
                 window("536772") if (f, i) in {(1, 1), (2, 3)} else DARK, True)
            if m.detail:
                box(x-1, x+1, N, N+.16, z-.18, z, TRIM)
                box(x-.05, x+.05, N+.05, N+.12, z, z+h, SHADE)
    for x, w in ((-7.2, 1.6), (.4, 2.8), (6.8, 1.3)):
        pane(x-w/2, x+w/2, N+.05, 1.1, 4.1, BLACK, True)

    # Post Street, back plane then piers and spandrels in front of it.
    back = S+.32
    pane(-W+.01, W-.01, back, -2.5, 15, BLACK)
    box(-W, W, S, -18.8, 15.1, 16.45, CREAM, TRIM, False)
    box(-W, W, S, back, 13.15, 15.1, CREAM, False)
    box(-W, W, S, back, 9.8, 10.95, CREAM)
    box(-W, W, S, back, 5.75, 7.75, CREAM)
    for i in range(7):
        x0, x1 = max(-W, -W+BAY*i-.6), min(W, -W+BAY*i+.6)
        box(x0, x1, S-.09, back, 7.75, 14.3, CREAM, bottom=False)
    for f, (z, h) in enumerate(((7.75, 2.05), (10.95, 2.2))):
        for i in range(6):
            x0, x1 = -W+BAY*i+.6, -W+BAY*(i+1)-.6
            w = (x1-x0)/3
            for k in range(3):
                pane(x0+k*w, x0+(k+1)*w, back-.05, z, z+h,
                     window("536772") if (f, i, k) in LIT else DARK)
            if m.detail:
                for k in (1, 2):
                    box(x0+k*w-.05, x0+k*w+.05, back-.13, back-.05, z, z+h, TRIM)
                box(x0, x1, back-.13, back-.05, z+h-.1, z+h, TRIM)
                box(x0-.12, x1+.12, S-.22, S, z-.16, z, TRIM)

    # Street cornice on dentils, over a frieze with small roundels.
    box(-W, W, S-.55, S, 7.1, 7.36, TRIM)
    box(-W, W, S-.3, S, 6.86, 7.1, SHADE)
    # Crown cornice, scroll brackets on every pier and a pierced frieze.
    box(-W, W, S-1.08, S, 15.02, 15.32, TRIM)
    box(-W, W, S-.42, S, 14.62, 15.02, CREAM)
    for i in range(7):
        x = min(W-.24, max(-W+.24, -W+BAY*i))
        box(x-.22, x+.22, S-.95, S, 14.62, 15.02, TRIM)
        if m.detail:
            box(x-.2, x+.2, S-.6, S, 14.2, 14.62, TRIM)
            box(x-.17, x+.17, S-.3, S, 13.75, 14.2, TRIM)
    if m.detail:
        for i in range(48):
            x = -W+(i+.5)*2*W/48
            box(x-.11, x+.11, S-.45, S-.3, 6.9, 7.1, TRIM, False, False)
            box(x-.13, x+.13, S-.7, S-.42, 14.84, 15.02, TRIM, False)
        for i in range(6):
            a = -W+BAY*i+.7
            pane(a, a+BAY-1.4, S-.03, 13.5, 14.15, SHADE)
            for k in range(8):
                x = a+.13+k*(BAY-1.66)/7
                pane(x-.05, x+.05, S-.05, 13.58, 14.07, BLACK)
        for x in (-W+.62, 0, W-.62):
            m.quad(*[P(x+dx, S-.04, 6.3+dz) for dx, dz in
                     ((0, -.23), (.23, 0), (0, .23), (-.23, 0))], SHADE)

    # Ground storey: panelled end piers, a slim middle pier, two shopfronts.
    for x0, x1 in ((-W, -W+1.25), (-.3, .3), (W-1.25, W)):
        box(x0, x1, S-.1, back, -2.5, 5.75, CREAM)
        box(x0-(x0 > -W)*.08, x1+(x1 < W)*.08, S-.24, S-.1, 5.1, 5.6, TRIM)
        box(x0, x1, S-.2, S-.1, -.5, .45, TRIM)
        if m.detail and x1-x0 > 1:
            pane(x0+.25, x1-.25, S-.13, .85, 4.7, SHADE)
            pane(x0+.33, x1-.33, S-.15, .95, 4.6, CREAM)
    for shop, (x0, x1, door) in enumerate(((-W+1.25, -.3, 2), (.3, W-1.25, 0))):
        w = (x1-x0)/5
        for k in range(5):
            a, b = x0+k*w+.07, x0+(k+1)*w-.07
            lamp = window("6d6f69")
            pane(a, b, back-.06, .2 if k == door else .55, 3.3,
                 lamp if (shop, k) in SHOPS_LIT else DARK)
            pane(a, b, back-.06, 3.85, 5.5, DARK)
        # A dark band to the west, pale stone to the east. No lettering.
        box(x0, x1, back-.2, back, 3.3, 3.85, SHADE if shop else BLACK)
        if m.detail:
            for k in range(6):
                box(x0+k*w-.05, x0+k*w+.05, back-.16, back, 0, 5.75, BLACK, False, False)

    # Glazed lean-to skylight, high edge toward Grant Avenue.
    a, b, y0, y1 = -9.4, -4.75, -8.6, 2.6
    m.quad(P(a, y0, 16.55), P(b, y0, 17.95), P(b, y1, 17.95), P(a, y1, 16.55), glass("6d9094"))
    m.quad(P(a, y1, 15.2), P(a, y0, 15.2), P(a, y0, 16.55), P(a, y1, 16.55), GREY)
    m.quad(P(b, y0, 15.2), P(b, y1, 15.2), P(b, y1, 17.95), P(b, y0, 17.95), GREY)
    m.quad(P(a, y0, 15.2), P(b, y0, 15.2), P(b, y0, 17.95), P(a, y0, 16.55), GREY)
    m.quad(P(b, y1, 15.2), P(a, y1, 15.2), P(a, y1, 16.55), P(b, y1, 17.95), GREY)
    if m.detail:
        for i in range(1, 8):
            y = y0+(y1-y0)*i/8
            m.beam(P(a, y, 16.61), P(b, y, 18.01), .06, TRIM, 4)

    # Penthouse, plant and stair hatch in their surveyed positions.
    box(.2, 2.85, 7.4, 16.2, 14.8, 18.1, SIDE, GREY, False)
    box(.3, 1.65, 8.75, 9.85, 18.1, 19.5, GREY, bottom=False)
    box(5.8, 8.75, 15, 16.2, 14.8, 17.9, GREY, bottom=False)
    box(3.5, 8.7, 8.8, 10.4, 15.35, 16.5, "b4b7b4")
    box(-1.7, -.3, -13.6, -12.3, 15.5, 17.8, SIDE, GREY, False)
    box(-2.7, -.2, -15.2, -13.6, 15.5, 17.5, SIDE, GREY, False)
    if m.detail:
        for x in (4.6, 6.1, 7.6):
            m.column(x, 9.6, 16.5+STREET, .5, .12, BLACK, 10)
        for x in (3.9, 8.3):
            box(x-.1, x+.1, 8.9, 10.3, 14.9, 15.35, BLACK, False, False)
        box(2.85, 3.3, 7.8, 15.8, 15, 16.2, GREY, bottom=False)
        box(-1.3, -.4, .9, 1.7, 15.3, 16, GREY, bottom=False)
        box(.2, .8, 2.3, 3.1, 15.3, 16.1, GREY, bottom=False)
