"""The Baird Carillon on Ingalls Mall, Ann Arbor."""
from math import cos, sin, tau
from art import ashlar, brass, glass, metal, rectangle, standing_seam, warm, washed


PLACE = dict(name="Burton Memorial Tower", at=[-83.738707026, 42.279435771],
             group="attraction", angle=.14, view=[0, 0, 27, 19.12, 56, -28],
             detail=54, replace=[[-6.32, -6.17, 6.32, 6.17]],
             lot=dict(ground=[-7.5, -7.33, 7.5, 7.33], surface="plaza"))

LIMESTONE = ashlar("d9c6a7")
EDGE = ashlar("eee0c3")
SILL = ashlar("b79f80")
RECESS = ashlar("c2aa87")
GLASS = glass("42505b")
DARK = metal("403f3b")
COPPER = standing_seam("749582")
DIAL = washed("f6d494")
BRONZE = brass("876746")


def panel_box(m, z, width, depth, h, tint, top=False):
    m.box(0, 0, z, width, depth, h, tint, top=top, bottom=False)


def clock(m, side):
    """Open dial suspended in front of the belfry. No opaque clock disk."""
    def point(angle, r, depth=0):
        return side.pt(side.length / 2 + r * sin(angle), 42.34 + r * cos(angle), .48 + depth)

    n = 32 if m.detail else 12
    for i in range(n):
        m.wire(point(i*tau/n, 2.23), point((i+1)*tau/n, 2.23), .091, DIAL)
    for i in range(12):
        a = i*tau/12
        m.wire(point(a, 1.79), point(a, 2.2), .079 if i%3 else .106, DIAL)
    for a, length in [(10.16*tau/12, 1.23), (10*tau/60, 1.86)]:
        m.wire(point(a, -.28, .14), point(a, length, .14), .12, DIAL)
    if m.detail:
        m.beam(point(0, 0, -.4), point(0, 0, .23), .17, BRONZE, 8)


def shaft(m):
    panel_box(m, -.55, 12.63, 12.34, 1.18, SILL, LIMESTONE)
    panel_box(m, .63, 12.31, 12.08, .79, LIMESTONE, EDGE)
    panel_box(m, 1.42, 11.68, 11.52, 35.15, LIMESTONE)
    for j, face in enumerate(m.walls(rectangle(0, 0, 11.68, 11.52))):
        s = face.length/2
        if j in (0, 2):
            face.panel(s, .09, 3.04, 4.92, RECESS, .074)
            face.panel(s, .13, 2.45, 4.18, DARK, .55)
            face.panel(s, .13, .12, 4.18, BRONZE, .59)
            if m.detail:
                face.box(s, 4.41, 3.13, 1.22, .44, EDGE, .36)
                for t in (-.54, .54):
                    face.panel(s+t, 1.45, .81, 2.32, GLASS, .61)
            m.light(*face.xy(s, 1.1), 3.24, 6.85, "ffd391")
        for i, t in enumerate((-3.76, 0, 3.76)):
            if m.detail:
                face.panel(s+t, 5.12, 1.49, 28.1, RECESS, .06)
            for f in range(8):
                z = 5.84+f*3.73
                lit = (j*5+i*11+f*7+i*f)%23 < 3
                if m.detail or lit:
                    face.panel(s+t, z, .88, 1.43, warm("918879") if lit else GLASS, .14)
                if m.detail:
                    face.panel(s+t, z-.16, 1.02, .13, EDGE, .19)
                    face.panel(s+t, z+.96, .92, .085, DARK, .19)
        for u in (-4.96, -2.44, -1.16, 1.16, 2.44, 4.96):
            face.box(s+u, 1.42, .63, .59, 35.32, EDGE, .1)
        if m.detail:
            for u in (-3.76, -1.88, 0, 1.88, 3.76):
                face.box(s+u, 35.47, .93, .79, 1.31, SILL, .08)
                face.box(s+u, 35.32, .61, .87, .56, LIMESTONE, .11)


def carillon(m):
    # Set the bells well inside the louvres. A few silhouettes read at street level.
    panel_box(m, 36.57, 11.93, 11.8, .58, SILL, DARK)
    panel_box(m, 37.15, 7.69, 7.69, 13.49, glass("26323b"))
    for j, face in enumerate(m.walls(rectangle(0, 0, 11.68, 11.52))):
        s = face.length/2
        for u in (-5.28, -3.06, -1.02, 1.02, 3.06, 5.28):
            outside = abs(u) > 5
            height = 11.37 if outside else 16.73
            face.box(s+u, 36.57, .82 if outside else .7, 1.41, height, LIMESTONE, -.33)
            if m.detail:
                face.panel(s+u, 36.67, .17, height-.25, EDGE, .44)
                face.box(s+u, 36.57+height, .56, 1.12, .78, EDGE, -.41)
        if m.detail:
            for t in (-4.16, -2.04, 0, 2.04, 4.16):
                for z in (39.14, 46.5):
                    x, y = face.xy(s+t, -1.44)
                    m.column(x, y, z, .53, .94, BRONZE, 8, .28)
                    m.column(x, y, z, .59, .14, BRONZE, 8)
                face.panel(s+t, 49.61, 1.11, 2.85, GLASS, -.67)
            for z in (40.46, 47.66):
                face.box(s, z, 10.73, .23, .23, DARK, -1.24)
        clock(m, face)
        m.light(*face.xy(s, .9), 42.57, 9.13, "ffcf8d")
        m.light(*face.xy(s, .9), 32.18, 7.33, "ffdaa3")
    panel_box(m, 48.21, 10.13, 10.13, 5.14, RECESS, SILL)
    panel_box(m, 53.35, 10.46, 10.46, 1.31, LIMESTONE, EDGE)
    panel_box(m, 54.66, 10.86, 10.86, .59, SILL, COPPER)
    eaves = rectangle(0, 0, 11.03, 10.96)
    m.prism(eaves, 55.25, 58.56, COPPER, roof=rectangle(0, 0, .45, .45))
    if m.detail:
        for x, y in eaves:
            m.wire((x, y, 55.26), (0, 0, 58.73), .087, metal("91a69a"))
        m.column(0, 0, 58.56, .21, .22, BRONZE, 6)


def build(m):
    shaft(m)
    carillon(m)
