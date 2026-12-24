"""Anthony and Louise Viaer Alumni Hall · Austin, Texas.

A raised, two-storey block crossed by a lower north-south bar. Local X points
to the campus lawn, Y runs up the hill along the long axis.
"""
from art import glass, rectangle, standing_seam, warm
from details import hip, shrub

PLACE = {'name': 'Anthony and Louise Viaer Alumni Hall',
 'at': [-97.72263819, 30.265315],
 'angle': -22.08,
 'group': 'attraction',
 'order': 64,
 'view': [0.8, 0, 6.4, 19.9, 57, -52],
 'detail': 67,
 'replace': [[0.6, -0.15, 3, 3]],
 'anchor': [0.75, 0, 17.6]}

WHITE, STUCCO, TRIM = "eeede6", "dedcd2", "faf9f3"
ROOF = standing_seam("bcc5c8")
DARK, LIT = glass("4b5f69"), warm("56666c")
EAVE, PITCH = 11.1, .625
# Eave rectangles from the survey. Walls stand about a metre inside.
BAR = (.6, 0, 9.5, 27.6)
BLOCK = (.75, -.1, 16.9, 16.2)
OVER = .95


def cross(inset):
    bx, by, bw, bd = BAR
    cx, cy, cw, cd = BLOCK
    w, e = bx-bw/2+inset, bx+bw/2-inset
    s, n = by-bd/2+inset, by+bd/2-inset
    W, E = cx-cw/2+inset, cx+cw/2-inset
    S, N = cy-cd/2+inset, cy+cd/2-inset
    return [(w, s), (e, s), (e, S), (E, S), (E, N), (e, N),
            (e, n), (w, n), (w, N), (W, N), (W, S), (w, S)]


def bay(m, f, u, z, h, n=1, on=False, *, w=.98, transom=True):
    """One to three double-hung sashes, each below a small divided transom."""
    pitch = w+.2
    total = n*pitch+.12
    if m.detail:
        f.panel(u, z-.08, total, h+.16, TRIM, .04)
        f.box(u, z-.2, total+.16, .3, .14, TRIM, .06)
    for i in range(n):
        s = u+(i-(n-1)/2)*pitch
        f.panel(s, z, w, h, LIT if on else DARK, .075)
        if not m.detail:
            continue
        top = z+h-.52 if transom else z+h
        f.panel(s, z+(top-z)*.5-.035, w, .07, TRIM, .1)
        if transom:
            f.panel(s, top-.045, w, .09, TRIM, .1)
            for k in (-1, 0, 1):
                f.panel(s+k*w/4, top, .045, .52, TRIM, .1)


def dormer(m, side, on):
    """Hipped dormer, running back until it dies into the main roof."""
    cx, cy = BLOCK[0], 0
    def p(d, y, z):
        return (cx+side*d, cy+y, z)
    face, eave, half = 7.35, 7.95, 1.95
    m.box(cx+side*(face+4.6)/2, cy, 11.2, face-4.6, 2.9, 2.14, WHITE)
    m.box(cx+side*(eave+4.6)/2, cy, 13.22, eave-4.6, 2*half, .14, TRIM)
    ridge, back = 14.45, 2.9
    for s in (-1, 1):
        m.quad(p(eave, s*half, 13.36), p(eave-half, 0, ridge),
               p(back, 0, ridge), p(4.4, s*half, 13.36), ROOF)
    m.tri(p(eave, -half, 13.36), p(eave, half, 13.36), p(eave-half, 0, ridge), ROOF)
    a, b = (cx+side*face, -1.45), (cx+side*face, 1.45)
    f = m.wall(a, b) if side > 0 else m.wall(b, a)
    bay(m, f, 1.45, 12.02, 1.08, 2, on, w=.98, transom=False)


def porch(m, side):
    """Gabled entrance in the inner corner, with broad stairs to the lawn."""
    y0, y1 = side*7.2, side*11.7
    y, d = (y0+y1)/2, abs(y1-y0)
    x0, x1 = 4.4, 8.5
    x, w = (x0+x1)/2, x1-x0
    m.box(x, y, -1.5, w, d, 3.85, STUCCO)
    # Low walls guard the raised floor. The east side stays open at the stair.
    m.box(x, y1-side*.15, 2.35, w, .3, .85, STUCCO, top=TRIM)
    for s in (-1, 1):
        py = y+s*1.62
        m.box(x1-.28, py, 2.35, .56, .56, 4.12, WHITE)
        m.box(x1-.28, py, 6.47, .8, .8, .16, TRIM)
        if m.detail:
            m.box(x1-.28, py, 6.63, .52, .52, .14, TRIM)
            m.column(x1-.28, py, 6.77, .16, .3, TRIM, 6, .06)
        # Stepped cheek walls.
        m.box(9.45, py, -1.2, 1.9, .42, 3.75, STUCCO, top=TRIM)
    for i in range(11 if m.detail else 5):
        k = 1 if m.detail else 2.2
        m.box(8.5+(i+.5)*.3*k, y, -1.2, .3*k, 2.82, 3.38-(i*k)*.17, "cdcac0")
    # Shallow gable with a plain white tympanum facing the campus.
    low, high, h = 5.62, 6.5, d/2+.2
    m.box(x1-.24, y, 5.3, .3, 2.7, .36, TRIM)
    m.tri((x1-.1, y-h+.3, low), (x1-.1, y+h-.3, low), (x1-.1, y, high-.06), WHITE)
    for s in (-1, 1):
        m.quad((x0, y, high), (x1+.25, y, high), (x1+.25, y+s*h, low), (x0, y+s*h, low), ROOF)
    m.box(x, y, low-.16, w+.3, 2*h-.1, .13, TRIM)
    # A paneled double door in the wall of the lower bar.
    f = m.wall((4.4, y-1.2), (4.4, y+1.2))
    f.panel(1.2, 2.36, 1.96, 2.75, TRIM, .04)
    f.panel(1.2, 2.36, 1.7, 2.1, "6c5745", .08)
    f.panel(1.2, 4.54, 1.7, .46, LIT, .08)
    m.light(6.6, y, 4.3, 2.3, "ffbf72", True)
    # Little pent hood over the areaway beside the main stairs.
    c = side*6.35
    m.box(9.05, c, -1.2, 1.7, .22, 3.3, STUCCO, top=TRIM)
    m.quad((8.2, c-side*.1, 4.2), (9.9, c-side*.1, 3.65),
           (9.9, side*7.95, 3.65), (8.2, side*7.95, 4.2), ROOF)
    if m.detail:
        m.box(9.72, c, 2.1, .16, .16, 1.55, TRIM)


def build(m):
    plan = cross(OVER)
    m.prism(cross(OVER-.12), -2, 2.62, STUCCO, TRIM)
    m.prism(plan, 2.62, EAVE-.2, WHITE, cap=False)
    m.prism(cross(.06), EAVE-.24, EAVE, TRIM, bottom=True)
    for x, y, w, d in (BAR, BLOCK):
        hip(m, x, y, EAVE, w, d, PITCH*min(w, d)/2, ROOF)
    for side in (-1, 1):
        dormer(m, side, side > 0)
        porch(m, side)
        # Pent hoods shelter the basement doors on the downhill side.
        y = side*9.0
        m.quad((-3.0, y-1.3, 3.12), (-3.0, y+1.3, 3.12),
               (-4.75, y+1.3, 2.62), (-4.75, y-1.3, 2.62), ROOF)
        m.box(-3.35, y, -1, .12, 1.25, 3.2, "6c5745")
        for s in (-1, 1):
            m.box(-4.55, y+s*1.12, -1, .17, .17, 3.66, TRIM)
        # Chimneys rise by the western inner corners.
        m.box(-3.2, side*7.25, 11.2, 1.06, 1.1, 5.06, "cbb79c")
        m.box(-3.2, side*7.25, 16.26, 1.22, 1.26, .24, "d8c7ae", top="6b6056")

    walls = m.walls(plan)
    if m.detail:
        for f in walls:
            for z, h in ((6.42, .13), (10.3, .12)):
                f.box(f.length/2, z, f.length+.1, .14, h, TRIM)

    # South and north ends: two banks of triple sashes on both main floors.
    for index, lit in ((0, {(1, 0)}), (6, {(0, 1)})):
        f = walls[index]
        for j in (0, 1):
            u = f.length*(.27+.46*j)
            bay(m, f, u, 3.35, 2.75, 3, (0, j) in lit, w=.84)
            bay(m, f, u, 7.4, 2.75, 3, (1, j) in lit, w=.84)
            f.panel(u, .75, 1.5, .85, DARK, .05)

    # Three high windows above recessed panels, over each entrance.
    for index, on in ((1, 1), (5, 0)):
        f = walls[index]
        for j in range(3):
            u = f.length*(j+.5)/3
            bay(m, f, u, 8.82, 1.33, 1, j == on, w=1.02)
            if m.detail:
                f.panel(u, 7.35, 1.18, 1.05, "dfded6", .04)

    # East front: a central triple window flanked by singles and stair windows.
    f = walls[3]
    mid = f.length/2+.1
    bay(m, f, mid, 7.4, 2.75, 3, False, w=.84)
    for j in (-1, 0, 1):
        bay(m, f, mid+j*3.05, 3.35, 2.75, 1, j == 1)
        f.panel(mid+j*3.05, 1.5, .95, .7, DARK, .15)
        if j:
            bay(m, f, mid+j*3.05, 7.4, 2.75, 1, j == -1)
            bay(m, f, mid+j*5.75, 5.75, 3.3, 1, j == 1)
            bay(m, f, mid+j*5.75, 3.35, 1.2, 1, False, transom=False)

    # West faces of the bar and the returns of the taller block.
    for index, lit in ((7, 1), (11, 0)):
        f = walls[index]
        for floor, z in enumerate((3.35, 7.4)):
            bay(m, f, f.length/2, z, 2.75, 2, floor == lit)
    for index in (8, 10):
        for z in (3.35, 7.4):
            bay(m, walls[index], walls[index].length/2, z, 2.75)

    # The two lower floors project farther west beneath a flat roof.
    west = rectangle(-7.9, -.35, 2.5, 14.4)
    m.prism(west, -2, 7.28, WHITE, cap=False)
    m.box(-7.98, -.35, 7.28, 2.66, 14.7, .24, TRIM, top="c9cccb")
    f, upper = m.walls(west)[3], walls[9]
    for j in range(3):
        u = f.length*(j+.5)/3
        bay(m, f, u, 3.35, 2.75, 3, j == 2, w=.9)
        bay(m, f, u, .45, 1.45, 2, False, w=.9, transom=False)
        bay(m, upper, upper.length*(j+.5)/3, 7.85, 2.3, 3, j == 0, w=.9)

    if m.detail:
        with m.drape():
            for i in range(-4, 5):
                shrub(m, 9.0, i*1.12, .02, .5+.09*(i % 3), "65834f" if i % 2 else "557546", 7)
