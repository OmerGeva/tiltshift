"""Royal Alexandra Theatre, 260 King Street West, 1907, John M. Lyle.

The origin is the middle of the auditorium. King Street is on the negative Y
side. Plan extents follow City of Toronto massing record 2946. That record has
one overall height, so the lower roof levels are estimates.
"""
from math import cos, pi, sin

from art import (ashlar, brick, glass, leaf, lit, metal, pavers, rectangle,
                 shingle, warm)

PLACE = dict(
    name="Royal Alexandra Theatre",
    at=[-79.38759307, 43.64739234],
    angle=16.69,
    group="attraction",
    view=[0, -10, 9, 19.3, 58, 6],
    detail=60,
    replace=[
        [[-7.62, -29.48], [7.63, -29.48], [7.63, -21.55], [12.2, -21.55], [12.2, -10.46],
         [12.08, -10.46], [12.08, 10.45], [15.25, 10.45], [15.25, 30.06], [-15.25, 30.06],
         [-15.25, 10.45], [-12.08, 10.45], [-12.08, -10.46], [-12.19, -10.46],
         [-12.19, -21.55], [-7.62, -21.55]],
    ],
    lot=dict(ground=[[-8.6, -30], [8.6, -30], [8.6, -22.5], [13.1, -22.5], [13.1, 9.5],
                     [16.2, 9.5], [16.2, 31], [-16.2, 31], [-16.2, 9.5], [-13.1, 9.5],
                     [-13.1, -22.5], [-8.6, -22.5]], surface="plaza"),
)

STONE = ashlar("cfbea0")
TRIM = "d8c9ad"
DEEP = "b7a587"
BUFF = brick("bda581")
SIDE = brick("a98a6b")
SLATE = shingle("92948d")
COPPER = metal("4b917a")
PATINA = metal("86bfa9")
ROOF = "68504a"
TAR = "706960"
GREY = metal("a9adac")
DARK = metal("2c2d30")
SASH = "ece6d6"
PANE = glass("46525a")
GLOW = warm("46525a")
BULB = lit("ffd48a")
CASE = warm("b9a274")
SIGN = "eee7d8"

HALF, WING = 7.62, 12.19
FRONT, SETBACK, HOUSE, STAGE, BACK, END = -25.27, -21.55, -10.46, 10.45, 24.9, 30.06
BELT, CORNICE, PARAPET, CREST = 4.7, 10.9, 12.1, 15.5
WINGTOP, HALL, FLY, TOP, REAR = 9.2, 17.0, 27.0, 28.8, 9.4


def ring(x0, y0, x1, y1):
    return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]


def parapet(m, x0, y0, x1, y1, z, top, deck, wall, coping, t=.4):
    """A roof tray. The outer walls stop at z and this supplies the rim."""
    a, b = ring(x0, y0, x1, y1), ring(x0+t, y0+t, x1-t, y1-t)
    m.cap(b, z, deck)
    m.sides(a, z, a, top, wall)
    m.sides(b[::-1], z, b[::-1], top, wall)
    m.cap(a, top, coping, [b[::-1]])


def sash(m, w, s, z, width, h, on=False, cols=4, rows=4, frame=.12, out=.05):
    if m.detail:
        w.panel(s, z-frame, width+2*frame, h+2*frame, SASH, out)
    w.panel(s, z, width, h, GLOW if on else PANE, out+.03)
    if m.detail:
        for i in range(1, cols):
            w.panel(s-width/2+width*i/cols, z, .1 if i*2 == cols else .05, h, SASH, out+.05)
        for i in range(1, rows):
            w.panel(s, z+h*i/rows-.025, width, .05, SASH, out+.054)


def surround(m, w, s, z, width, h):
    """Stone architrave, bracketed head and sill for a main storey window."""
    for side in (-1, 1):
        w.box(s+side*(width/2+.2), z, .3, .3, h+.1, TRIM, .08)
        if m.detail:
            w.box(s+side*(width/2+.45), z+h-.55, .24, .55, 1.1, TRIM, .12)
    w.box(s, z+h+.1, width+.8, .26, .55, TRIM, .08)
    w.box(s, z+h+.65, width+1.3, .8, .2, TRIM, .2)
    if m.detail:
        w.box(s, z+h+.52, width+1.05, .55, .13, DEEP, .14)
        w.box(s, z-.25, width+.9, .5, .22, TRIM, .12)
        # A plain oval boss stands in for the carved panel.
        x, y = w.xy(s, .24)
        m.ellipsoid(x, y, z+h+.17, .26, .1, .2, DEEP, 8, 4)


def case(m, w, s, z=.95, width=1.15, h=2.35):
    """Blank display case, with no poster."""
    w.box(s, z, width, .22, h, DARK, .1)
    w.panel(s, z+.14, width-.24, h-.28, CASE, .225)


def dormer(m, x):
    n = 10 if m.detail else 6
    y0, y1, z, up = -24.15, -22.9, 12.0, .95
    def arch(r):
        return [(x+r, z)]+[(x+r*cos(pi*i/n), z+up+r*sin(pi*i/n)) for i in range(n+1)]+[(x-r, z)]
    outer, inner = arch(.84), arch(.52)
    for (a, b), (c, d) in zip(outer, outer[1:]):
        m.quad((a, y0, b), (a, y1, b), (c, y1, d), (c, y0, d), COPPER)
    for (a, b), (c, d), (e, f), (g, h) in zip(outer, outer[1:], inner, inner[1:]):
        m.quad((a, y0, b), (c, y0, d), (g, y0, h), (e, y0, f), PATINA)
    mid = (x, y0+.12, z+.5)
    for (a, b), (c, d) in zip(inner, inner[1:]):
        m.tri(mid, (a, y0+.12, b), (c, y0+.12, d), GLOW if x > 0 else PANE)
    if m.detail:
        m.box(x, y0+.08, z, .07, .06, 1.4, SASH)
        m.box(x, y0+.08, z+.9, 1.0, .06, .06, SASH)


def front(m):
    body = ring(-HALF, FRONT, HALF, HOUSE)
    m.prism(body, 0, CORNICE, STONE, cap=False)
    # Channelled ground storey, plinth, belt and entablature on three sides.
    def course(out, z, h, tint):
        r = ring(-HALF-out, FRONT-out, HALF+out, HOUSE)
        m.prism(r, z, z+h, tint, bottom=True)
    course(.22, 0, .75, DEEP)
    course(.24, BELT, .3, TRIM)
    course(.12, 9.35, .28, TRIM)
    course(.35, 10.05, .22, TRIM)
    course(.95, 10.45, .22, TRIM)
    course(1.12, 10.67, .25, TRIM)
    if m.detail:
        for i in range(1, 7):
            z = .75+.56*i
            for w in m.walls(body)[:1]+[m.wall((HALF, FRONT), (HALF, SETBACK)),
                                        m.wall((-HALF, SETBACK), (-HALF, FRONT))]:
                w.panel(w.length/2, z, w.length, .045, DEEP, .03)
        # Dentils under the projecting cornice.
        w = m.wall((-HALF, FRONT), (HALF, FRONT))
        for i in range(35):
            w.box(.22+w.length*i/35, 10.27, .22, .55, .18, TRIM, .4, False)
        for a, b in (((HALF, FRONT), (HALF, HOUSE)), ((-HALF, HOUSE), (-HALF, FRONT))):
            w = m.wall(a, b)
            for i in range(33):
                w.box(.22+w.length*i/33, 10.27, .22, .55, .18, TRIM, .4, False)

    w = m.wall((-HALF, FRONT), (HALF, FRONT))
    c = HALF
    # Ionic order: single pilasters at the ends and pairs beside the middle bay.
    for s, wide in ((c-7.0, .95), (c-3.35, .72), (c-2.5, .72), (c+2.5, .72), (c+3.35, .72), (c+7.0, .95)):
        w.box(s, 5.0, wide, .26, 4.0, TRIM, .1)
        w.box(s, 8.98, wide+.24, .44, .36, TRIM, .12)
        if m.detail:
            w.box(s, 5.0, wide+.18, .4, .24, TRIM, .12)
            for side in (-1, 1):
                x, y = w.xy(s+side*(wide/2+.02), .32)
                m.beam((x, y-.08, 9.1), (x, y+.12, 9.1), .16, TRIM, 8)
    for x in (-5.15, 5.15):
        sash(m, w, c+x, 5.35, 1.65, 2.75, on=x > 0, rows=5)
        surround(m, w, c+x, 5.35, 1.65, 2.75)
    sash(m, w, c, 5.35, 2.9, 2.75, on=True, cols=6, rows=5)
    surround(m, w, c, 5.35, 2.9, 2.75)

    # Street level windows with splayed heads, blank cases, and the entrance.
    for x in (-5.35, 5.35):
        sash(m, w, c+x, 1.1, 1.45, 2.2, on=x < 0)
        w.box(c+x, 3.45, 2.0, .2, .5, TRIM, .06)
        case(m, w, c+x-1.55)
        case(m, w, c+x+1.55)
    w.box(c, .02, 5.0, .16, 3.5, DARK, .3)
    w.panel(c, 2.72, 4.7, .72, SIGN, .39)
    for i in range(6):
        w.panel(c-2.0+.8*i, .15, .64, 2.35, warm("6b5337") if i % 2 else glass("33302c"), .39)
        if m.detail:
            w.box(c-2.0+.8*i+.22, 1.0, .05, .06, .5, GREY, .44)
    for s in (-1, 1):
        w.box(c+s*2.7, 0, .5, .5, 3.6, TRIM, .2)

    # The open sides, each with a corner pilaster order and one window.
    for a, b, near in (((HALF, FRONT), (HALF, SETBACK), 0), ((-HALF, SETBACK), (-HALF, FRONT), 1)):
        w = m.wall(a, b)
        for s in (.6, w.length-.6):
            w.box(s, 5.0, .85, .24, 4.0, TRIM, .1)
            w.box(s, 8.98, 1.05, .4, .36, TRIM, .12)
        case(m, w, w.length/2, width=1.1)
    # Return walls above the wings.
    for x in (-HALF, HALF):
        a, b = ((x, SETBACK), (x, HOUSE)) if x > 0 else ((x, HOUSE), (x, SETBACK))
        w = m.wall(a, b)
        if m.detail:
            for s in (3.7, 7.4):
                w.panel(s, 9.65, 2.2, .3, DEEP, .03)

    # Stepped parapet, with the raised middle and its plinth.
    t = .75
    m.box(0, FRONT+t/2+.05, 10.92, 2*HALF-.1, t, PARAPET-10.92, STONE)
    for x in (-HALF+.05+t/2, HALF-.05-t/2):
        m.box(x, (FRONT+HOUSE+t)/2, 10.92, t, HOUSE-FRONT-t-.1, PARAPET-10.92, STONE, bottom=False)
    m.box(0, FRONT+t/2-.02, 10.92, 7.3, t+.24, 1.85, STONE)
    m.box(0, FRONT+t/2-.02, 12.77, 7.7, t+.6, .2, TRIM)
    m.box(0, FRONT+t/2+.1, 12.97, 4.56, t, .3, TRIM)
    m.box(0, FRONT+t/2+.1, 13.27, 1.7, .6, .22, TRIM)
    m.ellipsoid(0, FRONT+t/2+.05, 13.45, .52, .3, 1.35, TRIM, 10 if m.detail else 6, 6 if m.detail else 4)
    if m.detail:
        for s in (-1, 1):
            m.ellipsoid(s*.62, FRONT+t/2+.1, 13.45, .28, .2, .75, TRIM, 7, 4)
            m.box(s*5.6, FRONT+t/2, 11.95, 3.9, t+.2, .16, TRIM)
            m.box(s*5.55, FRONT+.03, 11.2, 3.0, .1, .42, DEEP)
            m.box(s*3.35, FRONT-.1, 11.05, .5, .16, 1.6, TRIM)
        # Name panel left blank.
        m.box(0, FRONT-.1, 11.25, 5.6, .1, 1.15, TRIM)

    # Mansard. Both rings come from the survey.
    low, high = ring(-6.4, -24.06, 6.4, HOUSE), ring(-5.45, -23.1, 5.45, HOUSE)
    m.cap(ring(-HALF+.7, FRONT+.7, HALF-.7, HOUSE), 10.98, TAR)
    m.prism(low, 10.98, 11.5, STONE, cap=False)
    m.prism(low, 11.5, CREST-.25, SLATE, cap=False, roof=high)
    m.cap(high, CREST-.25, ROOF)
    m.box(0, -23.1, CREST-.42, 11.4, .42, .42, COPPER)
    for x in (-5.45, 5.45):
        m.box(x, (-23.1+HOUSE)/2+.1, CREST-.42, .42, HOUSE+23.1-.25, .42, COPPER)
    if m.detail:
        for i in range(12):
            m.box(-5.5+i, -23.1, CREST, .16, .2, .14, COPPER, bottom=False)
        for x in (-5.45, 5.45):
            for i in range(1, 12):
                m.box(x, -23.1+1.05*i, CREST, .2, .16, .14, COPPER, bottom=False)
        for x in (-1, 1):
            m.beam((x*6.42, -24.08, 11.5), (x*5.47, -23.12, CREST-.3), .1, COPPER, 5)
    for x in (-4.95, 4.95):
        dormer(m, x)
    # Small roof plant.
    m.box(.6, -17.6, CREST-.25, 1.2, .9, .9, GREY, bottom=False)
    m.column(1.0, -19.6, CREST-.25, .38, .65, GREY, 8)
    if m.detail:
        m.column(-2.2, -14.2, CREST-.25, .12, .8, GREY, 6)
        m.column(-3.2, -20.3, CREST-.25, .1, .7, GREY, 6)


def canopy(m):
    y0, z, h = -29.48, 3.6, .62
    mid, deep = (y0+FRONT)/2, FRONT-y0
    m.box(0, mid, z, 2*HALF, deep, h, DARK, top=ROOF)
    m.box(0, y0+.1, z+h, 2*HALF+.12, .32, .12, DARK)
    for x in (-HALF+.1, HALF-.1):
        m.box(x, mid+.15, z+h, .32, deep-.3, .12, DARK)
    # Pale pressed panels on the fascia, blank.
    for a, b, n in (((-HALF, y0), (HALF, y0), 26), ((HALF, y0), (HALF, FRONT), 7), ((-HALF, FRONT), (-HALF, y0), 7)):
        w = m.wall(a, b)
        if m.detail:
            w.row(n, z+.1, .4, w.length/n*.76, lambda i: warm("cdbf9d" if i % 2 else "aeb8bb"), out=.03)
            k = n*2
            for i in range(k):
                w.box(w.length*(i+.5)/k, z+h+.12, .12, .12, .12, BULB, -.08)
        else:
            w.panel(w.length/2, z+.13, w.length-.3, .34, warm("bdb49a"), .03)
            w.panel(w.length/2, z+h+.02, w.length-.2, .09, BULB, .08)
    # The bulb-lined soffit.
    count = 15 if m.detail else 5
    for i in range(count):
        x = -HALF+2*HALF*(i+.5)/count
        a, b, y, e = x-.11, x+.11, y0+.3, FRONT-.4
        m.quad((a, y, z-.02), (a, e, z-.02), (b, e, z-.02), (b, y, z-.02), BULB)
    # Blank sign over the canopy and blank projecting sign above it.
    m.box(0, y0+1.0, 4.34, 7.0, .3, 1.2, DARK)
    for y, s in ((y0+.84, 1), (y0+1.16, -1)):
        a, b = (-3.38, 3.38) if s > 0 else (3.38, -3.38)
        m.quad((a, y, 4.44), (b, y, 4.44), (b, y, 5.44), (a, y, 5.44), warm(SIGN))
    m.box(0, -27.15, 5.75, .5, 2.5, 3.1, DARK)
    for s in (-1, 1):
        x = s*.27
        a, b = (-28.2, -26.1) if s > 0 else (-26.1, -28.2)
        m.quad((x, a, 5.95), (x, b, 5.95), (x, b, 8.65), (x, a, 8.65), warm(SIGN))
        if m.detail:
            for i in range(9):
                for y in (-28.32, -25.98):
                    m.box(s*.29, y, 5.85+.35*i, .08, .1, .1, BULB)
    m.beam((0, FRONT, 8.95), (0, -28.4, 8.95), .07, DARK, 4)
    if m.detail:
        for x in (-6.4, -3.0, 3.0, 6.4):
            m.wire((x, y0+.5, z+h), (x, FRONT-.25, 8.0), .025, "2c2d30")
    for s in (-1, 1):
        # Globe lamps either side of the stone front.
        m.beam((s*7.0, FRONT, 5.55), (s*7.0, FRONT-.75, 5.75), .045, DARK, 4)
        m.ellipsoid(s*7.0, FRONT-.8, 5.3, .22, .22, .44, lit("fff0cf"), 8 if m.detail else 5, 5 if m.detail else 3)
    for x in (-5, 0, 5):
        m.light(x, -27.4, 3.3, 6.5, "ffc983")


def wings(m):
    for s in (-1, 1):
        x0, x1 = (HALF, WING) if s > 0 else (-WING, -HALF)
        cx = (x0+x1)/2
        body = ring(x0, SETBACK, x1, HOUSE)
        m.prism(body, 0, BELT, STONE, cap=False)
        m.prism(body, BELT, 8.55, BUFF, cap=False)
        parapet(m, x0, SETBACK, x1, HOUSE, 8.55, WINGTOP, TAR, BUFF, TRIM, .35)
        # Stone bands run around the exposed corner only.
        def band(out, z, h, tint):
            a, b = (x0, x1+out) if s > 0 else (x0-out, x1)
            m.prism(ring(a, SETBACK-out, b, HOUSE), z, z+h, tint, cap=False if z > 8 else None, bottom=True)
        band(.16, 0, .7, DEEP)
        band(.2, BELT, .28, TRIM)
        # The wing cornice sits outside the parapet wall.
        w = m.wall((x0, SETBACK), (x1, SETBACK))
        o = m.wall((x1, SETBACK), (x1, HOUSE)) if s > 0 else m.wall((x0, HOUSE), (x0, SETBACK))
        for q in (w, o):
            q.box(q.length/2, 8.2, q.length+.3, .36, .32, TRIM, .16)
        k = w.length/2
        sash(m, w, k, 1.1, 1.35, 2.2, on=s > 0)
        sash(m, w, k, 5.75, 1.35, 1.75, on=s < 0)
        w.box(k, 7.6, 1.95, .16, .42, TRIM, .05)
        w.box(k, 3.4, 1.9, .16, .5, TRIM, .05)
        case(m, w, k+s*1.45, width=1.05)
        for i, q in enumerate((2.4, 5.6, 8.8)):
            sash(m, o, q, 5.75, 1.1, 1.7, on=i == (0 if s > 0 else 2), cols=2)
            if m.detail:
                o.box(q, 5.5, 1.5, .24, .16, TRIM, .08)
                o.box(q, 7.5, 1.5, .12, .3, TRIM, .04)
        if m.detail:
            for i in range(1, 7):
                for q in (w, o):
                    q.panel(q.length/2, .7+.57*i, q.length, .045, DEEP, .03)
        m.box(cx, -18.6, 8.55, 2.4, 1.9, 1.5, metal("9db0b3"), bottom=False)
        if s < 0:
            m.box(cx, -14.4, 8.55, 2.4, 1.9, 1.3, GREY, bottom=False)
    # Flag on a short staff, blank red.
    a, b = (9.0, SETBACK, 5.1), (9.0, SETBACK-1.5, 6.4)
    m.beam(a, b, .035, GREY, 4)
    for q in (1, -1):
        p = [(9.0, SETBACK-1.45, 6.3), (9.0, SETBACK-.55, 5.52), (9.12, SETBACK-.6, 4.3), (9.1, SETBACK-1.1, 4.5)]
        m.quad(*(p if q > 0 else p[::-1]), "a62f38")
    # Fire stair landings in the east passage.
    if m.detail:
        for z in (5.0, 8.0):
            m.box(12.75, -13.2, z, .95, 3.0, .1, DARK)
            m.rail([(13.2, -14.7, z+1), (13.2, -11.7, z+1)], .035, DARK, 4)
            for y in (-14.7, -13.7, -12.7, -11.7):
                m.beam((13.2, y, z), (13.2, y, z+1), .025, DARK, 4)
        m.beam((12.95, -11.8, 5.1), (12.95, -14.6, 8.0), .08, DARK, 4)


def house(m):
    """Auditorium, fly tower, and the low strips around the stage."""
    a = ring(-12.08, HOUSE, 12.08, STAGE)
    m.prism(a, 0, HALL-.75, SIDE, cap=False)
    parapet(m, -12.08, HOUSE, 12.08, STAGE, HALL-.75, HALL, ROOF, BUFF, TRIM, .4)
    south = m.wall((-12.08, HOUSE), (12.08, HOUSE))
    # Exposed south wall and its cornice, on either side of the mansard.
    for s in (2.95, 21.21):
        south.box(s, 15.1, 5.9, .5, .32, TRIM, .24)
        south.box(s, 15.42, 6.0, .7, .1, COPPER, .32)
        if m.detail:
            for i in range(13):
                south.box(s-2.7+.45*i, 14.86, .2, .34, .24, TRIM, .16, False)
    east = m.wall((12.08, HOUSE), (12.08, STAGE))
    west = m.wall((-12.08, STAGE), (-12.08, HOUSE))
    for w in (east, west):
        w.box(w.length/2, 15.1, w.length, .3, .28, TRIM, .14)
        for i in range(6):
            w.box(1.0+3.78*i, 0, .75, .3, 15.1, BUFF, .14)
        for i in range(5):
            on = i == (3 if w is east else 1)
            sash(m, w, 2.9+3.78*i, 6.0, 1.05, 2.0, on=on, cols=2, rows=2)
            sash(m, w, 2.9+3.78*i, 10.6, 1.05, 1.8, cols=2, rows=2)
        for i in (1, 3):
            w.panel(2.9+3.78*i, .1, 1.7, 2.35, DARK, .04)

    # Rooftop plant follows the arrangement seen from above.
    z = HALL-.75
    for x, y, w, d, h in ((-9.6, 8.1, 2.4, 2.4, 1.6), (9.5, 8.1, 2.4, 2.4, 1.6), (9.7, -7.4, 2.7, 3.0, 1.9),
                          (-9.7, -7.4, 2.3, 3.4, 1.8), (.1, -7.0, 1.7, 1.4, 1.0)):
        m.box(x, y, z+.15, w, d, h, GREY)
        if m.detail:
            m.box(x, y, z, w*.8, d*.8, .15, DARK, bottom=False)
            for q in (-1, 1):
                m.column(x, y+q*d*.24, z+h+.15, min(w, d*.5)*.38, .1, DARK, 10)
    m.box(0, 1.6, z, 2.5, 5.2, 1.5, ROOF, bottom=False)
    m.box(-.1, 5.8, z, 1.8, 3.0, 2.0, GREY, bottom=False)
    if m.detail:
        m.box(5.9, 3.9, z, 1.2, 1.0, .35, PATINA, bottom=False)
        m.box(-1.0, -8.6, z, 1.0, 1.0, .4, PATINA, bottom=False)
        m.column(-2.2, 7.8, z, .42, .8, GREY, 8)

    # Stage. The tall part lines up with the auditorium; the edges stay low.
    m.prism(ring(-15.25, STAGE, 15.25, BACK), 0, REAR, SIDE, cap=False)
    for x0, x1 in ((-15.25, -12.08), (12.08, 15.25)):
        parapet(m, x0, STAGE, x1, BACK, REAR, REAR+.45, ROOF, SIDE, TRIM, .3)
    m.prism([(-15.25, BACK), (-15.25, END), (-11.6, END), (-11.6, 28.55), (11.6, 28.55), (11.6, END),
             (15.25, END), (15.25, BACK)][::-1], 0, REAR-1, SIDE, cap=ROOF)
    fly = ring(-12.08, STAGE, 12.08, BACK)
    m.prism(fly, REAR-1, FLY-.5, SIDE, cap=False)
    parapet(m, -12.08, STAGE, 12.08, BACK, FLY-.5, FLY, TAR, SIDE, PATINA, .55)
    for w in m.walls(fly):
        w.box(w.length/2, FLY-1.0, w.length+.4, .3, .42, PATINA, .14)
        if m.detail:
            w.box(w.length/2, FLY-1.6, w.length+.2, .2, .2, TRIM, .08)
            n = 7 if w.length > 20 else 5
            lo = HALL if w.a[1] == w.b[1] == STAGE else REAR+.45
            for i in range(n):
                w.box(.45+(w.length-.9)*i/(n-1), lo, .8, .24, FLY-1.6-lo, BUFF, .1)
    # Smoke vents. Survey size, centered on the roof as seen from above.
    cy = (STAGE+BACK)/2
    for x, tint in ((-3.4, TAR), (0, metal("c2c9c8")), (3.4, TAR)):
        h = TOP-FLY+.5
        m.box(x, cy, FLY-.5, 2.9, 5.5, h-.12, GREY, bottom=False)
        m.box(x, cy, TOP-.12, 3.1, 5.7, .12, tint)
        if m.detail and x == 0:
            for i in range(1, 6):
                m.box(0, cy-2.85+.95*i, TOP-.03, 2.9, .07, .03, GREY)
    # Lane side: scene dock and plain service openings.
    lane = m.wall((11.6, 28.55), (-11.6, 28.55))
    lane.box(11.6, .1, 4.2, .1, 4.2, DARK, .05)
    for i, s in enumerate((2.0, 5.2, 18.0, 21.2)):
        lane.panel(s, .1, 1.3, 2.3, DARK, .04)
        sash(m, lane, s, 5.0, 1.2, 1.7, on=i == 1, cols=2, rows=2)


def build(m):
    # The lot reaches under the canopy. Its paving stops at the front wall, so
    # the public sidewalk stays with the map.
    m.cap([(x, max(y, FRONT-.6)) for x, y in PLACE["lot"]["ground"]], .03, pavers("a49c90"))
    house(m)
    front(m)
    wings(m)
    canopy(m)
