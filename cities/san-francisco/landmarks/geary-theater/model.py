"""Geary Theater, 415 Geary Street, with the attached corner building at 401-405 Geary.

Original geometry in metres. The origin is the middle of the theatre's Geary front at
sidewalk level. +Y faces Geary Street and +X runs toward Mason Street.
"""
from math import cos, pi, sin
from art import ashlar, brick, glass, lit, warm

SITE = [(-14.95, -41.2), (26.6, -41.2), (26.6, -30.1), (27, -30.1), (27, .75),
        (15.3, .75), (15.3, 1.5), (-15, 1.5)]
PLACE = dict(name="Geary Theater", at=[-122.4102773, 37.7870077], angle=9.2,
             group="attraction", order=66, view=[3, -9, 11, 19.35, 56, 205], detail=54,
             replace=[SITE])

W, E = -14.95, 14.95          # theatre side walls
BASE = -3                     # below the lowest Mason Street sidewalk
BAYS = (-6.1, 0, 6.1)
PAIRS = (-9.6, -8.55, -3.6, -2.5, 2.5, 3.6, 8.55, 9.6)

CREAM = "e4dac3"
TRIM = "ded2b9"
BUFF = brick("cfb096")
SIDE = "dacdb8"
SHADE = "c9bba5"
ROOF = "a9a8a4"
GOLD = "c9ad5f"
BLUE = "3f59a3"
IRON = "4c5557"
SASH = "38554d"
PALE = "dcdcd8"
DARK = "474c55"
PANE = glass("394b55")


def bx(m, x0, x1, y0, y1, z0, z1, paint, top=None, bottom=False):
    m.box((x0+x1)/2, (y0+y1)/2, z0, x1-x0, y1-y0, z1-z0, paint, top=top, bottom=bottom)


def north(m, x0, x1, y, z0, z1, paint):
    """A quad that looks at Geary Street."""
    m.quad((x1, y, z0), (x0, y, z0), (x0, y, z1), (x1, y, z1), paint)


def east(m, x, y0, y1, z0, z1, paint):
    """A quad that looks at Mason Street."""
    m.quad((x, y0, z0), (x, y1, z0), (x, y1, z1), (x, y0, z1), paint)


def rim(m, x0, x1, y0, y1, z0, z1, t, paint, sides="nsew"):
    """Parapet strips that stand on a roof."""
    if "n" in sides:
        bx(m, x0, x1, y1-t, y1, z0, z1, paint)
    if "s" in sides:
        bx(m, x0, x1, y0, y0+t, z0, z1, paint)
    if "e" in sides:
        bx(m, x1-t, x1, y0+t, y1-t, z0, z1, paint)
    if "w" in sides:
        bx(m, x0, x0+t, y0+t, y1-t, z0, z1, paint)


def fan(m, x, y, z, r, paint, n):
    """A half disc that looks at Geary Street."""
    for i in range(n):
        a, b = pi*i/n, pi*(i+1)/n
        m.tri((x, y, z), (x+r*cos(b), y, z+r*sin(b)), (x+r*cos(a), y, z+r*sin(a)), paint)


def band(m, x, y0, y1, z, r0, r1, paint, n):
    """A half-round moulding: the street face and the underside of the arch."""
    for i in range(n):
        a, b = pi*i/n, pi*(i+1)/n
        p = [(x+r*cos(t), z+r*sin(t)) for r, t in ((r0, a), (r0, b), (r1, b), (r1, a))]
        m.quad(*[(u, y1, v) for u, v in p], paint)
        m.quad((p[0][0], y1, p[0][1]), (p[0][0], y0, p[0][1]),
               (p[1][0], y0, p[1][1]), (p[1][0], y1, p[1][1]), paint)


def massing(m):
    # Tall front block, stepped auditorium and lower side aisles.
    bx(m, W, E, -9.2, -.95, BASE, 22, SIDE, top=ROOF)
    bx(m, -13.1, 13.1, -26.9, -9.2, 19, 22, SIDE, top=ROOF)
    bx(m, W, E, -26.9, -9.2, BASE, 19.75, SIDE, top=ROOF)
    for x0, x1 in ((W, W+.4), (E-.4, E)):
        bx(m, x0, x1, -9.2, -1, 22, 24.9, SIDE)
    for x0, x1 in ((-13.1, -12.7), (12.7, 13.1)):
        bx(m, x0, x1, -26.9, -9.2, 22, 23.2, SIDE)
    # Shallow gable along the auditorium.
    for s in (-1, 1):
        a, b, c, d = (0, -26.9, 23.58), (s*12.7, -26.9, 22.32), (s*12.7, -1.1, 22.32), (0, -1.1, 23.58)
        m.quad(*((a, b, c, d) if s > 0 else (d, c, b, a)), ROOF)
    for x0, x1 in ((-12.7, -11.1), (11.4, 12.7)):
        bx(m, x0, x1, -9.4, -9.2, 22.3, 23.6, SIDE)
    # Stagehouse, its raised lofts and the plant around them.
    bx(m, W, 13.1, -41.2, -26.9, BASE, 25.8, SIDE, top=ROOF)
    bx(m, 13.1, E, -36.9, -26.9, BASE, 19.1, SIDE, top=ROOF)
    bx(m, 13.1, E, -41.2, -36.9, BASE, 15.6, SIDE, top=ROOF)
    bx(m, -5.1, 6.9, -37.9, -32.9, 25.8, 29.6, SIDE, top="b7b5b0")
    bx(m, -12.1, 2.9, -31.9, -28.9, 25.8, 28.57, SHADE, top="c8bfae")
    bx(m, -11.1, -8.1, -37.9, -31.9, 25.8, 28.6, SHADE, top="b9b2a5")
    bx(m, -14.1, -12.1, -36.9, -31.4, 25.8, 29.1, SIDE, top="c8bfae")
    bx(m, -11.1, -8.3, -28.9, -27.0, 25.8, 28.38, SIDE, top="c8bfae")
    bx(m, .4, 2.6, -28.9, -27.0, 25.8, 28.75, SIDE, top="c8bfae")
    bx(m, 10.2, 11.9, -38.9, -30.9, 25.8, 28.6, SIDE, top="c8bfae")
    bx(m, -11.1, 8.9, -41.2, -39.9, 25.8, 27.4, SHADE, top="c8bfae")
    # Vertical shafts on the Mason side of the stage wall.
    for y in (-35.4, -34.1, -30.3):
        bx(m, 13.1, 13.75, y-.45, y+.45, 19.1, 27.2, SHADE)


def front(m):
    n = 12 if m.detail else 6
    # Street storey with three entrances under the marquee.
    bx(m, W, E, -.95, 0, BASE, 5.0, ashlar(CREAM), top=TRIM)
    # Solid piers either side of the three great windows.
    for s in (-1, 1):
        a, b = sorted((s*14.95, s*9.95))
        bx(m, a, b, -.95, 0, 5, 16.4, BUFF, top=False)
        bx(m, *sorted((s*14.85, s*10)), 0, .22, 5.2, 6.75, CREAM)
        for c in (14.15, 10.35):
            bx(m, s*c-.42, s*c+.42, 0, .2, 6.75, 16.4, CREAM, top=False)
            if m.detail:
                bx(m, s*c-.5, s*c+.5, 0, .3, 6.75, 7.05, TRIM)
                bx(m, s*c-.52, s*c+.52, 0, .36, 15.35, 16.4, TRIM, top=False, bottom=True)
                for k in (-.22, 0, .22):
                    north(m, s*c+k-.04, s*c+k+.04, .22, 7.2, 15.2, "c4b799")
        if m.detail:
            c = s*12.25
            north(m, c-1.05, c+1.05, .03, 8, 14.5, brick("c39f86"))
            north(m, c-1.35, c+1.35, .04, 15.4, 16.1, CREAM)
    north(m, -9.95, 9.95, -.95, 5, 16.4, CREAM)
    # Paired columns, set in front of the recessed window wall.
    for x in PAIRS:
        m.column(x, -.1, 6.75, .47, 8.6, CREAM, n, .41, cap=False)
        if m.detail:
            m.column(x, -.1, 6.4, .6, .35, TRIM, 10)
            m.column(x, -.1, 15.3, .42, .85, TRIM, 8, .68, cap=False)
            bx(m, x-.6, x+.6, -.7, .5, 16.15, 16.4, CREAM, top=False, bottom=True)
        else:
            bx(m, x-.55, x+.55, -.65, .45, 15.35, 16.4, TRIM, top=False, bottom=True)
    for x in (-9.08, -3.05, 3.05, 9.08):
        bx(m, x-1.15, x+1.15, -.95, .5, 5, 6.4, CREAM)
    for x in BAYS:
        window_bay(m, x)
    # Main entablature, attic, crown and parapet.
    bx(m, W, E, -.95, .25, 16.4, 17.55, CREAM, top=False, bottom=True)
    bx(m, W-.05, E+.05, -.95, .75, 17.55, 18.12, TRIM, bottom=True)
    bx(m, W, E, -.95, 0, 18.12, 22, BUFF, top=False)
    bx(m, W-.05, E+.05, -.95, .55, 21.9, 22.35, CREAM, bottom=True)
    bx(m, W-.1, E+.1, -.95, 1.2, 22.35, 22.95, TRIM, bottom=True)
    bx(m, W, E, -.95, -.2, 22.95, 23.8, CREAM)
    for x in (-13.5, -9.08, -3.05, 3.05, 9.08, 13.5):
        bx(m, x-.95, x+.95, -.9, -.12, 23.8, 24.85, BUFF, top=TRIM)
    for x in (-14.3, -10.35, -8.55, -3.6, -2.5, 2.5, 3.6, 8.55, 10.35, 14.3):
        north(m, x-.34, x+.34, .06, 18.12, 21.9, CREAM)
    for x in BAYS:
        north(m, x-1.65, x+1.65, .05, 18.95, 21.35, GOLD)
        north(m, x-.42, x+.42, .1, 19.15, 21.15, PANE)
    for x in (-12.3, 12.3):
        north(m, x-.75, x+.75, .05, 18.95, 21.35, GOLD)
    if m.detail:
        for x, w in [(x+d, .42) for x in BAYS for d in (-1.03, 1.03)]+[(-12.3, .55), (12.3, .55)]:
            north(m, x-w, x+w, .08, 19.2, 21.1, "7da096")
            for z in (19.65, 20.65):
                m.quad((x+w*.75, .11, z), (x, .11, z-.36), (x-w*.75, .11, z), (x, .11, z+.36), GOLD)
        for i in range(60):
            x = W+.25+29.4*i/59
            bx(m, x-.11, x+.11, .25, .5, 17.25, 17.55, TRIM, top=False)
            bx(m, x-.11, x+.11, .55, .95, 22.08, 22.35, TRIM, top=False)
        north(m, W, E, .27, 16.85, 16.95, "c7b998")
        for i in range(13):
            x = -14.4+28.8*i/12
            bx(m, x-.16, x+.16, .85, 1.18, 22.95, 23.3, CREAM)


def window_bay(m, x):
    n = 12 if m.detail else 6
    y = -.95
    north(m, x-1.95, x+1.95, y+.05, 13.2, 16.4, BLUE)
    # Terracotta fruit piers beside the glass.
    for s in (-1, 1):
        bx(m, *sorted((x+s*1.25, x+s*1.8)), y, y+.25, 6.4, 12.3, "a8764c", top=False)
        if m.detail:
            for i in range(9):
                z = 6.75+i*.63
                m.box(x+s*(1.46 if i % 2 else 1.6), y+.3, z, .24, .16, .3,
                      ("64824f", "b9543d", "d2a249")[i % 3])
    # The double-height lobby glows behind the lower panes. The upper glass stays dark.
    north(m, x-1.25, x+1.25, y+.04, 6.2, 12.3, PANE)
    for c in (-.84, 0, .84):
        for i in range(2 if x or not c else 3):
            z = 6.4+i*1.2
            north(m, x+c-.36, x+c+.36, y+.07, z+.06, z+1.1, warm("ecd6aa"))
    bx(m, x-1.95, x+1.95, y, y+.4, 12.3, 13.2, CREAM, bottom=True)
    fan(m, x, y+.1, 13.2, 1.15, PANE, n)
    band(m, x, y+.05, y+.4, 13.2, 1.15, 1.68, CREAM, n)
    if m.detail:
        for d in (-.42, .42):
            bx(m, x+d-.04, x+d+.04, y+.07, y+.14, 6.2, 12.3, SASH, top=False)
            bx(m, x+d-.035, x+d+.035, y+.1, y+.16, 13.2, 14.22, SASH, top=False)
        for i in range(1, 5):
            z = 6.2+i*1.22
            bx(m, x-1.25, x+1.25, y+.07, y+.15, z-.04, z+.04, SASH)
        m.ellipsoid(x, y+.42, 15.55, .3, .16, .48, "8fb3a4", 8, 4)
        for s in (-1, 1):
            m.beam((x+s*.35, y+.35, 15.8), (x+s*1.05, y+.35, 15.35), .13, GOLD, 4)
            m.beam((x+s*1.05, y+.35, 15.35), (x+s*1.75, y+.35, 15.85), .13, "7f9a62", 4)
        # Balustrade.
        for i in range(8):
            u = x-1.65+3.3*i/7
            bx(m, u-.09, u+.09, .1, .3, 5.25, 6.12, CREAM, top=False)
    bx(m, x-1.9, x+1.9, -.02, .4, 5, 5.25, CREAM)
    bx(m, x-1.9, x+1.9, 0, .38, 6.12, 6.4, CREAM, bottom=True)
    # Blank banner on its bracket.
    m.quad((x-1.5, 1.55, 7.3), (x-1.5, .5, 7.3), (x-1.5, .5, 13.1), (x-1.5, 1.55, 13.1), "b94632")
    m.quad((x-1.5, .5, 7.3), (x-1.5, 1.55, 7.3), (x-1.5, 1.55, 13.1), (x-1.5, .5, 13.1), "b94632")
    if m.detail:
        m.beam((x-1.5, -.9, 13.6), (x-1.5, 1.7, 13.12), .035, "393b3c", 3)


def entrance(m):
    y = .04
    for x in BAYS:
        north(m, x-1.75, x+1.75, y, 0, 3.5, "a99b78")
        for c in (-1.2, -.4, .4, 1.2):
            north(m, x+c-.36, x+c+.36, y+.04, .1, 2.6, "cdbd92")
            north(m, x+c-.24, x+c+.24, y+.08, 1.1, 2.4, warm("f1d59b"))
        north(m, x-1.6, x+1.6, y+.05, 2.75, 3.35, glass("56605c"))
        if m.detail:
            for s in (-1, 1):
                bx(m, x+s*1.9-.15, x+s*1.9+.15, 0, .16, 0, 3.7, CREAM)
                north(m, x+s*1.9-.08, x+s*1.9+.08, .19, .6, 3.3, "6d86a0")
            bx(m, x-2.05, x+2.05, 0, .18, 3.7, 4.0, TRIM, bottom=True)
    # Blank poster cases and the closed service bays at each end.
    for x in (-9.2, -3.05, 3.05, 9.2):
        north(m, x-.65, x+.65, .05, .85, 3.2, "5a4c36")
        north(m, x-.55, x+.55, .08, .95, 3.1, "c5c1b4")
    for x in (-12.4, 12.4):
        north(m, x-2.1, x+2.1, .04, -.4, 3.5, "b7a57b")
        if m.detail:
            for c in (-1.05, 0, 1.05):
                north(m, x+c-.44, x+c+.44, .08, .2, 1.6, "c9b88e")
                north(m, x+c-.44, x+c+.44, .08, 1.8, 3.2, "c9b88e")


def wave(x):
    return max([.72*max(0, cos(pi*(x-c)/5.6))**1.2 for c in BAYS if abs(x-c) < 2.8] or [0])


def marquee(m):
    step = .56 if m.detail else 1.4
    xs = [-15]+[c-2.8+i*step for c in BAYS for i in range(round(5.6/step)+1)]+[15]
    for a, b in zip(xs, xs[1:]):
        za, zb = 4.28+wave(a), 4.28+wave(b)
        la, lb = za-.12, zb-.12
        m.quad((a, .1, za), (b, .1, zb), (b, 3.8, zb), (a, 3.8, za), IRON)
        m.quad((b, .1, lb), (a, .1, la), (a, 3.8, la), (b, 3.8, lb), "38403f")
        m.quad((b, 3.9, zb-.4), (a, 3.9, za-.4), (a, 3.9, za+.15), (b, 3.9, zb+.15), "5b6564")
        m.quad((a, 3.8, za-.4), (b, 3.8, zb-.4), (b, 3.8, zb+.15), (a, 3.8, za+.15), "5b6564")
        m.quad((a, 3.8, za+.15), (b, 3.8, zb+.15), (b, 3.9, zb+.15), (a, 3.9, za+.15), "69726f")
    for x in (-15, 14.9):
        bx(m, x, x+.1, .1, 3.9, 3.88, 4.43, "5b6564", bottom=True)
    if not m.detail:
        return
    for i in range(48):
        x = -14.8+29.6*i/47
        m.box(x, 3.85, 4.41+wave(x), .24, .1, .16, "727b77")
    for x in BAYS:
        m.box(x, 3.87, 5.1, .42, .2, .45, "727b77")
        m.column(x, 2.2, 4.55, .2, .1, lit("ffe3b0"), 8)
    for x in (-9, 9):
        m.box(x, 3.87, 4.4, .5, .25, .85, "727b77")
    for x in (-14.4, -9, -3.05, 3.05, 9, 14.4):
        m.beam((x, 3.7, 4.45), (x, .3, 8.4), .06, "3b4041", 4)


def corner(m):
    """The two-storey building on the corner and the taller Mason Street wing."""
    x0, x1, y0, y1 = E, 27, -30.1, .75
    bx(m, x0, x1, y0, y1, BASE, 8.55, PALE, top="d9d9d4")
    rim(m, x0+.01, x1, y0, y1, 8.55, 9.95, .35, PALE, "ne")
    bx(m, x0+.05, x1+.06, y1, y1+.06, 9.3, 9.98, DARK)
    bx(m, x1, x1+.06, y0, y1, 9.3, 9.98, DARK)
    # Dark shop base, glazed bays and a flat awning around the corner.
    north(m, x0+.05, x1+.06, y1+.06, BASE, 4.1, DARK)
    east(m, x1+.06, y0, y1+.06, BASE, 4.1, DARK)
    bx(m, x0+.3, x1+1.55, y1+.06, y1+1.2, 2.72, 3.15, "50565e", bottom=True)
    bx(m, x1+.06, x1+1.55, -22.9, y1+.06, 2.5, 2.95, "50565e", bottom=True)
    for i, x in enumerate((17.0, 20.0, 23.0, 25.6)):
        north(m, x-1.05, x+1.05, y1+.1, .3, 2.6, warm("dfb67b") if i == 2 else PANE)
    for i, y in enumerate((-1.3, -4.6, -7.9, -11.2, -14.5, -17.8, -21.1, -26.5)):
        east(m, x1+.1, y-1.25, y+1.25, -.45, 2.3, warm("dfb67b") if i in (0, 3) else PANE)
    lights = {(1, 2), (1, 5)}
    for f, spots in enumerate(((18.2, 23.6), (-2.4, -6.6, -10.8, -15, -19.2, -23.4, -27.4))):
        for i, s in enumerate(spots):
            paint = warm("d5b680") if (f, i) in lights else PANE
            if f:
                east(m, x1+.05, s-1.02, s+1.02, 5.55, 7.6, paint)
            else:
                north(m, s-1.02, s+1.02, y1+.05, 5.55, 7.6, paint)
            if m.detail:
                for a, b, z, h in ((-1.12, 1.12, 5.4, .15), (-1.12, 1.12, 7.6, .12), (-.04, .04, 5.55, 2.05)):
                    if f:
                        bx(m, x1, x1+.12, s+a, s+b, z, z+h, "7a7f84", bottom=True)
                    else:
                        bx(m, s+a, s+b, y1, y1+.12, z, z+h, "7a7f84", bottom=True)
    # Rooftop hatch and vents.
    bx(m, 19.4, 21.8, -13.7, -11, 8.55, 10.2, "c5c5c0", top="b2b2ae")
    if m.detail:
        for x, y in ((18, -20), (22.6, -22.5), (23.4, -5.5), (18.4, -5)):
            bx(m, x-.4, x+.4, y-.4, y+.4, 8.55, 9.15, "b6b7b4")
        m.beam((16, -26, 8.75), (16, -7, 8.75), .1, "a1a3a2", 4)
        # Fire balcony and its ladder on the Mason side.
        bx(m, x1+.06, x1+1.05, -8.8, -4.6, 5.0, 5.1, "8b8d8a", bottom=True)
        for z in (5.55, 6.05):
            m.rail([(x1+.06, -8.8, z), (x1+1.05, -8.8, z), (x1+1.05, -4.6, z), (x1+.06, -4.6, z)],
                   .03, "8b8d8a", 3)
        for y in (-8.8, -7.4, -6, -4.6):
            m.beam((x1+1.05, y, 5.05), (x1+1.05, y, 6.05), .03, "8b8d8a", 3)
        for y in (-5.4, -4.95):
            m.beam((x1+.3, y, 5.05), (x1+.3, y, 11), .035, "8b8d8a", 3)
        for i in range(13):
            m.beam((x1+.3, -5.4, 5.5+i*.42), (x1+.3, -4.95, 5.5+i*.42), .02, "8b8d8a", 3)
    # Blank panel sign, framed, over the corner.
    a = -pi/4
    m.box(x1+.75, y1+.75, 4.35, 2.1, .3, 1.7, "3c4443", a, top="3c4443")
    if m.detail:
        for s in (-1, 1):
            m.box(x1+.75+s*.17*sin(pi/4), y1+.75+s*.17*cos(pi/4), 4.5, 1.85, .05, 1.4, "b9beb8", a)

    # Former dressing-room wing at the south end.
    s0, s1, e = -41.2, -30.1, 26.6
    wall = brick("bfa58c")
    bx(m, E, e, s0, s1, BASE, 13.95, wall, top="77866c")
    rim(m, E, e, s0, s1, 13.95, 14.55, .4, TRIM)
    bx(m, E, 15.9, -36.9, -30.5, 13.95, 17.43, SIDE, top="c8bfae")
    bx(m, 18.8, 20, -39.9, -36.2, 13.95, 16.2, "b8b5ac", top="a4a29c")
    for f in range(4):
        z = .1+f*3.35
        for i in range(4):
            y = -39.7+i*2.75
            on = (f, i) in {(1, 2), (2, 0), (3, 3)}
            east(m, e+.05, y-.55, y+.55, z, z+1.85, warm("d9b57c") if on else PANE)
            if m.detail:
                bx(m, e, e+.14, y-.68, y+.68, z-.16, z, TRIM, bottom=True)
                bx(m, e, e+.1, y-.62, y+.62, z+1.85, z+2.05, TRIM, bottom=True)
    bx(m, e, e+.3, s0, s1, 13.35, 13.85, TRIM, bottom=True)
    if m.detail:
        bx(m, e, e+.12, s0, s1, 2.45, 2.75, TRIM, bottom=True)


def build(m):
    massing(m)
    front(m)
    entrance(m)
    marquee(m)
    corner(m)
    for x in BAYS:
        m.light(x, 2.3, 4.1, 4.2, "ffd49a", False)
    # Soft uplight along the marquee roof reaches the columns.
    for x in PAIRS[::2]:
        m.light(x+.5, .7, 6.9, 3.2, "ffc890", False)
