"""Scribner Building, 153-157 Fifth Avenue. Limestone front between two party walls.

Local -Y faces Fifth Avenue and +X runs south along the sidewalk. Depths on the
facade are measured outward from the recessed plane behind the window bays.
"""
from art import ashlar, brick, masonry, rectangle, glass, window, metal, shingle, standing_seam

PLACE = dict(name="Scribner Building", at=[-73.9900346, 40.7404387],
             angle=-118.87, group="building", detail=60,
             replace=[[0, 0, 12, 16]], view=[0, -6, 15, 19.6, 52, 120],
             anchor=[0, -9, 34])

HALF = 9.436          # surveyed frontage 18.87 m
FRONT, REAR = -11.468, 11.468
PLANE = FRONT + .45   # recessed plane behind the three wide bays
EAVE, DECK, RIDGE = 27.1, 30.9, 31.34
SET = -8.7            # top of the mansard slope

STONE = ashlar("d6c8b0")
SMOOTH = masonry("dccfb8")
TRIM = masonry("e6dac4")
JOINT = masonry("a4967f")
IRON = metal("30363a")
DARK = glass("3a4850")
ON = window("8f887a")
SLATE = shingle("6c6470")
COPPER = standing_seam("7db59d")
PARTY = brick("96705c")
CENTRES = (-3.6, 0, 3.6)
SIDES = (-7.45, 7.45)


class Front:
    """Facade helper. x is measured from the axis of symmetry."""
    def __init__(self, m):
        self.m, self.w = m, m.wall((-HALF, PLANE), (HALF, PLANE))

    def panel(self, x, z, w, h, paint, out):
        self.w.panel(x+HALF, z, w, h, paint, out)

    def box(self, x, z, w, h, paint, near, far, top=None):
        self.w.box(x+HALF, z, w, far-near, h, paint, (near+far)/2, top)

    def shape(self, points, near, far, paint):
        """Extrude a convex x/z outline, anticlockwise as seen from the street."""
        at = [[self.w.pt(x+HALF, z, d) for x, z in points] for d in (near, far)]
        for i in range(1, len(points)-1):
            self.m.tri(at[1][0], at[1][i], at[1][i+1], paint)
        for i in range(len(points)):
            j = (i+1) % len(points)
            self.m.quad(at[1][i], at[0][i], at[0][j], at[1][j], paint)


def band(f, z, h, reach, paint=TRIM):
    """A string course that breaks forward around both end bays."""
    f.box(0, z, 11, h, paint, 0, .25+reach)
    for s in (-1, 1):
        f.box(s*7.468, z, 3.936, h, paint, 0, .45+reach)


def triple(f, x, z, h, lights, frame, post):
    """Wide middle sash between narrow side lights."""
    for dx, w, on in zip((-.89, 0, .89), (.44, 1.1, .44), lights):
        f.panel(x+dx, z, w, h, ON if on else DARK, .06)
        if f.m.detail:
            f.panel(x+dx, z+h*.52, w, .09, IRON, .08)
    for dx in (-.61, .61):
        f.box(x+dx, z, .17 if frame == IRON else .22, h, frame, .02, post, top=False)


def scrolls(f, x, z, k, out):
    """Generic oval cartouche. No emblem or lettering."""
    m = f.m
    px, py = f.w.xy(x+HALF, out)
    n, rows = (10, 6) if m.detail else (6, 4)
    m.ellipsoid(px, py, z, .58*k, .24*k, .72*k, TRIM, n, rows)
    m.ellipsoid(px, py, z+.68*k, .5*k, .2*k, .3*k, SMOOTH, 6, 4)
    if m.detail:
        for s in (-1, 1):
            m.ellipsoid(px+s*.68*k, py, z-.28*k, .3*k, .2*k, .34*k, SMOOTH, 6, 4)
            m.ellipsoid(px+s*.55*k, py, z+.42*k, .2*k, .17*k, .24*k, SMOOTH, 6, 4)


def storefront(f):
    m = f.m
    f.panel(0, 0, 10.7, 6.35, IRON, .03)
    # Shallow iron arch across the three central bays, over a glazed shop.
    for x, w in ((-3.55, 3.1), (0, 3.1), (3.55, 3.1)):
        f.panel(x, .75, w, 3.1, ON if x < 0 else DARK, .07)
        f.panel(x, 4.2, w, 1.8, ON if x == 0 else DARK, .07)
    n = 12 if m.detail else 6
    def under(x):
        return 5.95 - 1.45*(x/5.35)**2
    for i in range(n):
        a, b = -5.35+10.7*i/n, -5.35+10.7*(i+1)/n
        f.shape([(a, under(a)), (b, under(b)), (b, 6.4), (a, 6.4)], .1, .26, IRON)
    f.box(0, 3.85, 10.7, .34, IRON, .03, .32)
    for x in (-1.78, 1.78):
        f.box(x, 0, .34, 6.1, IRON, .03, .36)
    for x in (-3.55, 3.55):
        f.box(x, 0, 3.2, .72, IRON, .03, .22)
    # Recessed central pair of doors.
    f.box(0, 3.3, 2.5, .28, IRON, .05, .42)
    for x in (-1.1, 0, 1.1):
        f.box(x, 0, .16, 3.3, IRON, .05, .22, top=False)
    if m.detail:
        for x in (-.55, .55):
            f.panel(x, 0, .95, .75, IRON, .12)
            f.box(x*.32, 1.25, .05, 1.1, metal("b59a6a"), .12, .22)
        for x in (-4.85, 4.85):
            f.panel(x, 5.8, .62, .3, metal("586166"), .29)


def side_bay(f, x, side):
    """One narrow bay: door and mezzanine light, then a window per floor."""
    m = f.m
    f.box(x, 0, 3.97, EAVE-1.6, STONE, 0, .45, top=False)
    lit_floors = {-1: (3,), 1: (2, 5)}[side]
    rows = [(0, .1, 1.5, 3.1), (1, 4.75, 1.0, 1.05), (2, 8.05, 1.22, 2.95),
            (3, 13.1, 1.22, 2.65), (4, 17.65, 1.12, 1.55), (5, 22.35, 1.0, 2.35)]
    for floor, z, w, h in rows:
        f.panel(x, z, w, h, ON if floor in lit_floors else DARK, .49)
        if m.detail:
            for s in (-1, 1):
                f.box(x+s*(w/2+.1), z, .2, h, SMOOTH, .45, .58, top=False)
            f.box(x, z+h, w+.4, .2, SMOOTH, .45, .6)
            if floor:
                f.box(x, z-.16, w+.5, .16, TRIM, .45, .66)
                f.panel(x, z+h*.5, w, .08, IRON, .52)
    # Bracketed hoods over the door and third-floor window.
    for z, w in ((3.72, 2.75), (16.2, 2.2)):
        f.box(x, z, w, .3, TRIM, .45, .98)
        if m.detail:
            f.box(x, z-.2, w-.3, .2, SMOOTH, .45, .72)
            for s in (-1, 1):
                f.box(x+s*(w/2-.2), z-.85, .2, .85, TRIM, .45, .82)
    # Broad pilasters and slender posts at the fifth floor.
    for s in (-1, 1):
        f.box(x+s*1.45, 21.95, .86, 3.4, SMOOTH, .45, .57)
        if m.detail:
            f.box(x+s*1.45, 24.98, 1, .28, TRIM, .45, .66)


def facade(m):
    f = Front(m)
    m.box(0, PLANE+.15, 0, 2*HALF, .3, EAVE, SMOOTH, top=False)
    storefront(f)
    for x, side in zip(SIDES, (-1, 1)):
        side_bay(f, x, side)

    # The piers stand proud of the glass, so each opening has real depth.
    f.box(0, 6.4, 11, 1.65, STONE, 0, .25)
    for x, w in ((-5.14, .72), (-1.8, 1.24), (1.8, 1.24), (5.14, .72)):
        f.box(x, 8.05, w, 2.95, STONE, 0, .25, top=False)
        f.box(x, 13.1, w, 7.1, SMOOTH, 0, .25, top=False)
        f.box(x, 22.35, w, 2.6, SMOOTH, 0, .25, top=False)
        if m.detail:
            f.box(x, 19.55, w+.14, .42, TRIM, .2, .36)
            f.box(x, 24.55, w+.12, .4, TRIM, .2, .37)
            f.box(x, 13.1, w+.1, .34, TRIM, .2, .33)
            for i in range(-2, 3):
                if abs(i) < 2 or w > 1:
                    f.panel(x+i*.2, 22.6, .06, 1.8, JOINT, .27)
    f.box(0, 11, 11, 2.1, SMOOTH, 0, .25)
    f.box(0, 20.2, 11, 2.15, SMOOTH, 0, .25)
    f.box(0, 24.95, 11, .55, SMOOTH, 0, .25)

    occupied = {2: ((0, 1, 1), (0, 0, 0), (0, 1, 0)), 3: ((0, 0, 0), (0, 1, 0), (0, 0, 0)),
                4: ((0, 1, 0), (0, 0, 0), (1, 1, 0)), 5: ((0, 0, 0), (0, 1, 1), (0, 0, 0))}
    for bay, x in enumerate(CENTRES):
        triple(f, x, 8.05, 2.95, occupied[2][bay], TRIM, .2)
        triple(f, x, 13.1, 2.95, occupied[3][bay], IRON, .17)
        triple(f, x, 16.75, 3.45, occupied[4][bay], IRON, .17)
        triple(f, x, 22.35, 2.6, occupied[5][bay], TRIM, .2)
        # Metal spandrel and little balcony inside the double-height opening.
        f.box(x, 16.05, 2.36, .7, IRON, 0, .3)
        if m.detail:
            f.panel(x, 19.4, 2.2, .1, IRON, .1)
            f.box(x, 17.3, 2.3, .07, IRON, .28, .34)
            for i in range(-5, 6):
                f.box(x+i*.22, 16.75, .04, .55, IRON, .29, .33, top=False)

    # String courses. The balustrade has shaded piercings under the windows.
    band(f, 7.05, .32, .22)
    band(f, 11.75, .34, .26)
    band(f, 21.4, .3, .32)
    band(f, 21.7, .2, .18)
    f.box(0, 12.09, 4.6, 1.0, TRIM, .25, .72)
    f.box(0, 11.78, 4.8, .32, TRIM, .25, .88)
    for s in (-1, 1):
        f.box(s*1.95, 10.35, .42, 1.43, TRIM, .25, .74)
    if m.detail:
        for x in CENTRES:
            d = .745 if x == 0 else .275
            for i in range(-4, 5):
                f.panel(x+i*.25, 12.35, .13, .5, JOINT, d)
        for i in range(-13, 14):
            x = i*.69
            f.panel(x, 20.85, .19, .19, JOINT, .275 if abs(x) < 5.45 else .475)
        # Rusticated joints on the two lowest storeys.
        for z in (.7, 1.4, 2.1, 2.8, 4.45, 5.15, 5.85, 8.5, 9.1, 9.7, 10.3):
            for s in (-1, 1):
                for x, w in ((s*8.83, 1.13), (s*6.07, 1.13)):
                    f.panel(x, z, w, .07, JOINT, .465)
            if z > 8:
                for x, w in ((-5.14, .72), (-1.8, 1.24), (1.8, 1.24), (5.14, .72)):
                    f.panel(x, z, w, .07, JOINT, .27)
        # Blank name panel with a plain garland in the ground-floor frieze.
        f.box(0, 6.48, 2.7, .5, TRIM, .25, .38)
        for s in (-1, 1):
            for x, k in ((1.62, .27), (2.05, .2)):
                m.ellipsoid(*f.w.xy(s*x+HALF, .3), 6.73, k, .13, k*.8, SMOOTH, 6, 4)

    # Main cornice on closely spaced consoles.
    band(f, 25.5, .5, .16, SMOOTH)
    band(f, 26.4, .32, .92)
    band(f, 26.72, .38, 1.08, TRIM)
    band(f, 26, .4, .3, JOINT)
    if m.detail:
        for i in range(-14, 15):
            x = i*.655
            d = .25 if abs(x) < 5.45 else .45
            f.box(x, 26.02, .27, .38, TRIM, d+.28, d+.8, top=False)


def crown(m):
    f = Front(m)
    # Slate slope between raised party-wall copings.
    foot = PLANE+.35
    y, z = foot, EAVE
    m.quad((-HALF, y, z), (HALF, y, z), (HALF, SET, 30.45), (-HALF, SET, 30.45), SLATE)
    m.box(0, SET+.08, 30.28, 2*HALF-.5, .5, .72, COPPER)
    m.box(0, SET+.14, 31.0, 2*HALF-.5, .7, RIDGE-31.0, metal("687a79"))
    for s in (-1, 1):
        a, b = s*HALF, s*(HALF-.34)
        lo, hi = min(a, b), max(a, b)
        p = [(FRONT+.35, EAVE), (SET+.6, EAVE), (SET+.6, RIDGE), (SET-.3, RIDGE), (FRONT+.35, 28.3)]
        for i in range(1, 4):
            m.tri((hi, *p[0]), (hi, *p[i]), (hi, *p[i+1]), PARTY if s > 0 else TRIM)
            m.tri((lo, *p[0]), (lo, *p[i+1]), (lo, *p[i]), PARTY if s < 0 else TRIM)
        for i in (2, 3, 4):
            q, r = p[i], p[(i+1) % 5]
            m.quad((lo, *q), (lo, *r), (hi, *r), (hi, *q), TRIM)

        # Low parapet, end pedestal, split curved pediment and cartouche.
        f.box(s*4.0, EAVE, 4.0, .85, SMOOTH, .02, .3)
        f.box(s*4.0, 27.95, 4.0, .16, TRIM, 0, .4)
        x = s*7.35
        f.box(x, EAVE, 3.2, 1.1, SMOOTH, .02, .62)
        f.box(x, 28.2, 3.45, .16, TRIM, 0, .74)
        if m.detail:
            f.panel(x, 27.38, 2.3, .55, JOINT, .635)
            f.panel(x, 27.43, 2.2, .45, TRIM, .65)
        for t in (-1, 1):
            arc = [(x+t*1.7, 28.36), (x+t*.6, 28.36), (x+t*.6, 28.95), (x+t*1.2, 28.72)]
            f.shape(arc[::-1] if t > 0 else arc, .15, .62, TRIM)
        scrolls(f, x, 28.98, .72, .5)

        # Copper-framed roof window in the slope.
        x = s*4.75
        m.box(x, -9.37, 28.15, 2.6, 1.5, 1.45, COPPER)
        for i, dx in enumerate((-.72, 0, .72)):
            m.box(x+dx, -10.14, 28.32, .62, .04, 1.08, ON if s < 0 and i == 1 else DARK, top=False)

        # Side consoles soften the join between parapet and stone dormer.
        f.shape([(s*2.3, 28.1), (s*3.35, 28.1), (s*2.75, 28.55), (s*2.3, 29.4)][::s], .02, .3, TRIM)

    # Stone dormer. It stands on the cornice and runs back into the roof.
    m.box(0, -9.7, EAVE, 4.5, 2.7, 3.9, SMOOTH, top=False)
    for s in (-1, 1):
        f.box(s*1.72, EAVE, .98, 3.45, STONE, .02, .3)
        if m.detail:
            f.box(s*1.72, 30.1, 1.1, .35, TRIM, .02, .4)
            f.panel(s*1.72, 27.3, .06, 2.75, JOINT, .315)
    triple(f, 0, 27.25, 3.1, (0, 1, 0), TRIM, .24)
    f.box(0, 29.55, 2.3, .16, TRIM, .02, .22)
    f.box(0, 30.45, 4.5, .55, SMOOTH, .02, .34)
    m.box(0, -9.75, 31.0, 5.2, 3.2, .24, TRIM)
    for s in (-1, 1):
        ped = [(s*2.6, 31.24), (s*2.6, 31.34), (s*.62, 32.05), (s*.62, 31.24)]
        f.shape(ped if s > 0 else ped[::-1], -1.5, .5, TRIM)
    scrolls(f, 0, 31.98, 1, .32)


def roof(m):
    # The slope meets a flat deck. Party walls are raised slightly above it.
    y0, y1 = SET, REAR
    mid, deep = (y0+y1)/2, y1-y0
    m.quad((-HALF, y0, DECK), (HALF, y0, DECK), (HALF, y1, DECK), (-HALF, y1, DECK), "8d9092")
    for s in (-1, 1):
        m.box(s*(HALF-.17), mid+.3, DECK, .34, deep-.6, RIDGE-DECK, PARTY, top=TRIM, bottom=False)
    m.box(0, REAR-.17, DECK, 2*HALF-.68, .34, RIDGE-DECK, PARTY, top=TRIM, bottom=False)
    if m.detail:
        for i in range(-6, 7):
            m.box(i*1.35, REAR-.17, RIDGE, .3, .3, .16, TRIM, bottom=False)

    # Pyramidal skylight near the middle, seen in the 2024 overhead image.
    base = rectangle(0, -1, 5.1, 5.1)
    m.box(0, -1, DECK, 5.3, 5.3, .4, metal("a9aca6"))
    m.prism(base, 31.32, 32.5, glass("7f9698"), roof=rectangle(0, -1, .16, .16))
    if m.detail:
        for x, y in base:
            m.beam((x, y, 31.33), (0, -1, 32.53), .06, metal("c3c5bd"), 4)
        for t in (-1.7, -.85, 0, .85, 1.7):
            k = 1-abs(t)/2.55
            for s in (-1, 1):
                top = 31.33+1.2*k
                m.beam((t, -1+s*2.55, 31.35), (t, -1+s*2.55*(1-k), top), .03, metal("b9bcb5"), 3)
                m.beam((s*2.55, -1+t, 31.35), (s*2.55*(1-k), -1+t, top), .03, metal("b9bcb5"), 3)
    # Low plant and roof hatch. Their heights are illustrative.
    for x, y, w, d, h in ((-7.1, -2.9, 1.1, 1.0, .9), (-6.7, .7, 1.2, .8, .8),
                          (4.1, -2.3, 1.0, .9, .7), (6.2, .3, 2.4, 2.0, .45)):
        m.box(x, y, DECK, w, d, h, metal("a5aaa9"))
        if m.detail and h > .6:
            m.column(x, y, DECK+h, .3, .06, metal("565d60"), 8)
    m.column(5.6, -4.1, DECK, .22, .9, metal("c5c8c5"), 8)


def build(m):
    # Party walls and rear wall share one brick envelope.
    m.quad((HALF, PLANE+.3, 0), (HALF, REAR, 0), (HALF, REAR, EAVE), (HALF, PLANE+.3, EAVE), PARTY)
    m.quad((-HALF, REAR, 0), (-HALF, PLANE+.3, 0), (-HALF, PLANE+.3, EAVE), (-HALF, REAR, EAVE), PARTY)
    m.quad((HALF, SET+.6, EAVE), (HALF, REAR, EAVE), (HALF, REAR, DECK), (HALF, SET+.6, DECK), PARTY)
    m.quad((-HALF, REAR, EAVE), (-HALF, SET+.6, EAVE), (-HALF, SET+.6, DECK), (-HALF, REAR, DECK), PARTY)
    m.quad((HALF, REAR, 0), (-HALF, REAR, 0), (-HALF, REAR, DECK), (HALF, REAR, DECK), PARTY)
    facade(m)
    crown(m)
    roof(m)

    # Rear openings above the low neighbors. This bay pattern is estimated.
    back = m.wall((HALF, REAR), (-HALF, REAR))
    for floor, z in enumerate((13.2, 17.4, 22.3, 27.4)):
        for bay in range(5):
            s = 2.2+bay*(2*HALF-4.4)/4
            on = (floor, bay) in ((0, 3), (1, 0), (2, 2), (3, 4))
            back.panel(s, z, 1.7, 2.3, ON if on else DARK, .06)
            if m.detail:
                back.box(s, z-.2, 2, .25, .2, TRIM, .1)
                back.box(s, z+2.3, 2, .14, .22, JOINT, .07)
                back.panel(s, z+1.12, 1.7, .08, IRON, .09)
                back.panel(s, z, .08, 2.3, IRON, .09)
