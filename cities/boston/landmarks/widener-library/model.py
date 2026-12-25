"""Widener Library in Harvard Yard. +Y is the Tercentenary Theatre portico."""
from math import pi
from art import ashlar, brick, glass, standing_seam, window, rectangle
from details import pediment

PLACE = dict(name="Widener Library", group="civic",
             at=[-71.11649399, 42.37345598], angle=-13.8,
             view=[0, 8, 11, 18.45, 57, -146],
             replace=[[0, 0, 40, 50]],
             clear=[[0, -1, 62, 80], [0, 46, 42, 13]], detail=88)

BRICK = brick("9c5a48")
STONE = ashlar("e2d8c4")
TRIM = "ebe2d0"
SHADE = "c9bda6"
GRANITE = "bdb8ae"
COPPER = standing_seam("7d9c95")
RIDGE = "8fada5"
DECK = "646a6c"
WHITE = "d8d7d0"
GREY = "8d9495"
INK = glass("36434b")
SASH = "6f7a7b"
SKY = glass("7f9a9f")
LAMP = window("ffcf8f")

# Eaves, water table and roof lines in metres above the survey's local grade.
TABLE, SPRING, CORNICE, EAVE = 4.4, 15, 18.1, 22.5
BAY = 44.3/13
PORCH = 37.8/11


def plan(e=0, porch=False):
    """The outline with every face moved outward by e. The porch is recessed."""
    a, front = (19.4-e, 35.8+e) if porch else (19.8+e, 40+e)
    half = [(22.8+e, -39.8-e), (22.8+e, -37.6-e), (30.1+e, -37.6-e), (30.1+e, -23.3+e),
            (29.2+e, -23.3+e), (29.2+e, 21-e), (30.1+e, 21-e), (30.1+e, 37.9+e),
            (a, 37.9+e), (a, front)]
    return half + [(-x, y) for x, y in half[::-1]]


def occupied(*key):
    n = 17
    for k in key:
        n = (n*31 + k*7 + 11) % 101
    return n % 9 == 0


def opening(w, s, z, width, h, key, out=.06, frame=False):
    """Stacked sashes. The same few rooms are lit at both detail levels."""
    w.panel(s, z, width, h, INK, out)
    rows = max(1, round(h/3.2))
    for i in range(rows):
        if occupied(*key, i):
            w.panel(s, z+i*h/rows+.12, width-.16, h/rows-.24, LAMP, out+.03)
    if not w.model.detail:
        return
    if frame:
        for side in (-1, 1):
            w.box(s+side*(width/2+.17), z-.1, .34, .22, h+.2, TRIM, .05)
        w.box(s, z+h, width+1, .34, .42, TRIM, .08)
        w.box(s, z-.32, width+1, .42, .3, TRIM, .1)
    w.panel(s, z, .07, h, SASH, out+.06)
    for i in range(1, rows*2):
        w.panel(s, z+i*h/rows/2, width, .06 if i % 2 else .16, SASH, out+.06)


def order(m, x, y, z, h, r):
    """A tapered column with an original, simplified leafy capital."""
    n = 12 if m.detail else 6
    m.box(x, y, z, r*2.7, r*2.7, .28, TRIM, bottom=False)
    if m.detail:
        m.column(x, y, z+.28, r*1.25, .24, TRIM, n, r*1.05)
    top = z+h-1.55
    m.column(x, y, z+.28, r, top-z-.28, TRIM, n, r*.86, cap=False)
    if m.detail:
        m.column(x, y, top, r*.98, .12, SHADE, n)
        m.column(x, y, top+.12, r*.9, .62, SHADE, 8, r*1.22, cap=TRIM)
        m.column(x, y, top+.72, r*.94, .58, TRIM, 8, r*1.5, cap=False, phase=pi/8)
    else:
        m.column(x, y, top, r*.86, 1.55, SHADE, n, r*1.45, cap=False)
        return
    m.box(x, y, top+1.3, r*2.75, r*2.75, .25, TRIM)


def pilaster(w, s, width=1.35, capital=True):
    w.box(s, TABLE, width, .44, SPRING-TABLE, STONE, .1)
    if w.model.detail:
        w.box(s, TABLE, width+.24, .6, .42, TRIM, .14)
        if capital:
            w.box(s, SPRING-1.25, width+.1, .56, .55, SHADE, .14)
            w.box(s, SPRING-.72, width+.34, .72, .5, TRIM, .18)


def band(m, ring, z, top, paint, deck=None, hole=(50, 64), under=True):
    """A projecting course. Its hidden middle stays open above the courts."""
    m.prism(ring, z, top, paint, cap=False)
    inner = [rectangle(0, 0, *hole)[::-1]]
    m.cap(ring, top, deck or paint, inner)
    if under:
        m.cap(ring, z, paint, inner)


def shell(m):
    # Plinth, basement, water table and main walls below one entablature.
    m.prism(plan(.35), -1.6, .55, GRANITE)
    m.prism(plan(.05), .55, TABLE-.3, STONE, cap=False)
    m.prism(plan(.3, True), TABLE-.38, TABLE, TRIM)
    m.prism(plan(0, True), TABLE, SPRING, BRICK, cap=False)
    m.prism(plan(.08), SPRING, 16.9, STONE, cap=False, bottom=True)
    m.prism(plan(.35), 16.9, 17.45, SHADE, cap=False)
    band(m, plan(.9), 17.45, CORNICE, TRIM)
    # Brick attic, with a pale coping over the roof deck.
    m.prism(plan(-.4), CORNICE, 21.85, BRICK, cap=False)
    band(m, plan(-.2), 21.85, EAVE, TRIM, DECK, (55.4, 71.8), m.detail)
    if not m.detail:
        return
    for w in m.walls(plan(.35)):
        n = round(w.length/.82)
        for i in range(n if n > 2 else 0):
            w.box((i+.5)*w.length/n, 17.1, .36, .5, .35, TRIM, .2, top=False)
    for w in m.walls(plan(.08)):
        w.box(w.length/2, 15.72, w.length, .12, .14, TRIM, .05)


def ends(m):
    """Brick corner blocks facing north and south."""
    for north in (True, False):
        y, inner = (37.9, 19.8) if north else (-37.6, 22.8)
        a = y-.4 if north else y+.4
        for side in (-1, 1):
            lo, hi = sorted((side*inner, side*30.1))
            w = m.wall((hi, y), (lo, y)) if north else m.wall((lo, y), (hi, y))
            u = m.wall((hi, a), (lo, a)) if north else m.wall((lo, a), (hi, a))
            s, key = w.length/2, (3 if north else 5, side+2)
            w.panel(s, .55, w.length-1, TABLE-.95, BRICK, .08)
            opening(w, s, 9.7, 1.75, 3.7, (*key, 1), frame=True)
            opening(w, s, 5.3, 1.55, 2.6, (*key, 2))
            for d in (-1, 1):
                w.panel(s+d*.95, 1.4, 1.15, 1.5, INK, .13)
            for j in (-1, 0, 1):
                opening(u, s+j*2.1, 19, 1.15, 1.9, (*key, 4+j))


def colonnades(m):
    """East and west: temple fronts at both ends of thirteen tall bays."""
    for side in (-1, 1):
        def wall(x, lo, hi):
            return m.wall((x, lo), (x, hi)) if side > 0 else m.wall((-x, hi), (-x, lo))
        w, attic = wall(29.2, -23.3, 21), wall(28.8, -23.3, 21)
        w.panel(w.length/2, TABLE, w.length, SPRING-TABLE, STONE, .03)
        for i in range(13):
            s = (i+.5)*BAY
            opening(w, s, 4.95, 1.55, 9.75, (7, side+2, i))
            if m.detail:
                w.panel(s, 1.25, 1.1, 1.9, INK, .11)
            opening(attic, s, 19, 1.1, 1.9, (9, side+2, i))
        for i in range(14):
            pilaster(w, min(max(i*BAY, .5), w.length-.5), 1.35, False)
        for c in (28, -29.9):
            x = side*30.7
            m.box(x, c, -1.6, 2.6, 13.2, TABLE+1.22, STONE, top=False, bottom=False)
            m.box(x, c, TABLE-.38, 2.75, 13.4, .38, TRIM)
            m.box(side*30.5, c, SPRING, 1.9, 13, 1.9, STONE, top=False)
            m.box(side*30.6, c, 16.9, 2.3, 13.5, .55, SHADE, top=False)
            m.box(side*30.7, c, 17.45, 2.8, 14.8, CORNICE-17.45, TRIM)
            face = wall(31.45, c-7.4, c+7.4)
            # The gable runs back to the attic, so its soffit never floats.
            p = [(side*31.45, c-7.4, CORNICE), (side*31.45, c+7.4, CORNICE), (side*31.45, c, 21.3)]
            q = [(side*29.7, b, z) for _, b, z in p]
            for j in (0, 1):
                loop = (p[j], q[j], q[2], p[2])
                m.quad(*(loop[::-1] if (j == 0) == (side > 0) else loop), GREY)
            pediment(face, 7.4, CORNICE, 14.8, 3.2, STONE, TRIM, .05)
            back = wall(30.1, c-7, c+7)
            back.panel(7, TABLE, 11.9, SPRING-TABLE, STONE, .03)
            podium = wall(32, c-7, c+7)
            for j in range(4):
                order(m, side*31, c+(j-1.5)*3.45, TABLE, SPRING-TABLE, .56)
            for j in (-1, 0, 1):
                opening(back, 7+j*3.45, 5, 1.7, 9.4, (11, side+2, j+2, 1 if c > 0 else 2))
                if m.detail:
                    podium.panel(7+j*3.45, 1.25, 1.1, 1.9, INK, .04)
                    for z in (8, 11.1):
                        back.box(7+j*3.45, z, 1.9, .3, .45, TRIM, .12)


def north(m):
    # Twelve columns across eleven bays, above the broad granite stair.
    m.box(0, 38.1, .5, 40.6, 5.1, 3.4, GRANITE, bottom=False)
    for i in range(12):
        order(m, (i-5.5)*PORCH, 39.45, 3.9, SPRING-3.9, .62)
    w = m.wall((19.4, 35.8), (-19.4, 35.8))
    s = w.length/2
    w.box(s, 8.75, w.length, .2, .3, TRIM, .08)
    for i in range(11):
        a = s+(i-5)*PORCH
        opening(w, a, 9.7, 1.75, 4.3, (13, i))
        if abs(i-5) < 2:
            w.box(a, 3.9, 2.75, .3, 4.5, TRIM, .1)
            w.panel(a, 3.9, 1.75, 3.7, INK, .3)
            w.panel(a, 6.75, 1.6, .72, LAMP, .33)
            if m.detail:
                w.panel(a, 3.9, .1, 2.8, SASH, .33)
                w.box(a, 8.15, 3.1, .5, .3, TRIM, .2)
        else:
            opening(w, a, 4.6, 1.4, 2.7, (15, i))
    if m.detail:
        for x in (-12, -4, 4, 12):
            m.light(x, 38, 8, 9, "ffc27c")
    # Each tread owns its front edge. Fewer, deeper steps suffice far away.
    n = 22 if m.detail else 8
    run, rise = 11.6/n, 3.4/n
    for i in range(n):
        y, z = 40.65+i*run, 3.9-i*rise
        m.quad((-15.3, y, z), (15.3, y, z), (15.3, y+run, z), (-15.3, y+run, z), "cbc7bd")
        m.quad((15.3, y+run, z-rise), (-15.3, y+run, z-rise), (-15.3, y+run, z), (15.3, y+run, z), "a9a59c")
    for side in (-1, 1):
        m.box(side*18, 45.5, -1, 5.3, 10, 5.1, STONE, top=False, bottom=False)
        m.box(side*18, 45.5, 4.1, 5.6, 10.3, .35, TRIM)
        m.box(side*18, 45.5, -1, 5.7, 10.4, 1.7, GRANITE, bottom=False)
    # The brick attic over the porch has blank recessed bays.
    u = m.wall((19.4, 39.6), (-19.4, 39.6))
    for i in range(8):
        u.box(.6+i*(u.length-1.2)/7, CORNICE, .8, .2, 3.75, SHADE, .04)


def south(m):
    w = m.wall((-22.8, -39.8), (22.8, -39.8))
    u = m.wall((-22.4, -39.4), (22.4, -39.4))
    s, step = w.length/2, 3.75
    w.panel(s, TABLE, w.length, SPRING-TABLE, STONE, .03)
    for i in range(11):
        d = (i-5)*step
        opening(w, s+d, 4.95, 1.95, 9.7, (17, i))
        opening(u, u.length/2+d, 19, 1.3, 1.9, (19, i))
        if i == 5:
            w.box(s, -.3, 2.9, .5, 3.7, TRIM, .2)
            w.panel(s, -.1, 1.7, 2.9, INK, .47)
            w.panel(s, 2.1, 1.5, .55, LAMP, .5)
        else:
            w.panel(s+d, 1.5, 1.3, 1.5, INK, .11)
    for i in range(12):
        pilaster(w, s+(i-5.5)*step, 1.4)
        if m.detail:
            u.box(u.length/2+(i-5.5)*step, CORNICE, .75, .2, 3.75, SHADE, .04)


def acroteria(m):
    if not m.detail:
        return
    ring = plan(-.45)
    for w in m.walls(ring):
        # The north and south centre blocks have a plain coping.
        if w.length < 5 or abs(w.a[1]) > 39 and abs(w.b[1]) > 39:
            continue
        n = round(w.length/1.4)
        for j in range(n):
            a = (j+.5)*w.length/n
            p, q, r = w.pt(a-.42, EAVE, .1), w.pt(a+.42, EAVE, .1), w.pt(a, EAVE+.46, 0)
            b, c = w.pt(a-.42, EAVE, -.2), w.pt(a+.42, EAVE, -.2)
            m.tri(p, q, r, TRIM)
            m.tri(c, b, r, SHADE)
            m.tri(b, p, r, TRIM)
            m.tri(q, c, r, TRIM)


def roof(m):
    e = EAVE
    # Shallow green copper planes, with the crest nearest the outer walls.
    # Dark roofing laps partway up the slope over each centre block.
    for k, x1, y1, z1, half, t in ((-1, 23, -31, 24.8, 22.6, .6), (1, 20, 28.7, 25.7, 19.6, .3)):
        y, z, x = k*36+(y1-k*36)*t, e+(z1-e)*t, 27.8+(x1-27.8)*t
        for lower, upper, tint in (((-27.8, -half), (-x, -half), COPPER), ((-half, half), (-half, half), DECK),
                                   ((half, 27.8), (half, x), COPPER)):
            p = [(lower[0], k*36, e), (lower[1], k*36, e), (upper[1], y, z), (upper[0], y, z)]
            m.quad(*(p if k < 0 else p[::-1]), tint)
        p = [(-x, y, z), (x, y, z), (x1, y1, z1), (-x1, y1, z1)]
        m.quad(*(p if k < 0 else p[::-1]), COPPER)
    m.quad((23, -31, 24.8), (18.5, -26.5, 23.3), (-18.5, -26.5, 23.3), (-23, -31, 24.8), COPPER)
    for k in (-1, 1):
        def quad(*p):
            p = [(k*x, y, z) for x, y, z in p]
            m.quad(*(p if k > 0 else p[::-1]), COPPER)
        quad((27.8, -36, e), (27.8, 36, e), (23, 26, 24.9), (23, -31, 24.8))
        quad((23, -31, 24.8), (23, 9.3, 24.8), (18.5, 9.3, 23.3), (18.5, -26.5, 23.3))
        t = [(k*27.8, 36, e), (k*20, 28.7, 25.7), (k*23, 26, 24.9)]
        m.tri(*(t if k > 0 else t[::-1]), COPPER)
        # Small ventilators sit on the inner slope.
        m.box(k*19.6, -7.4, 23.2, 1.5, 1.5, 1.4, COPPER)
        m.column(k*19.6, -7.4, 24.6, 1.25, .9, RIDGE, 4, 0, phase=pi/4)
        if m.detail:
            for y in (-24, -10, 4, 18):
                m.box(k*25.6, y, 23.35, .65, .65, .35, WHITE)
            m.rail([(k*23, -31, 24.83), (k*23, 26, 24.93), (k*20, 28.7, 25.73)], .12, RIDGE, 4)
            m.rail([(k*27.8, -36, e+.05), (k*23, -31, 24.83)], .1, RIDGE, 4)
            m.rail([(k*27.8, 36, e+.05), (k*21.5, 27.4, 25.33)], .1, RIDGE, 4)
    m.box(-2.4, -27.3, 23.2, 1.5, 1.5, 1.6, COPPER)
    m.column(-2.4, -27.3, 24.8, 1.25, .9, RIDGE, 4, 0, phase=pi/4)
    # White inner roof around the former light courts.
    court = rectangle(0, -6.85, 31, 32.3)
    m.cap(rectangle(0, -8.6, 37, 35.8), 23.3, WHITE, [court[::-1]])
    m.prism(court[::-1], 16.8, 23.3, "c7bba9", cap=False)
    m.cap(court, 16.8, "a09c94")
    top = [(23, 9.3), (23, 26), (20, 28.7), (-20, 28.7), (-23, 26), (-23, 9.3)]
    m.cap(top, 24.7, WHITE)
    m.quad((-20, 28.7, 24.7), (20, 28.7, 24.7), (20, 28.7, 25.7), (-20, 28.7, 25.7), WHITE)
    m.quad((-23, 9.3, 16.8), (23, 9.3, 16.8), (23, 9.3, 24.7), (-23, 9.3, 24.7), WHITE)
    m.box(-.5, 17.5, 24.7, 22, 10, 2.5, WHITE, bottom=False)
    m.box(0, 14, 27.2, 11, 3, 1.3, GREY, bottom=False)
    for x, y, a, b, h in [(18, 14.7, 2.2, 3, 1.1), (-16.2, 14.6, 2.4, 3, 1.2), (-17, 22, 1.6, 1.6, .8),
                          (5, 25, 1.2, 1.2, .8), (-8, 26, 1.1, 1.1, .8), (19, 21, 1.4, 1.4, .8)]:
        m.box(x, y, 24.7, a, b, h, GREY, bottom=False)
    if m.detail:
        for x in (-8, -4, 4, 7.5):
            m.box(x, 19.6, 27.2, 1.5, 1.7, .6, GREY, bottom=False)
    for k in (-1, 1):
        m.box(k*12.2, 5.8, 16.8, 6.6, 7, 6.9, WHITE, bottom=False)
        for a, b, c, d in ((0, 3.35, 6.6, .3), (0, -3.35, 6.6, .3), (-3.15, 0, .3, 6.4), (3.15, 0, .3, 6.4)):
            m.box(k*12.2+a, 5.8+b, 23.7, c, d, .9, WHITE, bottom=False)


def skylights(m):
    # Two curved glass roofs replaced the open light courts.
    curve = [(6.6, 19.5), (9.5, 21.5), (12, 22.75), (15.5, 23.55)]
    y0, y1 = -22.9, 2.25
    for k in (-1, 1):
        for (a, z), (b, t) in zip(curve, curve[1:]):
            q = [(k*a, y0, z), (k*b, y0, t), (k*b, y1, t), (k*a, y1, z)]
            m.quad(*(q if k > 0 else q[::-1]), SKY)
            if m.detail:
                for j in range(17):
                    y = y0+(y1-y0)*j/16
                    m.beam((k*a, y, z+.05), (k*b, y, t+.05), .055, "c9d2d0", 3)
                m.beam((k*b, y0, t+.05), (k*b, y1, t+.05), .08, "c9d2d0", 4)
        # A lower glass wall faces the rotunda.
        q = [(k*6.6, y0, 16.8), (k*6.6, y0, 19.5), (k*6.6, y1, 19.5), (k*6.6, y1, 16.8)]
        m.quad(*(q if k > 0 else q[::-1]), SKY)
    # Memorial rotunda with hipped skylights before and behind it.
    m.box(0, -17.4, 16.8, 9, 10.8, .35, "8f8a80", bottom=False)
    m.prism(rectangle(0, -17.8, 6, 7.4), 17.1, 19.1, SKY, roof=rectangle(0, -17.8, .6, 2))
    m.column(0, -7, 16.8, 6.1, 2, "8c7c72", 8, phase=pi/8)
    m.column(0, -7, 18.8, 5.4, 2.05, standing_seam("83746b"), 16, .8)
    m.column(0, -7, 20.85, .8, .4, GREY, 8, .25)
    if m.detail:
        for x, y, a in ((5.2, -7, 0), (-5.2, -7, 0), (0, -1.8, pi/2), (0, -12.2, pi/2)):
            m.box(x, y, 18.3, 1.3, 1.6, 1, "83746b", a)
    m.box(0, 5.3, 16.8, 11.4, 7.8, 1.95, WHITE, bottom=False)
    m.box(0, 5.8, 18.75, 7.8, 7, 2.1, "d7d2c6", bottom=False)
    m.prism(rectangle(0, 5.8, 8.1, 7.2), 20.85, 22.6, SKY, roof=rectangle(0, 5.8, .5, .5))


def build(m):
    shell(m)
    ends(m)
    colonnades(m)
    north(m)
    south(m)
    acroteria(m)
    roof(m)
    skylights(m)
