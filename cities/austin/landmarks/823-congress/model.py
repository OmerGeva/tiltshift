"""823 Congress and the shopfronts sharing its survey record · Austin, Texas."""
from art import ashlar, brick, glass, lit_stone, metal, rectangle, standing_seam, warm, window
from architecture import mechanical

PLACE = dict(name="823 Congress", at=[-97.7415347, 30.2702779], angle=-17.6,
             group="building", order=101, view=[0, 0, 25, 18.45, 56, 38],
             detail=67, replace=[[0, 0, 3, 3]], anchor=[-10, 14, 66.8])

# Tower edges, storeys and column grid. Metres from the site point.
W, E, S, N = -23.0, 26.6, -.9, 41.3
COLS = [W+.35+i*(E-W-.7)/7 for i in range(8)]
ROWS = [S+.35+j*(N-S-.7)/6 for j in range(7)]
COURT, ARM, CORE, HEEL = COLS[3]+.35, ROWS[4]-.35, COLS[6]-.35, ROWS[3]-.35
FIRST, RISE, FLOORS, ROOF, TOP, CROWN = 7.0, 3.9, 14, 61.6, 62.4, 70.3
DEEP = 1.85

CONCRETE = "d6dfe3"
RIM = "e9eef0"
PANEL = "a3b9c6"
RIB = "8ea8b7"
PANE = glass("33434f")
ROOM = window("3b4850")
BRONZE = metal("38434b")
PALE_ROOF = "d3d3cd"


def inside(ring, d):
    """Move the edges of a right-angled counterclockwise plan inward."""
    out = []
    for i, (x, y) in enumerate(ring):
        for (ax, ay), (bx, by) in ((ring[i-1], (x, y)), ((x, y), ring[(i+1) % len(ring)])):
            n = abs(bx-ax)+abs(by-ay)
            x, y = x-(by-ay)/n*d, y+(bx-ax)/n*d
        out.append((x, y))
    return out


def occupied(floor, bay, side):
    """Same scattered offices at both levels of detail."""
    return (floor*37+bay*23+side*41+floor*bay*11) % 19 < 5


def band(m, ring, z, top):
    """Slab edge and balcony upstand. The balcony floor sits lower inside."""
    m.sides(ring, z, ring, top, CONCRETE)
    if not m.detail:
        m.cap(ring, top, RIM)
        return
    lip = inside(ring, .2)
    m.cap(ring, top, RIM, [lip[::-1]])
    m.sides(lip[::-1], z+.45, lip[::-1], top, "bcc8cd")
    m.cap(lip, z+.45, "aab3b5")


def ribs(m, wall, z, top):
    if m.detail:
        n = round(wall.length/.88)
        for i in range(n):
            wall.panel((i+.5)*wall.length/n, z, .36, top-z, RIB, .07)


def tower(m):
    plan = [(W, S), (COURT, S), (COURT, ARM), (CORE, ARM), (CORE, HEEL), (E, HEEL), (E, N), (W, N)]
    turn, back, d = ROWS[1], ROWS[5], .24
    # Deep recesses on the streets, almost flush ribbed panels elsewhere.
    body = [(W+DEEP, S+DEEP), (COURT-DEEP, S+DEEP), (COURT-DEEP, turn), (COURT-d, turn),
            (COURT-d, ARM+d), (CORE+d, ARM+d), (CORE+d, HEEL+d), (E-d, HEEL+d),
            (E-d, back), (E-DEEP, back), (E-DEEP, N-DEEP), (W+DEEP, N-DEEP)]
    glazed = {0: 3, 1: 1, 9: 1, 10: 7, 11: 6}
    for k, w in enumerate(m.walls(body)):
        w.panel(w.length/2, FIRST, w.length, ROOF-FIRST, PANE if k in glazed else PANEL, 0)
        if k not in glazed:
            ribs(m, w, FIRST, ROOF)
            continue
        n = glazed[k]
        bay = w.length/n
        for j in range(n):
            for f in range(FLOORS):
                z = FIRST+f*RISE+.8
                if occupied(f, j, k):
                    lamp = (f+j) % 3
                    w.panel((j+(lamp+.5)/3)*bay, z+.12, bay/3-.2, 2.42, ROOM, .05)
            if m.detail:
                for t in range(3):
                    w.panel((j+t/3)*bay+.06, FIRST, .12, ROOF-FIRST, BRONZE, .09)
        if m.detail:
            for f in range(FLOORS):
                w.panel(w.length/2, FIRST+f*RISE+1.62, w.length, .08, BRONZE, .1)
    # Narrow windows beside the columns on the courtyard walls.
    for k, n in ((3, 3), (4, 3)):
        w = m.walls(body)[k]
        for j in range(n):
            for f in range(1, FLOORS):
                w.panel((j+.5)*w.length/n+2.62, FIRST+f*RISE+.8, .72, 2.65,
                        ROOM if occupied(f, j, k+5) else PANE, .1)
    for f in range(FLOORS):
        band(m, plan, FIRST+f*RISE-.45, FIRST+f*RISE+.8)
    band(m, plan, ROOF-.45, TOP)
    m.cap(inside(plan, .2), ROOF+.08, PALE_ROOF)
    m.cap(plan[::-1], FIRST-.45, "b06e4e")
    # Taller elevator and plant volume continues the two service bays.
    lift = [(COLS[5]-.2, ARM+d), (CORE+d, ARM+d), (CORE+d, HEEL+d), (E-d, HEEL+d),
            (E-d, back-.2), (COLS[5]-.2, back-.2)]
    m.prism(lift, ROOF, CROWN-.15, PANEL, "dcdcd6")
    for w in m.walls(lift):
        ribs(m, w, TOP, CROWN-.8)
        for z, h in ((ROOF+RISE-.45, .95), (CROWN-.8, .8)):
            w.box(w.length/2, z, w.length+.3, .4, h, CONCRETE, .03)
    # Square columns run past every slab.
    grid = {(0, j) for j in range(7)} | {(i, 6) for i in range(8)} | {(i, 0) for i in range(4)}
    grid |= {(3, j) for j in range(5)} | {(i, 4) for i in range(3, 7)} | {(6, 3), (7, 3), (7, 4), (7, 5)}
    for i, j in sorted(grid):
        high = CROWN if (i, j) in ((6, 3), (7, 3), (7, 4), (7, 5)) else TOP+.03
        m.box(COLS[i], ROWS[j], -3, .92, .92, high+3, CONCRETE, top=RIM, bottom=False)
    if m.detail:
        # Slim guardrails over the street balconies.
        for k, first, last in ((0, 0, 1), (1, 0, .25), (5, .67, 1), (6, 0, 1), (7, 0, 1)):
            w = m.walls(plan)[k]
            for f in range(FLOORS):
                w.panel(w.length*(first+last)/2, FIRST+f*RISE+1.02, w.length*(last-first), .07, BRONZE, -.1)
    # Rooftop enclosure on the Congress wing, with its blank ribbed screen.
    x0, x1, y0, y1 = -18.1, -3.0, 6.4, 21.0
    m.prism([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], ROOF, 66.4, PANEL, "e4e4de")
    for w in m.walls([(x0, y0), (x1, y0), (x1, y1), (x0, y1)]):
        ribs(m, w, ROOF, 66.3)
    if m.detail:
        for x, y, a, b in ((-15.6, 8.4, 1.4, 1.6), (-12.9, 8.2, 1.8, 1.8)):
            m.box(x, y, 66.4, a, b, .8, "8f999b")
        for x, y in ((14.0, 32.4), (15.9, 32.2)):
            m.column(x, y, CROWN-.15, .65, .75, "7c8789", 10)
        for x, y, a, b in ((22.4, 28.4, 1.6, 1.3), (23.6, 27.3, 1.9, 1.7), (23.0, 24.6, 1.3, 1.6)):
            m.box(x, y, CROWN-.15, a, b, .9, "899496")
        m.box(8.3, 37.2, ROOF+.08, 1.3, 2.7, 1.3, "b08e66")
        # Window-washing davits along the street parapets.
        for x in COLS[:6]:
            m.beam((x+3.2, N-.5, TOP), (x+3.2, N-2.8, ROOF+.5), .07, "a18569", 4)
        for y in ROWS[1:6]:
            m.beam((W+.5, y+3, TOP), (W+2.8, y+3, ROOF+.5), .07, "a18569", 4)
    # Blank vertical sign blade beside the second Congress column.
    m.box(W-.95, ROWS[1]+.65, 14.2, 1.65, .4, 18.6, lit_stone("e8eff2"))
    m.box(W-1.82, ROWS[1]+.65, 14.2, .1, .5, 18.6, metal("356b9b"))


def ground_floor(m):
    """Shops set behind a tall corner arcade and an alley podium."""
    shop = [(W+4.9, S), (E-.3, S), (E-.3, N-4.6), (W+4.9, N-4.6)]
    m.sides(shop, -3, shop, FIRST-.4, "9aa3a5")
    walls = m.walls(shop)
    for k, n in ((2, 14), (3, 12)):
        w = walls[k]
        bay = w.length/n
        w.panel(w.length/2, .45, w.length, 6.05, PANE, .06)
        for j in range(n):
            if (j*5+k*3) % 7 < 3:
                w.panel((j+.5)*bay, .6, bay-.25, 2.75, warm("695b45"), .1)
        w.panel(w.length/2, 3.55, w.length, .42, BRONZE, .16)
        if m.detail:
            for j in range(n+1):
                w.box(min(max(j*bay, .1), w.length-.1), .3, .14, .2, 6.2, BRONZE, .12)
            for j in (3, 6, 9):
                for side in (-1, 1):
                    w.panel((j+.5)*bay+side*.45, .5, .07, 2.7, "a8b4b9", .15)
    # Glass lobby in the northeast bay.
    m.box(COLS[6]+1.1, N-2.7, -1, 9.4, 3.7, 4.4, glass("8bb7bd"), top="b9c9ca", bottom=False)
    if m.detail:
        for x in (15.8, 18.1, 20.4, 22.7, 25):
            m.box(x, N-.83, -1, .09, .09, 4.4, metal("d2dcde"))
        # White screens around the openings to the lower level.
        for y in (4.0, 32.4):
            m.box(W+2.1, y, -.2, 3.2, 6, 1.45, "eef2f1", top="4c5554", bottom=False)
    for y in (3.5, 13.8, 24.2, 34.5):
        m.light(W+2.4, y, 5.6, 5.4, "ffd9a6", m.detail)
    for x in (-12, 2, 16, 22):
        m.light(x, N-2.2, 5.6, 5.2, "ffd9a6", m.detail)


def podium(m):
    """Skylit court and the roof plant behind the L-shaped tower."""
    m.box(5.6, 20.4, FIRST-.4, 13.9, 12.8, .9, "a7a198", top="8f8a80", bottom=False)
    m.box(12.4, 6.7, FIRST-.4, 27.7, 14.7, 4.3, "c9cfcf", top="d1d2cc", bottom=False)
    m.box(19.4, 16.9, FIRST-.4, 13.8, 6.0, 4.3, "c9cfcf", top="bfc1bd", bottom=False)
    alley = m.wall((E-.3, S), (E-.3, HEEL))
    alley.panel(alley.length/2, -3, alley.length, 13.8, "c2cbce", .06)
    for z in (6.5, 10.1):
        alley.box(alley.length/2, z, alley.length, .2, .8, CONCRETE, .12)
    # Court skylight in three rows of three panes.
    m.box(5.7, 21.2, 7.5, 4.9, 4.9, .45, "dcdfda", top=glass("b7cbd1"))
    if m.detail:
        for t in (-.82, .82):
            m.box(5.7+t, 21.2, 7.96, .16, 4.9, .07, "eef0ec")
            m.box(5.7, 21.2+t, 7.96, 4.9, .16, .07, "eef0ec")
    m.box(1.2, 3.2, 10.9, 3.3, 7.6, 7.9, "d4d9d8", top="dededa")
    # Cooling towers with open fan stacks.
    m.box(18.9, 5.6, 10.9, 9.2, 11.2, 4.0, "aeb4b0", top="99a09c")
    for y in (3.1, 8.0):
        m.column(18.4, y, 14.9, 1.95, .75, "7d8785", 16 if m.detail else 8, cap="3c474a")
        if m.detail:
            m.column(18.4, y, 15.66, .42, .16, "c6cccb", 8)
            for a, b in ((3.5, .24), (.24, 3.5)):
                m.box(18.4, y, 15.66, a, b, .06, "b5bdbc")
    mechanical(m, 8.7, 11.0, 10.9, 5.8, 4.2, 1.5, "c1c7c6", vents=3)
    mechanical(m, 3.6, 11.2, 10.9, 2.6, 4.4, 1.1, "aab2b1")
    m.box(8.6, 3.4, 10.9, 8.2, 6.3, .5, "8b9496", top="77817f")
    if m.detail:
        for x in (5.8, 8.2, 10.6):
            m.box(x, 2.8, 11.4, 1.1, 1.8, .85, "bcc3c2")
        for x, y in ((14.9, 16), (18.2, 17.6), (22, 15.7)):
            m.box(x, y, 10.9, 2.2, 1.6, 1.2, "b7bfbf")
        m.rail([(24.7, 1, 11.5), (24.7, 15, 11.5), (17, 18.6, 11.5)], .2, "dfe3e1", 5)


def store(m, w, height, count, frame, awning=0):
    """Glazed shopfront, with a hung canopy on some fronts."""
    bay = w.length/count
    for j in range(count):
        lamp = j % 3 == 1
        w.panel((j+.5)*bay, -.05, bay-.36, height, warm("675442") if lamp else PANE, .07)
        if m.detail:
            w.panel((j+.5)*bay, height*.72, bay-.36, .12, frame, .12)
            w.panel((j+.5)*bay, -.05, .1, height*.72, frame, .11)
    if awning:
        w.box(w.length/2, height*.86, w.length-.3, awning, .24, frame, awning/2+.05)
        if m.detail:
            for j in range(count+1):
                s = .4+(w.length-.8)*j/count
                m.beam(w.pt(s, height*.86+.24, awning-.15), w.pt(s, height+1.5, .1), .035, frame, 4)


def arched(m, w, z, h, count, width, trim):
    for j in range(count):
        s = (j+.5)*w.length/count
        w.arch(s, z-.14, width+.42, h+.38, trim, .09, 8 if m.detail else 4)
        w.arch(s, z, width, h, ROOM if j == 1 else PANE, .15, 8 if m.detail else 4)
        if m.detail:
            w.panel(s, z, .09, h-.1, "8d6146", .2)
            w.box(s, z-.3, width+.7, .3, .18, trim, .12)


def parapet(m, x0, x1, y0, y1, z, top, paint, cap):
    """Walls rise beyond a separate roof surface."""
    ring = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    lip = inside(ring, .3)
    m.sides(ring, -3, ring, top, paint)
    m.cap(ring, top, "d8d3c7", [lip[::-1]])
    m.sides(lip[::-1], z, lip[::-1], top, "b9b5aa")
    m.cap(lip, z, cap)
    return m.walls(ring)


def neighbours(m):
    """Five low roofs included in the same city footprint."""
    lime, cream = ashlar("d8cbb0"), lit_stone("eee6d3")
    buff, red = brick("c5a873"), brick("a5694c")
    iron = metal("38403f")
    # 811: narrow stone front, roof garden and metal-roofed rear storey.
    west = parapet(m, -23.7, .5, -9.5, S-.06, 14.1, 14.7, lime, "a98b68")[3]
    store(m, west, 4.5, 4, iron, 1.8)
    arched(m, west, 7.6, 3.9, 3, 1.3, cream)
    west.box(west.length/2, 13.0, west.length+.2, .8, .5, cream, .3)
    west.box(west.length/2, 13.9, west.length+.1, .45, .85, cream, .15)
    if m.detail:
        for s in (.35, west.length-.35):
            for j in range(18):
                west.box(s, .1+j*.7, .68, .2, .55, cream, .08)
    m.box(-17.3, -4.9, 14.1, 9.4, 4.9, .28, "6b8b45")
    m.box(9.0, -5.2, -3, 17, 8.5, 20.9, "d5d3ca", top=standing_seam("91a4ab"), bottom=False)
    m.box(20.05, -5.2, -3, 5.1, 8.3, 15.9, "c3bfb4", top="b9b7ad", bottom=False)
    if m.detail:
        for x in (-20.6, -14.2, -10.9):
            m.box(x, -8.4, 14.1, 2.6, .8, .75, "8f8d7f", top="567642")
        for x, y in ((-9.3, -5.3), (-6.7, -3.2)):
            m.box(x, y, 14.1, 1.9, .8, .72, "75543e")
        m.box(-3.4, -7.1, 14.1, 2.5, 2.5, .13, "ac5c42")
    for x, y in ((-20.8, -3.2), (-14.5, -7.6)):
        m.tree(x, y, 14.3, 3.2)
    # 809: single-storey hall behind an older brick shopfront.
    m.box(-2.6, -12.75, -3, 41.2, 6.45, 7.7, red, top="70675d", bottom=False)
    m.box(-23.35, -12.75, -3, .8, 6.35, 9.0, brick("a78360"), top="a5a39c", bottom=False)
    front = m.wall((-23.75, -9.6), (-23.75, -15.9))
    front.panel(front.length/2, 6.1, front.length, 1.9, "a4a49e", .05)
    store(m, front, 4.0, 3, metal("6c6557"))
    front.box(front.length/2, 6.0, front.length, .25, .18, "c4a27e", .1)
    m.box(1.8, -12.7, 4.7, 1.7, 1.7, .6, "a7aaa2")
    # 807: two storeys of pale stone with a raised rear section.
    west = parapet(m, -24.2, 8, -22.95, -16.0, 8.9, 9.9, lime, "8f8d86")[3]
    m.box(16.6, -19.48, -3, 17.2, 6.95, 15.5, "b9ae99", top="a9a69c", bottom=False)
    store(m, west, 4.0, 3, iron, 1.2)
    arched(m, west, 5.35, 2.85, 3, 1.2, cream)
    west.box(west.length/2, 9.1, west.length+.15, .85, .45, cream, .32)
    mechanical(m, -8, -19.4, 8.9, 5.8, 2.7, 1.4, "a8adaa", vents=3)
    m.box(1.6, -19.8, 8.9, 3.8, 2.2, 1.1, "b9beba")
    # 803: plain stucco shop, one broad window and a long set-back top floor.
    west = parapet(m, -24.25, 25.4, -30.0, -23.0, 12.95, 13.9, "d8cfb9", "c9c8c1")[3]
    store(m, west, 4.1, 3, iron, 2.6)
    west.panel(west.length/2, 7.1, 3.6, 4.4, glass("587d83"), .08)
    if m.detail:
        for s in (-1.2, 0, 1.2):
            west.panel(west.length/2+s, 7.1, .09, 4.4, iron, .13)
    west.box(west.length/2, 13.5, west.length+.1, .5, .4, cream, .16)
    m.box(-8.5, -26.6, 12.9, 17, 6.1, 4.6, red, top="eeeeea", bottom=False)
    m.box(9.2, -26.6, 12.9, 18.4, 6.1, 3.6, red, top="e6e6e0", bottom=False)
    for x in (-13.7, -9.4, -5.1):
        m.wall((-17, -29.65), (0, -29.65)).panel(x+17, 13.7, 2, 2.6, PANE, .06)


def corner_store(m):
    """801: chamfered buff brick block with a white cornice and hung canopies."""
    buff, white = brick("c9ad77"), lit_stone("f1ebdc")
    iron = metal("323b3b")
    x0, x1, y0, y1, c = -24.4, 25.4, -44.3, -30.05, 2.7
    plan = [(x0+c, y0), (x1, y0), (x1, y1), (x0, y1), (x0, y0+c)]
    m.sides(plan, -3, plan, 14.75, buff)
    m.cap(plan, 14.72, "e2e2dc")
    # Wall index, upper windows and shop bays.
    for k, n, bays in ((0, 13, 11), (3, 4, 4), (4, 1, 1)):
        w = m.walls(plan)[k]
        store(m, w, 4.5, bays, iron, 2.7 if k != 4 else 2.2)
        step = w.length/n
        for floor, z in enumerate((6.15, 10.0)):
            for j in range(n):
                s = (j+.5)*step
                w.panel(s, z-.12, 1.5, 2.65, white, .07)
                lit = (j*7+floor*5+k) % 9 < 2
                w.panel(s, z, 1.08, 2.35, ROOM if lit else PANE, .13)
                if m.detail:
                    w.panel(s, z+1.13, 1.08, .1, white, .17)
                    w.box(s, z+2.48, 1.72, .28, .3, white, .12)
                    w.box(s, z-.28, 1.65, .28, .17, white, .12)
        for z, h, d in ((5.15, .4, .45), (9.35, .22, .22), (13.35, .3, .5), (13.9, .55, .95), (14.55, .7, .5)):
            w.box(w.length/2, z, w.length+d*.35, d, h, white, d/2-.1)
        if m.detail and k != 4:
            for j in range(round(w.length/1.2)):
                w.box((j+.5)*w.length/round(w.length/1.2), 13.62, .3, .6, .3, white, .3)
        for j in range(1, n*2, 4):
            m.light(*w.pt(w.length*j/(n*2), 3.4, 1.7), 4.2, "ffd19a", m.detail)
    # White piers mark both ends of the diagonal corner.
    for x, y in (plan[0], plan[4]):
        m.box(x, y, 5.1, .95, .95, 10.6, white)
    if m.detail:
        for x in range(-16, 2, 3):
            m.box(x, -36.6, 14.72, 1.2, 1.1, 1, "8a9594")
        for x in range(8, 20, 3):
            m.box(x, -38.2, 14.72, 1.2, 1.1, 1, "8a9594")
        for x in (-21, 21):
            m.box(x, -33.8, 14.72, 2.2, 1.7, .8, "c7ccca")


def build(m):
    tower(m)
    ground_floor(m)
    podium(m)
    neighbours(m)
    corner_store(m)
