"""William Strickland's marble temple on Chestnut Street, Philadelphia.

The Chestnut Street portico faces negative Y. Heights start at the sidewalk.
"""
from math import cos, pi, sin, tau
from art import ashlar, glass, metal, rectangle, standing_seam, warm

PLACE = dict(name="Second Bank of the United States", at=[-75.14841343, 39.948564478],
             group="attraction", angle=170.75, view=[0, 3, 7, 19.05, 57, -40],
             detail=54, replace=[[-13.4, -24.9, 13.4, 24.9]],
             lot=dict(ground=[-19.2, -33.4, 19.2, 33.4], surface="plaza"))

MARBLE = ashlar("d8d5ca")
WALL = ashlar("c9c7bd")
SHAFT = "e3dfd2"
TRIM = "e8e5da"
SHADE = "aaa99f"
GROOVE = "8f8f88"
STEP = "bdbcb4"
GRANITE = ashlar("a9a8a1")
FLAGS = "c6c3b8"  # Solid stone. Ground paving materials dissolve into the live map.
ROOF = standing_seam("938b7e")
PATINA = metal("7c8a81")
IRON = metal("30363a")
GLASS = glass("3d4a54")
DOOR = "5c2e2b"

TERRACE, FLOOR, SOFFIT, EAVE, RIDGE = 1.42, 3.15, 11.4, 14.36, 17.48
SPACING = 3.49


def slope(x):
    return RIDGE - (RIDGE-EAVE)*abs(x)/13.8


def terrace(m):
    """Flagstone platform with a basement passage on each flank and a south gate."""
    wells = [rectangle(14.55, y, 1.55, 1.55) for y in (-17, -15.05, -13.1, -11.15, -9.2, -7.25)]
    front = [(-17.35, -32.5), (17.45, -32.5), (17.45, -1.4), (13, -1.4), (13, -20), (-13, -20),
             (-13, -1.4), (-17.35, -1.4)]
    back = [(17.45, .6), (17.45, 32.5), (1.45, 32.5), (1.45, 28.7), (-1.45, 28.7), (-1.45, 32.5),
            (-17.1, 32.5), (-17.1, .6), (-13, .6), (-13, 20), (13, 20), (13, .6)]
    m.sides(front, 0, front, TERRACE, GRANITE)
    m.sides(back, 0, back, TERRACE, GRANITE)
    m.cap(back, TERRACE, FLAGS)
    m.cap(front, TERRACE, FLAGS, [w[::-1] for w in wells] if m.detail else ())
    for w in wells:
        if m.detail:
            m.sides(w[::-1], .08, w[::-1], TERRACE, SHADE)
            m.cap(w, .08, "484d4e")
        else:
            m.cap(w, TERRACE+.04, "565b5b")
    # Short flights at the ends of the Chestnut Street terrace, and the south gate.
    for i in range(4 if m.detail else 2):
        n = 4 if m.detail else 2
        h = TERRACE*(n-i)/(n+1)
        for side, edge in ((-1, 17.35), (1, 17.45)):
            m.box(side*(edge+.36*(i+.5)*4/n), -29.55, 0, .36*4/n, 1.9, h, STEP, bottom=False)
        m.box(0, 28.7+.36*(i+.5)*4/n, 0, 2.9, .36*4/n, h, STEP, bottom=False)


def stairs(m, sign):
    """Ten marble risers between two plain cheek blocks."""
    n = 10 if m.detail else 5
    run, rise = 3.4/n, (FLOOR-TERRACE)/n
    a, b = (-11.5, 11.5) if sign < 0 else (11.5, -11.5)
    for i in range(n):
        y, z = 24.9+run*i, FLOOR-rise*i
        m.quad((a, sign*y, z-rise), (b, sign*y, z-rise), (b, sign*y, z), (a, sign*y, z), SHADE)
        if i < n-1:
            m.quad((a, sign*(y+run), z-rise), (b, sign*(y+run), z-rise),
                   (b, sign*y, z-rise), (a, sign*y, z-rise), STEP)
    for x in (-12.55, 12.55):
        m.box(x, sign*26.4, TERRACE, 2.1, 3, FLOOR-TERRACE+.05, MARBLE, bottom=False)


def shaft_ring(x, y, r):
    """Twenty shallow flutes meeting at sharp arrises."""
    return [(x+r*(1 if i % 2 else .925)*cos(tau*i/40), y+r*(1 if i % 2 else .925)*sin(tau*i/40))
            for i in range(40)]


def column(m, x, y):
    if m.detail:
        levels = [(FLOOR, .69), (6.3, .655), (10.6, .53)]
        for (z, r), (top, upper) in zip(levels, levels[1:]):
            m.sides(shaft_ring(x, y, r), z, shaft_ring(x, y, upper), top, SHAFT)
        m.lathe(x, y, [(.55, 10.6), (.6, 10.72), (.79, 11.02)], TRIM, 16)
    else:
        m.column(x, y, FLOOR, .67, 7.87, SHAFT, 8, .55, cap=False)
    m.box(x, y, 11.02, 1.62, 1.62, SOFFIT-11.02, TRIM, top=False)


def framed(m, face, s, z, w, h, fill, deep=False):
    """A marble surround with a pane, door or blank panel inside it."""
    if m.detail:
        face.box(s, z, w+.5, .16, h+.26, TRIM, .02)
        face.panel(s, z+.02, w, h-.02, fill, .13)
        if deep:
            face.panel(s, z+.2, w-.42, h-.42, MARBLE, .17)
    else:
        face.panel(s, z, w, h, fill, .06)


def sash(m, face, s, z, w, h, lit=False):
    framed(m, face, s, z, w, h, warm("6f6b60") if lit else GLASS)
    if m.detail:
        face.panel(s, z+h*.49, w, .09, TRIM, .17)
        for u in (-w/6, w/6):
            face.panel(s+u, z, .05, h, TRIM, .16)


def body(m):
    m.box(0, 0, 0, 26.8, 49.8, FLOOR, MARBLE, top=STEP, bottom=False)
    faces = m.walls(rectangle(0, 0, 25.7, 42.6))
    m.prism(rectangle(0, 0, 25.7, 42.6), FLOOR, SOFFIT, WALL, cap=False)
    for j, face in enumerate(faces):
        mid = face.length/2
        if j in (0, 2):
            # Corner antae answer the end columns.
            for s in (.62, face.length-.62):
                face.box(s, FLOOR, 1.24, .3, SOFFIT-FLOOR, MARBLE, .1, top=False)
            framed(m, face, mid, FLOOR, 1.75, 3.35, DOOR if j else "443533")
            for s in (-2*SPACING, 2*SPACING):
                framed(m, face, mid+s, FLOOR, 1.75, 3.35, SHADE)
            if j == 2:
                sash(m, face, mid-SPACING, FLOOR+.45, 1.45, 2.75)
                sash(m, face, mid+SPACING, FLOOR+.45, 1.45, 2.75, True)
            for i in ((-2, 0, 2) if j == 0 else (-2, -1, 0, 1, 2)):
                framed(m, face, mid+i*SPACING, 8.45, 1.75, 1.55, SHADE, True)
            for s in (-7, 0, 7):
                m.light(*face.xy(mid+s, 1.9), FLOOR+.2, 5.6, "ffd9a0")
        else:
            flank(m, face, mid + (-.3 if j == 1 else .3), j)


def flank(m, face, mid, j):
    """Banking room lunette at the centre, smaller office windows toward each end."""
    lights = {1: (-12.2, 7.9), 3: (3.3, -16.5)}[j]
    if m.detail:
        face.arch(mid, 9.35, 3.35, 1.9, TRIM, .05, 12)
    face.arch(mid, 9.5, 2.9, 1.6, warm("6f6b60") if j == 1 else GLASS, .09, 12 if m.detail else 6)
    framed(m, face, mid, 4.15, 2.65, 4.05, GLASS)
    if m.detail:
        for a in (pi/4, pi/2, 3*pi/4):
            m.wire(face.pt(mid, 9.65, .13), face.pt(mid+1.42*cos(a), 9.65+1.42*sin(a), .13), .035, TRIM)
        face.panel(mid, 4.15, .24, 4.05, TRIM, .17)
        face.panel(mid, 6.95, 2.65, .16, TRIM, .17)
        for s in (-.72, .72):
            face.panel(mid+s, 4.15, .05, 4.05, TRIM, .16)
        face.panel(mid, 5.5, 2.65, .06, TRIM, .16)
    for s in (-16.5, -12.2, -7.9, -3.3, 3.3, 7.9, 12.2, 16.5):
        sash(m, face, mid+s, 4.35, 1.35, 2.85, s in lights)
        if abs(s) < 4:
            framed(m, face, mid+s, 8.65, 1.35, 1.55, SHADE)
        else:
            sash(m, face, mid+s, 8.65, 1.35, 1.55)
    plinth = m.walls(rectangle(0, 0, 26.8, 49.8))[j]
    c = plinth.length/2 + (-.4 if j == 1 else .4)
    plinth.panel(c, .02, 1.25, 2.2, "4a4b47", .04)
    if m.detail:
        for s in (-14.5, -10, -5.5, 5.5, 10, 14.5):
            plinth.panel(c+s, 1.75, 1.2, .7, GLASS, .04)
        for s in (-9.9, 9.9):
            face.box(mid+s, FLOOR, .16, .16, SOFFIT-FLOOR, PATINA, .1, top=False)


def entablature(m):
    m.box(0, 0, SOFFIT, 25.9, 48.7, 1.08, MARBLE, top=False, bottom=WALL)
    m.box(0, 0, 12.48, 26.1, 48.9, .13, TRIM)
    m.box(0, 0, 12.61, 25.8, 48.6, 1.12, WALL, top=False, bottom=False)
    m.box(0, 0, 13.73, 27.1, 49.95, .2, SHADE, top=False)
    m.box(0, 0, 13.93, 27.5, 50.4, .36, TRIM)
    faces = m.walls(rectangle(0, 0, 25.8, 48.6))
    for face in (faces[0], faces[2]):
        for i in range(15):
            s = face.length/2 + (i-7)*(12.5/7)
            if m.detail:
                face.box(s, 12.61, .78, .2, 1.12, TRIM, .02)
                for u in (-.15, .15):
                    face.panel(s+u, 12.63, .085, .98, GROOVE, .135)
                face.box(s, 12.36, .78, .16, .12, TRIM, .1)
            else:
                face.panel(s, 12.61, .78, 1.12, TRIM, .04)


def roof(m):
    for sign in (-1, 1):
        a, b = (sign*13.8, -24.2*sign), (sign*13.8, 24.2*sign)
        m.quad((*a, EAVE), (*b, EAVE), (0, b[1], RIDGE), (0, a[1], RIDGE), ROOF)
        m.quad((a[0], a[1], EAVE-.14), (b[0], b[1], EAVE-.14), (*b, EAVE), (*a, EAVE), PATINA)
        # Recessed plain tympanum.
        y = sign*24.25
        tri = [(-13.1, y, 14.29), (13.1, y, 14.29), (0, y, 17.15)]
        m.tri(*(tri if sign < 0 else tri[::-1]), MARBLE)
        # Raking cornice, two inclined marble beams with a thin copper edge.
        for side in (-1, 1):
            inner, outer = sign*24.1, sign*25.28
            def at(x, y, down):
                return (side*x, y, slope(x)+.1-down)
            def face(p, q, r, s, tint):
                m.quad(*((p, q, r, s) if side*sign < 0 else (s, r, q, p)), tint)
            face(at(0, outer, .5), at(13.8, outer, .5), at(13.8, outer, .13), at(0, outer, .13), TRIM)
            face(at(0, outer, .13), at(13.8, outer, .13), at(13.8, outer, 0), at(0, outer, 0), PATINA)
            face(at(0, outer, 0), at(13.8, outer, 0), at(13.8, inner, 0), at(0, inner, 0), ROOF)
            face(at(0, inner, .5), at(13.8, inner, .5), at(13.8, outer, .5), at(0, outer, .5), SHADE)
            face(at(0, inner, 0), at(13.8, inner, 0), at(13.8, inner, .2), at(0, inner, .2), PATINA)
            face(at(13.8, outer, .5), at(13.8, inner, .5), at(13.8, inner, 0), at(13.8, outer, 0), TRIM)
    if m.detail:
        m.beam((0, -24.1, RIDGE), (0, 24.1, RIDGE), .07, PATINA, 4)
    for y in (-11.1, -.1, 11.1):
        for x in (-12.6, 12.6):
            m.box(x, y, 14.35, 1.4, 2.7, 1.98, MARBLE, bottom=False)
            m.box(x, y, 16.33, 1.58, 2.9, .23, TRIM)
            if m.detail:
                m.box(x, y, 16.56, .8, 1.9, .04, "4a4a46", bottom=False)
    # Two flush hatches and two low vents from the roof survey.
    for x, y, w, d in ((-3, 16, 2, 1.3), (2.85, -17.4, 2.2, 1.5)):
        m.box(x, y, slope(x)-.25, w, d, .7, ROOF, bottom=False)
    for x, y in ((1.6, 9.5), (3.1, -12.2)):
        m.column(x, y, slope(x)-.1, .3, .6, PATINA, 8 if m.detail else 5)


def ironwork(m):
    """South railing: plain hoops stand in for the historic pattern."""
    y, base, top = 32.3, TERRACE, 2.38
    spans = ((-17, -1.6), (1.6, 17.3))
    if not m.detail:
        for a, b in spans:
            m.wire((a, y, top), (b, y, top), .05, IRON)
            m.wire((a, y, base+.12), (b, y, base+.12), .04, IRON)
        return
    for a, b in spans:
        for z in (base+.1, top-.12, top):
            m.wire((a, y, z), (b, y, z), .028, IRON)
        n = 14
        for i in range(n+1):
            x = a+(b-a)*i/n
            m.wire((x, y, base), (x, y, top+.08), .035, IRON)
            if i < n:
                c = x+(b-a)/n/2
                for k in range(8):
                    p, q = tau*k/8, tau*(k+1)/8
                    m.wire((c+.37*cos(p), y, 1.89+.37*sin(p)), (c+.37*cos(q), y, 1.89+.37*sin(q)), .022, IRON)
        for x in (a, b):
            if abs(x) < 2:
                m.box(x, y, 0, .5, .5, TERRACE+.1, MARBLE, bottom=False)
    # Slender guard on the Chestnut Street edge and around the light wells.
    for path in ([(-17.1, -32.2), (17.2, -32.2)], [(15.6, -18.1), (15.6, -6.2)]):
        (x, y), (u, v) = path
        m.wire((x, y, 2.3), (u, v, 2.3), .022, IRON)
        for i in range(9):
            t = i/8
            m.wire((x+(u-x)*t, y+(v-y)*t, TERRACE), (x+(u-x)*t, y+(v-y)*t, 2.3), .022, IRON)
    m.wire((0, -24.8, FLOOR+.95), (0, -28.3, TERRACE+.95), .03, IRON)


def build(m):
    terrace(m)
    body(m)
    for sign in (-1, 1):
        stairs(m, sign)
        for i in range(8):
            column(m, (i-3.5)*SPACING, sign*23.65)
    entablature(m)
    roof(m)
    ironwork(m)
