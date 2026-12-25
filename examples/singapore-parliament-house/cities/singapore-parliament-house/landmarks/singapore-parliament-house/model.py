"""Parliament House, Singapore. Three granite blocks and the restored Block C.

Local -Y is the ceremonial front (north-west). +X runs toward the river.
"""
from math import cos, pi, sin
from art import ashlar, glass, metal, pavers, rectangle, warm, washed, water

PLACE = dict(
    name="Parliament House", at=[103.850438, 1.2891455], angle=-125.5,
    group="attraction", view=[4, 8, 9, 17.75, 56, 158], detail=150,
    replace=[
        [[-57, -9], [-24, -9], [-24, -15], [24, -15], [24, -9], [59, -9], [59, 10], [-57, 10]],
        [[28.2, 10], [58.6, 10], [58.6, 58.6], [28.2, 58.6]],
        [[-52.4, 35.5], [15.9, 35.5], [15.9, 60.1], [-52.4, 60.1]],
        [[-47.5, 10], [-29, 10], [-29, 35.5], [-47.5, 35.5]],
        [[32, 58.6], [49.7, 58.6], [49.7, 72.3], [32, 72.3]],
        [[58.6, 31.7], [71.7, 31.7], [71.7, 53.3], [58.6, 53.3]],
    ],
    lot=dict(
        ground=[[-58.2, -12], [-46, -29], [-26, -41], [-12, -46], [12, -46], [26, -41],
                [46, -29], [63, -14], [73, 10], [73, 54], [52, 73.5], [31, 73.5],
                [24, 61.5], [-53.6, 61.5], [-58.2, 38]],
        driveway=dict(path=[[0, -27], [0, -46]], width=12, color="9a6a60"),
    ),
)

GRANITE = ashlar("b5bbbd")
PALE = "c3c9ca"
CORNICE = "9da5a8"
LEDGE = "8a9396"
STUCCO = "e6e3da"
TRIM = "f3f0e8"
TILE = "bd5734"
HIP = "d08562"
CREST = "ccd0ce"
DARK = glass("26313a")
PANE = glass("35444e")
WARM = warm("6d5a43")
BRICK = pavers("9a6a60")
STONE = pavers("b9b5ac")
STEEL = metal("c9cfd1")


def pane(i, j=0, k=0):
    """Same few occupied rooms at both scales."""
    return WARM if (i*7+j*5+k*3+i*j) % 11 in (2, 6) else PANE


def rect(x0, y0, x1, y1, grow=0.):
    return [(x0-grow, y0-grow), (x1+grow, y0-grow), (x1+grow, y1+grow), (x0-grow, y1+grow)]


def faces(m, x0, y0, x1, y1):
    """Front, river, garden and street walls."""
    return m.walls(rect(x0, y0, x1, y1))


def cornice(m, x0, y0, x1, y1, z, grow=.7, tint=CORNICE, h=.8):
    """Flared stone lip with a flat rim. The roof deck lies on top."""
    m.sides(rect(x0, y0, x1, y1), z-h, rect(x0, y0, x1, y1, grow), z-.25, tint)
    m.prism(rect(x0, y0, x1, y1, grow), z-.25, z, PALE)


def block(m, x0, y0, x1, y1, z0, z1, tint=GRANITE, grow=.7):
    m.prism(rect(x0, y0, x1, y1), z0, z1-.5, tint, cap=False)
    cornice(m, x0, y0, x1, y1, z1, grow)


def bands(m, x0, y0, x1, y1, levels):
    if m.detail:
        for z in levels:
            m.prism(rect(x0, y0, x1, y1, .11), z, z+.22, LEDGE)


def hip(m, x0, y0, x1, y1, z, rise, tint=TILE):
    """Hipped tile roof with its ridge on the long axis."""
    w, d = x1-x0, y1-y0
    a, b, c, e = [(x, y, z) for x, y in rect(x0, y0, x1, y1)]
    if w >= d:
        p, q = (x0+d/2, (y0+y1)/2, z+rise), (x1-d/2, (y0+y1)/2, z+rise)
        m.quad(a, b, q, p, tint); m.tri(b, c, q, tint)
        m.quad(c, e, p, q, tint); m.tri(e, a, p, tint)
        hips = [(a, p), (e, p), (b, q), (c, q), (p, q)]
    else:
        p, q = ((x0+x1)/2, y0+w/2, z+rise), ((x0+x1)/2, y1-w/2, z+rise)
        m.tri(a, b, p, tint); m.quad(b, c, q, p, tint)
        m.tri(c, e, q, tint); m.quad(e, a, p, q, tint)
        hips = [(a, p), (b, p), (c, q), (e, q), (p, q)]
    if m.detail:
        for s, t in hips:
            m.beam(s, t, .13, HIP, 4)


def front_range(m):
    """Two long wings, their projecting pavilions and attic windows."""
    for k, (x0, x1) in enumerate(((-57, -12.5), (12.5, 59))):
        side = -1 if k == 0 else 1
        block(m, x0, -9, x1, 10, 0, 17)
        hip(m, x0+1, -8, x1-1, 9, 17, 4.6)
        bands(m, x0, -9, x1, 10, (5.4, 14.4))
        # Four broad window bays between piers.
        p0, p1 = sorted((side*31, side*50))
        block(m, p0, -13.3, p1, -9, 0, 12.8, grow=.55)
        bands(m, p0, -13.3, p1, -9, (5, 9.6))
        w = m.wall((p0, -13.3), (p1, -13.3))
        for i in range(4):
            s = w.length/2+(i-1.5)*3.4
            w.panel(s, .5, 1.75, 3.9, pane(i, 0, k), .06)
            w.panel(s, 5.7, 1.75, 3.5, pane(i, 1, k), .06)
        if m.detail:
            for i in range(5):
                w.box(w.length/2+(i-2)*3.4, .1, 1.25, .5, 9.3, PALE, .2)
        w = m.wall((x0, -9), (x1, -9))
        # Paired attic windows sit above the pavilion parapet.
        for i in range(5):
            for d in (-.75, .75):
                w.panel(side*(33.5+i*3.5)+d-x0, 13.6, .85, 1.7, pane(i, 2, k), .06)
        for i in range(3):
            w.panel(side*(25.5+i*1.9)-x0, 7, .85, 7.3, pane(i, 3, k), .06)
        for i in range(2):
            w.panel(side*(53.2+i*2.1)-x0, 6.2, .85, 8, DARK, .06)
        # Courtyard windows.
        w = m.wall((x1, 10), (x0, 10))
        for i in range(12):
            if k == 0 and not 2 <= i <= 4 or k == 1 and i > 7:
                for j in range(2):
                    w.panel(2.4+i*3.6, 6.2+j*4.7, 1.5, 2.3, pane(i, j, k+4), .06)
    # River gable: a tall entrance recess with narrow slots beside it.
    for x, a, b in ((59, -9, 10), (-57, 10, -9)):
        w = m.wall((x, a), (x, b))
        w.panel(9.5, .4, 6.4, 8.3, DARK, .07)
        for i, s in enumerate((2.5, 3.5, 4.5, 14.5, 15.5, 16.5)):
            for j in range(2):
                w.panel(s, 1+j*4.7, .45, 3.1, pane(i, j, 8), .07)
        for i, s in enumerate((7, 8.4, 10.6, 12)):
            w.panel(s, 11.3, .65, 2.1, pane(i, 2, 9), .07)
        if m.detail:
            for s in (7.9, 9.5, 11.1):
                w.box(s, .4, .16, .1, 8.3, LEDGE, .12)


def tower(m):
    """Stepped lantern and the prism roof."""
    m.box(0, 1, 0, 25, 24, 24.4, GRANITE, top=False, bottom=False)
    cornice(m, -12.5, -11, 12.5, 13, 24.9, .8)
    m.box(0, 1, 24.9, 21.4, 21.4, 1.1, PALE, bottom=False)
    base, top = rectangle(0, 1, 20.6, 20.6), rectangle(0, 1, 6, 6)
    m.prism(base, 26, 34, TILE, cap=STEEL, roof=top)
    m.box(0, 1, 34, 6.5, 6.5, .35, STEEL)
    if m.detail:
        for a, b in zip(base, top):
            m.beam((*a, 26), (*b, 34), .15, HIP, 4)
        for z in (34.85, 35.3):
            m.edge(rectangle(0, 1, 6.3, 6.3), z, .05, STEEL, 3)
        for x in range(-3, 4, 2):
            for y in (-2.15, 4.15):
                m.box(x, y, 34.35, .1, .1, .95, STEEL)
    # The projecting crest bay carries only a blank framed panel.
    m.prism([(-5.2, -11), (-4, -13.2), (4, -13.2), (5.2, -11)], 12, 22.9, CREST, cap=PALE)
    w = m.wall((-4, -13.2), (4, -13.2))
    w.panel(4, 17.6, 3.7, 3.6, LEDGE, .07)
    w.panel(4, 17.95, 3, 2.9, CREST, .12)
    w = m.wall((-12.5, -11), (12.5, -11))
    for side in (-1, 1):
        for i in range(4):
            w.panel(12.5+side*(6.5+i*1.35), 15.6, .62, 6.9, WARM if (i+side) % 3 == 1 else DARK, .07)
    for x, a, b in ((12.5, -11, 13), (-12.5, 13, -11)):
        w = m.wall((x, a), (x, b))
        for i in range(4):
            s = 4.2+i*1.35 if x > 0 else 19.8-i*1.35
            w.panel(s, 18.2, .62, 4.7, WARM if i == 1 else DARK, .07)
    w = m.wall((12.5, 13), (-12.5, 13))
    for i in range(5):
        for j in range(3):
            w.panel(4.5+i*4, 4.7+j*4.6, 1.6, 2.6, pane(i, j, 11), .07)
    flag(m, 0, 1, 34.35, 40.5, 2.5)


def flag(m, x, y, z, top, w):
    m.box(x, y, z, .16, .16, top-z, STEEL)
    h = w*.62
    for a, b, tint in ((top-h/2, top-.05, washed("c8313b")), (top-h, top-h/2, washed("f3f1ec"))):
        p, q = (x+.1, y, a), (x+w, y+.5, a-.1)
        r, s = (x+w, y+.5, b-.1), (x+.1, y, b)
        m.quad(p, q, r, s, tint)
        m.quad(s, r, q, p, tint)


def entrance(m):
    """Terrace band, three glazed bays and the vehicle porch."""
    for side in (-1, 1):
        x0, x1 = sorted((side*16.5, side*24))
        m.prism(rect(x0, -15.5, x1, -9), 0, 9.6, GRANITE, cap=False)
        bands(m, x0, -15.5, x1, -9, (4.7, 9))
        w = m.wall((x0, -15.5), (x1, -15.5))
        outer = m.wall((24, -15.5), (24, -9)) if side > 0 else m.wall((-24, -9), (-24, -15.5))
        for j in range(2):
            for i in range(5):
                outer.panel(1.3+i*.95, 1.2+j*4.4, .38, 3, DARK, .07)
        w.panel(1.1 if side > 0 else w.length-1.1, 5.4, 1, 3.2, PANE, .07)
        w.panel(1.1 if side > 0 else w.length-1.1, .9, 1, 3.2, PANE, .07)
    block(m, -24, -15.5, 24, -9, 9.6, 13.1, grow=.6)
    # Recessed foyer glass behind two piers.
    w = m.wall((-16.5, -13), (16.5, -13))
    m.quad((-16.5, -15.5, 9.6), (-16.5, -13, 9.6), (16.5, -13, 9.6), (16.5, -15.5, 9.6), LEDGE)
    for i in range(3):
        w.panel(5.5+i*11, .1, 11, 9.5, DARK, 0)
    for i in (1, 4, 7):
        w.panel(2.2+i*3.6, .5, 2.6, 3.3, WARM, .08)
    for x in (-5.5, 5.5):
        m.column(x, -14.6, 0, .7, 9.6, PALE, 12 if m.detail else 6, cap=False)
    if m.detail:
        for i in range(1, 12):
            w.box(i*33/12, 5, .12, .12, 4.5, LEDGE, .08)
    # Porch roof: parapet ring around dark slatted glazing.
    for x, y, a, d in ((0, -27.2, 34, .8), (-16.6, -21.2, .8, 11.4), (16.6, -21.2, .8, 11.4)):
        m.box(x, y, 4.7, a, d, 2.6, GRANITE, top=PALE)
    ring = rect(-17, -27.6, 17, -15.5)
    m.sides(ring, 6.8, rect(-17, -27.6, 17, -15.5, .5), 7.2, CORNICE)
    m.cap(rect(-17, -27.6, 17, -15.5, .5), 7.3, PALE, [rect(-16.2, -26.8, 16.2, -15.5)[::-1]])
    m.sides(rect(-17, -27.6, 17, -15.5, .5), 7.2, rect(-17, -27.6, 17, -15.5, .5), 7.3, PALE)
    m.box(0, -19.95, 5.9, 32.4, 13.7, .2, DARK)
    for x in (-5.5, 5.5):
        m.box(x, -21.15, 6.1, .8, 11.3, .5, PALE, bottom=False)
    if m.detail:
        for i in range(8):
            m.box(0, -25.9+i*1.35, 6.1, 32.4, .22, .28, metal("58646b"), bottom=False)
    for i in range(8):
        wide = i in (0, 7)
        m.box(-15.9+i*31.8/7, -26.8, 0, 2.2 if wide else 1.05, 1.6 if wide else 1.05, 4.7, GRANITE,
              top=False, bottom=False)


def chamber(m):
    """River block: a columned tier below a recessed clerestory and hip roof."""
    x0, y0, x1, y1 = 28.2, 10, 58.6, 58.6
    m.prism(rect(x0, y0, x1, y1), 0, 5, GRANITE, cap=PALE)
    m.prism(rect(x0+2.4, y0, x1-2.4, y1-2.4), 5, 13, DARK, cap=False)
    # Solid stone bays at the ends of the garden elevation.
    m.box((x0+x1)/2, y1-1.5, 5, 20, 2.4, 8, GRANITE, top=False)
    m.prism(rect(x0, y0, x1, y1), 13, 15.2, GRANITE, cap=False)
    m.cap(rect(x0, y0, x1, y1)[::-1], 13, LEDGE)
    cornice(m, x0, y0, x1, y1, 15.6)
    n = 12 if m.detail else 6
    for i in range(13):
        y = y0+1+i*(y1-y0-2)/12
        m.column(x1-.8, y, 5, .58, 8, PALE, n, cap=False)
        if y > 20:
            m.column(x0+.8, y, 5, .58, 8, PALE, n, cap=False)
    glazing = m.wall((x1-2.4, y0), (x1-2.4, y1-2.4))
    for i in (1, 4, 5, 9):
        glazing.panel(3+i*3.88, 5.3, 2.4, 3.1, WARM, .07)
    if m.detail:
        for i in range(24):
            glazing.box(1.1+i*1.94, 5, .12, .12, 8, LEDGE, .06)
        glazing.box(glazing.length/2, 8.6, glazing.length, .12, .18, LEDGE, .06)
    c = (x0+3.2, y0+1, x1-3.2, y1-3.2)
    m.prism(rect(*c), 15.6, 18.3, PALE, cap=False)
    hip(m, c[0]-.7, c[1]-.7, c[2]+.7, c[3]+.7, 18.3, 5.2)
    m.cap(rect(*c, .7)[::-1], 18.3, LEDGE)
    for w in (m.wall((c[2], c[1]), (c[2], c[3])), m.wall((c[0], c[3]), (c[0], c[1]))):
        for i in range(11):
            w.panel(2.4+i*3.95, 16.3, 1.15, 1.3, pane(i, 0, 14), .06)
    w = m.wall((c[2], c[3]), (c[0], c[3]))
    for i in range(6):
        w.panel(2.4+i*3.85, 16.3, 1.15, 1.3, pane(i, 1, 15), .06)
    w = m.wall((x1, y0), (x1, 31.7))
    for i in range(5):
        w.panel(2.4+i*4, 1, 1.8, 2.5, pane(i, 2, 16), .06)
    # Planted terrace toward the river and the lower garden pavilion.
    m.prism(rect(58.6, 31.7, 71.7, 53.3), 0, 5, GRANITE, cap=washed("6f8d5b"))
    for x, y, a, d in ((71.35, 42.5, .7, 21.6), (65.1, 32.05, 13, .7), (65.1, 52.95, 13, .7)):
        m.box(x, y, 5, a, d, .8, PALE, bottom=False)
    w = m.wall((71.7, 31.7), (71.7, 53.3))
    for i in range(5):
        w.panel(2.8+i*4, 1, 2, 2.4, pane(i, 0, 17), .06)
    block(m, 32, 58.6, 49.7, 72.3, 0, 8.6, grow=.45)
    hip(m, 34, 59.2, 47.7, 70.3, 8.6, 2.6)
    for w in faces(m, 32, 58.6, 49.7, 72.3)[1:]:
        for i in range(3):
            w.panel(w.length*(i+.5)/3, 3.6, 1.5, 2.7, pane(i, 1, 18), .06)


def heritage(m):
    """Block C: white stucco, paired bays and arched corner pediments."""
    x0, y0, x1, y1 = -52.4, 35.5, 15.9, 60.1
    m.prism(rect(x0, y0, x1, y1), 0, 13, STUCCO, cap=False)
    m.prism(rect(x0, y0, x1, y1, .16), 0, .8, TRIM)
    if m.detail:
        m.prism(rect(x0, y0, x1, y1, .16), 5.1, 5.5, TRIM)
    cornice(m, x0, y0, x1, y1, 12.4, .75, TRIM, .7)
    m.prism(rect(x0, y0, x1, y1), 12.4, 14.4, STUCCO, cap=False)
    m.cap(rect(x0, y0, x1, y1), 14.4, TRIM, [rect(x0, y0, x1, y1, -.7)[::-1]])
    inner = rect(x0, y0, x1, y1, -.7)
    m.sides(inner[::-1], 13, inner[::-1], 14.4, STUCCO)
    m.cap(inner, 13, LEDGE)
    hip(m, x0+3, y0+2.4, x1-3, y1-2.4, 13.2, 4.6)
    for f, w in enumerate(faces(m, x0, y0, x1, y1)):
        n = 18 if w.length > 40 else 6
        step = (w.length-1.8)/n
        for i in range(n):
            s = .9+(i+.5)*step
            hidden = f == 0 and 1 < i < 6  # the Public Block meets this wall
            if hidden:
                continue
            for j, (z, h) in enumerate(((1.2, 2.9), (6.7, 3.2))):
                w.panel(s, z, 1.55, h, pane(i, j, f+20), .06)
            if m.detail:
                w.arch(s, 10, 2, 1, TRIM, .1, 4)
                w.panel(s, 8.2, 1.55, .1, TRIM, .09)
                w.panel(s, 6.7, .1, 3.2, TRIM, .09)
        for i in range(0, n+1, 2):
            if f == 0 and 1 < i < 6:
                continue
            w.box(.9+i*step, 5.5, .65, .35, 6.3, TRIM, .12)
        # Segmental pediments break the parapet beside each corner.
        for s in (4.4, w.length-4.4):
            pediment(m, w, s)


def pediment(m, w, s):
    n = 10 if m.detail else 6
    pts = [(s-3.6*cos(pi*i/n), 12.4+3.1*sin(pi*i/n)) for i in range(n+1)]
    for (a, b), (c, d) in zip(pts, pts[1:]):
        m.quad(w.pt(a, 12.4, .5), w.pt(c, 12.4, .5), w.pt(c, d, .5), w.pt(a, b, .5), STUCCO)
        m.quad(w.pt(c, 12.4, -.8), w.pt(a, 12.4, -.8), w.pt(a, b, -.8), w.pt(c, d, -.8), STUCCO)
        m.quad(w.pt(a, b, .8), w.pt(c, d, .8), w.pt(c, d, -.8), w.pt(a, b, -.8), TRIM)
        if m.detail:
            m.beam(w.pt(a, b, .7), w.pt(c, d, .7), .24, TRIM, 4)


def courtyard(m):
    """Public Block and the covered passage beside the old building."""
    x0, y0, x1, y1 = -47.5, 10, -29, 35.4
    m.prism(rect(x0, y0, x1, y1), 0, 11.6, GRANITE, cap=PALE)
    for x in (x0, x1):
        m.box(x, (y0+y1)/2, 11.6, .5, y1-y0, .7, PALE, bottom=False)
    hip(m, x0+1.5, y0+1.6, x1-1.5, y1-1.6, 11.7, 2.8)
    for w in (m.wall((x1, y0), (x1, y1)), m.wall((x0, y1), (x0, y0))):
        for i in range(6):
            for j in range(2):
                w.panel(2.4+i*4.1, 1.8+j*4.8, 1.8, 2.7, pane(i, j, 30), .06)
    m.box(22.05, 49, 4.2, 12.3, 15, .5, metal("59656c"))
    for x in (17.5, 26.6):
        for y in (42.3, 55.7):
            m.box(x, y, 0, .5, .5, 4.2, PALE, top=False, bottom=False)
    m.cap(rect(-29, 10, 28.2, 35.5), .11, STONE)
    m.cap(rect(15.9, 35.5, 28.2, 58), .11, STONE)


def arc(k, a0, a1, n):
    """Crescent concentric with the front fence. k is the distance past it."""
    return [((50+k)*cos(a), -12+(24+k)*sin(a)) for a in (pi+a0+(a1-a0)*i/n for i in range(n+1))]


def band(m, k0, k1, a0, a1, z, tint, n, h=0.):
    p, q = arc(k0, a0, a1, n), arc(k1, a0, a1, n)
    for i in range(n):
        m.quad((*q[i], z+h), (*q[i+1], z+h), (*p[i+1], z+h), (*p[i], z+h), tint)
        if h:
            m.quad((*q[i], z), (*q[i+1], z), (*q[i+1], z+h), (*q[i], z+h), tint)
            m.quad((*p[i+1], z), (*p[i], z), (*p[i], z+h), (*p[i+1], z+h), tint)


def forecourt(m):
    n = 14 if m.detail else 8
    court = arc(0, 0, pi, 2*n)
    m.cap(court+[(50, -9), (-50, -9)], .11, BRICK)
    # Water crescents stop at the ceremonial gate.
    for a0, a1 in ((.08, 1.37), (pi-1.37, pi-.08)):
        band(m, 1.2, 4, a0, a1, .13, water("668e98"), n)
        band(m, .3, .75, a0, a1, .05, TRIM, n, .75)
        band(m, 4, 4.5, a0, a1, .05, PALE, n, .3)
        if m.detail:
            for i, (x, y) in enumerate(arc(.52, a0, a1, 44)):
                m.box(x, y, .8, .1, .1, 1, TRIM, bottom=False)
            for a, b in zip(arc(.52, a0, a1, n), arc(.52, a0, a1, n)[1:]):
                m.wire((*a, 1.65), (*b, 1.65), .05, TRIM)
    m.quad((-6, -46, .11), (6, -46, .11), (6, -35.9, .11), (-6, -35.9, .11), BRICK)
    for x in (-9.2, 9.2):
        m.prism(rect(x-2.4, -41, x+2.4, -34.6), 0, 3.7, GRANITE, cap=False)
        cornice(m, x-2.4, -41, x+2.4, -34.6, 4.2, .65)
        w = m.wall((x-2.4, -41), (x+2.4, -41))
        w.panel(2.4, 1.3, 1.7, 1.6, DARK, .06)
        w = m.wall((6.8, -34.6), (6.8, -41)) if x > 0 else m.wall((-6.8, -41), (-6.8, -34.6))
        w.panel(3.2, 1.3, 1.9, 1.6, WARM, .06)
    if m.detail:
        for i in range(25):
            m.box(-6+i*.5, -37.4, .15, .09, .09, 1.9, TRIM, bottom=False)
        for z in (.4, 1.8):
            m.box(0, -37.4, z, 12.4, .12, .12, TRIM)
    # Garden bed with clipped shrubs and two flagpoles before the porch.
    bed = [(14*cos(pi+pi*i/10), -28.4+3.4*sin(pi+pi*i/10)) for i in range(11)]
    m.cap(bed, .15, washed("71924d"))
    for x in (-11, -7.4, 7.4, 11):
        m.ellipsoid(x, -29.3, .1, .85, .85, 1.15, washed("3f6b38"), 8 if m.detail else 6, 5 if m.detail else 3)
    for x in (-2.7, 2.7):
        flag(m, x, -30.4, 0, 9.5, 1.7)
    for x, y in arc(6.6, .22, 1.2, 4)+arc(6.6, pi-1.2, pi-.22, 4):
        m.tree(x, y, 0, 10.5, "palm")
    for x, y in ((66, 18), (67, 26), (64, 58), (57, 64), (23, 63)):
        m.tree(x, y, 0, 9)


def build(m):
    front_range(m)
    tower(m)
    entrance(m)
    chamber(m)
    heritage(m)
    courtyard(m)
    forecourt(m)
    # Warm floods at the prism's foot and under the river columns.
    for x, y in ((-11.3, -9.6), (11.3, -9.6), (-11.3, 11.8), (11.3, 11.8)):
        m.light(x, y, 26.2, 7, "ffb765")
    m.light(0, -14.6, 14.4, 6, "ffdfb4")
    for y in (17, 30, 43, 55):
        m.light(57.4, y, 5.4, 4, "ffc27a")
