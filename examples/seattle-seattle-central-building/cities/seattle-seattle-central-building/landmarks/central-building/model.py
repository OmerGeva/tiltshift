"""Central Building, 810 Third Avenue, Seattle, 1907.

The origin is the middle of the half block, at the Third Avenue sidewalk.
Third Avenue is on the negative Y side, Columbia Street on +X, Marion Street
on -X and the alley on +Y. Plan and heights follow the 2021 federal lidar.
The side streets really climb about six metres to the alley. The lot is flat
here, so the ground storey simply continues along them.
"""
from art import ashlar, clear_glass, glass, metal, rectangle, warm, washed

PLACE = dict(
    name="Central Building", at=[-122.332704109, 47.604695314], angle=-58.4,
    group="attraction", view=[0, -4, 14, 18.3, 55, 20], detail=70,
    replace=[[-36.6, -16.9, 36.6, 16.9]],
    lot=dict(ground=[-37.7, -18, 37.7, 16.93], surface="plaza"),
)

STONE = ashlar("dcdad1")              # speckled pale grey terra cotta
TRIM = "e6e3da"
SHADE = "bdbab0"
STUCCO = "c6c0b2"
CORNICE = metal("747a7b")
ROOF = "8d8b84"
PLANT = metal("a3a6a4")
GRANITE = "9a9b98"
IRON = metal("33383a")
FASCIA = metal("6d7274")              # blank shop fascia
PANE = glass("3a474f")
LAMP = warm("3a474f")                 # the same pane by day, lit at night
BLIND = "cfc9b2"

X, Y = 36.6, 16.9                     # 240 by 111 feet
WING, SET = 10.55, -11.45             # recess above the entrance
C0, C1, CY = 16.7, 23.1, -3.15        # light courts
BACK = 11.85                          # rear wall of the middle range
LOW, TERRACE, DECK, TOP = 6.5, 13.5, 29.7, 31.2
SILLS = [14.65 + 3.03 * i for i in range(5)]
TALL = 1.98
DEEP = .3


def occupied(face, floor, bay):
    return (face * 7 + floor * 11 + bay * 5 + floor * bay * 3) % 19 < 3


def sweep(m, path, profile, tint, ends=True):
    """Run an (out, z) profile along an open right-angled path with mitres."""
    normals = []
    for (a, b), (c, d) in zip(path, path[1:]):
        n = abs(c - a) + abs(d - b)
        normals.append(((d - b) / n, (a - c) / n))
    def at(i, o, z):
        near = {normals[max(i - 1, 0)], normals[min(i, len(normals) - 1)]}
        return (path[i][0] + o * sum(n[0] for n in near),
                path[i][1] + o * sum(n[1] for n in near), z)
    for i in range(len(path) - 1):
        for p, q in zip(profile, profile[1:]):
            m.quad(at(i, *p), at(i + 1, *p), at(i + 1, *q), at(i, *q), tint)
    if ends:
        for i, flip in ((0, False), (len(path) - 1, True)):
            ring = [at(i, *p) for p in profile]
            for p, q in zip(ring[1:], ring[2:]):
                m.tri(*((ring[0], q, p) if flip else (ring[0], p, q)), tint)


def bay(m, w, s0, s1, out, z0, z1, rows, face, blinds=True, tint=STONE):
    """One bay of wall. Openings are real recesses up close.

    rows holds (sill, head, [(left, right), ...], key) from bottom to top.
    """
    def flat(a, b, c, d, paint=tint, o=out):
        if b - a > .01 and d - c > .01:
            m.quad(w.pt(a, c, o), w.pt(b, c, o), w.pt(b, d, o), w.pt(a, d, o), paint)
    if not m.detail:
        flat(s0, s1, z0, z1)
    z = z0
    for sill, head, cells, key in rows:
        if m.detail:
            flat(s0, s1, z, sill)
            s = s0
        for i, (a, b) in enumerate(cells):
            lit = key and occupied(face, key, i + int(s0 * 1.7))
            if not m.detail:
                flat(a, b, sill, head, LAMP if lit else PANE, out + .07)
                continue
            flat(s, a, sill, head)
            s = b
            back = out - DEEP
            flat(a, b, sill, head, LAMP if lit else PANE, back)
            m.quad(w.pt(a, sill, out), w.pt(a, sill, back), w.pt(a, head, back), w.pt(a, head, out), SHADE)
            m.quad(w.pt(b, sill, back), w.pt(b, sill, out), w.pt(b, head, out), w.pt(b, head, back), SHADE)
            m.quad(w.pt(a, head, back), w.pt(b, head, back), w.pt(b, head, out), w.pt(a, head, out), SHADE)
            m.quad(w.pt(a, sill, out), w.pt(b, sill, out), w.pt(b, sill, back), w.pt(a, sill, back), TRIM)
            mid = (sill + head) / 2
            if blinds and not lit and (i * 5 + key * 3 + face + int(s0)) % 7 < 2:
                flat(a + .06, b - .06, mid, head - .05, BLIND, back + .03)
            flat(a, b, mid - .045, mid + .045, IRON, back + .07)
            if b - a > 2.1:
                flat((a + b) / 2 - .05, (a + b) / 2 + .05, sill, head, IRON, back + .08)
        if m.detail:
            flat(s, s1, sill, head)
        z = head
    if m.detail:
        flat(s0, s1, z, z1)


def group(s0, s1, n, width, gap):
    """n windows of one width, a mullion apart, centred on the bay."""
    a = (s0 + s1 - n * width - (n - 1) * gap) / 2
    return [(a + i * (width + gap), a + i * (width + gap) + width) for i in range(n)]


def shaft(m, w, s0, s1, out, n, width, gap, face):
    cells = group(s0, s1, n, width, gap)
    rows = [(z, z + TALL, cells, 3 + i) for i, z in enumerate(SILLS)]
    bay(m, w, s0, s1, out, TERRACE, DECK, rows, face)


def base(m, w, s0, s1, out, n, width, gap, pier, face, shop=True):
    """Storefront, mezzanine, second floor and third floor of one bay."""
    a, b = s0 + pier[0], s1 - pier[1]
    third = group(s0, s1, n, width, gap)
    parts = 2 if b - a < 4.2 else 4
    second = group(a, b, parts, (b - a - .12 * (parts - 1)) / parts, .12)
    rows = [(.45, 5.65, [(a, b)], 0), (6.45, 8.85, second, 1), (10.55, 12.7, third, 2)]
    bay(m, w, s0, s1, out, 0, TERRACE, rows, face, blinds=n > 1)
    o = out - DEEP + .1 if m.detail else out + .12
    w.panel((a + b) / 2, 3.45, b - a, .72, FASCIA if shop else SHADE, o)
    for i in range(parts):                                  # a few lit shop windows
        if shop and (i * 5 + int(s0) + face * 3) % 7 < 2:
            wide = (b - a) / parts
            w.panel(a + wide * (i + .5), .6, wide - .14, 2.7, LAMP, o - .04)
    if m.detail:
        for i in range(1, parts):
            w.panel(a + (b - a) * i / parts, .45, .09, 5.2, IRON, o - .02)
        w.panel((a + b) / 2, 4.17, b - a, .09, IRON, o + .02)


def shield(m, w, s, z, out):
    """Plain stand-in for a cartouche and its pendant plaque."""
    w.box(s, z + .95, .62, .3, .75, TRIM, out + .1)
    w.box(s, z + .42, .92, .2, .36, TRIM, out + .07)
    w.box(s, z, .4, .2, .3, TRIM, out + .07)


def street_fronts(m):
    front, right, left = (m.wall((-X, -Y), (X, -Y)), m.wall((X, -Y), (X, Y)), m.wall((-X, Y), (-X, -Y)))
    # Third Avenue. Each wing has two broad bays between narrow projecting ones.
    P = .15
    for k in (0, 1):
        spans = [(-P, 5.5, P, 1, 2.35), (5.5, 13.6, 0, 3, 1.62), (13.6, 21.7, 0, 3, 1.62), (21.7, 26.05, P, 1, 1.75)]
        for j, (a, b, o, n, width) in enumerate(spans):
            pier = (.95 if j else 1.2, .3 if j in (1, 2) else .95)
            if j == 2:
                pier = (.3, .95)
            if k:
                a, b, pier = 73.2 - b, 73.2 - a, pier[::-1]
            shaft(m, front, a, b, o, n, width, .5, k)
            base(m, front, a, b, o, n, width, .5, pier, k)
            if m.detail and n == 1:
                for s in (a + .68, b - .68):
                    shield(m, front, s, 11.1, o)
                    shield(m, front, s, 7.2, o)
        for s in ((5.5, 21.7) if not k else (73.2 - 5.5, 73.2 - 21.7)):
            sgn = -1 if (s in (5.5, 73.2 - 21.7)) else 1
            a, b = front.xy(s, P), front.xy(s, 0)
            quad = [(*b, 0), (*a, 0), (*a, DECK), (*b, DECK)]
            m.quad(*(quad if sgn > 0 else quad[::-1]), STONE)
    # Columbia and Marion. Six even paired bays between the corners.
    for face, w in ((2, right), (3, left)):
        flip = face == 3
        edge = [0, 5.0] + [5.0 + 3.97 * i for i in range(1, 7)] + [2 * Y]
        for j, (a, b) in enumerate(zip(edge, edge[1:])):
            corner = j in (0, 7)
            if flip:
                a, b = 2 * Y - b, 2 * Y - a
            lo, hi = a - (P if a < .01 else 0), b + (P if b > 2 * Y - .01 else 0)
            o = P if corner else 0
            n, width = (1, 1.8) if corner else (2, 1.32)
            shaft(m, w, lo, hi, o, n, width, .42, face)
            base(m, w, lo, hi, o, n, width, .42, (.95, .95) if corner else (.42, .42), face, corner)
            if m.detail and corner:
                for s in (lo + .68, hi - .68):
                    shield(m, w, s, 11.1, o)
        for s, sgn in ((5.0, -1), (2 * Y - 4.98, 1)):
            a, b = w.xy(s, P), w.xy(s, 0)
            quad = [(*b, 0), (*a, 0), (*a, DECK), (*b, DECK)]
            m.quad(*(quad if sgn > 0 else quad[::-1]), STONE)


def entrance(m):
    """Three-storey entrance bay, open behind four granite columns."""
    in_y = -15.1
    screen = m.wall((-WING, in_y), (WING, in_y))
    bays = [(.55, 6.9), (7.45, 13.65), (14.2, 20.55)]
    m.quad((-WING, in_y, 0), (WING, in_y, 0), (WING, in_y, 8.75), (-WING, in_y, 8.75), STONE)
    for j, (a, b) in enumerate(bays):
        c, wide = (a + b) / 2, b - a - .5
        for i in range(3):
            s = c + (i - 1) * wide / 3
            screen.panel(s, .25, wide / 3 - .1, 4.6, LAMP if j == 1 or i == 1 else PANE, .06)
            screen.panel(s, 5.6, wide / 3 - .1, 2.7, LAMP if (i + j) % 3 == 0 else PANE, .06)
        screen.panel(c, 4.85, wide, .75, IRON, .07)
        if m.detail:
            for i in range(4):
                screen.panel(c + (i - 1.5) * wide / 3, .25, .11, 8.05, IRON, .11)
            screen.panel(c, 3.0, wide, .1, IRON, .12)
            screen.panel(c, 7.0, wide, .09, IRON, .12)
    for x in (-WING, WING):                     # returns of the wings
        v = [(x, -Y, 0), (x, in_y, 0), (x, in_y, 8.75), (x, -Y, 8.75)]
        m.quad(*(v if x < 0 else v[::-1]), STONE)
    m.quad((-WING, in_y, 8.75), (WING, in_y, 8.75), (WING, -Y, 8.75), (-WING, -Y, 8.75), SHADE)
    for x in (-9.85, -3.38, 3.38, 9.85):
        n = 14 if m.detail else 6
        m.column(x, -16.3, 0, .62, 8.75, GRANITE, n, .5, cap=False)
        if m.detail:
            m.box(x, -16.3, 0, 1.3, 1.16, .32, GRANITE)
            m.column(x, -16.3, .32, .74, .2, GRANITE, n, .66)
            m.box(x, -16.3, 8.45, 1.18, 1.16, .3, TRIM)
    front = m.wall((-WING, -Y), (WING, -Y))
    cells = []
    for c in (3.72, 10.55, 17.38):
        cells += group(c - 3, c + 3, 3, 1.52, .42)
    bay(m, front, 0, 2 * WING, 0, 8.75, TERRACE, [(10.55, 12.7, cells, 2)], 5)
    if m.detail:
        front.panel(10.55, 9.02, 6.1, .62, TRIM, .05)       # blank name panel
        for s in (7.14, 13.96):
            front.box(s, 10.3, .85, .16, 3.0, TRIM, .06)
            front.box(s, 13.25, .5, .42, .5, TRIM, .3)
        for a, b in cells:
            for s in (a - .21, b + .21):
                front.box(s, 12.45, .42, .16, .25, TRIM, .08)
        for s in (3.72, 17.38):
            shield(m, front, s, 8.8, 0)
    # Terrace and its parapet.
    m.quad((-WING, -Y, TERRACE), (WING, -Y, TERRACE), (WING, SET, TERRACE), (-WING, SET, TERRACE), ROOF)
    front.box(10.55, 14.05, 7.1, .5, 1.15, TRIM, -.12)
    for c in (3.5, 17.6):
        front.box(c, 14.05, 7, .4, .2, TRIM, -.12)
        front.box(c, 14.98, 7, .46, .22, TRIM, -.12)
        count = 18 if m.detail else 5
        for i in range(count):
            s = c - 3.5 + 7 * (i + .5) / count
            front.box(s, 14.25, .36 if i % 6 == 5 or not m.detail else .17, .2, .73, TRIM, -.12, top=False)
    front.box(10.55, TERRACE, 2 * WING, .5, .55, STONE, -.25)


def canopy(m):
    """Three glazed steel canopies over the entrance, blank edges."""
    for c in (-6.55, 0, 6.55):
        w0, w1, y0, y1 = c - 3.05, c + 3.05, -19.9, -16.95
        m.quad((w0, y0, 6.85), (w1, y0, 6.85), (w1, y1, 6.6), (w0, y1, 6.6), clear_glass("9fb9bd"))
        m.box(c, y0, 6.55, 6.1, .12, .24, IRON)
        m.box(c, y1, 6.3, 6.1, .12, .24, IRON)
        for i in range(7 if m.detail else 3):
            x = w0 + 6.1 * i / (6 if m.detail else 2)
            m.beam((x, y1, 6.42), (x, y0, 6.68), .075, IRON, 4)
        if m.detail:
            for x in (w0 + .1, w1 - .1):
                m.beam((x, -16.9, 5.1), (x, -18.6, 6.45), .07, IRON, 4)
            m.box(c, -18.4, 6.4, 6.1, .09, .14, IRON)
        m.light(c, -17.9, 5.2, 5.5, "ffd59a")


def recess(m):
    """Upper walls set 18 feet back over the entrance."""
    side_l, back, side_r = (m.wall((-WING, -Y), (-WING, SET)), m.wall((-WING, SET), (WING, SET)),
                            m.wall((WING, SET), (WING, -Y)))
    cells = []
    for c in (4.15, 10.55, 16.95):
        cells += group(c - 3, c + 3, 3, 1.45, .45)
    bay(m, back, 0, 21.1, 0, TERRACE, DECK, [(z, z + TALL, cells, 3 + i) for i, z in enumerate(SILLS)], 6)
    for face, w in ((7, side_l), (8, side_r)):
        a, b = (-.15, 5.45) if face == 7 else (0, 5.6)
        shaft(m, w, a, b, 0, 1, 1.75, 0, face)


def alley(m):
    """Plain stuccoed rear, light courts and low second-floor roof."""
    ring = [(X, Y), (C1, Y), (C1, CY), (C0, CY), (C0, BACK), (-C0, BACK),
            (-C0, CY), (-C1, CY), (-C1, Y), (-X, Y)]
    low = m.wall((X, Y), (-X, Y))
    low.panel(36.6, 0, 73.2, LOW, STUCCO, 0)
    m.cap([(-C1, Y), (-C1, CY), (-C0, CY), (-C0, BACK), (C0, BACK), (C0, CY), (C1, CY), (C1, Y)], LOW, ROOF)
    for j, (a, b) in enumerate(zip(ring, ring[1:])):
        w = m.wall(a, b)
        w.panel(w.length / 2, LOW, w.length, DECK + .3 - LOW, STUCCO, 0)
        n = max(2, round(w.length / 3.1))
        for f, z in enumerate([7.6, 10.75] + SILLS):
            for i in range(n):
                s = w.length * (i + .5) / n
                on = occupied(j + 9, f, i)
                if (i * 5 + j * 3) % 11 == 4:
                    continue                                # blind stretches of wall
                w.panel(s, z, 1.2, 1.85, LAMP if on else PANE, .05)
                if m.detail:
                    w.panel(s, z + .9, 1.2, .07, "b4afa3", .08)
                    w.panel(s, z - .14, 1.4, .13, TRIM, .08)
    # Coping, with a lip that stops at the metal cornice.
    sweep(m, [(31.4, Y)] + ring[1:-1] + [(-31.4, Y)],
          [(0, DECK + .3), (-.35, DECK + .3), (-.35, DECK)], STUCCO, False)
    for i in range(8):
        low.panel(5.2 + 9 * i, .3, 2.5, 2.9, IRON, .06)
        low.panel(5.2 + 9 * i, 4.1, 2.2, 1.4, LAMP if i in (2, 5) else PANE, .06)
    # Small stair heads and ducts that stand in the courts and behind the middle range.
    for x, y, wd, d, top in ((-18.9, 13.1, 4.6, 3.6, 10.9), (19.7, 13.3, 4.6, 3.6, 10.9),
                             (-8.2, 14.2, 7, 2.2, 8.6), (6.3, 14.2, 9, 2.2, 9.1)):
        m.box(x, y, LOW, wd, d, top - LOW, STUCCO, top=ROOF, bottom=False)
    # Fire escape on the south bar.
    if m.detail:
        w = m.wall((X, Y), (C1, Y))
        for i, z in enumerate([7.4, 10.55] + [s - .2 for s in SILLS]):
            w.box(9.4, z, 4.2, .95, .09, IRON, .5)
            w.box(9.4, z + .95, 4.2, .05, .05, IRON, .96)
            if i:
                k = 1.6 if i % 2 else -1.6
                m.beam(w.pt(9.4 + k, z, .75), w.pt(9.4 - k, z - 3, .75), .07, IRON, 4)


def cornices(m):
    P = .15
    wings = [(-31.4, Y), (-X, Y), (-X, -Y), (-WING, -Y)], [(WING, -Y), (X, -Y), (X, Y), (31.4, Y)]
    round_front = [(-X, Y), (-X, -Y), (X, -Y), (X, Y)]
    if m.detail:
        for z, h, o in ((5.72, .16, .22), (9.75, .16, .3), (9.91, .22, .48), (13.32, .2, .34)):
            path = round_front
            if z < 9:
                for part in ([(-X, Y), (-X, -Y), (-WING, -Y)], [(WING, -Y), (X, -Y), (X, Y)]):
                    sweep(m, part, [(P, z), (o, z), (o, z + h), (P, z + h)], TRIM)
                continue
            sweep(m, path, [(0, z), (o, z), (o, z + h), (0, z + h)], TRIM)
    else:
        sweep(m, round_front, [(0, 9.75), (.48, 9.91), (.48, 10.13), (0, 10.13)], TRIM)
    sweep(m, round_front, [(0, 13.52), (.62, 13.62), (.62, 13.92), (0, 14.05)], TRIM)
    crown = [(-31.4, Y), (-X, Y), (-X, -Y), (-WING, -Y), (-WING, SET), (WING, SET),
             (WING, -Y), (X, -Y), (X, Y), (31.4, Y)]
    near = [(0, 29.05), (.32, 29.05), (.32, 29.5), (.5, 29.6), (.5, 30.3), (1.15, 30.36),
            (1.15, 30.75), (1.0, TOP), (-.4, TOP), (-.4, DECK)]
    far = [(0, 29.05), (.4, 29.3), (.5, 30.3), (1.15, 30.36), (1.0, TOP), (-.4, TOP), (-.4, DECK)]
    sweep(m, crown, near if m.detail else far, CORNICE)
    if m.detail:                                            # modillions
        for a, b in zip(crown, crown[1:]):
            w = m.wall(a, b)
            n = round(w.length / 1.3)
            for i in range(n):
                s = w.length * (i + .5) / n
                if b == (-WING, SET) and s > w.length - 1.1 or a == (WING, SET) and s < 1.1:
                    continue
                w.box(s, 29.92, .42, .55, .42, CORNICE, .77, top=False)


def roof(m):
    ring = [(-X, -Y), (-WING, -Y), (-WING, SET), (WING, SET), (WING, -Y), (X, -Y), (X, Y), (C1, Y),
            (C1, CY), (C0, CY), (C0, BACK), (-C0, BACK), (-C0, CY), (-C1, CY), (-C1, Y), (-X, Y)]
    m.cap(ring, DECK, ROOF)
    def hut(x0, x1, y0, y1, top, tint=PLANT, cap=ROOF):
        m.box((x0 + x1) / 2, (y0 + y1) / 2, DECK, x1 - x0, y1 - y0, top - DECK, tint, top=cap, bottom=False)
    for x0, x1 in ((-11.7, -3.0), (3.2, 11.8)):             # lift penthouses
        hut(x0, x1, -.85, 4.75, 36.0, STUCCO)
        if m.detail:
            m.edge(rectangle((x0 + x1) / 2, 1.95, x1 - x0, 5.6), 36.0, .1, PLANT, 4)
            w = m.wall((x0, -.85), (x1, -.85))
            for s in (2.2, 4.35, 6.5):
                w.panel(s, 32.6, 1.3, 1.5, PANE, .05)
    m.box(-6.5, 1.8, 36.0, 1.5, 1.5, .8, PLANT)
    m.box(8.2, 2.6, 36.0, 1.3, 1.6, .5, PLANT)
    hut(1.6, 9.8, 4.75, 7.3, 33.4)
    hut(-10.5, -5.5, 4.75, 6.8, 32.6)
    hut(29.7, 35.3, 1.6, 4.0, 32.8)
    hut(-35.1, -29.4, -.05, 2.35, 32.8)
    hut(-23.65, -22.3 - .8, 11.3, 12.5, 33.3, SHADE)
    if m.detail:
        for x, y, r in ((-28, -9, .45), (-20, -8, .35), (0, 9.6, .4), (18, -9, .45), (27, 10, .4), (-29, 10, .35)):
            m.column(x, y, DECK, r, .9, PLANT, 8)
        for x, y in ((-17.5, -9), (14, -10), (30, -4)):
            m.box(x, y, DECK, 2.4, 1.6, 1.15, PLANT, bottom=False)
    # The old rooftop observation pavilion at Third and Columbia.
    x0, x1, y0, y1 = 29.4, 36.1, -16.1, -10.7
    hut(x0, x1, y0, y1, 33.75, TRIM)
    m.box((x0 + x1) / 2, (y0 + y1) / 2, 33.75, x1 - x0 + .9, y1 - y0 + .9, .4, TRIM, top=ROOF)
    for j, w in enumerate(m.walls(rectangle((x0 + x1) / 2, (y0 + y1) / 2, x1 - x0, y1 - y0))):
        n = 4 if j % 2 == 0 else 3
        for i in range(n):
            w.panel(w.length * (i + .5) / n, 31.65, w.length / n - .45, 1.6,
                    LAMP if (i + j) % 5 == 1 else PANE, .06)
    if m.detail:
        for x in (x0, x1):
            for y in (y0, y1):
                m.box(x, y, 33.6, 1.5, .34, .5, TRIM)
    m.column(35.8, -15.8, 34.15, .1, 4.6, washed("d5d0c2"), 6, .06)
    m.column(35.8, -15.8, 38.75, .13, .16, washed("d5d0c2"), 6)


def flags(m):
    """Two angled poles beside the entrance bay with plain cloth."""
    for x, cloth in ((-10.9, "a8454a"), (10.9, "2f7d57")):
        a, b = (x, -17, 14.3), (x, -18.9, 17.0)
        m.beam(a, b, .06, washed("d8d5cc"), 5 if m.detail else 3)
        p = [(x, -18.8, 16.85), (x, -17.75, 15.35), (x + .25, -17.85, 13.75), (x + .1, -18.75, 14.9)]
        m.quad(*p, cloth)
        m.quad(*p[::-1], cloth)


def build(m):
    street_fronts(m)
    entrance(m)
    canopy(m)
    recess(m)
    alley(m)
    cornices(m)
    roof(m)
    flags(m)
