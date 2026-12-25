"""The Modern, formerly Third and Lenora, in Belltown, Seattle.

+X runs along Third Avenue toward Lenora Street and +Y toward the alley.
Zero is the Third Avenue sidewalk, 45.4 m in the survey's vertical datum.
"""
from zlib import crc32
from art import edges, glass, lit, metal, rectangle, standing_seam, warm

W, E, S, N = -27.2, 27.25, -16.55, 16.55      # podium and lot line
WING, COURT, ARM = -7.45, -.4, 5.55           # the notch in the Z plan
FRONT, END, BACK = -5.5, 16.5, -5.1           # set-back faces

PLACE = dict(name="The Modern", at=[-122.34208015, 47.61274242], angle=139,
             group="attraction", view=[0, 0, 63, 17.45, 58, 197], detail=80,
             replace=[[W, S, E, N]],
             lot=dict(ground=[W-.25, S-.6, E+.6, N+.05], surface="plaza"))

SLATE = metal("7f8587")
FASCIA = metal("686e71")
EDGE = metal("87919a")
LOUVRE = metal("2c3239")
GLASS = glass("3a4e5c")
OFFICE = glass("4a6473")
CROWN = glass("5f8f9c")
SHOP = glass("33434d")
PANEL = standing_seam("6d7375")
MULLION = metal("2b3641")
DECK = "777c7e"
PAVER = "d8d6cc"
SEDUM = "a39468"
WELL = "3e444a"
PALE = metal("c3c9cb")

# Glass and panel widths repeat from each outer corner: wide, narrow, wide...
PERIOD = 4.6
WIDE, NARROW = (0, 2.35), (3.0, 3.88)
PIERS = ((2.35, 3.0), (3.88, 4.6))

STREET, TERRACE, AMENITY = 6.5, 44.15, 48.35
STOREY = 3.35
LOUNGE = AMENITY+22*STOREY                    # 122.05
TOP = 134.15
OFFICES = [STREET+4.1125*i for i in range(9)]+[TERRACE]
HOMES = [TERRACE, AMENITY]+[AMENITY+STOREY*i for i in range(1, 23)]

PLAN = [(W, FRONT), (WING, FRONT), (WING, COURT), (ARM, COURT), (ARM, S),
        (E, S), (E, BACK), (END, BACK), (END, N), (W, N)]
BASE = [(W, S), (E, S), (E, N), (W, N)]


def inset(ring, t):
    """Move every side of a square-cornered plan inward."""
    out = []
    for i, (x, y) in enumerate(ring):
        (a, b), (c, d) = ring[i-1], ring[(i+1) % len(ring)]
        u, v = x-a, y-b
        p, q = c-x, d-y
        k, j = abs(u)+abs(v), abs(p)+abs(q)
        out.append((x-t*(v/k+q/j), y+t*(u/k+p/j)))
    return out


def spans(wall, parts, backward):
    """The pieces of a repeating bay that fall on one wall."""
    for i in range(int(wall.length/PERIOD)+1):
        for a, b in parts:
            a, b = i*PERIOD+a, min(i*PERIOD+b, wall.length)
            if b-a > .12:
                yield i, (wall.length-(a+b)/2 if backward else (a+b)/2), b-a


def occupied(k, i, f, odds):
    return crc32(f"{k}.{i}.{f}".encode()) % 100 < odds


def weave(m, wall, k, levels, top, odds, backward=False, homes=False):
    """Flush metal piers and floor bands over a sheet of dark glass."""
    z0 = levels[0]
    for i, s, w in spans(wall, PIERS, backward):
        if m.detail:
            wall.box(s, z0, w, .32, top-z0, SLATE, 0, top=False)
        else:
            wall.panel(s, z0, w, (TOP if homes else top)-z0, SLATE, .16)
    half = wall.length/2
    for z in levels[1:]:
        wall.panel(half, z-.36, wall.length, .76, SLATE, .13)
        if m.detail:
            wall.panel(half, z-.37, wall.length, .07, MULLION, .2)
    wall.panel(half, z0, wall.length, .42, SLATE, .13)
    # Rooms are the same in both levels of detail.
    for part, bay in enumerate((WIDE, NARROW)):
        for i, s, w in spans(wall, [bay], backward):
            full = w > .8
            if m.detail and part == 0 and w > 2:
                t = s+(-1 if backward else 1)*.42
                wall.panel(t, z0, .07, top-z0, MULLION, .09)
            for f, (a, b) in enumerate(zip(levels, levels[1:]+[top])):
                lo, h = a+.4, b-a-.76
                if h < 1:
                    continue
                if full and occupied(k, 2*i+part, f, odds):
                    wall.panel(s, lo, w, h, warm("56666c"), .05)
                if m.detail and homes and part == 1 and full and (i+k) % 3:
                    wall.panel(s, lo+.78, w, .08, MULLION, .09)
                if m.detail and homes and part == 0 and w > 2 and i % 2 == k % 2:
                    wall.panel(s-.35, b-.3, 1.3, .54, LOUVRE, .17)


def crown(m, wall, k, backward):
    """The tall glass storeys that screen the lounge and the plant."""
    half = wall.length/2
    for i, s, w in spans(wall, PIERS, backward):
        if m.detail:
            wall.box(s, LOUNGE, w, .32, TOP-LOUNGE, SLATE, 0, top=False)
    wall.panel(half, TOP-.8, wall.length, .8, FASCIA, .19)
    if m.detail:
        for z in (LOUNGE+1.25, LOUNGE+4.75, LOUNGE+8.35):
            wall.panel(half, z, wall.length, .13, MULLION, .1)
        for i, s, w in spans(wall, [WIDE], backward):
            if w > 2:
                wall.panel(s+(-1 if backward else 1)*.42, LOUNGE, .07, TOP-LOUNGE-.8, MULLION, .09)
    for part, bay in enumerate((WIDE, NARROW)):
        for i, s, w in spans(wall, [bay], backward):
            if w > .8 and occupied(k+40, i, part, 24):
                wall.panel(s, LOUNGE+1.4, w, 3.33, warm("6c8488"), .05)


def podium(m):
    m.prism(BASE, STREET-.4, TERRACE, OFFICE, cap=DECK, bottom=True)
    front, lenora, alley, party = m.walls(BASE)
    weave(m, front, 1, OFFICES, TERRACE, 5, backward=True)
    weave(m, lenora, 2, OFFICES, TERRACE, 5)
    weave(m, alley, 3, OFFICES, TERRACE, 4)
    # A plain metal wall rises above the neighbour before the windows begin.
    solid = OFFICES[6]
    weave(m, party, 4, OFFICES[6:], TERRACE, 4)
    party.panel(party.length/2, 0, party.length, solid, PANEL, .16)
    for wall in (front, lenora, alley, party):
        wall.panel(wall.length/2, TERRACE-.3, wall.length, .34, FASCIA, .19)
    if m.detail:
        for z in OFFICES[:6]:
            party.panel(party.length/2, z, party.length, .07, MULLION, .2)


def street(m):
    # Shops sit back behind a line of columns, under a thin steel canopy.
    ring = [(W, S+1.1), (E-1.1, S+1.1), (E-1.1, N), (W, N)]
    m.prism(ring, -.5, STREET-.38, SHOP, cap=False)
    front, lenora, alley, _ = m.walls(ring)
    for k, wall in enumerate((front, lenora)):
        wall.panel(wall.length/2, 4.7, wall.length, STREET-.4-4.7, FASCIA, .06)
        wall.panel(wall.length/2, -.5, wall.length, .85, FASCIA, .06)
        n = round(wall.length/3.07)
        for i in range(n):
            s = wall.length*(i+.5)/n
            if (i*5+k*3) % 7 < 2:
                wall.panel(s, .5, wall.length/n-.5, 3.4, warm("7d7565"), .05)
            if m.detail:
                wall.box(s-wall.length/n/2+.06, .3, .12, .16, 4.4, MULLION, .04)
                wall.panel(s, 3.1, wall.length/n, .09, MULLION, .1)
    for i in range(7):
        m.box(W+.45+i*(E-W-.9)/6, S+.45, -.5, .7, .7, STREET+.1, SLATE, top=False, bottom=False)
    for i in range(1, 5):
        m.box(E-.45, S+.45+i*(N-S-.9)/4, -.5, .7, .7, STREET+.1, SLATE, top=False, bottom=False)
    alley.panel(alley.length/2, -.5, alley.length, STREET+.15, PANEL, .08)
    for s, w, h in ((9, 6.2, 4.3), (21, 7.4, 4.6)):
        alley.panel(s, 0, w, h, LOUVRE, .14)
        if m.detail:
            for z in range(1, 5):
                alley.panel(s, z*.88, w, .06, SLATE, .18)
    # Canopies follow the survey: deep at the entry and along Lenora.
    for a, b, c, d in ((W+.1, S-2.35, -4.6, S), (-4.6, S-5.2, 4.7, S), (4.7, S-2.35, E, S),
                       (E, S-2.0, E+3.65, 13.7)):
        x, y, w, h = (a+c)/2, (b+d)/2, c-a, d-b
        m.box(x, y, 3.87, w, h, .28, EDGE, top=metal("8f979b"))
    if m.detail:
        for i in range(9):
            x = W+3+i*6
            m.quad((x-.5, S-1.4, 3.85), (x-.5, S-1.1, 3.85), (x+.5, S-1.1, 3.85), (x+.5, S-1.4, 3.85), lit("ffd9a0"))
    for x in (-18, 0, 18):
        m.light(x, S-1.5, .5, 3.2, "ffcf94")
    for y in (-8, 5):
        m.light(E+1.6, y, .5, 3.2, "ffcf94")


def tower(m):
    m.prism(PLAN, TERRACE, LOUNGE, GLASS, cap=False)
    for k, wall in enumerate(m.walls(PLAN)):
        # Bays start at each outer corner of the plan.
        backward = k in (0, 2, 4, 7)
        weave(m, wall, 10+k, HOMES, LOUNGE, 12, backward, homes=True)
        crown(m, wall, 10+k, backward)


def well(m, a, b, c, d, z, top):
    m.sides([(a, b), (a, d), (c, d), (c, b)], z, [(a, b), (a, d), (c, d), (c, b)], top, WELL)
    m.quad((a, b, z), (c, b, z), (c, d, z), (a, d, z), "30363c")


def roof(m):
    inner = inset(PLAN, .42)
    m.sides(PLAN, LOUNGE, PLAN, TOP, CROWN)
    m.sides(inner[::-1], 132.4, inner[::-1], TOP, FASCIA)
    for (a, b), (c, d) in zip(edges(PLAN), edges(inner)):
        m.quad((*a, TOP), (*b, TOP), (*d, TOP), (*c, TOP), EDGE)
    w, e, s, n = W+.42, END-.42, FRONT+.42, N-.42
    rim = 4.0
    # Wing deck with two open plant wells.
    holes = [(-22.8, -2.7, -19, 1.8), (-18.4, -2.7, -14, 2.8)]
    m.cap([(w, s), (WING-.42, s), (WING-.42, rim), (w, rim)], 132.65, "9aa3a7",
          [rectangle((a+c)/2, (b+d)/2, c-a, d-b) for a, b, c, d in holes])
    for h in holes:
        well(m, *h, 126.4, 132.65)
    # Corner deck around two banks of cooling towers, just below its surface.
    banks = [(8.9, -15.1, 16, -9.1), (17, -15.1, 24.2, -9.1)]
    a, b, c, d = ARM+.42, S+.42, E-.42, BACK-.42
    m.cap([(a, b), (c, b), (c, d), (END, d), (END, BACK), (a, BACK)], 132.65, "9aa3a7",
          [rectangle((p+r)/2, (q+t)/2, r-p, t-q) for p, q, r, t in banks])
    for p, q, r, t in banks:
        well(m, p, q, r, t, 126.4, 132.65)
        m.box((p+r)/2, (q+t)/2, 126.4, r-p-.9, t-q-.8, 5.6, PALE, bottom=False)
        for i in (-1, 1):
            m.column((p+r)/2+i*1.62, (q+t)/2, 132, 1.38, .3, EDGE, 16 if m.detail else 8, cap=LOUVRE)
    for x, y in ((-10.3, -3), (-10.3, .2)):
        m.column(x, y, 132.65, 1.05, .32, PALE, 16 if m.detail else 8, cap=LOUVRE)
    # Main deck: pale pavers, dry sedum and a long raised strip.
    m.prism([(w, rim), (WING-.42, rim), (WING-.42, COURT+.42), (ARM+.42, COURT+.42),
             (ARM+.42, BACK), (e, BACK), (e, n), (w, n)], 132.6, 133.05, FASCIA, cap=PAVER)
    m.box((w+WING-.42)/2, rim+.1, 132.65, WING-.42-w, .3, 1.42, FASCIA, top=EDGE, bottom=False)
    m.box(-12, 9.3, 133.05, 22, 4.3, .95, metal("89959d"), bottom=False)
    for a, b, c, d in ((10, -3, 13, 13.2), (1, 10.2, 10, 13.2), (-22, 12.2, 1, 13.2),
                       (1, 4, 7.5, 6.4), (-22, 5.4, 1, 6.4)):
        m.box((a+c)/2, (b+d)/2, 133.05, c-a, d-b, .16, SEDUM, bottom=False)
    if m.detail:
        for i in range(1, 11):
            m.box(-23+2*i, 9.3, 134, .12, 4.1, .05, LOUVRE, bottom=False)
    # Swing-arm davits stand over the parapet at the positions surveyed.
    for x, y, u, v in ((13.4, 15.5, .5, 1), (13.6, 9.6, 1, .5), (4.4, .7, -.35, 1),
                       (-.2, .7, -.35, 1), (-8.6, 1.1, .1, 1), (21.6, -15.4, 1, -.1)):
        m.beam((x, y, 132.6), (x, y, 137), .13, PALE, 6 if m.detail else 3)
        m.beam((x, y, 137), (x+2*u, y+2*v, 137.15), .1, PALE, 5 if m.detail else 3)


def terraces(m):
    # Two-storey room in the notch, then the open decks at the office roof.
    x, y = (WING+ARM)/2, (FRONT+COURT)/2
    m.box(x, y, TERRACE, ARM-WING, COURT-FRONT, 7.75, GLASS, top=DECK, bottom=False)
    room = m.wall((WING, FRONT), (ARM, FRONT))
    for z in (0, 3.5, 7.15):
        room.panel(room.length/2, TERRACE+z, room.length, .6, SLATE, .12)
    for i in range(5):
        room.panel(.35+i*(room.length-.7)/4, TERRACE, .7, 7.75, SLATE, .15)
    room.panel(4.9, TERRACE+.65, 2.2, 2.8, warm("6c8488"), .05)
    rail = glass("8ba6b1")
    lines = [((W+.2, FRONT), (W+.2, S+.2)), ((W+.2, S+.2), (ARM, S+.2)),
             ((E-.2, BACK), (E-.2, N-.2)), ((E-.2, N-.2), (END, N-.2))]
    for a, b in lines:
        for p, q in ((a, b), (b, a)) if m.detail else ((a, b),):
            side = m.wall(p, q)
            side.panel(side.length/2, TERRACE, side.length, 1.1, rail, .02)
        if m.detail:
            m.beam((*a, TERRACE+1.12), (*b, TERRACE+1.12), .04, EDGE, 4)
    m.box(-9, -11.2, TERRACE, 24, 5.4, .1, "4c5457", bottom=False)
    if m.detail:
        for x, y, w, d in ((-20.6, -14.6, 10, 1.2), (-6, -14.6, 14, 1.2), (-24.6, -10.5, 1.4, 5.5),
                           (24.9, 5, 1.3, 14), (20.5, 14.6, 6, 1.2)):
            m.box(x, y, TERRACE, w, d, .55, FASCIA, top="66774c", bottom=False)
        for x in (-12, -8, -1):
            m.box(x, -11.2, TERRACE+.1, 2.2, .9, .45, "a58a66", bottom=False)
    for x, y, h in ((-22.6, -13.6, 2.9), (-20.6, -10.6, 3.1), (-22.4, -8.4, 2.7)):
        m.tree(x, y, TERRACE, h)


def build(m):
    street(m)
    podium(m)
    tower(m)
    terraces(m)
    roof(m)
