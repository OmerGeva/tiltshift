"""A stepped blue glass tower on a grey podium, with a low shoulder on Fulton Street."""
from art import curtain, glass, metal, warm, window
from architecture import facade
from details import shrub

PLACE = dict(name="66 Rockwell Place", at=[-73.97970419, 40.68803399], angle=14.641,
             group="tower", order=143, detail=84, view=[14, -1, 71, 17.4, 52.0, -135],
             anchor=[14, -1, 139.5], replace=[[5.39, -6.08, 9, 9]])

# Site outline from the footprint record. All levels are measured roof planes.
SITE = [(12.5, 23.3), (-5.4, 4.6), (-3.4, -3.5), (-30.1, -10.2), (-26.2, -23.3), (25.3, -23.3),
        (30.1, 7.5)]
COURT, PODIUM, SHOULDER, SETBACK, ROOF, CROWN = 11.7, 22.3, 46.2, 106.5, 129.2, 139.5

# The Rockwell Place front, its recessed slot, and the narrow prow at the corner.
FRONT = [(22.8, -18.6), (26.1, 3.0), (24.7, 3.2), (25.0, 5.75), (25.4, 5.7), (25.8, 8.8)]
PROW = (16, 17.1)
WEST = [(14.9, 10.5), (12.7, 11), (12.4, 9)]

STONE, PALE = "85898d", "a4a8aa"
DECK = "cfd0ca"
SKIN = curtain("477ca3")
LINE = metal("91b2c6")
PANE = glass("4c7c9b")
DARK = glass("263f52")


def rail(m, a, b, z):
    """Glass balustrade at the edge of a roof terrace."""
    w = m.wall(a, b)
    w.box(w.length/2, z, w.length, .12, 1.05, glass("9fbfcd"), -.1)


def balconies(m, w, s, width, depth, first, last, count):
    """Separate slabs with glass fronts. Fewer but equally wide ones far away."""
    for j in range(count):
        if not m.detail and j % 3:
            continue
        z = first+(last-first)*j/(count-1)
        w.box(s, z, width, depth, .24, metal("b9c3c8"), depth/2)
        if m.detail:
            w.box(s, z+.24, width, .07, .95, glass("86a9bb"), depth-.05)


def vents(m, w, width, floors, first, step, columns):
    """Vertical files of dark operable panes, the pattern of both street fronts."""
    if not m.detail:
        return
    for j in range(floors):
        for i, u in enumerate(columns):
            if (3*j+5*i) % 7:
                w.panel(u, first+j*step+.95, width, .95, DARK, .16)


def frontage(m, w, corner, count, start):
    """Grey street front beside a double-height glazed corner lobby.

    'start' is true if the lobby lies at the beginning of the wall.
    """
    c = corner/2 if start else w.length-corner/2
    w.panel(c, .3, corner-.9, 10.1, DARK, .07)
    w.panel(c, 12.4, corner-.9, 9.1, PANE, .07)
    n = max(2, round(corner/1.6))
    pitch = (corner-1.1)/n
    for j in range(n):
        x = c+pitch*(j+.5-n/2)
        w.panel(x, 5.6, pitch-.14, 1.15, warm("d9c08d"), .11)
        if m.detail and j:
            for z, h in ((.3, 10.1), (12.4, 9.1)):
                w.panel(x-pitch/2, z, .1, h, LINE, .13)
    if m.detail:
        for z in (15.5, 18.6):
            w.panel(c, z, corner-.9, .13, LINE, .15)
    a = corner if start else 0
    step = (w.length-corner)/count
    for j in range(count):
        x = a+step*(j+.5)
        size = step-.75
        for k, (z, h) in enumerate(((12.4, 2.9), (16.3, 5.2))):
            w.panel(x, z, size, h, window("5f8daa") if (5*j+3*k) % 7 == 1 else PANE, .07)
            if m.detail:
                w.panel(x, z, .11, h, LINE, .11)
                if k:
                    w.panel(x+size/4, z+1.7, size/2-.12, .95, DARK, .12)
        w.panel(x, .4, size, 3.9, warm("63676a") if j % 3 == 1 else DARK, .07)
        w.panel(x, 5.3, size, 4.9, "62686d", .07)
        if m.detail:
            for k in range(1, 8):
                w.panel(x, 5.3+.6*k, size, .16, PALE, .12)
    w.box(w.length/2, COURT-.5, w.length, .5, .5, PALE, .1)


def crown(m):
    """Open screen around the sunken plant decks and the tank at the prow."""
    outer = [(11, -14.3), (21.9, -16), (24.6, 1.1), (25.4, 5.7), (25.8, 8.8), PROW,
             (14.9, 10.5), (13.7, 2.7)]
    north = [(14.3, 2.7), (24, 1.2), (25.1, 8.6), (16.4, 16)]
    south = [(11.7, -13.8), (21.4, -15.3), (22.6, -7.4), (13, -5.8)]
    screen, inside = metal("7d8a93"), "a3a8aa"
    m.sides(outer, ROOF, outer, CROWN, screen)
    m.cap(outer, CROWN, "c3c9ca", [north, south])
    a, b = (14.95, 6.8), (24.7, 5.9)
    for ring, z in ((north, 134), (south, 137.1)):
        m.sides(ring[::-1], z, ring[::-1], CROWN, inside)
    m.cap([a, b, north[2], north[3]], 134, "8c9294")
    m.cap([north[0], north[1], b, a], 137.2, "b4b7b5")
    m.quad((*b, 134), (*a, 134), (*a, 137.2), (*b, 137.2), inside)
    m.cap(south, 137.1, "b4b7b5")
    # Glass continues up the prow, as on the floors below.
    for p, q in ((outer[3], outer[4]), (outer[4], outer[5])):
        w = m.wall(p, q)
        w.panel(w.length/2, ROOF, w.length, 7.9, glass("4f84a8"), .05)
        for j in range(1, 3 if m.detail else 0):
            w.panel(w.length/2, ROOF+2.84*j-.12, w.length, .24, LINE, .073)
        n = round(w.length/2.6)
        for j in range(n+1 if m.detail else 0):
            w.panel(.065+(w.length-.13)*j/n, ROOF, .13, 7.9, LINE, .14)
    m.column(18.3, 11, 134, 1.95, 4.4, "9c8468", 14 if m.detail else 8)
    m.column(18.3, 11, 138.4, 2.08, .7, "b39c80", 14 if m.detail else 8, .25)
    m.box(17.2, -12.6, 137.1, 7.6, 2.7, 1.8, metal("a9b6bd"), -.155)
    for i in range(4):
        x, y = 16.6+1.95*i, 5-.3*i
        m.box(x, y, 137.2, 1.35, 2, 1.5, metal("d0d5d5"), -.155)
        if m.detail:
            m.column(x, y, 138.7, .5, .1, "4f5a60", 9)
    if m.detail:
        for p, q in zip(outer, outer[1:]+outer[:1]):
            w = m.wall(p, q)
            if p in outer[3:5]:
                continue
            for j in range(1, 8):
                w.panel(w.length/2, ROOF+1.25*j, w.length, .16, PALE, .07)
        for i in range(5):
            m.box(14.5+1.35*i, -12.2-.21*i, 138.9, .8, 2.1, .12, "5b666c", -.155)


def build(m):
    # Base, garden court and the two street podiums.
    m.prism(SITE, -3.4, COURT, STONE, "aaa99f")
    base = [(3.7, -23.3), (25.3, -23.3), (30.1, 7.5), (15.8, 20.3), (15.3, 16.9),
            (10.69, 21.3), (.8, 11.2), (8.1, 5), (5.9, -9.5), (3.9, -22.2)]
    m.prism(base, COURT, PODIUM, STONE, DECK)
    m.prism([(10.4, 21.1), (15.3, 16.9), (15.8, 20.3), (12.5, 23.3)], COURT, 15.9, STONE, DECK)
    flatbush = [(-26.2, -23.3), (-22.6, -23.3), (-26.2, -9.2), (-30.1, -10.2)]
    m.prism(flatbush, COURT, 22.9, STONE, DECK)
    frontage(m, m.wall(SITE[5], SITE[6]), 8.2, 7, False)
    frontage(m, m.wall(SITE[6], (15.8, 20.3)), 5.8, 5, True)
    w = m.wall(SITE[3], SITE[4])
    for j in range(4):
        x = w.length*(j+.5)/4
        w.panel(x, .4, 2.7, 4, warm("63676a") if j in (1, 2) else DARK, .07)
        for k, z in enumerate((5.6, 9, 12.4, 15.8, 19.2)):
            w.panel(x, z, 2.6, 2.5, window("5f8daa") if (3*j+2*k) % 7 == 2 else PANE, .07)
            if m.detail:
                w.panel(x, z, .11, 2.5, LINE, .11)

    # Glass tiers. Each wall plane has one owner at every height.
    south = [(3.9, -22.2), (19.7, -22.1), (19.9, -18.6)]
    low = south+FRONT+[(10.69, 21.6), (.8, 11.2), (8.1, 5)]
    mid = south+FRONT+[PROW]+WEST+[(8.9, 9.5)]
    high = [(6.3, -18.6)]+FRONT+[PROW]+WEST+[(11.7, 4.4), (10, 4.6)]
    for plan, z, top, floors in ((low, PODIUM, SHOULDER, 8), (mid, SHOULDER, SETBACK, 20),
                                 (high, SETBACK, ROOF, 8)):
        facade(m, plan, z, top, SKIN, LINE, bay=2.6, pier=.13, floors=floors, belt=.24, cap=DECK)
        step = (top-z)/floors
        w = m.wall(FRONT[0], FRONT[1])
        vents(m, w, 1.05, floors, z, step, [2.7, 7.6, 12.5, 17.4, 20.6])
        w = m.wall(FRONT[-1], PROW)
        vents(m, w, 1.05, floors, z, step, [1.8, 6.4, 10.7])
    for x, width, top in ((9.5, 11.6, 28.2), (19.35, 8.1, 38.2)):
        m.box(x, -22.7, PODIUM, width, 1.2, top-PODIUM, STONE, top=DECK, bottom=False)

    # Balconies: the front slot, over the shoulder, the south corner and the court.
    w = m.wall(FRONT[2], FRONT[3])
    w.panel(w.length/2, 75.6, w.length, ROOF-75.6, DARK, .15)
    balconies(m, w, w.length/2, 2.5, 2.1, 75.6, 126.4, 18)
    w = m.wall(PROW, WEST[0])
    balconies(m, w, w.length/2, 6.2, 1.8, SHOULDER+3, 125.1, 26)
    w = m.wall(south[1], south[2])
    balconies(m, w, w.length/2, 3.3, 2.9, 61.2, 103.4, 15)
    w = m.wall((5.9, -9.5), (4.5, -18.6))
    balconies(m, w, w.length/2, 9.2, 1.9, 40.2, 102.5, 22)

    # Terraces at the measured setbacks.
    for a, b, z in ((low[-3], low[-2], SHOULDER), (low[-2], low[-1], SHOULDER),
                    (south[0], south[1], SETBACK), ((8.9, 9.5), south[0], SETBACK),
                    (high[0], FRONT[0], ROOF), (FRONT[0], FRONT[1], ROOF),
                    ((10, 4.6), high[0], ROOF)):
        rail(m, a, b, z)
    crown(m)

    # Planted edges of the garden court. The layout is an estimate.
    for a, b in (((-24.5, -9.9), (-5.2, -5.1)), ((1.5, -22.2), (-20.5, -22.2))):
        w = m.wall(a, b)
        w.box(w.length/2, COURT, w.length, 1.3, .6, "8b7b69", 0, top="6f9058")
        if m.detail:
            for j in range(8):
                shrub(m, *w.xy(w.length*(j+.5)/8), COURT+.55, .72, "5f8f50", 7)
