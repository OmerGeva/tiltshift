"""Battle Hall · Austin, Texas."""
from math import cos, pi, sin
from art import ashlar, clay, glass, lit, metal, rectangle, warm
from details import archway, hip, roundel

PLACE = {'name': 'Battle Hall',
 'at': [-97.74043723, 30.28542342],
 'angle': -4.5,
 'group': 'attraction',
 'order': 75,
 'view': [4.5, 1.4, 8.4, 19.05, 52, -57],
 'detail': 67,
 'replace': [[-0.29, 1.63, 3, 3]],
 'anchor': [16, 2.65, 21.21]}

STONE = ashlar("eadfc6")
PLAIN = "eadfc6"
TRIM = "f6edd8"
IRON = metal("4c7a69")
GREEN = "5b907d"
TIMBER = "8a5a40"
SOFFIT = "6f9c8b"
ROOF = clay("be5e3d")
RIDGE = clay("cb7049")
DARK = glass("465a66")
ROOM = warm("4d5d64")

COURSE = 6.73        # string course between the storeys
SPRING = 10.95       # springline of the large arches
OPEN = 1.62          # radius of the recessed opening
RECESS = .5


def pane(on):
    return ROOM if on else DARK


def railing(m, f, u, z, width, out, h=.95):
    """Iron balcony: a thin floor, two rails, uprights and short returns."""
    f.box(u, z-.16, width+.16, out+.1, .16, IRON, out/2)
    if not m.detail:
        f.panel(u, z, width, .16, IRON, out)
        f.panel(u, z+h-.12, width, .12, IRON, out)
        return
    f.box(u, z+h-.08, width, .09, .08, IRON, out)
    for side in (-1, 1):
        f.box(u+side*width/2, z+h-.08, .08, out, .08, IRON, out/2)
    n = round(width/.3)
    for j in range(n+1):
        f.box(u+(j/n-.5)*width, z, .055, .055, h-.08, IRON, out)
    for side in (-.36, 0, .36):
        f.box(u+side*width, z-.5, .1, out*.7, .34, IRON, out*.35)


def square_window(m, f, u, z, w, h, on, grille=False):
    if m.detail:
        f.panel(u, z-.12, w+.34, h+.26, TRIM, .05)
        f.box(u, z-.2, w+.5, .22, .14, TRIM, .08)
    f.panel(u, z, w, h, pane(on), .09)
    if m.detail:
        f.panel(u, z, .09, h, TRIM, .12)
        f.panel(u, z+h*.62, w, .08, TRIM, .125)
        if grille:
            for t in (.08, .72):
                f.panel(u, z+t, w+.1, .07, IRON, .2)
            for j in range(6):
                f.panel(u+(j/5-.5)*w, z+.08, .05, .7, IRON, .19)


def arcade(m, f, centres, top):
    """Upper wall with real arched recesses. The body stands RECESS behind it."""
    edge = 0
    n = 10
    for u in centres:
        f.panel((edge+u-OPEN)/2, COURSE, u-OPEN-edge, top-COURSE, STONE, 0)
        edge = u+OPEN
        def at(j, out=0):
            a = pi*j/n
            return f.pt(u+OPEN*cos(a), SPRING+OPEN*sin(a), out)
        def over(j):
            return f.pt(u+OPEN*cos(pi*j/n), top, 0)
        for j in range(n):
            m.quad(at(j+1), at(j), over(j), over(j+1), STONE)
            m.quad(at(j+1), at(j+1, -RECESS), at(j, -RECESS), at(j), PLAIN)
        for s, a, b in ((u-OPEN, 0, -RECESS), (u+OPEN, -RECESS, 0)):
            m.quad(f.pt(s, COURSE, a), f.pt(s, COURSE, b),
                   f.pt(s, SPRING, b), f.pt(s, SPRING, a), PLAIN)
    f.panel((edge+f.length)/2, COURSE, f.length-edge, top-COURSE, STONE, 0)


def great_window(m, f, u, on, balcony=2.95):
    """Round-headed casement with its patterned tile border and balcony."""
    z = COURSE+.3
    back = -RECESS if m.detail else 0
    n = 10 if m.detail else 5
    f.arch(u, z, 2*OPEN-.2, SPRING+OPEN-.1-z, "a5a276", back+.04, n)
    if m.detail:
        f.arch(u, z, 2.5, SPRING+1.25-z, TRIM, back+.08, n)
    f.arch(u, z+.05, 2.24, SPRING+1.12-z-.05, pane(on), back+.12, n)
    if m.detail:
        for off in (-.42, .42):
            f.panel(u+off, z, .1, SPRING-z+.9, TRIM, back+.16)
        for level in (z+1.3, z+2.6, SPRING-.1):
            f.panel(u, level, 2.24, .1 if level < SPRING-.2 else .17, TRIM, back+.17)
        # Moulded archivolt, springing from the impost blocks.
        archway(f, u, SPRING, OPEN+.04, .3, .1, TRIM, TRIM, .1, n)
        archway(f, u, SPRING, OPEN+.4, .2, .16, PLAIN, PLAIN, .16, n)
    railing(m, f, u, COURSE+.36, balcony, .95)


def door(m, f, u, foot, w, h):
    f.box(u, foot, w+1.3, .3, h+.75, TRIM, .12)
    f.panel(u, foot, w, h, GREEN, .3)
    if m.detail:
        f.panel(u, foot, .07, h, "3f6b5c", .33)
        for side in (-1, 1):
            for j in range(3):
                f.panel(u+side*w*.25, foot+.25+j*h*.32, w*.33, h*.25, "74a592", .325)
        f.box(u, foot+h+.6, w+1.8, .5, .24, TRIM, .22)


def eaves(m, x, y, w, d, z, reach, thick, roof):
    """Painted soffit and fascia below the tile edge, with timber brackets."""
    m.box(x, y, z, w+2*reach-.3, d+2*reach-.3, thick, TIMBER, top=False, bottom=False)
    plan = rectangle(x, y, w+2*reach-.3, d+2*reach-.3)
    m.quad(*[(*p, z) for p in plan[::-1]], SOFFIT)
    if m.detail:
        for f in m.walls(rectangle(x, y, w, d)):
            n = round(f.length/1.38)
            for j in range(n):
                u = (j+.5)*f.length/n
                f.box(u, z-.3, .2, reach-.35, .3, "b06f4b", (reach-.35)/2)
                f.box(u, z-.62, .2, reach*.42, .32, "c98f63", reach*.21)


def ridge(m, x, y, z, length):
    m.box(x, y, z-.08, .34, length, .16, RIDGE, bottom=False)


def library(m):
    """Gilbert's reading-room block. Roof edges and ridge follow the survey."""
    x, y, w, d, top, peak = 17.05, 1.78, 18, 40.3, 14.47, 18.99
    plan = rectangle(x, y, w, d)
    m.prism(plan, -3.37, COURSE, STONE)
    if m.detail:
        m.prism(rectangle(x, y, w-2*RECESS, d-2*RECESS), COURSE, top, PLAIN, cap=False)
    else:
        m.prism(plan, COURSE, top, STONE, cap=False)
    south, east, north, west = m.walls(plan)
    step = 5.38
    front = [east.length/2+(j-3)*step for j in range(7)]
    # Lit rooms vary by bay. The same bays stay lit in the overview.
    lit_front = (1, 2, 5)
    sets = [(south, [south.length/2], (0,)), (east, front, lit_front),
            (north, [north.length/2], ()), (west, [3.3, west.length-3.3], (1,))]
    for f, centres, on in sets:
        s = f.length/2
        f.box(s, 2.05, f.length+.36, .36, .5, TRIM, .02)
        f.box(s, COURSE-.32, f.length+.5, .5, .5, TRIM, .03)
        f.box(s, top-.42, f.length+.3, .34, .42, TRIM, .02)
        if m.detail:
            arcade(m, f, centres, top)
        for j, u in enumerate(centres):
            great_window(m, f, u, j in on, 3.9 if f is east and j == 3 else 2.95)
        if f is west:
            continue
        # Impost mouldings tie the bays together between the openings.
        stops = [0]+[v for u in centres for v in (u-OPEN-.02, u+OPEN+.02)]+[f.length]
        for a, b in zip(stops[::2], stops[1::2]):
            if f is not east:
                a, b = max(a, s-OPEN-.75), min(b, s+OPEN+.75)
            f.box((a+b)/2, SPRING-.26, b-a, .3, .26, TRIM, .08)
        if m.detail:
            spots = [s+(j-3.5)*step for j in range(8)] if f is east else [s-3.1, s+3.1]
            for u in spots:
                roundel(f, u, 13.2, .47, "7d9cb8", "b7a56f", .05, .12, 12)
    # Ground floor: central green doors with three square openings either side.
    for j, u in enumerate(front):
        if j != 3:
            square_window(m, east, u, 3.15, 1.62, 2.5, j in (0, 4), True)
    for f in (south, north):
        s = f.length/2
        door(m, f, s, 2.1, 1.7, 3.1)
        for j, u in enumerate((s-5.1, s+5.1)):
            square_window(m, f, u, 3.15, 1.5, 2.4, f is north and j == 1, True)
    s = east.length/2
    door(m, east, s, 2.1, 2.3, 3.65)
    east.box(s, 1.6, 5.2, 1.6, .52, TRIM, .9)
    for side in (-1, 1):
        u = s+side*2.7
        east.box(u, 4.1, .34, .34, 1.05, IRON, .32)
        east.box(u, 4.35, .38, .38, .5, lit("ffd9a0"), .32)
        m.light(*east.pt(u, 3.4, 1.1), 5.2, "ffce8d")
    if m.detail:
        for u in (.5, east.length-.5):
            east.box(u, 2, .17, .17, top-2.1, "5b5146", .16)
    eaves(m, x, y, w, d, top, 1.76, .39, ROOF)
    hip(m, x, y, top+.39, 21.46, 43.91, peak-top-.39, ROOF)
    ridge(m, x, y, peak, 22.4)


def west_wing(m):
    x, y, w, d, top, peak = -17.62, 2.12, 18.71, 40.76, 15.08, 19.41
    plan = rectangle(x, y, w, d)
    m.prism(plan, -3.37, top, STONE, cap=False)
    for k, f in enumerate(m.walls(plan)):
        s = f.length/2
        f.box(s, COURSE-.3, f.length+.4, .38, .4, TRIM, .02)
        f.box(s, top-.42, f.length+.3, .34, .42, TRIM, .02)
        if k == 3:
            for j in range(11):
                u = (j+.5)*f.length/11
                square_window(m, f, u, 3.01, 1.5, 2.7, j in (2, 7, 8))
                square_window(m, f, u, 7.6, 1.6, 4.7, j in (1, 5, 6, 9))
        elif k != 1:
            for j in range(4):
                for i, z in enumerate((3.2, 7.5, 10.95)):
                    square_window(m, f, (j+.5)*f.length/4, z, 1.6, 2.35,
                                  (3*i+5*j+k) % 7 in (1, 4))
    eaves(m, x, y, w, d, top, 1.2, .39, ROOF)
    hip(m, x, y, top+.39, 21.13, 43.31, peak-top-.39, ROOF)
    ridge(m, x, y, peak, 22.2)
    # Grey panels in the slope facing the roof court.
    def slope(px):
        return peak-(px-x)*(peak-top-.39)/(21.13/2)
    for cy in (-3.1, 7.2):
        a, b = -12.4, -8.1
        ring = [(a, cy-2.5), (b, cy-2.5), (b, cy+2.5), (a, cy+2.5)]
        high = [(*p, slope(p[0])+.24) for p in ring]
        low = [(*p, slope(p[0])-.1) for p in ring]
        m.quad(*high, "929995")
        for i in range(4):
            j = (i+1) % 4
            m.quad(low[i], low[j], high[j], high[i], "777f80")


def link(m):
    """Lower tiled roof between the halls, folded around an open plant court."""
    x0, x1, y = -8.6, 9, 2
    half, eave, rim, court = 13.69, 13.3, 16, 7.4
    cx, wide = (x0+x1)/2, x1-x0
    m.box(.2, y, -2.38, 16.8, 2*half, eave+2.38, STONE, top=False)
    for side in (-1, 1):
        a, b = (-8.3, y+side*half), (7.95, y+side*half)
        f = m.wall(a, b) if side < 0 else m.wall(b, a)
        f.box(f.length/2, COURSE-.3, f.length, .38, .4, TRIM, .02)
        for i in range(4):
            u = (i+.5)*f.length/4
            square_window(m, f, u, 3.2, 1.6, 2.2, (i+side) % 4 == 2)
            square_window(m, f, u, 7.35, 1.7, 3, (i*3+side) % 4 == 1)
            f.panel(u, 11.35, 1.9, 1.05, GREEN, .08)
            if m.detail:
                railing(m, f, u, 7.2, 2.1, .5)
                for j in range(-2, 3):
                    f.panel(u+j*.36, 11.45, .05, .85, "8fb5a4", .11)
        if m.detail:
            n = 12
            for j in range(n):
                f.box((j+.5)*f.length/n, eave-.28, .18, .75, .28, "b06f4b", .4)
        outer, inner = y+side*(half+.95), y+side*court
        m.box(cx, y+side*(half+.45), eave, wide, 1.0, .12, TIMBER, top=False)
        ring = [(x0, outer, eave+.12), (x1, outer, eave+.12), (x1, inner, rim), (x0, inner, rim)]
        m.quad(*(ring if side < 0 else ring[::-1]), ROOF)
        m.box(0, inner, eave+1.2, 14.3, .3, rim-eave-1.08, "cfc3aa", bottom=False)
        # Tile closes the slope where it dies into each hall roof.
        for a, b in ((x0, -7.15), (7.15, x1)):
            m.box((a+b)/2, inner-side*.05, eave+1.2, b-a, .1, rim-eave-1.21, ROOF, bottom=False)
    for px in (-7, 7):
        m.box(px, y, 14.4, .3, 2*court, 1.55, "cfc3aa", bottom=False)
    m.box(0, y, 14.4, 14, 2*court, .6, "a89c89", bottom=False)
    # Simplified plant below the ridge lines, retained in the overview.
    for px, py, w, d, h, tint in ((-3.2, 5.2, 2.6, 1.8, 1.5, "cfcec6"),
                                  (-2.2, .6, 2.5, 2.7, 1.7, "6b7276"),
                                  (3.8, 3.7, 3, 3.2, 1.6, "cfcdc5"),
                                  (2.6, -1.8, 4, 1.2, 1.1, "b9bab4")):
        m.box(px, py, 15, w, d, h, tint, bottom=False)
    if m.detail:
        m.column(3.8, 3.7, 16.6, 1.05, .16, "59646a", 12)
        m.box(-.2, 3.2, 15.3, 5, .45, .45, "b9bcb8")
        m.box(1.4, 7.3, 15, .5, 3.4, .5, "b9bcb8")
        for px, py, z in ((9.4, 4.3, 16.1), (9.4, -.4, 16.1), (.3, 11.3, 15), (.3, -7.4, 15)):
            m.column(px, py, z, .22, .85, "e8e4d8", 7)


def build(m):
    link(m)
    library(m)
    west_wing(m)
    # Two low service bays on the surveyed outline, joined by a pale flat roof.
    for x in (-20.85, -15.1):
        m.box(x, -20.9, -3, 4.3, 5.4, 6.1, STONE, top=False)
    m.box(-17.95, -20.95, 3.1, 10.5, 5.8, .35, "e4e0d5")
    with m.drape():
        # Clipped hedges either side of the central approach.
        for side in (-1, 1):
            for j in range(4 if m.detail else 1):
                span = 15.6/(4 if m.detail else 1)
                m.box(30.6, 1.78+side*(4.4+(j+.5)*span), 0, 1.1, span, .8,
                      "57803f", top="6f9a4c", bottom=False)
