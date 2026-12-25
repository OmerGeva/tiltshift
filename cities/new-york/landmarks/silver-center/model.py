"""NYU's former Main Building: a stone base, five brick floors and a colonnade.

+X runs from Washington Square East into the block and +Y north along the
front. The origin is the middle of the city footprint, at sidewalk level.
"""
from math import cos, sin, tau
from art import ashlar, brick, glass, metal, warm, lit, rectangle
from details import doric, flag

# Survey outline, from the southwest corner. The notch is the rear light court.
PLAN = [(-16.5, -29), (15.65, -29), (15.65, -15.3), (15, -15.3), (15, -5.7), (10.4, -5.7),
        (10.4, 5.6), (15.6, 5.6), (15.6, 29.2), (-16.5, 29.2)]
MASK = [(-16.2, -28.7), (15.3, -28.7), (15.3, -15.6), (14.7, -15.6), (14.7, -6), (10.1, -6),
        (10.1, 5.9), (15.3, 5.9), (15.3, 28.9), (-16.2, 28.9)]
PLACE = dict(name="Silver Center", at=[-73.99559453, 40.73034572], angle=-32.735,
             group="building", view=[-3, 1, 23, 18.55, 56, 146], anchor=[0, 0, 50],
             replace=[MASK], clear=[MASK], detail=95)

WHITE = ashlar("ebe7db")
LIME = ashlar("dccfb7")
BRICK = brick("cfc0a6")
TRIM = "e6dac2"
CUT = "c3b294"
PATINA = "6fa58c"
PATINA_DARK = "4d8570"
COPPER_ROOF = "cfc79c"
FRAME = "35322f"
PANE = glass("43535d")
SHADE = glass("7e8580")
GOLD = metal("b08d43")
STEEL = metal("a9b0b1")
DECK = "8f8c86"
W, E, S, N = -16.5, 15.6, -29, 29.2
BOTTOM = -1.2
EAVE = 45
FLOOR = 4.14
MIDDLE = 11.9


def pane(key, floor, i):
    """The same scattered rooms stay lit at both levels of detail."""
    n = (key*37 + floor*53 + i*29 + (floor*i*7) % 31 + (i*i) % 11) % 17
    return warm("d9b483") if n in (3, 11) else warm("c9b697") if n == 7 else SHADE if n in (1, 9) else PANE


def opening(m, w, s, z, wide, high, fill, reveal, depth=.34, out=0, rail=True, sill=True):
    """One window. Up close it is set back in the wall, far away it is flat."""
    a, b, t = s-wide/2, s+wide/2, z+high
    if not m.detail:
        w.panel(s, z, wide, high, fill, out+.05)
        return
    p, back = w.pt, out-depth
    m.quad(p(a, z, out), p(a, z, back), p(a, t, back), p(a, t, out), reveal)
    m.quad(p(b, z, back), p(b, z, out), p(b, t, out), p(b, t, back), reveal)
    m.quad(p(a, t, back), p(b, t, back), p(b, t, out), p(a, t, out), reveal)
    w.panel(s, z, wide, high, fill, back)
    if rail:
        w.panel(s, z+high*.48, wide, .13, FRAME, back+.05)
    if sill:
        m.quad(p(a-.15, z-.22, out+.14), p(b+.15, z-.22, out+.14), p(b+.15, z, out+.14), p(a-.15, z, out+.14), TRIM)
        m.quad(p(a-.15, z, out+.14), p(b+.15, z, out+.14), p(b+.15, z, back), p(a-.15, z, back), TRIM)


def face(m, w, a, b, z, top, row, high, wide, windows, paint, out=0):
    """Wall around one row of windows, with real openings in the close model."""
    p = w.pt

    def flat(s0, s1, z0, z1):
        m.quad(p(s0, z0, out), p(s1, z0, out), p(s1, z1, out), p(s0, z1, out), paint)
    if not m.detail or not windows:
        flat(a, b, z, top)
        return
    flat(a, b, z, row)
    flat(a, b, row+high, top)
    at = a
    for s in windows:
        flat(at, s-wide/2, row, row+high)
        at = s+wide/2
    flat(at, b, row, row+high)


def band(m, z, h, out, paint):
    """A projecting course, mitred around the three street fronts."""
    def path(d):
        return [(E, N+d), (W-d, N+d), (W-d, S-d), (E, S-d)]
    q, r = path(out), path(-.2)
    for i in range(3):
        a, b, c, d = q[i], q[i+1], r[i+1], r[i]
        m.quad((*a, z), (*b, z), (*b, z+h), (*a, z+h), paint)
        m.quad((*a, z+h), (*b, z+h), (*c, z+h), (*d, z+h), paint)
        if m.detail or out > .5:
            m.quad((*d, z), (*c, z), (*b, z), (*a, z), paint)
    for y0, y1 in ((N-.2, N+out), (S-out, S+.2)):
        m.quad((E, y0, z), (E, y1, z), (E, y1, z+h), (E, y0, z+h), paint)


def pilaster(m, w, s, wide=.95, out=.3):
    w.box(s, 33.5, wide, out*2, 7.5, TRIM, 0, False)
    if m.detail:
        w.box(s, 33.5, wide+.24, out*2+.24, .42, LIME)
        w.box(s, 40.05, wide+.2, out*2+.2, .3, CUT)
        w.box(s, 40.42, wide+.42, out*2+.42, .58, TRIM)
        for k in (-.27, 0, .27):
            w.panel(s+k*wide, 34.2, .09, 5.7, CUT, out+.02)


def balustrade(m, w, s, wide, z, out, thick=.26):
    w.box(s, z+.82, wide, thick, .16, TRIM, out)
    if m.detail:
        w.box(s, z, wide, thick, .16, TRIM, out)
        n = max(3, round(wide/.42))
        for i in range(n):
            w.box(s+wide*((i+.5)/n-.5), z+.16, .15, .15, .66, TRIM, out, False)
    else:
        w.panel(s, z, wide, .82, CUT, out)


def quoins(m, w, s, wide=1):
    if m.detail:
        for i in range(17):
            w.panel(s, 12.35+i*1.2, wide*(1 if i % 2 else .7), .62, TRIM, .035)


def brick_floors(m, w, key, windows, length, wide=1.32, blind=None):
    """Floors three to seven."""
    for f in range(5):
        z = MIDDLE+f*FLOOR
        face(m, w, 0, length, z, z+FLOOR+(.05 if f == 4 else 0), z+.98, 2.35, wide, windows, BRICK)
        for i, s in enumerate(windows):
            opening(m, w, s, z+.98, wide, 2.35, SHADE if s == blind else pane(key, f, i), CUT)


def front(m):
    """Washington Square East: two gabled pavilions beside a five-bay loggia."""
    w = m.wall((W, N), (W, S))
    L = w.length
    P, bay = 15.2, (L-30.4)/5
    ends = (0, L-P)
    middle = [P+bay*(i+.5) for i in range(5)]
    single = [e+s for e in ends for s in (2.5, 6.1, 9.1, 12.7)]
    pairs = [c+d for c in middle for d in (-1.02, 1.02)]
    openings = sorted(single+pairs)

    # The white ground floor. Doric porches stand under both pavilions.
    p = w.pt
    solids = []
    for e in ends:
        solids += [(e, e+2.1), (e+13.1, e+P)]
        w.panel(e+7.6, BOTTOM, 11, 6.4, PANE, -1.3)
        w.panel(e+7.6, BOTTOM, 11, 1.2, "b9b5ab", -.02)
        m.quad(p(e+2.1, 0, 0), p(e+13.1, 0, 0), p(e+13.1, 0, -1.3), p(e+2.1, 0, -1.3), "b9b5ab")
        m.quad(p(e+2.1, 5.2, -1.3), p(e+13.1, 5.2, -1.3), p(e+13.1, 5.2, 0), p(e+2.1, 5.2, 0), WHITE)
        for k in (4.85, 7.6, 10.35):
            x, y = w.xy(e+k, -.55)
            if m.detail:
                doric(m, x, y, 0, 5.2, .52, WHITE, WHITE)
            else:
                m.column(x, y, 0, .48, 5.2, WHITE, 6, cap=False)
        for i, k in enumerate((3.4, 6.2, 9, 11.8)):
            if i in (1, 2):
                w.panel(e+k, .5, 1.7, 3.5, warm("d8b98c"), -1.24)
            if m.detail:
                w.panel(e+k, 3.9, 2.4, .16, FRAME, -1.2)
    door = 3.5
    edge = P
    for c in middle:
        solids.append((edge, c-door/2))
        edge = c+door/2
    solids.append((edge, L-P))
    for a, b in solids:
        w.panel((a+b)/2, BOTTOM, b-a, 5.2-BOTTOM, WHITE, 0)
        for s, turn in ((a, -1), (b, 1)):
            if .1 < s < L-.1 and m.detail and abs(s-P) > .1 and abs(s-L+P) > .1:
                q = [p(s, BOTTOM, 0), p(s, BOTTOM, -1.3), p(s, 5.2, -1.3), p(s, 5.2, 0)]
                m.quad(*(q if turn > 0 else q[::-1]), WHITE)
        if m.detail and b-a > .5:
            w.box((a+b)/2, BOTTOM, b-a+.16, .36, .95-BOTTOM, WHITE)
    for i, c in enumerate(middle):
        w.panel(c, BOTTOM, door, 5.2-BOTTOM, warm("caa674") if i == 2 else pane(9, 0, i), -.5)
        if m.detail:
            m.quad(p(c-door/2, 5.2, -.5), p(c+door/2, 5.2, -.5), p(c+door/2, 5.2), p(c-door/2, 5.2), WHITE)
            for k in (-.58, .58):
                w.box(c+k, 0, .11, .16, 5.2, FRAME, -.43)
            w.box(c, 3.35, door, .18, .22, FRAME, -.42)
            if i != 2:
                w.box(c, BOTTOM, door, .3, 1-BOTTOM, FRAME, -.38)
    w.panel(L/2, 5.2, L, 1.1, WHITE, 0)
    # Main entrance: a shallow porch, balcony and two lanterns.
    c = middle[2]
    for k in (-1.95, 1.95):
        x, y = w.xy(c+k, .55)
        if m.detail:
            doric(m, x, y, 0, 4.9, .36, WHITE, WHITE)
        else:
            m.column(x, y, 0, .34, 4.9, WHITE, 6, cap=False)
    w.box(c, 4.9, 5, 1.35, .75, WHITE, .5)
    w.box(c, 5.65, 5.4, 1.6, .28, TRIM, .55)
    w.box(c, BOTTOM, 5.2, 1.7, .22-BOTTOM, "bdb9ae", .6)
    balustrade(m, w, c, 4.9, 5.93, 1.12)
    m.light(*p(c, 3.2, 1.6), 7, "ffc98a")
    for k in (-3, 3):
        if m.detail:
            w.box(c+k, 2.35, .16, .45, .18, FRAME, .2)
            w.box(c+k, 2.53, .4, .4, .78, lit("ffd59a"), .4)
            w.box(c+k, 3.31, .5, .5, .18, FRAME, .4)

    # Limestone second floor.
    face(m, w, 0, L, 6.3, 11.05, 7.35, 2.95, 1.45, openings, LIME)
    for i, s in enumerate(openings):
        opening(m, w, s, 7.35, 1.45, 2.95, pane(1, 1, i), LIME, sill=False)
    brick_floors(m, w, 2, openings, L)
    for e in (.55, P-.55, L-P+.55, L-.55):
        quoins(m, w, e)

    # The university's floors. Engaged columns divide deep, shaded bays.
    for e in ends:
        sides = [e+2.5, e+12.7]
        for f in range(2):
            z = 33.5+f*3.75
            face(m, w, e, e+P, z, z+3.75, z+.72, 2.3, 1.32, [e+2.5, e+6.1, e+9.1, e+12.7], BRICK)
            for i, k in enumerate((2.5, 6.1, 9.1, 12.7)):
                opening(m, w, e+k, z+.72, 1.32, 2.3, pane(3, f, i+(8 if e else 0)), CUT, sill=f > 0)
        for k in (.65, 4.3, 7.6, 10.9, 14.55):
            pilaster(m, w, e+k, .95 if k in (.65, 14.55) else .8)
        w.box(e+7.6, 33.15, 7.8, 1.5, .4, TRIM, .55)
        balustrade(m, w, e+7.6, 7.6, 33.55, 1.12)
    face(m, w, P, L-P, 40.4, 41.05, 0, 0, 0, [], TRIM)
    edge = P
    for i, c in enumerate(middle):
        a, b = c-2.12, c+2.12
        face(m, w, edge, a, 33.5, 40.4, 0, 0, 0, [], TRIM)
        edge = b
        m.quad(p(a, 33.5, 0), p(a, 33.5, -1.1), p(a, 40.4, -1.1), p(a, 40.4, 0), CUT)
        m.quad(p(b, 33.5, -1.1), p(b, 33.5, 0), p(b, 40.4, 0), p(b, 40.4, -1.1), CUT)
        m.quad(p(a, 40.4, -1.1), p(b, 40.4, -1.1), p(b, 40.4, 0), p(a, 40.4, 0), CUT)
        m.quad(p(a, 33.5, 0), p(b, 33.5, 0), p(b, 33.5, -1.1), p(a, 33.5, -1.1), CUT)
        w.panel(c, 33.5, 4.24, 6.9, "5d554b", -1.1)
        for f in range(2):
            for j, k in enumerate((-1.3, 0, 1.3)):
                w.panel(c+k, 34.15+f*3.4, 1.1, 2.55, pane(4, f, i*3+j), -1.04)
        balustrade(m, w, c, 4.24, 33.5, -.15)
    face(m, w, edge, L-P, 33.5, 40.4, 0, 0, 0, [], TRIM)
    for i in range(6):
        s = P+bay*i
        for k in ((-.36, .36) if 0 < i < 5 else (.38 if i == 0 else -.38,)):
            x, y = w.xy(s+k, .12)
            m.column(x, y, 33.75, .34, 6.45, TRIM, 9 if m.detail else 5, .29, cap=False)
            if m.detail:
                w.box(s+k, 33.5, .8, .8, .3, LIME, .12)
                w.box(s+k, 40, .84, .66, .24, CUT, .14)
                w.box(s+k, 40.22, .72, .76, .2, TRIM, .14)
    # Attic windows sit between the entablature and the copper cornice.
    face(m, w, 0, L, 41.05, 44.1, 41.85, 1.6, 1.25, openings, BRICK)
    for i, s in enumerate(openings):
        opening(m, w, s, 41.85, 1.25, 1.6, pane(5, 9, i), CUT)
    for e in ends:
        gable(m, w, e, P)


def side(m, a, b, key, entrance):
    """Waverly Place and Washington Place share six paired bays and a blind end."""
    w = m.wall(a, b)
    L = w.length
    p = w.pt
    end = 3.7
    flip = key == 7

    def at(s):
        return L-s if flip else s
    bay = (L-end)/6
    centers = [end+bay*(i+.5) for i in range(6)]
    pairs = sorted(at(c+d) for c in centers for d in (-1, 1))
    blind = at(end/2)
    windows = sorted(pairs+[blind])

    # Ground floor openings, with bronze doors and tall transoms at the rear.
    face(m, w, 0, L, BOTTOM, 6.3, .15, 4.9, 3, sorted(at(c) for c in centers), WHITE)
    for i, c in enumerate(centers):
        doors = entrance and i < 2
        s = at(c)
        fill = warm("d8b681") if doors else pane(key, 0, i)
        opening(m, w, s, .15, 3, 4.9, fill, WHITE, .5, rail=False, sill=False)
        if m.detail:
            tint = GOLD if doors else FRAME
            for k in (-.5, .5):
                w.box(s+k, .15, .12, .14, 4.9, tint, -.42)
            w.box(s, 2.85, 3, .16, .42 if doors else .2, tint, -.42)
            if doors:
                for k in (-1.42, 1.42):
                    w.box(s+k, .15, .16, .16, 4.9, tint, -.42)
                w.box(s, .15, 3, .1, .55, tint, -.42)
            else:
                w.box(s, .15, 3, .16, .95, FRAME, -.38)
            w.box(at(c-bay/2), BOTTOM, bay-3.1, .34, .95-BOTTOM, WHITE)
    if entrance:
        s = at(end+bay)
        w.box(s, 5.2, bay*2+1, .7, 1.15, WHITE, .1)
        m.light(*p(s, 3.2, 1.5), 6.5, "ffcb91")
        if m.detail:
            for k in (-bay-.1, 0, bay+.1):
                w.box(s+k, 2.4, .36, .36, .75, lit("ffd59a"), .38)
                w.box(s+k, 3.15, .46, .46, .16, FRAME, .38)
                w.box(s+k, 2.24, .3, .5, .16, FRAME, .25)

    wide = sorted(at(c) for c in centers)
    face(m, w, 0, L, 6.3, 11.05, 7.35, 2.95, 2.5, wide, LIME)
    for i, s in enumerate(wide):
        opening(m, w, s, 7.35, 2.5, 2.95, pane(key, 1, i), LIME, sill=False)
        if m.detail:
            w.box(s, 7.35, .13, .1, 2.95, FRAME, -.27)
    brick_floors(m, w, key, windows, L, blind=blind)
    quoins(m, w, at(.5))
    quoins(m, w, at(L-.36), .66)

    # Pilasters take the place of the front colonnade.
    for f in range(2):
        z = 33.5+f*3.75
        group = sorted([at(c) for c in centers])
        face(m, w, 0, L, z, z+3.75, z+.72, 2.4, 3, group, BRICK)
        w.panel(blind, z+.6, 1.6, 2.62, TRIM, .04)
        w.panel(blind, z+.78, 1.25, 2.3, SHADE, .08)
        for i, s in enumerate(group):
            opening(m, w, s, z+.72, 3, 2.4, PANE, CUT, sill=f > 0, rail=False)
            for j, k in enumerate((-1, 0, 1)):
                fill = pane(key+3, f, i*3+j)
                if fill != PANE:
                    w.panel(s+k, z+.78, .86, 2.28, fill, -.3 if m.detail else .08)
            if m.detail:
                for k in (-.5, .5):
                    w.box(s+k, z+.72, .15, .14, 2.4, TRIM, -.27)
                w.box(s, z+1.75, 3, .1, .1, FRAME, -.28)
    for i in range(7):
        pilaster(m, w, at(end+bay*i-(.45 if i == 6 else 0)))
    face(m, w, 0, L, 41, 44.1, 41.85, 1.6, 1.25, windows, BRICK)
    for i, s in enumerate(windows):
        opening(m, w, s, 41.85, 1.25, 1.6, SHADE if s == blind else pane(key, 9, i), CUT)


def gable(m, w, e, wide):
    """Copper pediment over one pavilion, with a short pitched roof behind."""
    a, b, c = e-.05, e+wide+.05, e+wide/2
    if e == 0:
        a -= .95
    else:
        b += .95
    z, top, t = 45.15, 48.55, .5
    back, lip = -3.7, 1.1
    p = w.pt
    m.tri(p(a+.7, z, .25), p(b-.7, z, .25), p(c, top-.25, .25), PATINA_DARK)
    m.tri(p(b, z, back), p(a, z, back), p(c, top, back), CUT)
    m.quad(p(a, z, lip), p(c, top, lip), p(c, top, back), p(a, z, back), COPPER_ROOF)
    m.quad(p(c, top, lip), p(b, z, lip), p(b, z, back), p(c, top, back), COPPER_ROOF)
    for s, turn in ((a, 1), (b, -1)):
        r = s+turn*2
        q = [p(s, z, lip), p(r, z, lip), p(c, top-t*1.7, lip), p(c, top, lip)]
        u = [p(r, z, lip), p(r, z, .25), p(c, top-t*1.7, .25), p(c, top-t*1.7, lip)]
        m.quad(*(q if turn > 0 else q[::-1]), PATINA)
        m.quad(*(u if turn > 0 else u[::-1]), PATINA_DARK)
        if m.detail:
            for i in range(1, 8):
                f = i/8
                w.box(r+(c-r)*f, z+(top-t*1.7-z)*f-.22, .34, .7, .3, PATINA, .6)
    x, y = w.xy(c, -3)
    if m.detail:
        m.column(x, y, EAVE, .13, 14, "e9e7df", 7, .06)
        m.column(x, y, 59, .17, .24, GOLD, 7)


def courses(m):
    """Horizontal mouldings tie the three street fronts together."""
    for z, h, out, paint in [(6.3, .3, .22, WHITE), (6.6, .3, .48, WHITE),
                             (10.75, .3, .16, TRIM), (11.05, .42, .38, LIME), (11.47, .43, .72, CUT),
                             (32.65, .45, .22, CUT), (33.1, .4, .5, TRIM),
                             (41, .3, .34, TRIM), (43.75, .4, .3, PATINA_DARK),
                             (44.15, .45, .62, PATINA), (44.6, .55, 1.1, PATINA)]:
        if m.detail or h > .41 or out > .4:
            band(m, z, h, out, paint)
    if not m.detail:
        return
    for a, b in (((W, N), (W, S)), ((E, N), (W, N)), ((W, S), (E, S))):
        w = m.wall(a, b)
        n = round(w.length/1.18)
        for i in range(n):
            s = w.length*(i+.5)/n
            w.box(s, 44.28, .42, .5, .32, PATINA_DARK, .82, False)
        n = round(w.length/.95)
        for i in range(n):
            w.panel(w.length*(i+.5)/n, 32.72, .5, .31, TRIM, .25)


def rear(m):
    """Party walls and the light court, plain above the neighbouring roofs."""
    ring = PLAN[1:9]
    for a, b in zip(ring, ring[1:]):
        m.quad((*a, BOTTOM), (*b, BOTTOM), (*b, EAVE+.2), (*a, EAVE+.2), brick("a88f77"))
    # Dark court windows make the notch legible from overhead.
    w = m.wall((10.4, -5.7), (10.4, 5.6))
    for f in range(9):
        for i in range(3):
            w.panel(2.1+i*3.55, 7.4+f*4.1, 1.3, 2.2, pane(8, f, i), .05)


def tank(m, x, y, z, r, h, legs, roof):
    n = 16 if m.detail else 9
    m.column(x, y, z, r, h, "96765b", n, cap=False)
    m.column(x, y, z+h, r*1.08, r*.52, roof, n, 0, cap=False)
    if m.detail:
        for f in (.12, .37, .62, .87):
            m.column(x, y, z+h*f, r*1.015, .1, "554b43", n, cap=False)
        for i in range(4):
            a = tau*(i+.5)/4
            m.beam((x+r*.75*cos(a), y+r*.75*sin(a), z-legs), (x+r*.75*cos(a), y+r*.75*sin(a), z), .16, FRAME, 4)
    m.box(x, y, z-.3, r*1.9, r*1.9, .3, FRAME)
    if not m.detail:
        m.box(x, y, z-legs, r, r, legs-.3, FRAME, top=False, bottom=False)


def roof(m):
    """Mechanical blocks, placed from lidar and checked against the 2024 orthophoto."""
    m.cap(PLAN, EAVE, DECK)
    # North service floor, behind the Waverly Place cornice.
    m.box(2.5, 17, EAVE, 26, 19, 3.6, brick("b29b83"), top="c4bcae", bottom=False)
    m.box(11.4, 22.2, 48.6, 8.2, 8.4, 6.3, "d6d0c2", top="f0ede3", bottom=False)
    for y in (17.4, 22):
        m.box(-.9, y, 48.6, 10.6, 3, 1.7, STEEL, top=False, bottom=False)
        ring = rectangle(-.9, y, 10.8, 3.2)
        m.quad((*ring[0], 50.3), (*ring[1], 50.3), (ring[1][0], y, 51.4), (ring[0][0], y, 51.4), "9fa8a5")
        m.quad((*ring[2], 50.3), (*ring[3], 50.3), (ring[3][0], y, 51.4), (ring[2][0], y, 51.4), "b3bab6")
        for k in (0, 1):
            x = ring[k][0]
            tri = [(x, y-1.6, 50.3), (x, y+1.6, 50.3), (x, y, 51.4)]
            m.tri(*(tri if k else tri[::-1]), STEEL)
    # Central plant: a dark deck and a long cooling tower facing the square.
    m.box(2.1, -5.1, EAVE, 16.2, 16.8, 6.1, "6e6a65", top="565a5b", bottom=False)
    m.box(-10.4, -6, EAVE, 8.6, 17.8, 7.4, metal("7f8583"), top="b9b8b0", bottom=False)
    for i in range(5):
        y = -13+i*3.5
        m.column(-10.4, y, 52.4, 1.5, .55, "8b9190", 14 if m.detail else 7, cap="2f3536")
        if m.detail:
            m.box(-10.4, y, 52.98, 2.7, .26, .07, STEEL, .5+i*.4)
            m.box(-10.4, y, 53.06, .26, 2.7, .07, STEEL, .5+i*.4)
    if m.detail:
        w = m.wall((-14.7, 2.9), (-14.7, -14.9))
        for i in range(8):
            w.panel(1.2+i*2.2, 46.2, 1.8, 2.6, "3f4646", .04)
            w.panel(1.2+i*2.2, 49.3, 1.8, 2.2, "50585a", .04)
    m.box(-2.4, -13.55, 51.1, 9.2, 3, 3, "e3e4df", bottom=False)
    m.box(-2.4, -15.1, EAVE, 9.2, 3, 6.1, "77736d", top=False, bottom=False)
    if m.detail:
        for x in (-5.4, -2.4, .6):
            m.column(x, -13.55, 54.1, .85, .35, STEEL, 10, cap="3a4041")
        m.box(-5.3, 1.8, 51.1, 2.6, 2.4, .7, "c79a5c")
        m.box(-6.2, -4.3, 51.1, 2, 2, .8, "cda768")
        m.box(7.4, -3.4, 51.1, 2.4, 5.2, 1.2, "c9cbc6")
        # Open steel dunnage at each side of the central deck.
        for y0, y1, x0, x1 in ((3.9, 6.6, -4.5, 6), (-17.4, -14.4, 3.1, 9.2)):
            zz = 52.2
            for y in (y0, y1):
                m.beam((x0, y, zz), (x1, y, zz), .15, "d9dbd7", 4)
            k = 4
            for i in range(k+1):
                x = x0+(x1-x0)*i/k
                m.beam((x, y0, zz), (x, y1, zz), .13, "d9dbd7", 4)
                if i < k and y0 < 0:
                    m.beam((x, y0, zz), (x+(x1-x0)/k, y1, zz), .1, "d9dbd7", 4)
            for x in (x0, x1):
                m.beam((x, y0, EAVE), (x, y0, zz), .14, "8d9291", 4)
                m.beam((x, y1, EAVE), (x, y1, zz), .14, "8d9291", 4)
    # South roof, with a large timber tank, a pale bulkhead and a skylight.
    tank(m, 5.3, -18, 52.2, 2.6, 4.8, 7.2, "a9aca7")
    tank(m, 11, -11.6, 48.9, 1.2, 2.4, 3.9, "c2a277")
    tank(m, 8, -11.2, 52, 1.15, 2, .9, "c2a277")
    m.box(11.2, -23, EAVE, 7.4, 9, 2.6, brick("a88f77"), top="cfc08c", bottom=False)
    m.box(-3.5, -24.6, EAVE, 8, 3.8, 1.2, "c9c5b9", top="e4e2da", bottom=False)
    if m.detail:
        for y in (-20.4, -19.6, -18.8):
            m.beam((-12.6, y, 45.8), (-1, y, 45.8), .24, STEEL, 5)
            m.beam((-12.6, y, 45.8), (-12.6, y, 51), .24, STEEL, 5)
        m.box(-9.4, -24.4, EAVE, 2, 3, 1, "a9825f")


def build(m):
    front(m)
    side(m, (E, N), (W, N), 6, True)
    side(m, (W, S), (E, S), 7, False)
    courses(m)
    rear(m)
    roof(m)
