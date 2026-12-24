"""87 Franklin Street. Local +Y faces Franklin Street, +X runs toward Broadway."""
from art import ashlar, brick, glass, metal, warm, window

PLACE = dict(name="87 Franklin Street", at=[-74.0049008, 40.7178575], angle=-30.86,
             group="building", view=[0, 9, 12, 20.1, 43, -137],
             anchor=[0, 8, 27], detail=66,
             replace=[[0, 0, 3, 10]])

STONE = ashlar("9c9284")
TRIM = "aaa091"
SOOT = "81796e"
BASE = brick("64433b")
LIME = "bbb09c"
STUCCO = "b3a48c"
REAR = brick("9a7362")
COPING = "ded9cc"
ROOF = "9b9690"
IRON = "292b2d"
CORNICE = metal("4a4642")
SASH = "c9c3b4"
DARK = ("35424a", "3d4a50", "2f3b43")

EAST, WEST, FRONT, BACK = 3.58, -3.58, 13.8, -13.7
# Lidar profile from street to yard: position, deck, east parapet, west coping.
PROFILE = [(13.8, 23.08, 24.65, 23.3), (8.5, 22.72, 24.55, 23.1),
           (2, 22.2, 23.9, 22.6), (-4, 21.65, 23.6, 22.15),
           (-9, 21.9, 23.5, 22.25), (-13.7, 22.25, 23.4, 22.5)]
# Sill, height and floor line. Estimated from the graduated facade.
FLOORS = [(6.1, 2.85, 5.62), (10.35, 2.35, 9.72), (14.2, 2.05, 13.62), (17.75, 1.85, 17.2)]
BAYS = (1.32, 3.58, 5.84)
LIT = {(0, 2), (2, 0)}


def shell(m):
    rows = list(zip(PROFILE, PROFILE[1:]))
    for (y, deck, ep, wp), (v, deck2, ep2, wp2) in rows:
        m.quad((WEST, y, deck), (WEST, v, deck2), (EAST, v, deck2), (EAST, y, deck), ROOF)
        # The low neighbor at 85 leaves the east wall open to view.
        m.quad((EAST, v, 0), (EAST, y, 0), (EAST, y, ep), (EAST, v, ep2), STUCCO)
        m.quad((WEST, y, 0), (WEST, v, 0), (WEST, v, wp2), (WEST, y, wp), STUCCO)
        for x, side, top, top2, w in ((EAST, -1, ep, ep2, .34), (WEST, 1, wp, wp2, .3)):
            i = x + side*w
            if side < 0:
                m.quad((i, y, top), (i, v, top2), (x, v, top2), (x, y, top), COPING)
                m.quad((i, y, deck), (i, v, deck2), (i, v, top2), (i, y, top), STUCCO)
            else:
                m.quad((x, y, top), (x, v, top2), (i, v, top2), (i, y, top), COPING)
                m.quad((i, v, deck2), (i, y, deck), (i, y, top), (i, v, top2), STUCCO)
    for y, sign, row in ((FRONT, 1, PROFILE[0]), (BACK, -1, PROFILE[-1])):
        _, deck, ep, wp = row
        for a, b, top in ((WEST, WEST+.3, wp), (EAST-.34, EAST, ep)):
            p, q = (b, a) if sign > 0 else (a, b)
            m.quad((p, y, deck), (q, y, deck), (q, y, top), (p, y, top), STUCCO)
    m.quad((EAST, FRONT, 0), (WEST, FRONT, 0), (WEST, FRONT, 23.08), (EAST, FRONT, 23.08), STONE)
    m.quad((WEST, BACK, 0), (EAST, BACK, 0), (EAST, BACK, 22.25), (WEST, BACK, 22.25), REAR)


def opening(m, w, s, z, width, h, pane):
    w.panel(s, z, width, h, SASH, .05)
    w.panel(s, z+.06, width-.14, h-.12, pane, .11)
    if m.detail:
        w.panel(s, z+h*.49, width-.1, .075, SASH, .17)
        w.panel(s, z+.06, .05, h-.12, SASH, .17)


def facade(m):
    w = m.wall((EAST, FRONT), (WEST, FRONT))
    mid, full = w.length/2, w.length
    for floor, (sill, h, line) in enumerate(FLOORS):
        w.box(mid, sill-.2, full, .32, .18, TRIM, .02)
        for bay, s in enumerate(BAYS):
            pane = (warm("77715f") if (floor, bay) in LIT
                    else glass(DARK[(floor*2+bay) % 3]))
            opening(m, w, s, sill, 1.12, h, pane)
            for side in (-1, 1):
                w.box(s+side*.67, sill, .22, .24, h+.2, TRIM, .1)
            w.box(s, sill+h, 1.12, .24, .2, TRIM, .1)
            if floor < 3:
                w.box(s, sill+h+.32, 1.86, .62, .17, SOOT, .1)
                if m.detail:
                    w.box(s, sill+h+.2, 1.6, .36, .12, TRIM, .1)
            if m.detail:
                for side in (-1, 1):
                    w.box(s+side*.6, sill-.4, .16, .26, .2, SOOT, .08)
    # Window air conditioners noted in the 2023 reference photograph.
    if m.detail:
        for floor in (0, 3):
            w.box(BAYS[1], FLOORS[floor][0]+.02, .62, .5, .4, metal("c4c2b8"), .3)

    # Sheet-metal cornice, closed at each party line.
    w.box(mid, 21.15, full, .22, .16, CORNICE, .06)
    w.box(mid, 21.31, full, .16, 1.02, CORNICE, .04)
    w.box(mid, 22.33, full, .84, .22, CORNICE, .2)
    w.box(mid, 22.55, full, 1.0, .26, CORNICE, .24)
    w.box(mid, 22.81, full, 1.16, .33, CORNICE, .28)
    count = 9 if m.detail else 5
    for i in range(count):
        w.box(.2+(full-.4)*i/(count-1), 21.68, .2, .46, .65, CORNICE, .24)


def storefront(m):
    w = m.wall((EAST, FRONT), (WEST, FRONT))
    mid, full = w.length/2, w.length
    w.box(mid, 0, full, .3, 5.12, BASE, 0)
    w.box(mid, 5.12, full, .46, .2, LIME, .04)
    w.box(mid, 0, full, .36, .38, LIME, .02)
    w.box(mid, 3.62, full, .36, .26, LIME, .02)
    # Residential entrance and shop window are a restrained estimate.
    w.panel(1.02, .08, 1.36, 3.4, LIME, .23)
    w.panel(1.02, .08, 1.04, 2.42, metal("30383a"), .29)
    w.panel(1.02, 2.58, 1.04, .7, glass("39474d"), .29)
    w.panel(4.35, .42, 4.5, 3.12, metal("343638"), .23)
    for i in range(3):
        s = 2.9+i*1.45
        w.panel(s, .72 if i != 1 else .46, 1.28, 2.04 if i != 1 else 2.3,
                window("51605f") if i == 2 else glass("384950"), .29)
        w.panel(s, 2.88, 1.28, .54, glass("43535a"), .29)
    if m.detail:
        w.panel(1.02, .95, .62, 1.3, glass("42525a"), .35)
        w.box(1.4, 1.15, .05, .08, .3, metal("a3a099"), .36)
        w.box(4.65, 1.2, .05, .08, .5, metal("a3a099"), .36)
        w.panel(4.35, .46, .05, 2.3, metal("343638"), .35)
        w.panel(5.96, 4.05, .28, .5, metal("777b7b"), .2)
        w.box(1.02, 3.98, .3, .26, .22, metal("50524f"), .27)
        m.light(*w.pt(1.02, 3.9, .5), 3.2, "ffc27d")


def fire_escape(m):
    w = m.wall((EAST, FRONT), (WEST, FRONT))
    a, b, out = .4, 6.72, 1.16
    levels = [sill-.3 for sill, _, _ in FLOORS]
    for level, z in enumerate(levels):
        # Slats stay separate from the frame so daylight reads through.
        for edge in (.36, out):
            w.box((a+b)/2, z, b-a, .07, .09, IRON, edge)
        for s in (a, b):
            w.box(s, z, .07, out-.2, .09, IRON, .68)
        if m.detail:
            for i in range(5):
                w.box((a+b)/2, z+.03, b-a, .07, .03, IRON, .49+i*.13)
            for s in (a+.5, 2.45, 4.71, b-.5):
                m.beam(w.pt(s, z, out-.08), w.pt(s, z-.55, .06), .025, IRON, 4)
        else:
            w.box((a+b)/2, z+.03, b-a, .42, .03, IRON, .75)
        for dz in (.48, .92):
            if dz < .5 and not m.detail:
                continue
            m.rail([w.pt(a, z+dz, .1), w.pt(a, z+dz, out), w.pt(b, z+dz, out),
                    w.pt(b, z+dz, .1)], .024, IRON, 4)
        n = 26 if m.detail else 8
        for i in range(n+1):
            p = a+(b-a)*i/n
            m.wire(w.pt(p, z+.09, out), w.pt(p, z+.92, out), .011, IRON)
        for s in (a, b):
            for o in ((.4, .65, .9) if m.detail else (.65,)):
                m.wire(w.pt(s, z+.09, o), w.pt(s, z+.92, o), .011, IRON)
    # Each flight descends from the Broadway side toward Church Street.
    for low, high in zip(levels, levels[1:]):
        for o in (.5, .98):
            m.beam(w.pt(1.75, high+.05, o), w.pt(4.35, low+.09, o), .04, IRON, 4)
        if m.detail:
            n = 13
            for i in range(1, n):
                t = i/n
                w.box(1.75+2.6*t, high+(low-high)*t+.05, .2, .46, .03, IRON, .74)
            m.beam(w.pt(1.75, high+.85, .98), w.pt(4.35, low+.92, .98), .018, IRON, 4)
    # Retractable ladder kept above the entrance.
    for s in (.5, .86):
        m.beam(w.pt(s, 3.2, 1.23), w.pt(s, 8.9, 1.23), .022, IRON, 4)
    if m.detail:
        for i in range(17):
            m.wire(w.pt(.5, 3.4+i*.33, 1.23), w.pt(.86, 3.4+i*.33, 1.23), .012, IRON)


def rear(m):
    w = m.wall((WEST, BACK), (EAST, BACK))
    for floor, (sill, h, _) in enumerate(FLOORS):
        for bay, s in enumerate(BAYS):
            pane = warm("77715f") if (floor, bay) == (1, 1) else glass(DARK[(floor+bay) % 3])
            opening(m, w, s, sill, 1.05, h*.88, pane)
            w.box(s, sill-.16, 1.3, .24, .14, LIME, .06)
            if m.detail:
                w.box(s, sill+h*.88, 1.3, .14, .2, LIME, .03)
    w.box(w.length/2, 22.02, w.length, .24, .2, metal("6e6a63"), .1)
    # Low yard extension seen in the 2017 returns, absent from the footprint.
    ring = [(WEST+.05, -16.1), (EAST-.05, -16.1), (EAST-.05, BACK), (WEST+.05, BACK)]
    m.prism(ring, 0, 4.1, REAR, cap="77736d")


def deck(x, y):
    for (a, h, *_), (b, k, *_) in zip(PROFILE, PROFILE[1:]):
        if b <= y <= a:
            return h+(k-h)*(a-y)/(a-b)


def roof(m):
    # Bulkhead, skylight and sloped hatch use dimensions from lidar.
    m.box(2.28, 10.3, 22.75, 1.88, 2.55, 2.98, STUCCO, top=False, bottom=False)
    m.box(2.28, 10.3, 25.73, 2.04, 2.71, .14, COPING)
    m.quad((1.33, 10.7, 22.98), (1.33, 9.9, 22.95), (1.33, 9.9, 24.95), (1.33, 10.7, 24.95),
           metal("55595a"))
    x, w = .7, .46
    y, v = 6.8, 2.5
    top = [(x-w, y), (x-w, v), (x+w, v), (x+w, y)]
    rim = [(*p, deck(*p)+.28) for p in top]
    foot = [(*p, deck(*p)-.02) for p in top]
    for i in range(4):
        j = (i+1) % 4
        m.quad(foot[i], foot[j], rim[j], rim[i], COPING)
    m.quad(*rim, glass("596a70"))
    if m.detail:
        for i in range(1, 6):
            p = y+(v-y)*i/6
            m.beam((x-w, p, deck(x, p)+.3), (x+w, p, deck(x, p)+.3), .025, COPING, 4)
    x0, x1, y0, y1 = 2.05, 3.2, -2.7, -5.8
    b0, b1, t0, t1 = 21.7, 21.66, 22.42, 24.2
    m.quad((x0, y0, t0), (x0, y1, t1), (x1, y1, t1), (x1, y0, t0), metal("7d8588"))
    m.quad((x0, y0, b0), (x0, y1, b1), (x0, y1, t1), (x0, y0, t0), STUCCO)
    m.quad((x1, y1, b1), (x1, y0, b0), (x1, y0, t0), (x1, y1, t1), STUCCO)
    m.quad((x1, y0, b0), (x0, y0, b0), (x0, y0, t0), (x1, y0, t0), STUCCO)
    m.quad((x0, y1, b1), (x1, y1, b1), (x1, y1, t1), (x0, y1, t1), COPING)
    if m.detail:
        for x, y, h, r in ((.95, 10.4, 1.25, .09), (-.2, -6, 1.1, .1), (-1.5, 7.6, .5, .12)):
            z = deck(x, y)
            m.column(x, y, z-.02, r, h, metal("777b7a"), 8)
            m.column(x, y, z+h, r*1.7, .1, metal("8d918f"), 8)


def build(m):
    shell(m)
    storefront(m)
    facade(m)
    fire_escape(m)
    rear(m)
    roof(m)
