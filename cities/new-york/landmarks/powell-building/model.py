"""Powell Building, 105 Hudson Street: marble base, stacked orders, copper cornice."""
from math import cos, pi, sin

from art import ashlar, brick, glass, metal, rectangle, warm

PLACE = dict(name="Powell Building", at=[-74.0090037, 40.7195273], angle=-6.98,
             group="building", view=[2, -3, 23, 19.05, 49, -47], anchor=[0, 0, 49],
             replace=[[(-15.3, -10.4), (13.5, -10.4), (13.5, 11.6),
                       (-11.4, 11.6), (-11.4, 7.3), (-2, 7.3), (1, 3.8), (-15.3, 3.8)]])

MARBLE = ashlar("e2e4dc")
WHITE = "eceee6"
JOINT = "b6bbb5"
BODY = brick("ccae93")
TRIM = "dac8b1"
SHADE = "a4866e"
REAR = brick("a67861")
COPING = "d8d0c2"
COPPER = "5f8275"
COPPER_DARK = "456a5e"
APRON = "6d8a7e"
FRAME = "4c4640"
DECK = "8b857d"
PANES = ("3c4c57", "465a66", "334550")

W, E, S, N = -15.72, 13.95, -10.79, 11.98
ROOF, TOP = 43.3, 45.42
# The light court sits behind the west arm. Lidar places its low roof near 5.7 m.
COURT = [(-11.85, 5.7), (-2.4, 5.7), (-.1, 3.6), (-.1, 1.2), (-7.3, 1.2), (-7.3, 3.7)]
PLAN = [(W, S), (E, S), (E, N), (-11.85, N)] + COURT + [(W, 3.7)]

# Bay centre, kind. "order" bays stand between engaged columns, "arch" bays between them.
FRANKLIN = [(3.2, "order"), (9.15, "arch"), (14.84, "arch"), (20.53, "arch"), (26.47, "order")]
HUDSON = [(2.65, "order"), (7.8, "arch"), (12.8, "order"), (16.8, "order"), (20.6, "order")]
COLUMNS = ([.5, 1.2, 5.45, 6.12, 23.55, 24.22, 28.47, 29.17],
           [.5, 4.95, 10.7, 14.8, 18.7, 22.3])
# Slightly advanced end pavilions, by street.
PAVILIONS = ([(0, 6.5), (23.17, 29.67)], [(0, 5.3), (10.35, 22.77)])
UPPER = ([3.2, 9.15, 14.84, 20.53, 26.47], [2.65, 6.45, 9.2, 12.8, 16.8, 20.6])
PIERS = ([.55, 6.15, 12, 17.68, 23.52, 29.12], [.55, 4.75, 7.82, 10.85, 14.8, 18.7, 22.25])


def pane(side, floor, bay, chance=17):
    seed = (floor*131 + bay*67 + side*211 + floor*bay*19) % 997
    if (seed*seed + 41*seed) % 101 < chance:
        return warm("71858c")
    return glass(PANES[seed % 3])


def opening(m, w, s, z, width, h, paint, pair=False, sill=True, out=.07):
    """A dark opening with a pale surround. The pane is identical at both scales."""
    if m.detail:
        w.panel(s, z-.16, width+.44, h+.38, TRIM, out-.03)
    w.panel(s, z, width, h, paint, out)
    if m.detail:
        w.panel(s, z, .3 if pair else .09, h, TRIM if pair else FRAME, out+.03)
        for t in ((-1, 1) if pair else (0,)):
            w.panel(s+t*width*.3, z+h*.52, width*(.36 if pair else .96), .08, FRAME, out+.025)
        if sill:
            w.box(s, z-.24, width+.5, .3, .16, TRIM, .12)


def pediment(m, w, s, z, width, rise=.62):
    """Bracketed gable over a window, drawn as one shallow wedge."""
    a, b = s-width/2, s+width/2
    if not m.detail:
        m.tri(w.pt(a, z, .2), w.pt(b, z, .2), w.pt(s, z+rise, .2), TRIM)
        return
    d = .42
    w.box(s, z-.18, width, d, .2, TRIM, d/2)
    m.tri(w.pt(a, z+.02, d-.1), w.pt(b, z+.02, d-.1), w.pt(s, z+rise, d-.1), SHADE)
    for u, v in ((a, s), (s, b)):
        za, zb = (z+.02, z+rise) if u == a else (z+rise, z+.02)
        m.quad(w.pt(u, za, d), w.pt(v, zb, d), w.pt(v, zb+.17, d), w.pt(u, za+.17, d), TRIM)
        m.quad(w.pt(u, za+.17, d), w.pt(v, zb+.17, d), w.pt(v, zb+.17, 0), w.pt(u, za+.17, 0), TRIM)
    for t in (-1, 1):
        w.box(s+t*(width/2-.2), z-.72, .2, .3, .55, TRIM, .15)
    w.box(s, z-.02, .5, .2, .4, TRIM, d-.02)


def archivolt(m, w, s, spring, inner, outer, out, tint):
    n = 12 if m.detail else 6
    def at(i, r, o):
        a = pi*i/n
        return w.pt(s+r*cos(a), spring+r*sin(a), o)
    for i in range(n):
        m.quad(at(i, inner, out), at(i, outer, out), at(i+1, outer, out), at(i+1, inner, out), tint)
        if m.detail:
            m.quad(at(i, outer, out), at(i, outer, 0), at(i+1, outer, 0), at(i+1, outer, out), tint)


def oval(m, w, s, z, rx, rz, tint, out, n):
    ring = [w.pt(s+rx*cos(2*pi*i/n), z+rz*sin(2*pi*i/n), out) for i in range(n)]
    for i in range(1, n-1):
        m.tri(ring[0], ring[i], ring[i+1], tint)


def fan(m, w, s, z, r1, r2, count):
    """Radiating joints of the rusticated voussoirs."""
    for i in range(1, count):
        a = pi*i/count
        x, y, k = cos(a), sin(a), .035
        m.quad(*(w.pt(s+r*x+e*k*y, z+r*y-e*k*x, .05)
                 for r, e in ((r1, 1), (r2, 1), (r2, -1), (r1, -1))), JOINT)


def course(m, walls, z, h, out, tint, pavilion=0, top=None):
    """A projecting band wrapping the street corner without a doubled top face."""
    for i, w in enumerate(walls):
        extra = out if i == 0 else 0
        w.box((w.length+extra)/2, z, w.length+extra, out, h, tint, out/2, top)
        if pavilion:
            for a, b in PAVILIONS[i]:
                w.box((a+b)/2, z, b-a, pavilion, h, tint, out+pavilion/2, top)


def door(m, w, s, side):
    w.panel(s, .15, 1.75, 3.55, glass("40382f"), .08)
    if m.detail:
        for x in (-1.08, 1.08):
            for j in range(5):
                w.box(s+x, .1+j*.76, .5 if j % 2 else .36, .2, .42, WHITE, .1)
        w.panel(s, .15, .09, 2.6, FRAME, .11)
        w.panel(s, 2.75, 1.75, .1, FRAME, .11)
        for x in (-1.15, 1.15):
            w.box(s+x, 3.95, .28, .45, .75, WHITE, .22)
        w.box(s, 3.95, .55, .3, .75, WHITE, .15)
        w.box(s, .02, 2.3, .7, .15, "a7aaa5", .35)
    w.box(s, 4.7, 3, .75, .25, WHITE, .37)


def base(m, walls):
    if m.detail:
        for side, w in enumerate(walls):
            length = w.length if side == 0 else 15
            for j in range(14):
                w.panel(length/2, .75+j*.57, length, .06, JOINT, .025)
    franklin, hudson = walls
    arches = [(franklin, 0, i, s, 3.3 if k == "order" else 2.7) for i, (s, k) in enumerate(FRANKLIN)]
    arches.append((hudson, 1, 1, 7.8, 3.2))
    for w, side, i, s, width in arches:
        top, r = 4.35, width/2
        if m.detail:
            fan(m, w, s, top-r, r, r+1.15, 11)
            archivolt(m, w, s, top-r, r, r+.14, .1, WHITE)
        w.arch(s, .35, width, top-.35, pane(side, 1, i, 38), .08, 10 if m.detail else 5)
        if m.detail:
            for x in (-width*.19, width*.19):
                w.panel(s+x, .35, .09, top-.65, FRAME, .11)
            w.panel(s, top-r, width, .12, FRAME, .115)
            w.box(s, top, .5, .3, .85, WHITE, .13)
        for t in (-1, 1):
            w.panel(s+t*.86, 5.85, .92, 1.75, pane(side, 2, i*2+(t > 0)), .08)
            if m.detail:
                w.panel(s+t*.86, 6.75, .92, .08, FRAME, .11)
        if m.detail:
            w.box(s, 5.6, 3.2, .32, .22, WHITE, .14)
    for s in (2.65, 12.8):
        door(m, hudson, s, 1)
        if m.detail:
            oval(m, hudson, s, 6.55, .92, 1.2, WHITE, .06, 18)
        oval(m, hudson, s, 6.55, .66, .92, pane(1, 2, int(s)), .09, 14 if m.detail else 8)
    # The two bays added in 1905 have an ordinary shop front.
    s = 18.85
    hudson.panel(s, .55, 6.7, 2.95, glass("35424a"), .08)
    hudson.panel(s-1.7, .85, 1.55, 2.3, warm("80745f"), .1)
    hudson.panel(s, 5.35, 6.4, 2.3, glass("55666b"), .08)
    hudson.panel(s+1.6, 5.35, 1.6, 2.3, warm("71858c"), .1)
    if m.detail:
        hudson.box(s, 3.6, 7, .22, .25, WHITE, .1)
        for i in range(5):
            x = s-3.2+i*1.6
            hudson.panel(x, .55, .12, 2.95, FRAME, .12)
            hudson.panel(x, 5.35, .15, 2.3, WHITE, .12)
        hudson.box(s, 5.12, 6.7, .3, .2, WHITE, .14)


def orders(m, walls):
    for side, (w, layout) in enumerate(zip(walls, (FRANKLIN, HUDSON))):
        for s in COLUMNS[side]:
            for z, h in ((9.3, 6.6), (16.9, 6.5)):
                x, y = w.xy(s, .3)
                if m.detail:
                    w.box(s, z, .82, .82, 1.05, TRIM, .36)
                    m.column(x, y, z+1.05, .32, h-1.55, TRIM, 8, upper=.27, cap=False)
                    m.column(x, y, z+h-.5, .27, .3, SHADE, 8, upper=.42, cap=False)
                    w.box(s, z+h-.2, .86, .78, .2, TRIM, .36)
                else:
                    m.box(x, y, z, .6, .6, h, TRIM, w.angle, False, False)
        for i, (s, kind) in enumerate(layout):
            narrow = 1.5 if side and i > 1 else 1.65
            opening(m, w, s, 9.75, narrow, 2.55, pane(side, 3, i))
            pediment(m, w, s, 12.72, narrow+1)
            opening(m, w, s, 13.75, narrow+.25, 1.55, pane(side, 4, i), True)
            if kind == "order":
                opening(m, w, s, 17.5, narrow-.1, 2.35, pane(side, 5, i))
                if m.detail:
                    w.box(s, 20.3, narrow+.95, .42, .22, TRIM, .2)
                opening(m, w, s, 21.35, narrow+.25, 1.6, pane(side, 6, i), True)
            else:
                r = 1.42
                archivolt(m, w, s, 18.35, r, r+.55, .2, TRIM)
                if m.detail:
                    for t in (-1, 1):
                        w.box(s+t*(r+.27), 17, .55, .2, 1.35, TRIM, .1)
                    w.box(s, 19.72, .5, .42, .95, TRIM, .2)
                w.arch(s, 17.05, 2*r, 1.3+r, pane(side, 5, i, 24), .09, 12 if m.detail else 6)
                if m.detail:
                    for x in (-.48, .48):
                        w.panel(s+x, 17.05, .09, 2.55, FRAME, .12)
                    w.panel(s, 18.3, 2*r, .1, FRAME, .125)
                for t in (-1, 1):
                    opening(m, w, s+t*.98, 21.5, .9, 1.4, pane(side, 6, 2*i+(t > 0)+9))


def attic(m, walls):
    for side, w in enumerate(walls):
        lower = [s for s, _ in (FRANKLIN, HUDSON)[side]]
        for i, s in enumerate(lower):
            opening(m, w, s, 25.95, 1.9, 1.5, pane(side, 7, i), True)
        for i, s in enumerate(UPPER[side]):
            width = 2 if side == 0 else 1.7
            for floor, z in ((8, 29.45), (9, 33.05)):
                opening(m, w, s, z, width, 1.8, pane(side, floor, i), True)
            # The crown pairs a square window with an arch above.
            gable = side == 0 or i in (0, 3, 5)
            half = .92 if gable else .8
            opening(m, w, s, 37.05, 2*half, 1.5, pane(side, 10, i), True)
            if m.detail:
                archivolt(m, w, s, 41.05, half, half+.24, .14, TRIM)
                for t in (-1, 1):
                    w.panel(s+t*(half+.12), 39.8, .24, 1.25, TRIM, .14)
            w.arch(s, 39.85, 2*half, 1.2+half, pane(side, 11, i), .09, 8 if m.detail else 5)
            if m.detail:
                w.panel(s, 39.85, .16, 1.95, TRIM, .12)
                w.panel(s, 40.95, 2*half, .1, TRIM, .125)
            if gable:
                pediment(m, w, s, 39.2, 2.5, .66)
            elif m.detail:
                w.panel(s, 38.95, 1.6, .6, SHADE, .08)
        for s in PIERS[side]:
            w.box(s, 28.75, .75, .2, 6.95, TRIM, .1)
            w.box(s, 36.35, .8, .26, 5.75, TRIM, .13)
            if m.detail:
                for t in (-.2, .2):
                    w.panel(s+t, 37.1, .09, 4.4, SHADE, .275)
                    w.panel(s+t, 29.2, .09, 2.5, SHADE, .215)
                w.box(s, 42.1, 1, .42, .5, TRIM, .2)


def cornice(m, walls):
    course(m, walls, 8.75, .4, .32, WHITE, .1)
    course(m, walls, 15.95, .85, .62, TRIM, .2)
    course(m, walls, 23.4, .75, .35, TRIM, .2)
    course(m, walls, 24.7, .45, .85, TRIM, .25)
    course(m, walls, 28.25, .4, .5, TRIM)
    course(m, walls, 31.85, .25, .28, TRIM)
    course(m, walls, 35.7, .6, .75, TRIM)
    course(m, walls, 42.6, .95, .4, COPPER)
    course(m, walls, 43.55, .55, .95, COPPER_DARK, .15)
    # The top shelf ends at the lidar edge. End pavilions step forward.
    course(m, walls, 44.35, TOP-44.35, 2.05, COPPER, .25, top=APRON)
    if m.detail:
        for side, w in enumerate(walls):
            n = 34 if side == 0 else 26
            for i in range(n):
                w.box((i+.5)*w.length/n, 44.02, .3, 1.55, .34, COPPER, .85)
            for a, b in PAVILIONS[side]:
                k = round((b-a)/.62)
                for i in range(k):
                    w.box(a+(i+.5)*(b-a)/k, 24.15, .22, .6, .55, TRIM, .36)
    # Copper slopes back from the shelf to the terrace, with a mitred corner.
    r = 1.7
    m.quad((W, S, TOP), (E, S, TOP), (E-r, S+r, ROOF), (W, S+r, ROOF), APRON)
    m.quad((E, S, TOP), (E, N, TOP), (E-r, N, ROOF), (E-r, S+r, ROOF), APRON)
    m.tri((W, S, TOP), (W, S+r, ROOF), (W, S, ROOF), COPPER)
    m.tri((E, N, TOP), (E-r, N, ROOF), (E, N, ROOF), COPPER)


def rear(m):
    walls = m.walls(PLAN)
    levels = [(5, 17.7), (6, 21.45), (7, 25.95), (8, 29.45), (9, 33.05), (10, 37.05), (11, 40.4)]
    for index, w in enumerate(walls[2:], 2):
        # A low wall keeps the terrace edge. Lidar gives about 1.15 m.
        w.box(w.length/2, ROOF, w.length, .32, 1.15, REAR, -.16, COPING)
        exposed = index in (2, 10)
        count = int(w.length/(3.7 if exposed else 2.9))
        for bay in range(count):
            s = (bay+.5)*w.length/count
            for floor, z in levels:
                if index == 2 and floor < 8:
                    continue
                if exposed and (floor*3+bay*5+index) % 7 == 0:
                    continue
                width = 1.5 if (bay+index) % 3 else 1.05
                w.panel(s, z, width, 1.75, pane(index, floor, bay, 14), .05)
                if m.detail:
                    w.panel(s, z+.88, width, .08, FRAME, .08)
                    w.panel(s, z-.16, width+.25, .16, COPING, .08)


def rooftop(m):
    red, grey, cream = "8f4f49", "68686b", "d9cdb6"
    m.box(3.55, 2.5, ROOF, 8.7, 12.8, 3.1, REAR, top=red, bottom=False)
    m.prism(rectangle(3.2, 9.7, 8, 1.6), ROOF, 45.35, REAR, cap=red)
    m.box(-4.95, -2.65, ROOF, 8.3, 4.9, 2.8, cream, top=grey, bottom=False)
    m.box(2.35, 2.95, 46.4, 2.7, 1.9, 1.75, cream, top=grey, bottom=False)
    # The stair bulkhead is visible in 2024 but absent from the 2017 survey.
    m.box(1.9, -6.35, ROOF, 3.5, 4.4, 2.5, cream, top=grey, bottom=False)
    m.box(-15.05, -9.7, ROOF, 1.25, 1.25, 3.05, cream, bottom=False)
    for x, y, a in ((5.9, .55, 1.5), (6.4, -2.3, 1.5), (2.3, .1, 1.1)):
        m.prism(rectangle(x, y, a, a), 46.4, 47.1, COPPER, roof=rectangle(x, y, .3, .3))
    m.box(-3.4, -6.55, ROOF, 2.5, 1.5, 1.05, COPPER_DARK, top=glass("7fa79a"), bottom=False)
    m.box(-6.25, -6.45, ROOF, 1.9, 1.5, .7, cream, top=glass("ccc8a4"), bottom=False)
    for x, y, w, d, h in ((-6, -8.35, 2, 1, 1.25), (-3.1, -8.4, 2.1, .9, 1.2), (5, -7.3, 1.2, 2.1, 1.75)):
        m.box(x, y, ROOF, w, d, h, metal("b4b9b8"), bottom=False)
        if m.detail:
            for t in (-.25, .25):
                m.column(x+t*w, y+t*d*.2, ROOF+h, .3, .08, "535b5d", 8)
    if m.detail:
        m.quad((8.4, -8.8, ROOF+.06), (12.1, -8.8, ROOF+.06), (12.1, 3.2, ROOF+.06), (8.4, 3.2, ROOF+.06), "9a8878")
        m.quad((-15.3, -9, ROOF+.06), (-9.5, -9, ROOF+.06), (-9.5, 3.3, ROOF+.06), (-15.3, 3.3, ROOF+.06), "a08c74")
        for x, y in ((9.6, 6.8), (11, -5.9), (-10.8, 2.3)):
            m.box(x, y, ROOF+.07, 1.4, .8, .7, "b98a62", bottom=False)
        for i in range(7):
            m.box(-13.7+i*1.05, -8.55, ROOF+.07, .65, .65, .85, "58704b", bottom=False)
        for x, y in ((-10, 9.4), (-6.8, 8.6), (-4.3, 9.9)):
            m.column(x, y, ROOF, .3, .9, metal("aeb4b2"), 8)


def build(m):
    streets = [m.wall((W, S), (E, S)), m.wall((E, S), (E, N))]
    for w in streets:
        w.model.quad(w.pt(0, 0), w.pt(w.length, 0), w.pt(w.length, 8.95), w.pt(0, 8.95), MARBLE)
        w.model.quad(w.pt(0, 8.95), w.pt(w.length, 8.95), w.pt(w.length, ROOF), w.pt(0, ROOF), BODY)
    for w in m.walls(PLAN)[2:]:
        w.model.quad(w.pt(0, 0), w.pt(w.length, 0), w.pt(w.length, ROOF), w.pt(0, ROOF), REAR)
    m.cap(PLAN, ROOF, DECK)
    m.cap(COURT[::-1] + [(-11.85, 3.7)], 5.7, DECK)
    m.quad((-11.85, 5.7, 0), (-11.85, 3.7, 0), (-11.85, 3.7, 5.7), (-11.85, 5.7, 5.7), REAR)
    base(m, streets)
    orders(m, streets)
    attic(m, streets)
    cornice(m, streets)
    rear(m)
    rooftop(m)
