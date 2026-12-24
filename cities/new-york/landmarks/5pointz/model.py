"""5Pointz LIC. Local north runs towards Jackson Avenue."""
from art import ashlar, curtain, glass, metal, rectangle, window, leaf

SITE = [(-29.7, 66.1), (-29.5, -59.4), (-16.1, -93.2), (-6.7, -90),
        (26.6, -77.5), (26.7, 23), (25, 40.8), (26.8, 42.4), (26.4, 65.4)]
PLACE = dict(name="5Pointz", at=[-73.9457, 40.745], angle=27.56, group="building",
             view=[0, -8, 66, 17.17, 55, 70], detail=150, replace=[SITE])

stone = ashlar("dfd1bc")
trim = metal("f3e6ce")
slate = metal("71777b")
pane = glass("40586a")
sky = curtain("507487")


def block(m, x, y, w, d, base, top, floors, seed, back=None):
    ring = rectangle(x, y, w, d, 0)
    m.prism(ring, base, top, pane, slate)
    step = (top-base)/floors
    for side, wall in enumerate(m.walls(ring)):
        if side == back:
            continue
        n = round(wall.length/3.3)
        pitch = wall.length/n
        for j in range(n+1):
            s = j*pitch
            width = .92 if j % 3 == 0 else .64
            if m.detail and (j % 3 == 0 or j == n):
                wall.box(s, base, width, .48, top-base, stone, .08)
            else:
                wall.panel(s, base, width, top-base, stone, .18)
            if j < n and m.detail:
                wall.panel(s+pitch/2, base, .095, top-base, slate, .06)
        for k in range(floors):
            z = base+k*step
            if m.detail or floors > 10 or k % 2 == 0:
                wall.panel(wall.length/2, z, wall.length, .59, stone, .12)
            for j in range(n):
                if (j*43 + k*71 + j*k*13 + j*j*7 + seed + side*31 + k*k*3) % 101 < 17:
                    wall.panel((j+.5)*pitch, z+.73, pitch-1, step-.93,
                               window("809098"), .045)
    m.box(x, y, top, w+1.15, d+1.15, .49, trim, bottom=False)


def tower(m, x, y, north):
    sign = 1 if north else -1
    roof, floors = (151.8, 42) if north else (134, 36)
    shoulder = roof-14
    # Two staggered halves with a glazed seam and lower projecting wings.
    for i in (-1, 1):
        cx, cy = x+i*9.7, y+i*sign*3
        block(m, cx, cy, 19, 24, 10, shoulder, floors, i*23+sign)
        block(m, cx, cy-i*sign*17.6, 18.4, 11, 10, 40, 10, 50+i, 2 if i*sign > 0 else 0)
        m.box(cx, cy, shoulder+.49, 17.8, 21, 6, sky, top=slate, bottom=False)
        m.box(cx, cy, shoulder+6.49, 18, 21.2, .31, trim, bottom=False)
        if m.detail:
            for j in range(-4, 5):
                m.box(cx+j*1.98, cy, shoulder+.49, .13, 21.2, 6, trim)
    m.box(x, y, 10, 2, 19, shoulder-10, sky)
    m.box(x, y, shoulder+6.8, 25, 13, 3.6, sky, top=trim)
    m.box(x-3, y, roof-3.6, 15, 11, 3.6, slate, top=trim)
    if m.detail:
        for j in range(7):
            m.box(x-3, y, roof-3.4+j*.45, 15.25, 11.25, .12, metal("aab1ae"))


def build(m):
    m.prism(SITE, 0, 10, stone, "b1aca3")
    for wall in m.walls(SITE):
        n = max(1, round(wall.length/5))
        pitch = wall.length/n
        wall.row(n, .4, 5.1, pitch-.72, sky, out=.09)
        if m.detail:
            wall.row(n, 6.1, 3, pitch-1.3, pane, out=.09)
            wall.box(wall.length/2, 9.6, wall.length, .56, .4, trim)
    tower(m, -6, 38, True)
    tower(m, 3, -49, False)
    m.box(-6, 61, 10, 33, 9, 14, sky, top=slate, bottom=False)
    m.box(-6, 66, 5.7, 24, 4, .48, slate)
    for x in (-17, 14):
        m.box(x, -5, 10, 19, 33, .28, "809359", bottom=False)
        for j in range(4):
            y = -18+j*8
            if m.detail:
                m.box(x, y, 10.28, 6, 3, .5, stone, bottom=False)
            m.column(x, y, 10.78, 2.1, 3.6, leaf("507248"), 7 if m.detail else 4, 1.1)
