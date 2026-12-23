"""News Corp Building, with the avenue at the positive X end."""
from art import ashlar, curtain, glass, metal, rectangle, warm

PLACE = dict(name="News Corp Building", at=[-73.9825, 40.75865], angle=-29.05,
             group="tower", detail=84, view=[10, 7, 96, 17.1, 55, -32],
             anchor=[4, 7, 187], replace=[[-2.3, 6.9, 8, 8]])

STONE = ashlar("c3b7a6")
TRIM = metal("918372")
VENT = metal("343e43")
ROOF = "999790"


def flutes(m, w, base, top, count, vents=()):
    mid = w.length / 2
    pitch = w.length / count
    for z in vents:
        w.panel(mid, z, w.length, 5.1, VENT, .065)
        if m.detail:
            w.row(count, z, 5.1, .13, TRIM, out=.11)
            for j in range(8):
                w.panel(mid, z + .37 + j*.6, w.length, .085, metal("606362"), .09)
    for i in range(count+1):
        width = .71 if 0 < i < count else .51
        s = min(w.length-.255, max(.255, pitch*i))
        if m.detail:
            w.box(s, base, width, .38, top-base, STONE, .095)
        else:
            w.panel(s, base, width, top-base, STONE, .2)
    w.panel(mid, top-.55, w.length, .55, TRIM, .31)


def wing(m, x1, x2, y1, y2, height):
    ring = rectangle((x1+x2)/2, (y1+y2)/2, x2-x1, y2-y1)
    m.prism(ring, -1, height, curtain("495c66"), cap=ROOF)
    for w in m.walls(ring):
        flutes(m, w, 0, height-1, round(w.length/1.65))
        w.panel(w.length/2, height-1, w.length, 1, STONE, .05)
        if m.detail:
            w.box(w.length/2, height, .96*w.length, .25, .58, TRIM, -.15)


def build(m):
    # The lobby sits behind the outer line of piers.
    slab = rectangle(12.75, 7.3, 77.1, 39.8)
    m.box(12.75, 7.3, -1, 72.7, 35.4, 10.6, glass("385367"), top=False, bottom=False)
    m.prism(slab, 9.6, 181.2, curtain("526570"), cap=ROOF, bottom=True)
    for side, w in enumerate(m.walls(slab)):
        bays = 50 if w.length > 60 else 26
        flutes(m, w, 9.6, 181.2, bays, (25, 98, 174.8))
        if m.detail:
            for floor in range(1, 44):
                w.panel(w.length/2, 9.6+floor*3.86, w.length, .21, TRIM, .032)
        for i in range(0, bays+1, 2):
            s = .5+(w.length-1)*i/bays
            if side == 1 and abs(s-w.length/2) < 5:
                continue
            w.box(s, -1, .95, 1.52, 10.6, STONE, -.52)
            if m.detail:
                w.box(s, -.4, 1.06, 1.65, 1.05, VENT, -.52)
    # Avenue canopy, bronze fascia and individual illuminated doorways.
    m.box(52.4, 7.3, 5.8, 7, 14, .65, VENT, top=TRIM)
    m.box(55.93, 7.3, 5.95, .1, 14, .3, metal("d1c0a0"))
    for y in (3.5, 7.3, 11.1):
        m.box(49.3, y, .1, .52, 2.9, 5.5, TRIM)
        m.box(49.6, y, .2, .16, 2.42, 4.6, warm("867b67"))
        if m.detail:
            m.box(49.72, y, .2, .1, .13, 4.6, VENT)
            m.light(53, y, 5.6, 6)

    wing(m, 24.4, 70.3, -22.2, -12.66, 19.4)
    wing(m, 51.36, 70.3, -12.6, -8.3, 19.4)
    wing(m, -52.2, -25.86, -9.35, 23.7, 57.9)
    wing(m, -52.2, 8.4, 27.26, 36.1, 31.9)
    wing(m, -62.9, -37.2, -21.4, -9.41, 27)
    m.box(-39.05, 25.48, -1, 26.26, 3.45, 32.9, STONE, top=ROOF, bottom=False)
    for x, y, width, depth, h in [(-57.6, 1.45, 10.5, 11.2, 28),
                                   (-56, -6.8, 8.1, 4.9, 53.8),
                                   (-60.8, -6.8, 4.1, 5.1, 61.7)]:
        m.box(x, y, -1, width, depth, h+1, TRIM, top=ROOF, bottom=False)

    plant = rectangle(3.75, 7.15, 26.3, 13.5)
    m.prism(plant, 181.2, 186.4, metal("797975"), cap="bcb7ad")
    for w in m.walls(plant):
        w.panel(w.length/2, 182, w.length-1, 3.5, VENT, .08)
        if m.detail:
            for i in range(6):
                w.panel(w.length/2, 182.2+i*.54, w.length-1, .16, TRIM, .14)
    if m.detail:
        for w in m.walls(slab):
            w.box(w.length/2, 181.2, w.length-.42, .42, .64, STONE, -.21)
        for x in (23, 29, 35):
            m.box(x, 7, 181.2, 5, 12, 1.65, metal("b4b0a5"), bottom=False)
            for y in (4, 10):
                m.column(x, y, 182.85, 2.12, .38, TRIM, 16, cap=VENT)
                m.column(x, y, 183.23, .54, .25, TRIM, 8)
