"""Dark metal bays, an irregular white grid and scattered balconies on five joined lots."""
from math import atan2, cos, hypot, sin
from art import clear_glass, glass, metal, rectangle, warm, water

PLACE = dict(name="The Fleet", at=[-73.9823193, 40.6923366], angle=0,
             group="tower", order=188, detail=84, view=[12, 0, 48, 18.05, 46, 8],
             anchor=[12, 8, 96],
             replace=[[0, 0, 5, 5], [9.7, -13, 4, 4], [26.8, -4.3, 4, 4],
                      [28.5, 20.2, 5, 5], [26.1, 37.5, 5, 5]])

# The outer edge of five touching survey footprints. The notch is a light court.
SITE = [(-13.1, 10.3), (-.9, -20.4), (29.4, -22.3), (30.6, 6.2), (38.2, 5.8),
        (39.5, 44.5), (13.7, 45.7), (12.7, 30.5), (19, 30.2), (18, -2.9),
        (12.2, -2.8), (6.2, 9.5)]
#        Flatbush, Willoughby, 112 Fleet, its north side, Fleet Place, then lot lines
SETBACK = [1.2, 1.5, .9, 0, 1.5, 0, 0, 0, 0, 0, 0, 0]
STREET = (0, 1, 4)

SHOP, STOREY = 4.8, 2.95        # 29 storeys below the 90.4 m main roof
PODIUM, ROOF = SHOP+6*STOREY, 90.4
RISE = (ROOF-1.5-PODIUM)/22

DARK, WHITE = metal("42454b"), metal("e4e1da")
BRONZE, PANEL = metal("8d7469"), "d5d1c9"
COPPER, PANE = metal("a4735a"), glass("52687a")
ROOM, STORE = warm("66737c"), warm("7b7468")


def inset(ring, amounts):
    """Move each side in by its own setback and intersect the neighbors."""
    lines = []
    for i, (x, y) in enumerate(ring):
        u, v = ring[(i+1) % len(ring)]
        n = hypot(u-x, v-y)
        dx, dy = (u-x)/n, (v-y)/n
        lines.append((x-dy*amounts[i], y+dx*amounts[i], dx, dy))
    out = []
    for i, (x, y, a, b) in enumerate(lines):
        p, q, c, d = lines[i-1]
        t = ((x-p)*b-(y-q)*a)/(c*b-d*a)
        out.append((p+c*t, q+d*t))
    return out


TOWER = inset(SITE, SETBACK)


def pick(*key):
    """A repeatable value from 0 to 99, independent of model detail."""
    n = 17
    for k in key:
        n = (n*131+k*977+61) % 65521
        n = (n*n+k*37+11) % 65521
    return n % 100


def rooms(m, w, side, z, step, floors, first, bay, street):
    """Dark panes in one shell. Occupied rooms keep the same place at a distance."""
    n = max(1, round(w.length/bay))
    pitch = w.length/n
    sizes = ((-.235, .37), (.235, .37)) if street else ((0, .34),)
    tall = step*(.69 if street else .56)
    for j in range(n):
        x = pitch*(j+.5)
        if not m.detail:
            w.panel(x, z+.35, pitch*(.82 if street else .34), floors*step-.7, PANE, .045)
        for f in range(floors):
            b = z+f*step+step*.2
            for k, (dx, wide) in enumerate(sizes):
                on = pick(side, first+f, j) < 19 and (k == 0 or pick(side, first+f, j, 5) < 55)
                if on or m.detail:
                    w.panel(x+dx*pitch, b, wide*pitch, tall, ROOM if on else PANE,
                            .055 if m.detail else .1)
    return n, pitch


def podium(m):
    for i, w in enumerate(m.walls(SITE)):
        street = i in STREET
        w.panel(w.length/2, -2, w.length, PODIUM+2, DARK if street else PANEL, 0)
        if i in (2, 3):              # Party walls behind 112 Fleet Place
            continue
        n, pitch = rooms(m, w, i, SHOP, STOREY, 6, 1, 3.35 if street else 4.3, street)
        if not street:
            continue
        for j in range(n):
            x = pitch*(j+.5)
            w.panel(x, .35, pitch*.86, 3.35, STORE if pick(i, j) < 48 else PANE, .06)
            if m.detail:
                w.panel(x, 2.95, pitch*.86, .1, DARK, .09)
        w.box(w.length/2, 4.05, w.length, .5, .5, DARK, .22)
        groups = max(2, round(n/2))
        for j in range(groups+1):    # Deep white frames, two bays apart
            x = .45+(w.length-.9)*j/groups
            if m.detail:
                w.box(x, 0, .82, .42, PODIUM-.9, WHITE, .2)
            else:
                w.panel(x, 0, .82, PODIUM-.9, WHITE, .4)
        w.box(w.length/2, PODIUM-1.05, w.length+.4, .46, 1.75, WHITE, .21)
        if m.detail:
            for f in range(1, 6):
                w.panel(w.length/2, SHOP+f*STOREY-.13, w.length, .3,
                        BRONZE if f % 2 else WHITE, .12)
    m.cap(SITE, PODIUM, "a9aaa5")


def shaft(m):
    for i, w in enumerate(m.walls(TOWER)):
        street = i in STREET
        z, floors, first = PODIUM, 22, 7
        if i in (2, 3):              # The neighboring roof is 38.1 m above ground
            z, floors, first = PODIUM+6*RISE, 16, 13
        w.panel(w.length/2, PODIUM, w.length, ROOF-PODIUM, DARK if street else PANEL, 0)
        n, pitch = rooms(m, w, i, z, RISE, floors, first,
                         3.05 if street else 4.1, street)
        if not street:
            if m.detail:
                for f in range(3, floors, 3):
                    w.panel(w.length/2, z+f*RISE-.05, w.length, .09, "77797a", .035)
            continue
        for j in range(n+1):
            x = min(max(pitch*j, .24), w.length-.24)
            major = j in (0, n) or pick(i, j, 3) < 62
            w.panel(x, PODIUM, .48 if major else .24, ROOF-PODIUM,
                    WHITE if major else BRONZE, .16 if major else .125)
        # White floor lines run in blocks of bays. The rest stay dark.
        for f in range(1, 22):
            j = 0
            while j < n:
                end = min(n, j+2)
                if pick(i, j//2, f//5, 9) < 66:
                    while end < n and pick(i, end//2, f//5, 9) < 66:
                        end = min(n, end+2)
                    w.panel(pitch*(j+end)/2, PODIUM+f*RISE-.17, pitch*(end-j), .42, WHITE, .105)
                elif m.detail:
                    w.panel(pitch*(j+end)/2, PODIUM+f*RISE-.1, pitch*(end-j), .22, BRONZE, .09)
                j = end
        for j in range(0, n, 2):     # Broad alternating panels at the crown
            end = min(n, j+2)
            w.panel(pitch*(j+end)/2, ROOF-1.8, pitch*(end-j), 2.5,
                    (WHITE, BRONZE, WHITE, DARK)[(j//2+i) % 4], .19)
    m.cap(TOWER, ROOF, "aaa9a3")


def balcony(m, ring, z):
    """A rounded copper tray. Its last edge lies on the building."""
    m.prism(ring, z-.42, z, COPPER, "b7a995", bottom=True)
    if m.detail:
        rail = clear_glass("a9c8d2")
        for a, b in zip(ring, ring[1:]):
            w = m.wall(a, b)
            w.panel(w.length/2, z, w.length, 1.05, rail, -.04)
            w.panel(w.length/2, z+1.05, w.length, .07, metal("c7c4bc"), -.03)


def balconies(m):
    walls = m.walls(TOWER)
    # Wall, distance along it, width, floor. The scatter follows no single stack.
    spots = {0: ((3.2, 5, (2, 6, 13, 18)), (9.4, 5.8, (1, 4, 8, 11, 15, 20)),
                 (16.2, 6.2, (3, 6, 9, 12, 14, 19)), (22.6, 4.6, (2, 7, 10, 16))),
             1: ((8.1, 5.8, (2, 4, 9, 11, 15, 19)), (14.8, 6.2, (1, 7, 10, 16)),
                 (20.2, 5, (5, 12, 19)), (25.2, 4.8, (3, 8, 13, 20))),
             4: ((4.2, 5, (2, 6, 11, 17)), (12, 6, (4, 9, 13, 19)),
                 (20.5, 6.2, (1, 7, 12, 16, 20)), (30, 5.6, (3, 10, 14, 18)))}
    for side, columns in spots.items():
        w = walls[side]
        for x, wide, floors in columns:
            a, b = x-wide/2, x+wide/2
            shape = ((a, 0), (a, 1.05), (a+.55, 1.65), (b-.55, 1.65), (b, 1.05), (b, 0))
            if not m.detail:
                shape = ((a, 0), (a+.2, 1.6), (b-.2, 1.6), (b, 0))
            for f in floors:
                balcony(m, [w.xy(*p) for p in shape], PODIUM+f*RISE)
    a, b = walls[0], walls[1]
    n = a.length
    ring = [a.xy(n-4, 0), a.xy(n-4, 1.05), a.xy(n-3.4, 1.65), a.xy(n+.35, 1.65),
            b.xy(-.35, 1.65), b.xy(3.4, 1.65), b.xy(4, 1.05), b.xy(4, 0)]
    if not m.detail:
        ring = [ring[0], ring[2], ring[3], ring[4], ring[5], ring[7]]
    for f in (1, 3, 5, 8, 10, 12, 14, 16, 18, 20):
        # The two wall ends stay outside the corner, so the tray wraps it.
        balcony(m, ring+[TOWER[1]], PODIUM+f*RISE)


def roof(m):
    a = m.wall(TOWER[0], TOWER[1])
    turn = atan2(TOWER[1][1]-TOWER[0][1], TOWER[1][0]-TOWER[0][0])
    # Timber deck and pool beside Flatbush, sheltered by the pale stair and lift block.
    m.box(*a.xy(15.7, -5), ROOF, 20.4, 7.8, .24, "a57b5e", turn, bottom=False)
    m.box(*a.xy(15.7, -4.6), ROOF+.24, 14.4, 4.6, .16, "ddd0ba", turn, bottom=False)
    m.box(*a.xy(15.7, -4.6), ROOF+.4, 13.4, 3.6, .05, water("4aaeb9"), turn, bottom=False)
    blocks = [(*a.xy(16.4, -12), 13, 5.4, 6.2, turn), (22.7, -9.4, 9.6, 13, 5.2, -.062),
              (28.7, 25, 9, 19, 5.2, -.034)]
    for x, y, wide, deep, high, angle in blocks:
        m.box(x, y, ROOF, wide, deep, high, "d9d2c6", angle, "a7a9a7", bottom=False)
        ring = rectangle(x, y, wide+.16, deep+.16, angle)
        m.sides(ring, ROOF+high-.35, ring, ROOF+high+.3, WHITE)
        if m.detail:
            for w in m.walls(rectangle(x, y, wide, deep, angle)):
                w.panel(w.length/2, ROOF+3.1, w.length, .08, "77797a", .035)
                w.panel(w.length*.3, ROOF+.25, 1.1, 2.15, DARK, .05)
        for t in (-.27, .23):    # Fans on each plant roof
            u, v = (0, deep*t) if deep > wide else (wide*t, 0)
            px, py = x+u*cos(angle)-v*sin(angle), y+u*sin(angle)+v*cos(angle)
            m.box(px, py, ROOF+high, 2.6, 2.6, 1.25, "9ea7a8", angle, bottom=False)
            m.column(px, py, ROOF+high+1.25, .85, .16, "4d585e", 10 if m.detail else 5)
    # Low parapet with a glass guard, continuous around all five lots.
    guard = clear_glass("b3ced5")
    for i, w in enumerate(m.walls(TOWER)):
        w.box(w.length/2, ROOF, w.length, .34, .7, WHITE if i in STREET else PANEL, -.17)
        if m.detail:
            w.panel(w.length/2, ROOF+.7, w.length, .85, guard, -.16)
    if m.detail:
        for s in (6.9, 24.6):
            x, y = a.xy(s, -4)
            m.box(x, y, ROOF+.24, 1.6, 3, .8, "765b48", turn, bottom=False)
            m.tree(x, y, ROOF+1, 3, "Amelanchier")
        for x, y in ((35.3, 13), (35.9, 23), (36.4, 34), (22, 40), (31, 40)):
            m.box(x, y, ROOF, 1.5, 3.8, .75, "765b48", -.034, bottom=False)
            m.tree(x, y, ROOF+.7, 2.5, "Amelanchier")
        for s in (8, 14, 20):
            m.light(*a.xy(s, -8.3), ROOF+2.2, 4.5, "ffbf84", True)


def build(m):
    podium(m)
    shaft(m)
    balconies(m)
    roof(m)
