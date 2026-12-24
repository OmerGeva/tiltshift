"""The Park Millennium, from Broadway to Columbus Avenue."""
from art import brick, glass, metal, window, ashlar

PLACE = dict(name="The Park Millennium", at=[-73.98145, 40.77483], angle=-29,
             group="building", view=[4, -5, 81, 17.36, 60, 85], detail=105,
             replace=[[-1, -3, 16, 16]])

red = brick("a75540")
rust = brick("b96749")
roof = "898681"
silver = metal("c1cbca")
dark = glass("385367")
blue = glass("618296")
step = 3.0


def podium(m):
    plan = [(-26.7, -35), (41.4, -35), (41.4, 25.8), (-58.3, 25.8)]
    m.prism(plan, -1, 24.8, rust, cap=roof)
    for i, w in enumerate(m.walls(plan)):
        L = w.length
        w.panel(L/2, -.5, L, 6.6, ashlar("514e50"), .07)
        n = round(L/4)
        w.row(n, .4, 4.6, L/n-.52, lambda j: window("56717b") if (j+i)%5 == 1 else dark, out=.16)
        w.box(L/2, 5.7, L, .7, .54, silver)
        w.panel(L/2, 20.8, L-.6, 2.8, blue, .1)
        if m.detail:
            w.row(n*2, 20.8, 2.8, .12, silver, out=.19)
            for z in (7, 19.9, 24.25):
                w.panel(L/2, z, L, .25, "753f36", .12)
            if i in (2, 3):
                for k in range(12):
                    w.panel(L/2, 8+k*.94, L-.5, .21, "894933", .1)
        if i in (0, 3):
            for s in ([22, 40] if i == 0 else [14]):
                w.box(s, 4.8, 9 if i == 0 else 21, 4, .42, metal("969a99"), 1.8)
                w.panel(s, .15, 5, 4.5, blue, .26)
                if m.detail:
                    for dx in (-2.5, 0, 2.5):
                        w.panel(s+dx, .15, .16, 4.5, silver, .35)

    # Curving club wall over the raked Broadway frontage.
    club = [(-23.5,-30), (37,-30), (37,19), (-32.4,19),
            (-34,12), (-34.6,4), (-34.2,-4), (-32.4,-12.6), (-29,-22)]
    m.prism(club, 24.8, 38.5, red, cap=roof)
    for i, w in enumerate(m.walls(club)):
        L = w.length
        for z, h in [(26, 3), (32, 4.5)]:
            w.panel(L/2, z, L-.1, h, blue, .08)
            if m.detail:
                w.row(round(L/2), z, h, .14, silver, out=.16)
        w.panel(L/2, 37.7, L, .5, "cc8463", .1)
    m.prism([(-35,-9), (-32,-8), (-31,19), (-49.5,19)], 24.8, 37, rust, cap=roof)
    m.prism([(-32.3,-12.6), (-1.3,-12.6), (-1.3,18.95), (-32.3,18.95),
             (-33.9,12), (-34.5,4), (-34.1,-4)], 38.5, 42.1, rust, cap=roof)
    m.box(26.1, -5, 38.5, 15.2, 30.4, 4.7, red, top=roof)
    if m.detail:
        for x in (-25, -17, -9, 28):
            z = 42.1 if x < 0 else 43.2
            m.box(x, 3, z, 5, 8, 1.5, metal("757775"))
            for y in (1, 5):
                m.column(x, y, z+1.5, 1.55, .25, "46484a", 12)


def bays(w, start, width, count, first, end, seed, projecting=False):
    """One run of punched openings or a projecting metal window stack."""
    pitch = width/count
    center = start + width/2
    z0 = 43 + first*step
    height = (end-first)*step
    depth = .86 if projecting else .09
    if projecting:
        w.box(center, z0, width, .88, height, metal("879797"), .36)
        for j in range(count+1):
            w.panel(start+j*pitch, z0, .17, height, silver, .99)
    for j in range(count):
        x = start+(j+.5)*pitch
        span = pitch*(.94 if projecting else .69)
        if not w.model.detail:
            w.panel(x, z0, span, height, blue if projecting else glass("624c4d"), depth)
        for k in range(first, end):
            z = 43 + k*step
            occupied = (k*37+j*17+seed*13+k*j*7+k*k*3+seed*k)%53 < 8
            if w.model.detail or occupied:
                paint = window("668395") if occupied else (blue if projecting else dark)
                w.panel(x, z+.51, span, 2.25 if projecting else 1.92, paint, depth+.08)
                if w.model.detail and not projecting:
                    w.panel(x, z+.32, span+.14, .18, "d39774", .21)
    if projecting:
        for k in range(first, end):
            w.panel(center, 43+k*step+.08, width, .32, silver, .96)
        if w.model.detail:
            for j in range(count):
                w.panel(start+(j+.5)*pitch, z0, .085, height, silver, 1)


def build(m):
    podium(m)
    m.box(3.1, -5.4, 38.5, 8.8, 48.8, 125.6, red, top=roof)
    m.box(12.95, -5, 38.5, 10.9, 45.8, 121.8, rust, top=roof)
    # High masonry blade screens the recessed equipment deck.
    for x in (-1.07, 7.27):
        m.box(x, -5.4, 164.1, .46, 48.8, 6.4, red)
    for y in (-29.57, 18.77):
        m.box(3.1, y, 164.1, 7.88, .46, 6.4, red)
    for y in (-19, -5, 9):
        m.box(3.1, y, 164.1, 6, 10, 3.2, metal("68696b"))
        if m.detail:
            for dy in (-2.3, 2.3):
                m.column(3.1, y+dy, 167.3, 1.85, .4, "41494f", 12)

    west = m.wall((-1.3,19), (-1.3,-29.8))
    for j in range(3):
        x = .55+j*12.1
        bays(west, x, 9, 3, 0, 6, j)
        bays(west, x, 9, 3, 6, 40, j+3, True)
        bays(west, x+9, 3.1, 1, 0, 40, j+6)
    bays(west, 36.85, 11.4, 4, 0, 40, 9)
    east = m.wall((18.4,-27.9), (18.4,17.9))
    bays(east, .3, 17.4, 6, 0, 26, 10)
    for j in range(2):
        bays(east, 18+j*13.8, 5, 2, 0, 39, 11+j)
        bays(east, 23+j*13.8, 8.5, 3, 0, 39, 13+j, True)
    for i, (a,b) in enumerate([((-1.3,-29.8),(7.5,-29.8)), ((7.5,19),(-1.3,19)),
                              ((18.4,17.9),(7.5,17.9)), ((7.5,-27.9),(18.4,-27.9))]):
        w = m.wall(a,b)
        bays(w, .35, w.length-.7, 3 if i<2 else 4, 0, [40,40,39,26][i], 16+i)
    # Cantilevered glazed corner at the south end of the lower roof.
    m.box(19.3, -19, 121, 1.8, 17.8, 39.3, blue, top=roof)
    for i,(a,b,n) in enumerate([((7.5,-27.9),(20.2,-27.9),4), ((20.2,-27.9),(20.2,-10.1),6)]):
        w = m.wall(a,b)
        bays(w, 0, w.length, n, 26, 39, 22+i, True)
