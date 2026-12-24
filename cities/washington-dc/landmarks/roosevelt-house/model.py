"""1215 19th Street NW, the paired gray house and its pale southern half."""
from art import ashlar, brick, glass, metal, shingle, warm, washed
from architecture import steps
from details import doric, pediment, shrub

PLACE = dict(
    name='Theodore Roosevelt House',
    at=[-77.043216, 38.9062464],
    angle=0,
    group='building',
    order=210,
    detail=62,
    replace=[[0, 0, 4, 4]],
    view=[-1.5, 0.3, 6.5, 19.9, 40, 128],
)

gray = brick("a69d94")
gray_trim = "c9c1b6"
white = "e9e4d8"
cream = ashlar("ddd0ba")
cream_trim = "ebe1cf"
slate = shingle("71808c")
pale_roof = "aaa9a2"
flat = "aaa69e"
dark = glass("4a5860")
lamp = warm("766850")
BASE = -2.2


def east(y):
    """The shared east wall leans very slightly against the grid."""
    return 4.22-.0108*y


def west(m, x, north, south):
    return m.wall((x, north), (x, south))


def opening(w, s, z, width, h, on=False, arch=False, trim=white, lights=1):
    """One framed sash. The occupied rooms match at both scales."""
    pane = lamp if on else dark
    if arch:
        n = 8 if w.model.detail else 4
        w.arch(s, z-.1, width+.32, h+.26, trim, .05, n)
        w.arch(s, z, width, h, pane, .1, n)
    else:
        w.panel(s, z-.1, width+.32, h+.26, trim, .05)
        w.panel(s, z, width, h, pane, .1)
    if w.model.detail:
        for k in range(1, lights):
            w.panel(s+width*(k/lights-.5), z, .13, h-(width/2 if arch else 0), trim, .14)
        w.panel(s, z+h*.5, width, .07, trim, .13)
        w.box(s, z-.2, width+.46, .22, .13, trim, .11)


def band(w, z, h, depth, tint, extra=0):
    w.box(w.length/2, z, w.length+extra, depth, h, tint, depth/2)


def cornice(w, z, tint, shade):
    """Two projecting courses above a row of small dentils."""
    band(w, z, .22, .13, tint, .2)
    band(w, z+.42, .24, .4, tint, .7)
    if w.model.detail:
        n = max(2, round(w.length/.34))
        for i in range(n):
            w.panel(w.length*(i+.5)/n, z+.24, .17, .17, shade, .08)


def pavilion(m, x, back, north, south, top, wall):
    ring = [(back, north), (x, north), (x, south), (back, south)]
    m.prism(ring, BASE, top, wall, flat)
    return m.walls(ring)[:3]


def condenser(m, x, y, z):
    m.box(x, y, z, .82, .82, .8, "c6c8c3", bottom=False)
    if m.detail:
        m.column(x, y, z+.8, .31, .05, "4b555a", 8)


def gray_house(m):
    n, s = 15.25, 1.57
    ring = [(-3.65, s), (east(s), s), (east(n), n), (-3.65, n)]
    m.prism(ring, BASE, 10.62, gray, cap=False)
    # Slate on the two street sides, straight party walls on the others.
    roof = [(-2.35, s), (east(s), s), (east(n), n-1.25), (-2.35, n-1.25)]
    for i, tint in enumerate((gray, gray, slate, slate)):
        a, b = ring[i], ring[(i+1) % 4]
        c, d = roof[(i+1) % 4], roof[i]
        m.quad((*a, 10.62), (*b, 10.62), (*c, 13.5), (*d, 13.5), tint)
    m.cap(roof, 13.5, flat)
    m.beam((-3.6, s+.1, 10.75), (-2.33, s+.1, 13.6), .13, white, 4)
    m.beam((-2.33, s+.1, 13.56), (-2.33, n-1.25, 13.56), .1, white, 4)
    m.beam((-2.33, n-1.25, 13.56), (east(n), n-1.25, 13.56), .1, white, 4)

    centre = west(m, -3.65, 10.13, 6.61)
    c = centre.length/2
    opening(centre, c, 6.95, 1.12, 2.3, arch=True)
    cornice(centre, 9.96, gray_trim, "827a72")
    band(centre, 6.0, .16, .1, gray_trim)
    # Double dormer over the entrance.
    centre.box(c, 10.75, 2.1, 1.3, 1.92, white, -.45, top=slate)
    centre.box(c, 12.67, 2.45, 1.55, .2, white, -.42)
    for k in (-.44, .44):
        opening(centre, c+k, 11.1, .62, 1.3, on=k > 0, trim=white)
        # The sash belongs to the dormer cheek, just beyond the wall plane.
        centre.panel(c+k, 11.1, .62, 1.3, lamp if k > 0 else dark, .23)

    for j, (north, south) in enumerate(((14.1, 10.13), (6.61, 2.59))):
        faces = pavilion(m, -4.87, -3.6, north, south, 10.62, gray)
        front = faces[1]
        c = front.length/2
        opening(front, c, 2.25, 2.55, 2.45, on=j == 1, lights=3)
        for k in (-.92, .92):
            opening(front, c+k, 6.95, .92, 2.3, on=j == 0 and k > 0, arch=True)
            opening(front, c+k, .15, .85, .85)
        for w in faces:
            band(w, 1.48, .18, .13, gray_trim)
            band(w, 5.42, .14, .1, gray_trim)
            band(w, 6.0, .16, .1, gray_trim)
            cornice(w, 9.96, gray_trim, "827a72")
        # A shallow attic front carries the triangular gable.
        front.box(c, 10.62, 2.75, 1.9, 1.35, gray, -1.05, top=False)
        if m.detail:
            front.arch(c, 10.72, 1.05, .68, "746e68", -.06, 8)
            for k in (-1.2, 1.2):
                front.box(c+k, 10.62, .34, .16, 1.32, gray_trim, -.06)
        pediment(front, c, 12.12, 3.35, 1.08, gray, gray_trim, -.02)
        for sign in (-1, 1):
            u = c+sign*1.72
            a, b = front.pt(u, 12.1, .15), front.pt(u, 12.1, -2.6)
            p, q = front.pt(c, 13.24, .15), front.pt(c, 13.24, -2.6)
            m.quad(*((a, p, q, b) if sign < 0 else (p, a, b, q)), slate)

    side = m.wall((east(n), n), (-3.65, n))
    for z, h, on in ((2.25, 2.4, False), (6.95, 2.25, True)):
        opening(side, 1.85, z, 1.25, h, on=on, arch=z > 6)
    opening(side, 1.85, .15, .9, .85)
    for z in (1.48, 6.0):
        band(side, z, .16, .11, gray_trim)
    cornice(side, 9.96, gray_trim, "827a72")
    side.box(1.85, 10.75, 1.45, 1.2, 1.9, white, -.45, top=slate)
    side.panel(1.85, 11.1, .88, 1.3, dark, .19)
    # Broad chimney on Jefferson Place, taller than the slate roof.
    m.box(-1.47, 15.55, BASE, 2.9, 1.18, 18.35, gray, top=flat)
    m.box(-1.47, 15.55, 15.75, 3.12, 1.38, .22, gray_trim)
    m.box(-1.47, 15.55, 16.15, 3.18, 1.42, .3, gray_trim)
    if m.detail:
        for x in (-2.2, -.74):
            m.box(x, 15.55, 16.45, .8, .62, .04, "4a4744")

    for x, y in ((1.2, 12.7), (2.6, 12.7), (1.2, 11.2), (3.1, 11.2),
                 (3.1, 9.8), (1.5, 3.3), (2.5, 3.3), (3.5, 3.3)):
        condenser(m, x, y, 13.5)
    m.box(2.8, 5.7, 13.5, 1.25, 1.9, 1.0, "9da4a4", bottom=False)


def porch(m):
    w = west(m, -3.65, 10.13, 6.61)
    c = w.length/2
    w.box(c, BASE, 3.5, 1.9, 1.5-BASE, gray_trim, .95)
    w.arch(c, 1.5, 2.15, 3.15, white, .06, 10 if m.detail else 5)
    w.arch(c, 1.55, 1.8, 2.92, lamp, .1, 10 if m.detail else 5)
    w.box(c, 1.5, 1.8, .12, 2.02, white, .13)
    if m.detail:
        w.panel(c, 1.58, 1.0, 1.86, "d6d1c6", .22)
        for k in (-.68, .68):
            w.panel(c+k, 2.05, .24, 1.3, dark, .22)
    for k in (-1.12, 1.12):
        doric(m, *w.xy(c+k, 1.62), 1.5, 3.42, .19, white, white)
    w.box(c, 4.92, 4.05, 1.96, .55, gray_trim, .98)
    w.box(c, 5.47, 4.35, 2.12, .17, white, 1.06, top="9b9992")
    steps(w, c, 1.5, 2.05, 1.95, 1.5, "bdb6aa", count=7, out=1.9, base=BASE)
    if m.detail:
        for k in (-1.0, 1.0):
            m.rail([w.pt(c+k, 2.4, 1.95), w.pt(c+k, .95, 3.8)], .035, "30363a", 4)
            for d, z in ((1.95, 1.4), (3.8, 0)):
                m.beam(w.pt(c+k, z, d), w.pt(c+k, z+1, d), .035, "30363a", 4)
    m.light(*w.xy(c, 1.2), 4.3, 3.4, "ffc37c", m.detail)


def link(m):
    n, s = 1.57, -.72
    ring = [(-2.48, s), (east(s), s), (east(n), n), (-2.48, n)]
    m.prism(ring, BASE, 11.0, cream, "a7a79f")
    w = west(m, -2.48, n, s)
    c = w.length/2
    # Low garden entrance, arched room, broad window and roof studio.
    w.panel(c, -.05, 1.35, 2.2, "a8683a", .06)
    if m.detail:
        w.panel(c, .2, .78, 1.6, dark, .1)
    w.box(c, 2.28, 1.95, .85, .13, metal("475158"), .42)
    opening(w, c, 3.1, 1.32, 2.65, arch=True)
    opening(w, c, 6.55, 1.85, 1.9, on=True, lights=3)
    opening(w, c, 9.25, 1.9, 1.3, lights=3)
    band(w, 6.05, .17, .12, cream_trim)
    band(w, 10.78, .22, .24, cream_trim)
    a, b = w.pt(0, 11.0), w.pt(w.length, 11.0)
    p, q = w.pt(w.length, 12.35, -1.65), w.pt(0, 12.35, -1.65)
    m.quad(a, b, p, q, pale_roof)
    m.quad(q, p, w.pt(w.length, 11, -1.65), w.pt(0, 11, -1.65), cream)
    condenser(m, 1.1, .45, 11)
    m.box(2.9, .45, 11, 1.55, .85, .9, "aebab5", bottom=False)


def pale_house(m):
    n, s = -.72, -13.5
    ring = [(-3.56, s), (east(s), s), (east(n), n), (-3.56, n)]
    m.prism(ring, BASE, 10.62, cream, cap=False)
    roof = [(-2.2, s+1.1), (east(s), s+1.1), (east(n), n), (-2.2, n)]
    for i, tint in enumerate((pale_roof, cream, cream, pale_roof)):
        a, b = ring[i], ring[(i+1) % 4]
        c, d = roof[(i+1) % 4], roof[i]
        m.quad((*a, 10.62), (*b, 10.62), (*c, 13.2), (*d, 13.2), tint)
    m.cap(roof, 13.2, "b9b2a5")

    centre = west(m, -3.56, -5.83, -8.49)
    c = centre.length/2
    opening(centre, c, 2.5, 1.35, 2.75, arch=True, trim=cream_trim)
    opening(centre, c, 6.8, 1.45, 2.05, trim=cream_trim, lights=2)
    opening(centre, c, .1, 1.1, .95, trim=cream_trim)
    band(centre, 6.0, .17, .12, cream_trim)
    cornice(centre, 9.96, cream_trim, "b3a792")
    for j, (north, south) in enumerate(((-1.85, -5.83), (-8.49, -12.46))):
        faces = pavilion(m, -4.85, -3.5, north, south, 10.62, cream)
        front = faces[1]
        c = front.length/2
        opening(front, c, 2.5, 1.85, 2.8, on=j == 1, arch=True, trim=cream_trim, lights=2)
        for k in (-.92, .92):
            opening(front, c+k, 6.8, .98, 2.05, on=j == 0 and k < 0, trim=cream_trim)
            opening(front, c+k, .1, .9, .95, trim=cream_trim)
        for w in faces:
            band(w, 1.5, .18, .13, cream_trim)
            band(w, 6.0, .17, .12, cream_trim)
            cornice(w, 9.96, cream_trim, "b3a792")
        # Plain attic blocks, without the pointed gables of the gray house.
        front.box(c, 10.62, 2.7, 1.95, 1.62, cream, -1.12)
        front.box(c, 12.24, 2.95, 2.1, .2, cream_trim, -1.08, top="bcb5a7")
        front.panel(c, 10.98, 1.55, .82, dark, -.11)

    # The last narrow bay stops below the terrace beside the alley.
    low = [(-3.51, -15.45), (east(-15.4), -15.4), (east(s), s), (-3.55, s)]
    m.prism(low, BASE, 10.3, cream, "bcb29f")
    alley, _, _, end = m.walls(low)
    for w in (alley, end):
        band(w, 6.0, .17, .1, cream_trim)
        band(w, 10.1, .3, .16, cream_trim, .2)
    for j, z in enumerate((2.5, 6.8)):
        for k, x in enumerate((1.7, 4.0, 6.3)):
            opening(alley, x, z, 1.05, 2.0, on=j == 1 and k == 1, trim=cream_trim)
        opening(end, 1.0, z, .8, 2.0, trim=cream_trim)

    # Terrace: open railing, pitched stair enclosure and grouped fan units.
    edge = [(-2.05, n-.1, 14.15), (-2.05, s+1.25, 14.15), (east(s)-.12, s+1.25, 14.15)]
    m.rail(edge, .045, "646a6b", 4)
    if m.detail:
        m.rail([(x, y, 13.7) for x, y, _ in edge], .025, "646a6b", 4)
        for i in range(9):
            y = n-.1+(s+1.35-n)*i/8
            m.beam((-2.05, y, 13.2), (-2.05, y, 14.15), .035, "646a6b", 4)
        for i in range(1, 5):
            x = -2.05+(east(s)+1.93)*i/4
            m.beam((x, s+1.25, 13.2), (x, s+1.25, 14.15), .035, "646a6b", 4)
    e = east(-3.5)
    shed = [(1.75, -5.65), (e, -5.65), (e, -1.55), (1.75, -1.55)]
    m.sides(shed, 13.2, shed, 15.05, "bfc0ba")
    m.quad((1.65, -5.75, 15.05), (e, -5.75, 15.75), (e, -1.45, 15.75), (1.65, -1.45, 15.05), "92999a")
    m.tri((1.75, -5.65, 15.05), (e, -5.65, 15.05), (e, -5.65, 15.75), "bfc0ba")
    m.tri((e, -1.55, 15.05), (1.75, -1.55, 15.05), (e, -1.55, 15.75), "bfc0ba")
    m.quad((e, -5.65, 15.05), (e, -1.55, 15.05), (e, -1.55, 15.75), (e, -5.65, 15.75), "bfc0ba")
    if m.detail:
        m.wall((1.75, -1.55), (1.75, -5.65)).panel(2.05, 13.25, .95, 1.72, dark, .05)
    for x, y in ((.4, -9.5), (1.6, -9.5), (2.8, -9.5), (2.8, -10.5),
                 (.6, -11.5), (1.7, -11.5), (2.8, -11.5)):
        condenser(m, x, y, 13.2)


def build(m):
    gray_house(m)
    porch(m)
    link(m)
    pale_house(m)
    for y, r in ((10.75, .85), (5.95, .85)):
        shrub(m, -6.05, y, 0, r, "4a6f45", 9 if m.detail else 6)
