"""Candler Library · Emory University, Atlanta.

+X runs southeast along the building, +Y northeast away from the quadrangle.
Roof planes, eaves, wing, link and rooftop units are fitted to USGS lidar.
"""
from art import ashlar, clay, glass, lit_stone, metal, lit, window
from details import archway

PLACE = {'name': 'Candler Library',
 'at': [-84.3235806, 33.7912641],
 'angle': -54.05,
 'group': 'attraction',
 'view': [0, 0, 6, 19.0, 54, 34],
 'detail': 70,
 'replace': [],
 'anchor': [0, 0, 18.4]}

MARBLE = ashlar("dcdcdb")
PALE = "eae9e5"
PINK = "d3a08e"
STUCCO = "ccb59c"
TILE = clay("b0664e")
TIMBER = "54453c"
BRONZE = metal("5d4a35")
DARK = glass("3b4c59")
LIT = window("64645c")
BASE = -3.2
EAVE = 12.76
FLAT = 16.76


def occupied(face, floor, bay):
    """A stable scatter of occupied rooms, shared by both detail levels."""
    return (face*7+floor*5+bay*11+bay*bay*3+floor*bay) % 13 < 4


def pane(w, s, z, width, h, on, out=.05):
    m = w.model
    fill = LIT if on else DARK
    if not m.detail:
        w.panel(s, z, width, h, fill, out)
        return
    w.panel(s, z-.1, width+.24, h+.2, PALE, out)
    w.panel(s, z, width, h, fill, out+.04)
    w.panel(s, z, .06, h, PALE, out+.07)
    rows = 5 if h > 3 else 3
    for i in range(1, rows):
        w.panel(s, z+h*i/rows-.03, width, .06, PALE, out+.08)
    w.box(s, z-.22, width+.42, .22, .13, PALE, out+.05)


def lunette(w, s, z, width, h, on, out=.06):
    """Round-headed window with a fan of glazing bars."""
    m = w.model
    if m.detail:
        w.arch(s, z-.12, width+.34, h+.29, PALE, out, 12)
    w.arch(s, z, width, h, LIT if on else DARK, out+.04, 12 if m.detail else 6)
    if not m.detail:
        return
    spring = z+h-width/2
    if spring-z > .5:
        for k in (-1, 0, 1):
            w.panel(s+k*width*.25, z, .075, spring-z, PALE, out+.075)
        for k in (1, 2) if spring-z > 1.5 else ():
            w.panel(s, z+(spring-z)*k/3, width, .065, PALE, out+.085)
    w.panel(s, spring-.05, width, .11, PALE, out+.09)
    archway(w, s, spring, width*.24, .08, .02, PALE, PALE, out+.09, 8)
    for x, y in ((-.7, .7), (0, 1), (.7, .7)):
        a, b = width*.27, width*.49
        m.beam(w.pt(s+a*x, spring+a*y, out+.08), w.pt(s+b*x, spring+b*y, out+.08), .04, PALE, 3)


def brackets(w, z, reach, gap=1.25):
    n = max(2, round(w.length/gap))
    for j in range(n):
        w.box((j+.5)*w.length/n, z-.24, .16, reach, .24, TIMBER, reach/2)


def courses(w, belt=True):
    """Plaster basement, projecting plinth course and the pink attic band."""
    s, n = w.length/2, w.length
    w.panel(s, BASE, n, 2-BASE, STUCCO, .03)
    w.box(s, 2, n+.12, .24, .34, PALE, .06)
    if belt:
        w.panel(s, 9.86, n, .34, PINK, .04)
        if w.model.detail:
            w.box(s, 3.0, n+.08, .16, .16, PALE, .04)
            w.box(s, 12.2, n+.1, .2, .22, PALE, .05)


def wing(w, face, spots, blanks=()):
    """Four rows of sash windows in the paired rhythm of the quad front."""
    courses(w)
    for j, s in enumerate(spots):
        for f, (z, h) in enumerate(((.42, 1.25), (3.62, 1.85), (6.82, 1.85), (10.42, 1.25))):
            pane(w, s, z, 1.12, h, occupied(face, f, j))
    for s in blanks:
        w.panel(s, 10.6, 1.35, .82, PINK, .05)


def ledge(m, ring, z, thick=.3):
    m.prism(ring, z-thick, z, TIMBER, cap=TILE)
    m.cap(ring[::-1], z-thick, TIMBER)


def main_roof(m):
    ledge(m, [(-27.75, -13.25), (-8.1, -13.25), (-8.1, -16.5), (8.1, -16.5),
              (8.1, -13.25), (27.75, -13.25), (27.75, 14.1), (17.7, 14.1),
              (17.7, 13.2), (-17.7, 13.2), (-17.7, 14.1), (-27.75, 14.1)], EAVE)
    low = [(-27.06, -12.54), (27.06, -12.54), (27.06, 12.54), (-27.06, 12.54)]
    top = [(-19.03, -4.52), (19.03, -4.52), (19.03, 4.52), (-19.03, 4.52)]
    m.sides(low, EAVE, top, FLAT, TILE)
    m.cap(top, FLAT, "e5e4df")
    if m.detail:
        for a, b in zip(top, top[1:]+top[:1]):
            m.beam((*a, FLAT), (*b, FLAT), .13, "99543f", 5)
        for a, b in zip(low, top):
            if a[1] > 0:
                k = 1 if a[0] > 0 else -1
                m.beam((k*27.06, 13.45, EAVE), (k*21.41, 6.9, 15.6), .13, "99543f", 5)
                a, z = (k*21.41, 6.9), 15.6
            else:
                z = EAVE
            m.beam((*a, z), (*b, FLAT), .13, "99543f", 5)
    # The two ends of the northeast slope flare over shallow corner bays.
    for k in (-1, 1):
        inner, outer = (k*17.95, 13.45, EAVE), (k*27.06, 13.45, EAVE)
        high, hipped = (k*17.95, 6.9, 15.6), (k*21.41, 6.9, 15.6)
        old, side = (k*27.06, 12.54, EAVE), (k*17.95, 12.54, EAVE)
        faces = [(outer, inner, high), (outer, high, hipped), (inner, side, high), (old, outer, hipped)]
        for a, b, c in faces:
            m.tri(*((a, b, c) if k > 0 else (b, a, c)), TILE)
    # Entrance pavilion: a lower ridge returns into the main southwest slope.
    a, b = (-7.4, -15.85, EAVE), (7.4, -15.85, EAVE)
    c, d = (.95, -9.35, 16.0), (-.95, -9.35, 16.0)
    m.tri(a, b, c, TILE)
    m.tri(a, c, d, TILE)
    m.quad(b, (7.4, -12.54, EAVE), (.95, -6.05, 16.0), c, TILE)
    m.quad((-7.4, -12.54, EAVE), a, d, (-.95, -6.05, 16.0), TILE)
    m.quad(d, c, (.95, -6.05, 16.0), (-.95, -6.05, 16.0), TILE)
    # Rooftop equipment on the membrane roof.
    m.box(-.25, -3.25, FLAT, 7.7, 1.7, 1.19, "b9bdbc", top="cdd0ce", bottom=False)
    m.box(-11.9, 3.35, FLAT, 1.4, 1.3, .88, "c9ccca", bottom=False)
    if m.detail:
        for i in range(8):
            m.box(-3.6+i*.957, -4.13, FLAT+.22, .62, .06, .7, "7f8788")


def entrance(m):
    """Marble frontispiece: tall arch, paired pilasters and a blank tablet."""
    w = m.wall((-6.95, -15.2), (6.95, -15.2))
    c = w.length/2
    w.box(c, BASE, 14.3, .5, 2.55-BASE, PALE, .1)
    w.box(c, 9.86, 14.1, .3, .36, PINK, .08)
    w.box(c, 12.2, 14.1, .3, .24, PALE, .1)
    for x in (-6.15, -3.65, 3.65, 6.15):
        w.box(c+x, 2.55, 1.15, .34, 7.31, PALE, .1)
        w.panel(c+x, 10.55, .72, 1.3, PINK, .06)
        if m.detail:
            w.box(c+x, 2.55, 1.38, .46, .3, PALE, .12)
            w.box(c+x, 9.5, 1.36, .46, .3, PALE, .12)
    for i, x in enumerate((-4.9, 4.9)):
        pane(w, c+x, 4.5, .95, 4.5, True)
        pane(w, c+x, 10.55, 1.05, 1.3, i == 0)
    w.box(c, 10.5, 5.4, .12, 1.4, PALE, .06)
    if m.detail:
        w.panel(c, 10.68, 4.9, 1.04, MARBLE, .14)
    # Arch surround, shaded reveal, lunette and bronze doors.
    w.arch(c, 1.06, 4.5, 7.95, "c8c9c9", .37, 14 if m.detail else 8)
    for x in (-2.52, 2.52):
        w.box(c+x, 1.06, .55, .62, 5.7, PALE, .3)
    archway(w, c, 6.76, 2.25, .54, .4, PALE, PALE, .6, 16 if m.detail else 8)
    if m.detail:
        w.box(c, 8.95, .52, .5, .8, PALE, .5)
    lunette(w, c, 6.2, 3.1, 2.25, True, .4)
    w.box(c, 5.82, 3.8, .55, .24, PALE, .5)
    w.panel(c, 1.06, 2.75, 4.1, PALE, .42)
    w.panel(c, 1.06, 2.15, 3.75, BRONZE, .47)
    w.panel(c, 4.02, 1.85, .55, LIT, .51)
    if m.detail:
        for x in (-.51, .51):
            w.panel(c+x, 2.25, .62, 1.25, LIT, .51)
            w.panel(c+x, 1.35, .62, .65, "7a6244", .51)
        w.panel(c, 1.06, .07, 2.85, "2e2822", .52)
    # Six broad marble risers down to the quadrangle walk.
    n = 6 if m.detail else 3
    for j in range(n):
        y = -15.45-1.15-1.9*(j/(n-1))
        top = 1.06-(j/n)*1.0
        width = 8.4+2.6*j/(n-1)
        m.box(0, (y-15.45)/2, BASE, width, -15.45-y, top-BASE, PALE, bottom=False)
    for x in (-3.75, 3.75):
        m.box(x, -16.15, BASE, 1.2, 1.2, 1.3-BASE, MARBLE, top=PALE, bottom=False)
        m.column(x, -16.15, 1.3, .27, .35, "2c302e", 8, .15)
        m.column(x, -16.15, 1.65, .13, 2.0, "2c302e", 6, .09)
        m.column(x, -16.15, 3.65, .2, .28, lit("ffe2ae"), 8, .3)
        m.light(x, -16.15, 3.9, 5, "ffc37b", True)
    m.light(0, -16.9, 3.4, 6, "ffc37b")


def northeast_wing(m):
    """The single-storey 2003 addition, its hipped roof and raised doorway."""
    x0, x1, y1 = -17.8, 18.55, 25.1
    m.prism([(-18.4, 11.9), (18.4, 11.9), (18.4, 12.9), (x1, 12.9), (x1, y1), (x0, y1),
             (x0, 12.9), (-18.4, 12.9)], BASE, 6.7, MARBLE, cap="d9d2c2")
    out = [(-18.68, 15.9), (19.42, 15.9), (19.42, 26.0), (-18.68, 26.0)]
    ledge(m, out, 6.96, .28)
    p, q = (-12.73, 19.72, 9.52), (13.47, 19.72, 9.52)
    a, b = (-16.6, 15.92, 7.62), (17.34, 15.92, 7.62)
    c, d = (18.57, 25.02, 6.96), (-17.83, 25.02, 6.96)
    e, f = (18.57, 15.92, 6.96), (-17.83, 15.92, 6.96)
    m.quad(c, d, p, q, TILE)
    m.quad(a, b, q, p, TILE)
    m.quad(e, c, q, b, TILE)
    m.quad(d, f, a, p, TILE)
    m.quad(f, e, b, a, "d9d2c2")
    if m.detail:
        for u, v in ((p, q), (p, d), (q, c), (p, a), (q, b)):
            m.beam(u, v, .12, "99543f", 5)
    faces = [m.wall((x1, y1), (x0, y1)), m.wall((x1, 14.4), (x1, y1)), m.wall((x0, y1), (x0, 14.4))]
    for k, w in enumerate(faces):
        s, n = w.length/2, w.length
        w.panel(s, BASE, n, 1.45-BASE, STUCCO, .03)
        w.box(s, 1.45, n+.12, .24, .3, PALE, .06)
        if m.detail:
            w.box(s, 2.75, n+.08, .16, .16, PALE, .04)
            brackets(w if k == 0 else m.wall(*(((x1, 16.1), (x1, y1)) if k == 1 else ((x0, y1), (x0, 16.1)))), 6.68, .78)
        spots = [w.length/2+.375*(1 if k == 0 else 0)+g*(5.35+i*4.3+h) for g in (-1, 1)
                 for i in range(3) for h in (0, 1.75)] if k == 0 else [1.9, 3.65, 7.05, 8.8]
        for j, u in enumerate(spots):
            pane(w, u, 3.42, 1.1, 2.0, occupied(4+k, 1, j))
            if j % 2 == 0:
                pane(w, u, .2, .95, .85, occupied(4+k, 0, j))
    # Portal block, blank parapet, side piers and pink marble reveal.
    m.box(0, 25.9, BASE, 6.8, 1.6, 6.35-BASE, MARBLE, bottom=False)
    m.box(0, 25.75, 6.35, 7.1, 2.1, .3, "dcb9a8")
    m.box(0, 25.75, 6.65, 6.7, 1.75, 1.12, MARBLE)
    m.box(0, 25.75, 7.77, 7.0, 2.05, .2, PALE)
    f = m.wall((3.4, 26.7), (-3.4, 26.7))
    f.panel(3.4, 2.65, 3.9, 3.25, PINK, .04)
    f.panel(3.4, 2.65, 2.9, 2.75, BRONZE, .08)
    for x in (-1.2, -.46, .46, 1.2):
        f.panel(3.4+x, 3.3 if abs(x) < 1 else 2.8, .62 if abs(x) < 1 else .34, 1.35, LIT, .12)
    f.panel(3.4, 4.85, 2.65, .38, LIT, .12)
    for x in (-2.25, 2.25):
        f.box(3.4+x, 2.65, .55, .5, 3.7, PALE, .2)
        f.panel(3.4+x*1.27, 2.95, .3, 2.9, "59646b", .05)
    if m.detail:
        f.box(3.4, 7.0, 3.1, .1, .5, PALE, .0)
    n = 13 if m.detail else 5
    for j in range(n):
        y = 27.3+3.5*(j+1)/n
        m.box(0, (26.7+y)/2, BASE, 4.9, y-26.7, 2.65-2.55*j/n-BASE, PALE, bottom=False)
    for x in (-2.95, 2.95):
        m.box(x, 27.95, BASE, 1.05, 2.5, 3.3-BASE, MARBLE, bottom=False)
        m.box(x, 27.95, 3.3, 1.25, 2.7, .18, PALE)
        m.box(x, 29.75, BASE, 1.05, 1.1, 1.45-BASE, MARBLE, top=PALE, bottom=False)
        m.column(x, 28.4, 3.48, .33, .3, "2c302e", 8, .2)
        m.column(x, 28.4, 3.78, .17, .65, "2c302e", 7, .24)
        m.dome(x, 28.4, 4.65, .29, .29, lit("ffe5b8"), 10, 3)
        m.column(x, 28.4, 4.4, .17, .25, lit("ffe5b8"), 10, .29, cap=False)
        m.light(x, 28.4, 4.7, 5, "ffc37b", True)
    if m.detail:
        for x in (-2.3, 0, 2.3):
            m.beam((x, 27.2, 3.6), (x, 30.7, 1.05), .035, "3b3d3c", 4)
            for y, z in ((27.2, 2.6), (30.7, .1)):
                m.beam((x, y, z), (x, y, z+.98), .035, "3b3d3c", 4)


def link(m):
    """Enclosed crossing toward the neighbouring library, open underneath."""
    x0, x1, y0, y1 = 26.55, 45.0, -2.8, 3.8
    mid, y, n, d = (x0+x1)/2, (y0+y1)/2, x1-x0, y1-y0
    m.box(mid, y, 4.25, n, d, 5.03, "d5d3cd", top="b9b9b5")
    for w in (m.wall((x0, y0), (x1, y0)), m.wall((x1, y1), (x0, y1))):
        w.panel(w.length/2, 5.75, 15.2, 2.35, glass("2f3b44"), .05)
        w.box(w.length/2, 9.28, n, .34, .38, PALE, -.17)
        for j in range(7):
            s = w.length/2+(j-3)*15.2/6.0
            if m.detail:
                w.box(s, 5.75, .14, .12, 2.35, "626b70", .08)
        for j in (1, 4):
            w.panel(w.length/2+(j-2.5)*15.2/6, 5.95, 2.1, 1.95, LIT, .07)
        if m.detail:
            w.box(w.length/2, 5.45, n, .16, .22, PALE, .04)
    for x in (32.4, 40.6):
        for k in (y0+.6, y1-.6):
            m.box(x, k, BASE, 1.15, 1.0, 4.25-BASE, "d5d3cd", top=False, bottom=False)


def build(m):
    body = [(-26.55, -12.05), (-6.95, -12.05), (-6.95, -15.2), (6.95, -15.2),
            (6.95, -12.05), (26.55, -12.05), (26.55, 12.9), (18.4, 12.9),
            (18.4, 11.9), (-18.4, 11.9), (-18.4, 12.9), (-26.55, 12.9)]
    m.prism(body, BASE, EAVE-.3, MARBLE, cap=False)
    walls = m.walls(body)
    main_roof(m)
    # Next to the pavilion: one window, then three pairs, mirrored.
    rhythm = [1.45, 5.0, 6.75, 10.3, 12.05, 15.6, 17.35]
    panels = [3.2, 8.5, 13.8]
    wing(walls[4], 0, rhythm, panels)
    n = walls[0].length
    wing(walls[0], 1, [n-s for s in rhythm], [n-s for s in panels])
    wing(walls[11], 2, [3.0, 4.75, 11.6, 13.35, 20.2, 21.95], [8.2, 16.8])
    # The link covers the middle of the southeast end.
    wing(walls[5], 3, [2.8, 4.55, 20.4, 22.15])
    for k in (6, 10):
        w = walls[k]
        courses(w)
        for j, s in enumerate((w.length/2-.95, w.length/2+.95)):
            for i, (z, h) in enumerate(((3.62, 1.85), (6.95, 1.85), (10.42, 1.25))):
                pane(w, s, z, 1.05, h, occupied(k, i, j))
        for s in (1.2, w.length-1.2):
            w.panel(s, 10.6, .8, .82, PINK, .05)
    # Tall reading-room windows look over the lower northeast wing.
    w = walls[8]
    for j in range(7):
        lunette(w, w.length/2+(j-3)*5.05, 7.25, 2.5, 4.1, j in (1, 2, 5))
    w.panel(w.length/2, 11.75, w.length, .3, PINK, .04)
    for x in (-1, 1):
        r = walls[1] if x < 0 else walls[3]
        courses(r)
    if m.detail:
        for k, w in enumerate(walls):
            if w.length > 5:
                brackets(w, EAVE-.3, 1.15 if k != 2 else 1.25)
        for j in range(6):
            s = walls[8].length/2+(j-2.5)*5.05
            if j % 2 == 0:
                walls[8].box(s, 6.7, .13, .13, 5.6, TIMBER, .1)
    entrance(m)
    northeast_wing(m)
    link(m)
