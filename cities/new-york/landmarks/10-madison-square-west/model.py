"""10 Madison Square West, the 1915 building at 1107 Broadway with its setback top.

Local X runs along West 24th Street and Y runs north across the block.
Heights are above West 24th Street. Broadway is about 0.6 m higher.
"""
from art import ashlar, brick, clear_glass, edges, glass, leaf, metal, rectangle, turf, warm, window

# Survey outline, counterclockwise from the 24th Street party wall.
BASE = [(-22.64, -16.15), (29.55, -16.15), (32.72, -11.2), (16.78, 26.58),
        (-.51, 26.58), (-.51, -.03), (-22.64, -.03)]
COURT = [(-22.64, -.03), (-.51, -.03), (-.51, 26.5), (-23.4, 26.5), (-23.4, 12.42), (-22.64, 12.42)]
PLACE = dict(name="10 Madison Square West", at=[-73.98963, 40.74272], angle=-29,
             group="building", view=[8, 0, 47, 17.95, 58, -34], detail=88, replace=[BASE])

LIME = ashlar("ddd2bf")
TRIM = "e6dccb"
BRICK = brick("d2c4a9")
PLAIN = brick("c6b598")
DARK = metal("30363d")
GRANITE = "3a3b3e"
PANE = glass("5d7d86")
ROOM = window("8f9a92")
SHOP = window("a39c8b")
ROOF = "a9a499"
DECK = "bcae97"
UNIT = metal("c3c7c7")

DECK_Z, TIER, CORNER, UPPER, PENT = 66.68, 83.25, 87.5, 91.8, 96.4
STEP = (DECK_Z - 10.9) / 14                 # floors 3 to 16
RISE = (TIER - DECK_Z) / 4                  # floors 17 to 20


def level(n):
    return 10.9 + (n - 3) * STEP


def pane(face, bay, floor):
    return ROOM if (bay * 7 + floor * 11 + bay * floor * 3 + face * 5) % 17 < 3 else PANE


def offset(ring, d):
    """Move each edge outward by its own distance and mitre the corners."""
    if not isinstance(d, (list, tuple)):
        d = [d] * len(ring)
    lines = []
    for ((x, y), (u, v)), k in zip(edges(ring), d):
        n = ((u - x) ** 2 + (v - y) ** 2) ** .5
        a, b = (v - y) / n, (x - u) / n
        lines.append((a, b, a * x + b * y + k))
    out = []
    for (a, b, c), (p, q, r) in zip(lines[-1:] + lines[:-1], lines):
        det = a * q - b * p
        out.append(((c * q - b * r) / det, (a * r - c * p) / det))
    return out


def crown(m, ring, z, height, paint, floor=ROOF, thick=.38):
    """A parapet with its inside face, coping and roof deck."""
    inner = offset(ring, -thick)
    m.sides(ring, z, ring, z + height, paint)
    m.cap(ring, z + height, TRIM, holes=[inner])
    m.sides(inner[::-1], z, inner[::-1], z + height, paint)
    m.cap(inner, z, floor)


def sash(m, wall, s, z, w, h, paint, parts=1, out=.09):
    """One glazed opening. Close up it has a transom and slim mullions."""
    wall.panel(s, z, w, h, paint, out)
    if not m.detail:
        return
    wall.panel(s, z + h * .74, w, .09, DARK, out + .04)
    if parts > 1:
        for k in (-.24, .24):
            wall.panel(s + k * w, z, .13, h, DARK, out + .06)
    else:
        for k in (-.17, .17):
            wall.panel(s + k * w, z + h * .77, .06, h * .23, DARK, out + .04)


def wide(m, wall, s, w, face, bay):
    """Tall grouped openings beside each street corner."""
    for first, last in [(3, 5), (6, 8), (9, 11), (12, 14), (15, 16)]:
        low, high = level(first) + .62, level(last) + 3.3
        wall.panel(s, low - .1, w + .22, high - low + .2, DARK)
        for n in range(first, last + 1):
            sash(m, wall, s, level(n) + .62, w, 2.68, pane(face, bay, n), 3)
    if m.detail:
        wall.panel(s, 6.35, w + .75, 3.35, DARK)
    sash(m, wall, s, 6.45, w + .55, 3.15, pane(face, bay, 2), 3)
    shopfront(m, wall, s, w + .6, bay)


def shopfront(m, wall, s, w, bay):
    wall.panel(s, .95, w, 4.05, SHOP if bay in (3, 4, 6, 11) else PANE, .09)
    if m.detail:
        wall.panel(s, .1, w + .16, 5.0, DARK)
        wall.panel(s, 3.45, w, .17, DARK, .14)
        for k in (-.2, .2):
            wall.panel(s + k * w, .95, .09, 4.05, DARK, .14)


def street(m, wall, pairs, face, corner=6.25):
    """A calm brick grid between two tall corner bays."""
    wide(m, wall, corner / 2, 3.35, face, 0)
    wide(m, wall, wall.length - corner / 2, 3.35, face, pairs * 2 + 1)
    span = (wall.length - 2 * corner) / pairs
    mid, run = wall.length / 2, wall.length - 2 * corner
    wall.box(mid, level(4) - .5, run + .5, .8, .42, TRIM)
    for i in range(pairs):
        s = corner + (i + .5) * span
        shopfront(m, wall, s, 4.1, i + face)
        wall.panel(s, 6.35, 4.62, 3.35, DARK)
        wall.panel(s, level(3) + .3, 4.62, 2.95, DARK)
        wall.panel(s, level(15) + .5, 4.62, STEP + 2.9, DARK)
        for j in (0, 1):
            t, bay = s + (j - .5) * span / 2, 2 * i + j + 1
            sash(m, wall, t, 6.45, 1.62, 3.15, pane(face, bay, 2))
            sash(m, wall, t, level(3) + .4, 1.62, 2.75, pane(face, bay, 3))
            for n in range(4, 15):
                if m.detail:
                    wall.panel(t, level(n) + .6, 1.88, 2.58, DARK, .04)
                    wall.panel(t, level(n) + .46, 2.0, .14, TRIM, .1)
                sash(m, wall, t, level(n) + .68, 1.7, 2.42, pane(face, bay, n))
            for n in (15, 16):
                sash(m, wall, t, level(n) + .6, 1.62, 2.65, pane(face, bay, n))
    # Shallow brick piers and plain square accents stand in for the ornament.
    for i in range(pairs + 1):
        s = corner + i * span
        if 0 < i < pairs:
            wall.panel(s, level(15) + .5, .56, STEP + 2.9, TRIM, .26)
            if m.detail:
                wall.box(s, level(15) + .5, .56, .5, STEP + 2.9, TRIM)
                m.column(*wall.xy(s, .12), level(3) + .2, .36, 3.0, TRIM, 8, cap=False)
    if m.detail:
        for i in range(pairs * 2 + 1):
            s = corner + i * span / 2
            wall.box(s, level(4), .62, .22, STEP * 11 + .3, BRICK)
            if 0 < i < pairs * 2:
                for n in range(5, 15):
                    wall.panel(s, level(n) - .28, .46, .46, "b3a07c", .15)


def plain(m, wall, n, low, high, face, w=1.65):
    """Quiet court and party walls. Window positions are estimates."""
    for i in range(n):
        for f in range(low, high + 1):
            s = wall.length * (i + .5) / n
            if not m.detail and f < 14 and face in (5, 6):
                continue                    # Hidden inside the court from afar.
            wall.panel(s, level(f) + .7, w, 2.35, pane(face, i, f), .05)
            if m.detail:
                wall.panel(s, level(f) + 2.4, w, .1, DARK, .09)


def tower_bays(m, wall, n, z, floors, face, tall, only=None):
    """Limestone piers with dark spandrels. Grouped floors share one recess."""
    span = wall.length / n
    for i in range(n) if only is None else only:
        s = (i + .5) * span
        w = span * .69
        wall.panel(s, z + .5, w + .2, (floors - 1) * tall + 3.05, DARK)
        for f in range(floors):
            sash(m, wall, s, z + .6 + f * tall, w, 2.85, pane(face, i, f + 17), 3)


def base(m):
    m.sides(BASE, -.9, BASE, 10.5, LIME)
    m.sides(BASE, 10.5, BASE, DECK_Z, BRICK)
    crown(m, BASE, DECK_Z, .75, LIME, DECK)
    walls = m.walls(BASE)
    street(m, walls[0], 7, 1)
    street(m, walls[2], 5, 2)
    corner = walls[1]
    wide(m, corner, corner.length / 2, 3.35, 3, 0)
    # The belt courses turn the chamfer together with both street fronts.
    for z, h, d in [(10.2, .34, .3), (10.54, .36, .62)] if m.detail else [(10.2, .7, .55)]:
        m.prism(offset(BASE, [d, d, d, 0, 0, 0, 0]), z, z + h, TRIM, bottom=True)
    plain(m, walls[3], 4, 13, 16, 4)
    plain(m, walls[4], 6, 3, 16, 5)
    plain(m, walls[5], 5, 3, 16, 6)
    plain(m, walls[6], 3, 6, 16, 7)
    if m.detail:
        # Dark stone at the foot of each limestone pier.
        for wall, n in ((walls[0], 7), (walls[2], 5)):
            span = (wall.length - 12.5) / n
            for i in range(n + 1):
                wall.box(6.25 + i * span, -.7, 1.45, .34, 1.75, GRANITE)
            for s in (.5, wall.length - .5):
                wall.box(s, -.7, .95, .3, 1.75, GRANITE)
        # Raised blocks punctuate the terrace parapet at the pier lines.
        for wall, n in ((walls[0], 7), (walls[2], 5)):
            span = (wall.length - 12.5) / n
            for i in range(n + 1):
                wall.box(6.25 + i * span, DECK_Z + .75, .7, .4, .32, TRIM, out=-.2)


def entrance(m):
    wall = m.wall(BASE[2], BASE[3])
    wall.box(19.55, 4.95, 12.1, 4.0, .65, DARK, out=2.12, top="4d605f")
    wall.panel(20.5, .75, 3.7, 3.6, warm("c9a36c"), .17)
    if m.detail:
        for i in range(5):
            wall.box(14.6 + i * 2.48, 5.6, .12, 3.7, .1, DARK, out=2.12)
        wall.box(20.5, .7, 2.1, 1.0, 3.0, DARK, out=.55)
        wall.panel(20.5, .95, 1.7, 2.45, warm("d8b680"), 1.08)
        for s in (14.9, 17.65, 23.35, 26.0):
            wall.box(s, 2.3, .28, .22, 1.35, warm("ffdca4"), out=.2)
    for s in (16.5, 22.6):
        m.light(*wall.pt(s, 2.6, 2.2), 4, "ffd096")


def court(m):
    m.prism(COURT, -.6, 6.6, PLAIN, cap="a39d90")
    m.cap(rectangle(-12, 13.2, 15.5, 18), 6.72, turf("7d9159"))
    if m.detail:
        for x, y, w, d in [(-12, 3.0, 15.5, .9), (-12, 23.5, 15.5, .9), (-3.0, 13.2, .9, 17)]:
            m.box(x, y, 6.6, w, d, 1.0, leaf("63814b"), bottom=False)


P, Q = (26.0, -14.1), (28.6, -8.7)          # open chamfer of the setback tower
P2, Q2 = (23.1, -14.1), (27.47, -6.03)
TOWER = [(-7.7, -14.1), P2, Q2, (16.0, 21.2), (3.1, 21.2), (3.1, -.03), (-7.7, -.03)]
SHOULDER = [(14.5, -14.1), P2, Q2, (24.46, 1.17), (21.5, 0), (14.5, -10)]
SET = [(-6.0, -11.8), (22.0, -11.8), (25.3, -7.6), (13.94, 19.4), (3.1, 19.4), (3.1, -.03), (-6.0, -.03)]
CROWN = [(10.9, -9.3), (18.2, -9.3), (20.9, -5), (20.9, -2), (19.4, 1.2), (12.6, 1.2), (10.9, -4)]


def tower(m):
    m.sides(TOWER, DECK_Z, TOWER, TIER, LIME)
    m.cap(TOWER, TIER, DECK)
    walls = m.walls(TOWER)
    # Terrace parapets stop where the upper walls continue to the edge.
    for a, b in ((TOWER[0], (14.5, -14.1)), (SHOULDER[3], TOWER[3]),
                 (TOWER[3], TOWER[4]), (TOWER[6], TOWER[0])):
        rim = m.wall(a, b)
        rim.box(rim.length / 2, TIER, rim.length, .36, .72, LIME, out=-.18, top=TRIM)
    for wall, n, face in ((walls[0], 6, 8), (walls[2], 6, 9), (walls[3], 3, 10),
                          (walls[4], 5, 11), (walls[6], 3, 12)):
        tower_bays(m, wall, n, DECK_Z, 4, face, RISE)
    # The corner carries one more floor than the terraces on either side.
    m.sides(SHOULDER, TIER, SHOULDER, CORNER, LIME)
    m.cap(SHOULDER, CORNER, DECK)
    tower_bays(m, walls[0], 6, TIER, 1, 8, RISE, only=[5])
    tower_bays(m, walls[2], 6, TIER, 1, 9, RISE, only=[0])
    sash(m, walls[0], 24.0, TIER + .6, 1.7, 2.85, PANE)
    sash(m, walls[2], 6.35, TIER + .6, 1.7, 2.85, PANE)
    # Stacked loggias: a recessed glass wall behind two slender corner piers.
    slab = [P2, P, Q, Q2]
    back = m.wall(P2, Q2)
    front = m.wall(P, Q)
    for f in range(5):
        z = DECK_Z + f * RISE
        back.panel(back.length / 2, z + .25, back.length - .8, 3.2, pane(13, 1, f), .06)
        if f:
            m.prism(slab, z - .5, z + .12, LIME if f == 4 else DARK, cap=DECK, bottom=True)
        if m.detail:
            for k in (.3, .7):
                back.panel(back.length * k, z + .25, .14, 3.2, DARK, .1)
            if f:
                front.box(front.length / 2, z + .12, front.length - 1, .06, 1.0,
                          clear_glass("9db7bb"), out=-.12)
    m.prism(slab, CORNER - .75, CORNER, LIME, cap=DECK, bottom=True)
    for pier in ([(25.1, -14.1), P, (26.39, -13.29), (25.4, -13.1)],
                 [(28.21, -9.51), Q, (28.25, -7.87), (27.3, -8.7)]):
        m.prism(offset(pier, .06), DECK_Z, CORNER + .8, LIME, cap=TRIM)
    edge = [SHOULDER[0], P, Q, SHOULDER[3]]
    for a, b in zip(edge, edge[1:]) if m.detail else ():
        rim = m.wall(a, b)
        rim.box(rim.length / 2, CORNER, rim.length, .36, .7, LIME, out=-.18, top=TRIM)
    # Two more recessed floors step around the terrace.
    m.sides(SET, TIER, SET, UPPER, LIME)
    crown(m, SET, UPPER, .75, LIME)
    for wall, n, face in zip(m.walls(SET), (6, 1, 6, 2, 5, 0, 3), range(14, 21)):
        if n:
            tower_bays(m, wall, n, UPPER - RISE, 1, face, RISE)
            if n != 1 and face != 14 and face != 16:
                tower_bays(m, wall, n, TIER, 1, face + 3, RISE)
    tower_bays(m, m.wall(SET[0], SET[1]), 6, TIER, 1, 17, RISE, only=range(4))
    tower_bays(m, m.wall(SET[2], SET[3]), 6, TIER, 1, 18, RISE, only=range(2, 6))
    if m.detail:
        for wall, n in ((walls[0], 6), (walls[2], 6)):
            for i in range(n):
                s = wall.length * i / n
                if i:
                    wall.box(s, DECK_Z, .62, .3, TIER - DECK_Z + .72, LIME)


def fans(m, x, y, z, w, d, h, nx, ny):
    """A low condenser with dark fan openings, simplified to a few sides."""
    if not m.detail and h < 2.1:
        return
    m.box(x, y, z, w, d, h, UNIT, bottom=False)
    if m.detail:
        for i in range(nx):
            for j in range(ny):
                m.column(x + w * ((i + .5) / nx - .5), y + d * ((j + .5) / ny - .5),
                         z + h, min(w / nx, d / ny) * .36, .12, "41474a", 8)


def roof(m):
    m.prism(CROWN, UPPER, PENT, LIME, cap="b9ab95")
    for wall, n in zip(m.walls(CROWN), (2, 1, 1, 1, 2, 0, 0)):
        for i in range(n):
            wall.panel(wall.length * (i + .5) / n, UPPER + .9, wall.length / n * .66, 2.6, PANE)
    if m.detail:
        for a, b in list(edges(CROWN))[:5]:
            rim = m.wall(a, b)
            rim.box(rim.length / 2, PENT, rim.length, .3, .8, LIME, out=-.15, top=TRIM)
    # Lift and plant enclosure, with rows of condensers on its north half.
    m.box(7.95, 4.15, UPPER, 9.1, 9.1, 7.2, metal("a8a69e"), top="8e8d87", bottom=False)
    m.box(7.1, -2.4, UPPER, 11, 4.0, 9.9, LIME, top="a39d90", bottom=False)
    m.box(5.5, -1.0, UPPER + 9.9, 1.6, 1.4, 1.4, UNIT, bottom=False)
    for i in range(3):
        fans(m, 5.2 + i * 2.8, 4.4, UPPER + 7.2, 1.9, 7.6, .95, 1, 5)
    fans(m, 9.6, 14.9, UPPER, 2.6, 6.2, 3.9, 1, 3)
    fans(m, 6.2, 12.3, UPPER, 2.7, 3.9, 3.1, 2, 2)
    fans(m, 5.4, 17.2, UPPER, 3.2, 2.2, 2.2, 3, 2)
    for i in range(3):
        fans(m, 14.1 + i * .55, 8.3 - i * 2.5, UPPER, 2.7, 1.8, 2.0, 3, 1)
    # Screened plant on the 24th Street wing under an open steel frame.
    m.box(-.8, -5.2, UPPER, 8.0, 8.3, 3.9, metal("8b908f"), top="6d7170", bottom=False)
    m.box(7.1, -7.0, UPPER, 5.0, 4.0, .3, "e6e4dd", bottom=False)
    if m.detail:
        for x, y in ((-3, -7.3), (-3, -3.3)):
            fans(m, x, y, UPPER + 3.9, 2.6, 2.6, .5, 1, 1)
        top = [(-4.6, -9.2), (3.0, -9.2), (3.0, -1.2), (-4.6, -1.2)]
        for a, b in edges(top):
            m.beam((*a, UPPER + 5.1), (*b, UPPER + 5.1), .14, UNIT, 4)
            m.beam((*a, UPPER + 3.9), (*a, UPPER + 5.1), .14, UNIT, 4)
        for a, b in ((top[0], top[2]), (top[1], top[3])):
            m.beam((*a, UPPER + 5.1), (*b, UPPER + 5.1), .12, UNIT, 4)
    m.box(14.6, -2.2, PENT, 3.7, 2.9, .4, glass("6fa39a"), bottom=False)
    # Separate low plant pen at the west end of the 1915 roof.
    pen = rectangle(-17.4, -7.6, 7.6, 12.9)
    inner = offset(pen, -.22)
    m.sides(pen, DECK_Z, pen, 70.9, metal("d5d2c8"))
    m.sides(inner[::-1], DECK_Z + 1.9, inner[::-1], 70.9, metal("d5d2c8"))
    m.cap(pen, 70.9, TRIM, holes=[inner])
    m.cap(inner, DECK_Z + 1.9, "777a78")
    fans(m, -19.7, -7.6, DECK_Z + 1.9, 2.0, 11.5, 1.6, 1, 7)
    fans(m, -15.9, -9.5, DECK_Z + 1.9, 2.6, 5.5, 1.6, 2, 3)


def terraces(m):
    """Restrained planting beside the parapets. Exact planter sizes are estimates."""
    if not m.detail:
        return
    south, east = m.wall(BASE[0], BASE[1]), m.wall(BASE[2], BASE[3])
    for wall, spots in ((south, (18, 23.5, 29, 34.5, 40, 45.5)), (east, (8, 13.5, 19, 24.5, 30, 35.5))):
        for s in spots:
            wall.box(s, DECK_Z, 2.7, .6, .5, "8f8577", out=-.85)
            wall.box(s, DECK_Z + .5, 2.5, .5, .75, leaf("6b8450"), out=-.85)
    upper = m.wall(TOWER[2], TOWER[3])
    for s in (14, 19, 24):
        upper.box(s, TIER, 3.2, .55, 1.15, leaf("6b8450"), out=-.8)


def build(m):
    base(m)
    entrance(m)
    court(m)
    tower(m)
    roof(m)
    terraces(m)
