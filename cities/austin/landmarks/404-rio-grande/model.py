"""404 Rio Grande, Austin. A courtyard apartment block wrapped around a garage."""
from art import (
    ashlar, edges, glass, metal, pavers, pavement, rectangle, standing_seam, warm, water,
)

PLACE = dict(
    name="404 Rio Grande", at=[-97.75055, 30.2687], angle=-19, group="building",
    order=98, view=[0, 0, 5, 18.2, 47, 55], detail=62,
    replace=[[0, .58, 3, 3]], anchor=[-15, 28, 19.5],
)

ROOF = 15.1
PARAPET = 16.25
FLOORS = (.72, 4.55, 8.15, 11.72)
LIME = ashlar("ddd0b4")
TRIM = "f0ebdf"
CREAM = "e2d3b3"
WHITE = "e9e6dc"
SAGE = "9aa79c"
FRAME = "e9e5da"
IRON = "34383a"
MEMBRANE = "c8c7c0"
GREEN = standing_seam("5f8b76")
BROWN = standing_seam("75675b")
CONCRETE = "c1bbad"

# Counterclockwise, with each edge's wall colour. C is street stucco, W the
# courtyard stucco, S a projecting accent bay and - a plain wall.
OUTLINE = [
    (41.5, -43.1, "C"), (41.1, -32.3, "-"), (9.0, -32.3, "-"), (9.0, -28.2, "-"),
    (3.6, -28.2, "-"), (3.6, 13.8, "W"), (-8.7, 13.8, "W"), (-8.5, -3.1, "W"),
    (-6.9, -6.1, "W"), (-6.6, -18.4, "W"), (-9.8, -17.6, "W"), (-10.2, -16.4, "S"),
    (-20.0, -13.9, "W"), (-20.3, -14.9, "W"), (-24.9, -14.9, "W"), (-24.9, -11.2, "W"),
    (-24.2, -10.8, "W"), (-24.2, 13.0, "W"), (-24.8, 13.0, "W"), (-24.8, 15.7, "W"),
    (-24.2, 15.7, "W"), (-24.2, 18.7, "S"), (-13.0, 18.7, "W"), (-13.0, 18.1, "S"),
    (-8.9, 18.1, "W"), (-8.9, 19.3, "W"), (-2.2, 19.3, "W"), (-2.2, 18.3, "S"),
    (1.6, 18.3, "W"), (1.6, 19.3, "W"), (13.9, 19.3, "W"), (13.9, 18.0, "S"),
    (26.0, 18.3, "W"), (26.0, 20.2, "W"), (39.4, 20.2, "C"), (39.4, 40.0, "C"),
    (16.0, 39.4, "C"), (16.0, 40.4, "S"), (-2.8, 40.0, "C"), (-2.8, 39.0, "C"),
    (-17.7, 39.0, "C"), (-17.7, 39.6, "C"), (-37.0, 39.2, "C"), (-41.4, 39.2, "C"),
    (-44.7, 39.2, "-"), (-44.7, 22.3, "C"), (-46.0, 22.3, "S"), (-46.0, 3.2, "C"),
    (-45.2, 3.2, "C"), (-45.2, -12.0, "C"), (-45.2, -21.3, "C"), (-38.5, -29.4, "C"),
    (7.8, -42.8, "C"), (16.1, -44.2, "S"), (22.5, -43.2, "C"),
]
TINT = {"C": CREAM, "W": WHITE, "S": SAGE, "-": CREAM}

# Condenser groups around their vent shafts, at clusters of high laser returns.
PLANT = [(-31, 30, 0), (-13, 28, 0), (5, 28, 0), (25, 29.5, 0), (-35, 15.5, 1),
         (-35, 0, 1), (-35, -13.5, 1), (-24, -23.5, 0), (-5.5, -29.5, 0),
         (15, -36.5, 0), (27, -36.5, 0), (-1.5, -10, 1), (-1.2, 8, 1)]


POOL = [
    (-17.6, 12.6), (-18.6, 13.5), (-19.4, 13.7), (-19.9, 13.4), (-20.3, 12.7), (-20.2,
    -1.2), (-20.0, -4.2), (-19.6, -4.5), (-13.9, -4.2), (-14.5, -1.9), (-14.6, -0.1),
    (-12.6, 5.7), (-12.4, 7.9), (-12.9, 10.1), (-13.7, 11.8), (-14.8, 13.3), (-15.7, 13.7),
]


def lamp(i, j, k):
    """The same few occupied rooms at both scales."""
    return (i*7 + j*11 + k*5 + i*j) % 13 in (2, 7)


def opening(w, s, z, on, door):
    m = w.model
    width, high = (1.86, 2.42) if door else (1.96, 1.86)
    low = z - (.42 if door else 0)
    pane = warm("56616a") if on else glass("3f4e59")
    if not m.detail:
        w.panel(s, low, width, high, pane, .06)
        return
    w.panel(s, low-.1, width+.26, high+.2, FRAME, .05)
    w.panel(s, low, width, high, pane, .1)
    w.panel(s, low, .1, high, IRON, .14)
    if door:
        w.box(s, low-.18, 2.5, .56, .14, IRON, .3)
        w.panel(s, low+.88, 2.5, .09, IRON, .57)
        for q in (-1.2, -.6, 0, .6, 1.2):
            w.panel(s+q, low-.04, .055, .94, IRON, .57)
    else:
        w.panel(s, low+high*.5, width, .08, IRON, .14)


def dress(m, w, i, kind):
    """One facade: limestone base, stucco above, windows, belt and cornice."""
    c, n = w.length/2, w.length
    court = kind == "W" or 9 < i < 33
    top = 4.05 if not court else .72
    w.panel(c, -6.5, n, top+6.5, LIME, 0)
    w.panel(c, top, n, PARAPET-top, TINT[kind], 0)
    if n > 1:
        w.box(c, PARAPET-.62, n+.3, .42, .62, TRIM, .13)
        if m.detail and not court:
            w.box(c, 3.93, n+.1, .2, .26, TRIM, .08)
    if kind == "-" or n < 2.4:
        return
    count = max(1, round((n-.5)/4.15))
    for k in range(count):
        s = n*(k+.5)/count
        for j, z in enumerate(FLOORS):
            door = j > 0 and (k+i) % 3 == 1
            opening(w, s, z, lamp(i, j, k), door)


def skirt(m, a, b, inner):
    """Steep metal roof on a shallow bay beside the corner pavilion."""
    w = m.wall(a, b)
    c = w.length/2
    w.panel(c, -6.5, w.length, 10.55, LIME, 0)
    w.panel(c, 4.05, w.length, 7.6, CREAM, 0)
    m.quad(w.pt(0, 11.65, .28), w.pt(w.length, 11.65, .28),
           w.pt(w.length, PARAPET, -inner), w.pt(0, PARAPET, -inner), BROWN)
    for s in (0, w.length):
        p = [w.pt(s, -6.5), w.pt(s, -6.5, -inner), w.pt(s, PARAPET, -inner), w.pt(s, 11.65)]
        m.quad(*(p[::-1] if s == 0 else p), CREAM)
    if m.detail:
        w.box(c, 11.5, w.length, .34, .2, TRIM, .17)
    count = max(1, round(w.length/4))
    for k in range(count):
        for j, z in enumerate(FLOORS[:3]):
            opening(w, w.length*(k+.5)/count, z, lamp(3, j, k), j > 0 and k % 2 == 1)


def pavilion(m):
    """Limestone corner bay with a green hipped roof at Fifth and West."""
    plan = rectangle(-44.1, 37.0, 5.8, 6.4)
    m.prism(plan, -6.5, 14.9, LIME, cap=False)
    eave = rectangle(-44.1, 37.0, 7.0, 7.6)
    m.prism(eave, 14.9, 15.2, TRIM, cap=False, bottom=True)
    m.prism(eave, 15.2, 18.0, GREEN, roof=rectangle(-44.1, 37.0, .3, .9))
    for i, w in enumerate(m.walls(plan)):
        if i in (2, 3):
            for j, z in enumerate(FLOORS):
                opening(w, w.length/2, z, lamp(i, j, 1), 0 < j < 3)


def garage(m):
    """An open ramped deck, with laser levels at each end, behind the street wall."""
    def west(y): return 10.6 + max(0, 3-y)*.0515
    def east(y): return 10.6 - max(0, 3-y)*.0515
    y0, y1, y2, xa, xm, xb = -32.3, 3, 16.7, 3.6, 20.8, 39.5
    deck = pavement(CONCRETE)
    m.quad((xa, y0, west(y0)), (xm, y0, west(y0)), (xm, y1, 10.6), (xa, y1, 10.6), deck)
    m.quad((xm, y0, east(y0)), (xb, y0, east(y0)), (xb, y1, 10.6), (xm, y1, 10.6), deck)
    m.quad((xa, y1, 10.6), (xb, y1, 10.6), (xb, y2, 10.6), (xa, y2, 10.6), deck)
    # The split between the ramps, with a low barrier along the high side.
    m.quad((xm, y1, 10.6), (xm, y0, east(y0)), (xm, y0, west(y0)+.8), (xm, y1, 11.4), CONCRETE)
    m.quad((xm-.25, y0, west(y0)), (xm-.25, y1, 10.6), (xm-.25, y1, 11.4), (xm-.25, y0, west(y0)+.8), CONCRETE)
    m.quad((xm-.25, y0, west(y0)+.8), (xm-.25, y1, 11.4), (xm, y1, 11.4), (xm, y0, west(y0)+.8), TRIM)
    # Street wall. Its coping follows the ramp.
    def run(a, b, za, zb):
        w = m.wall(a, b)
        n = w.length
        m.quad(w.pt(0, -6.5), w.pt(n, -6.5), w.pt(n, zb), w.pt(0, za), CREAM)
        m.quad(w.pt(n, zb-1.1, -.3), w.pt(0, za-1.1, -.3), w.pt(0, za, -.3), w.pt(n, zb, -.3), CREAM)
        m.quad(w.pt(0, za, .14), w.pt(n, zb, .14), w.pt(n, zb, -.3), w.pt(0, za, -.3), TRIM)
        m.quad(w.pt(0, za-.3, .14), w.pt(n, zb-.3, .14), w.pt(n, zb, .14), w.pt(0, za, .14), TRIM)
        return w
    face = run((xb, y0), (xb, y1), east(y0)+1.1, 11.7)
    run((xb, y1), (xb, 9.3), 11.7, 11.7)
    run((30.4, y2), (xa, y2), 11.7, 11.7)
    face = m.wall((xb, y0), (xb, 9.3))
    n = face.length
    face.panel(n/2, -6.5, n, 7.3, LIME, .05)
    count = 8
    for k in range(count+1):
        s = .75+(n-1.5)*k/count
        face.box(s, -2.5, 1.25, .5, 10.4 if k % 2 else 9.0, LIME, .22)
    for k in range(count):
        s = .75+(n-1.5)*(k+.5)/count
        if k == 2:  # vehicle entrance
            face.panel(s, -.9, 3.7, 3.5, "252b2f", .09)
            face.panel(s, 4.3, 3.35, 1.9, "383d3f", .07)
            continue
        face.panel(s, 7.35, 3.35, 1.25, "383d3f", .07)
        for z in (1.1, 4.3):
            face.panel(s, z, 3.35, 1.9, "383d3f", .07)
            if m.detail:
                face.panel(s, z-.2, 3.5, .2, TRIM, .1)
                for q in (-1.1, -.37, .37, 1.1):
                    face.panel(s+q, z, .07, 1.9, "71736c", .11)
                face.panel(s, z+.92, 3.35, .07, "71736c", .11)
    for y in (-26, -17, -8, 1):
        if m.detail:
            m.column(xm-.12, y, west(y)+.6, .08, 5.0, "8d9090", 5)
            m.box(xm-.12, y, west(y)+5.6, 1.5, .3, .13, "8d9090")
        m.light(xm-.12, y, west(y)+5.45, 8, "ffd6a0", True)
    if m.detail:
        for x, length, rise in ((6.4, 5, west), (17.8, 5, west), (23.7, 5, east), (36.4, 5, east)):
            for k in range(12):
                y = -29.5+k*2.72
                z = rise(y)+.05
                dz = rise(y+.12)-rise(y)
                m.quad((x-length/2, y, z), (x+length/2, y, z), (x+length/2, y+.12, z+dz),
                       (x-length/2, y+.12, z+dz), "ece9df")


def stair_tower(m):
    """Garage lift and stair tower. Diagonal ribs brace its recessed roof."""
    x, y, wide, deep = 34.95, 13.1, 9.3, 7.7
    plan = rectangle(x, y, wide, deep)
    m.prism(plan, -6.5, 17.3, CREAM, cap=False)
    inner = rectangle(x, y, wide-.7, deep-.7)
    m.sides(inner[::-1], 16.1, inner[::-1], 17.3, TRIM)
    m.cap(inner, 16.1, MEMBRANE)
    m.cap(plan, 17.3, TRIM, holes=[inner[::-1]])
    face = m.wall(plan[1], plan[2])
    face.panel(deep/2, -6.5, deep, 10.55, LIME, .05)
    for z in (5.0, 9.0, 13.0):
        for s in (2.2, 5.5):
            face.panel(s, z, 1.7, 2.2, "383d3f", .07)
    if m.detail:
        face.box(deep/2, 3.95, deep+.1, .3, .25, TRIM, .1)
        for a, b in ((inner[0], inner[2]), (inner[1], inner[3])):
            m.beam((*a, 17.0), (*b, 17.0), .09, TRIM, 4)


def entrance(m):
    """Arched limestone gate between the lift tower and north wing."""
    w = m.wall((39.5, 16.9), (39.5, 20.2))
    w.panel(1.65, -6.5, 3.3, 12.0, LIME, 0)
    m.quad(w.pt(0, 5.5), w.pt(3.3, 5.5), w.pt(3.3, 5.5, -.7), w.pt(0, 5.5, -.7), TRIM)
    m.quad(w.pt(3.3, -.5, -.7), w.pt(0, -.5, -.7), w.pt(0, 5.5, -.7), w.pt(3.3, 5.5, -.7), LIME)
    w.arch(1.65, -.6, 2.15, 4.3, "3b3530", .06, 8 if m.detail else 4)
    m.light(*w.pt(1.65, 3.0, .7), 5, "ffc27a", True)
    if m.detail:  # planters and a blank hanging sign
        for y in (15.0, 22.0):
            m.box(40.4, y, -1.2, 1.4, 3.0, 1.9, LIME, top="6f8b52")
        m.box(40.5, 16.0, 4.9, 1.9, .1, .1, IRON)
        m.box(40.7, 16.0, 3.75, 1.4, .14, .95, "d9bd72")


def courtyard(m):
    """Red paved terrace, planting and the pool from the municipal outline."""
    floor = [(-24.9, -14.9), (-6.5, -18.5), (-6.5, -3), (-8.7, 13.8), (3.6, 13.8),
             (39.0, 16.7), (39.0, 20.2), (-24.9, 20.2)]
    m.cap(floor, .35, pavers("b87564"))
    pool = POOL
    cx = sum(x for x, _ in pool)/len(pool)
    cy = sum(y for _, y in pool)/len(pool)
    rim = [(cx+(x-cx)*1.16, cy+(y-cy)*1.09) for x, y in pool]
    m.prism(rim, .35, .5, "ece3cf")
    m.cap(pool, .56, water("49b9cf"))
    m.light(cx, cy, 2.2, 7, "74dbe8")
    for x, y, high in ((-11.5, 14.7, 9.8), (-22.6, 8.5, 7.5), (-20.6, -6.8, 9.6), (-12.8, -2.5, 7.4)):
        m.tree(x, y, .35, high, "oak")
    if m.detail:
        for k in range(5):
            for x in (-22.5, -10.4):
                m.box(x, -.3+k*1.75, .36, 1.75, .66, .34, "a65c42", bottom=False)


def rooftop(m):
    m.cap([p[:2] for p in OUTLINE], ROOF, MEMBRANE)
    # Rear faces of the parapet, so the roof reads as a shallow tray.
    for a, b in edges([p[:2] for p in OUTLINE]):
        w = m.wall(a, b)
        n = w.length
        m.quad(w.pt(n, ROOF, -.3), w.pt(0, ROOF, -.3), w.pt(0, PARAPET, -.3), w.pt(n, PARAPET, -.3), WHITE)
        m.quad(w.pt(0, PARAPET), w.pt(n, PARAPET), w.pt(n, PARAPET, -.3), w.pt(0, PARAPET, -.3), TRIM)
    m.box(-32, 22.7, ROOF, 7.2, 4.0, 3.0, "d5d0c4", bottom=False)
    # Smaller stair heads by the garage and at the south-east corner.
    m.box(6.1, 12.0, 8, 5, 3.5, 7.8, CREAM, top=MEMBRANE, bottom=False)
    m.box(6.3, -30.2, ROOF, 4.8, 3.6, 1.35, TRIM, top=MEMBRANE, bottom=False)
    m.box(37.6, -35.3, ROOF, 5.2, 4.4, 1.4, TRIM, top=MEMBRANE, bottom=False)
    # Green shed roof over the bay facing the garage.
    m.quad((13.9, 17.2, 13.7), (26, 17.5, 13.7), (26, 18.28, 14.7), (13.9, 17.98, 14.7), GREEN)
    for x, y, turned in PLANT:
        m.box(x, y, ROOF, 1.8, 1.8, 1.3, "bcb9b1", bottom=False)
        for side in (-2, 2):
            if m.detail:
                for k in range(5):
                    u, v = (k-2)*1.02, side
                    if turned:
                        u, v = v, u
                    m.box(x+u, y+v, ROOF, .78, .78, .86, metal("747b7d"), top="4b5254", bottom=False)
            else:
                u, v, a, b = (side, 0, .8, 4.9) if turned else (0, side, 4.9, .8)
                m.box(x+u, y+v, ROOF, a, b, .86, "6b7274", bottom=False)
    if m.detail:  # seams where the long membrane roofs meet
        m.box(-34.7, 4.2, ROOF, 20, .28, .22, "c6c4bc", bottom=False)
        m.box(-1.6, -19, ROOF, 9.4, .28, .22, "c6c4bc", bottom=False)


def build(m):
    ring = [p[:2] for p in OUTLINE]
    for i, (a, b) in enumerate(edges(ring)):
        dress(m, m.wall(a, b), i, OUTLINE[i][2])
    skirt(m, (-46.2, 33.7), (-46.2, 22.4), 1.5)
    pavilion(m)
    garage(m)
    stair_tower(m)
    entrance(m)
    courtyard(m)
    rooftop(m)
