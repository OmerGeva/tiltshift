"""Aon Center, 707 Wilshire Boulevard. A slim bronze shaft in a white frame.

The shaft narrows slightly toward the roof. Four curtain wall bays stand
proud of a white frame, which shows as the corner piers and the crown.
"""
from math import tau
from art import (clear_glass, glass, metal, pavers, warm, washed)

BAY_TOP, DECK = 253.45, 260.9
LOBBY = 13.9            # top of the clear glass wall at both ends
FLOOR = 3.96

PLACE = dict(
    name="Aon Center", at=[-118.256981405, 34.049227132], group="building", angle=-37.5,
    view=[0, 0, 128, 16.98, 60, 4], detail=70,
    replace=[[[-18.3, -29], [18.3, -29], [18.3, 29], [-18.3, 29]],
             [[-27.4, -15.8], [-18.3, -15.8], [-18.3, 15.2], [-30.4, 15.2], [-30.4, -.5], [-27.4, -.5]]],
    lot=dict(ground=[[-19.4, -38], [19.5, -38], [19.5, 37.5], [-19.4, 37.5], [-19.4, 16.3],
                     [-30.9, 16.3], [-30.9, -.9], [-27.9, -.9], [-27.9, -16.1], [-19.4, -16.1]], surface="plaza"))

WHITE = "e4e3de"
JOINT = "bdbdb9"
BRONZE = metal("53453f")
PANE = glass("2b333a")
BLIND = glass("6a665f")
GLAZING = glass("3f4345")   # panes and blinds together, seen from afar
MULLION = metal("8d8279")
DARK = metal("262527")
STEEL = metal("9da2a3")
DECKING = "b9bbb9"
GRAVEL = "918c84"
ROOMS = [warm("6f675a"), warm("6a665f"), warm("756c5d")]


def noise(*n):
    """The same quiet scatter at both levels of detail."""
    v = 2166136261
    for q in n:
        v = ((v ^ (q+977))*16777619) & 0xffffffff
        v ^= v >> 13
    return (v % 9973)/9973


def taper(z, base, top):
    return base+(top-base)*min(1, z/BAY_TOP)


def frame(z):
    """White frame: a rectangle with cut corners."""
    x, y, c = taper(z, 17.05, 16), taper(z, 26.6, 25.08), 1.65
    return [(-x+c, -y), (x-c, -y), (x, -y+c), (x, y-c), (x-c, y), (-x+c, y), (-x, y-c), (-x, -y+c)]


class Bay:
    """One curtain wall. t runs from -1 to 1 along it, out is in metres."""
    def __init__(self, m, side):
        self.m, self.side = m, side
        self.short = side in (0, 2)
        self.cells = 18 if self.short else 30

    def pt(self, t, z, out=0):
        if self.short:
            s, d = t*taper(z, 14.65, 13.68), taper(z, 28.12, 26.62)+out
        else:
            s, d = t*taper(z, 24.15, 22.84), taper(z, 18.25, 17.33)+out
        return {0: (s, -d, z), 1: (d, s, z), 2: (-s, d, z), 3: (-d, -s, z)}[self.side]

    def panel(self, a, b, z, top, tint, out=0.):
        self.m.quad(self.pt(a, z, out), self.pt(b, z, out), self.pt(b, top, out), self.pt(a, top, out), tint)

    def cell(self, i):
        return 2*i/self.cells-1


def shaft(m):
    # The frame starts above the lobby. Below, four piers and the lift core.
    ring, top = frame(LOBBY), frame(BAY_TOP)
    m.prism(ring, LOBBY, BAY_TOP, WHITE, cap=False, roof=top, bottom=True)
    for x in (-1, 1):
        for y in (-1, 1):
            pier = [(13.6, 23), (17.05, 23), (17.05, 24.95), (15.4, 26.6), (13.6, 26.6)]
            pier = [(x*u, y*v) for u, v in pier][::x*y]
            roof = [(u*.997, v*.997) for u, v in pier]
            m.prism(pier, 0, LOBBY, WHITE, cap=False, roof=roof)
    for side in range(4):
        bay = Bay(m, side)
        curtain_wall(m, bay)
        if bay.short:
            lobby(m, bay)


def curtain_wall(m, bay):
    start = LOBBY if bay.short else 0
    bay.panel(-1, 1, start, BAY_TOP, BRONZE)
    # Returns to the frame, and the ledge below the crown.
    back = -1.9
    for t in (-1, 1):
        a, b = (0, back) if t > 0 else (back, 0)
        m.quad(bay.pt(t, 0, a), bay.pt(t, 0, b), bay.pt(t, BAY_TOP, b), bay.pt(t, BAY_TOP, a), BRONZE)
    m.quad(bay.pt(-1, BAY_TOP), bay.pt(1, BAY_TOP), bay.pt(1, BAY_TOP, back), bay.pt(-1, BAY_TOP, back), DARK)
    if bay.short:
        # The clear wall takes 22 m of the 29 m bay. Dark glazing stays beside it.
        for a, b in ((-1, -.765), (.765, 1)):
            bay.panel(a, b, 0, LOBBY, BRONZE)
            if m.detail:
                for z in (.5, 5, 9.5):
                    bay.panel(a+.02, b-.02, z, z+3.9, PANE, .05)

    for row in range(62):
        top = BAY_TOP-(row+.87)*FLOOR
        z = top-2.05
        if z < (LOBBY+.8 if bay.short else 3.2):
            break
        if row in (19, 39):         # plant floors read as dark bands
            bay.panel(-1, 1, z-.5, top+.9, DARK, .05)
            continue
        bay.panel(-1, 1, z, top, PANE if m.detail else GLAZING, .05)
        # Rooms take two to five panes. Offices empty out floor by floor.
        i, busy = 0, .07+.16*noise(row, 5)**2+(.08 if noise(row//3, bay.side, 8) > .8 else 0)
        while i < bay.cells:
            n = min(bay.cells-i, 1+int(4*noise(row, i, bay.side)))
            pick = noise(row, i, bay.side, 3)
            a, b = bay.cell(i)+.006, bay.cell(i+n)-.006
            if pick < busy:
                bay.panel(a, b, z+.08, top-.08, ROOMS[int(noise(i, row)*3)], .09)
            elif m.detail and pick > .68:
                bay.panel(a, b, z+.06, top-.06, BLIND, .09)
            i += n

    # Bright fins run the whole height between every pane.
    for i in range(bay.cells+1):
        t, z = bay.cell(i), start
        if bay.short and i in (0, 1, bay.cells-1, bay.cells):
            z = 0
        w = .045/(14 if bay.short else 23.5)
        if m.detail:
            bay.panel(t-w, t+w, z, BAY_TOP, MULLION, .27)
            for s in (-1, 1):
                a, b = (.27, .04) if s > 0 else (.04, .27)
                m.quad(bay.pt(t+s*w, z, a), bay.pt(t+s*w, z, b), bay.pt(t+s*w, BAY_TOP, b),
                       bay.pt(t+s*w, BAY_TOP, a), MULLION)
        elif i % 2 == 0:
            bay.panel(t-w, t+w, z, BAY_TOP, MULLION, .2)


def lobby(m, bay):
    """A tall clear wall two feet in front of the bay, over a double height hall."""
    k = -1 if bay.side == 0 else 1
    front, wall = k*28.95, k*21.4
    def across(x0, x1, y, z, top, tint):
        a, b = (x0, x1) if k < 0 else (x1, x0)
        m.quad((a, y, z), (b, y, z), (b, y, top), (a, y, top), tint)
    across(-13.6, 13.6, wall, 0, LOBBY, warm("cfc0a4"))
    m.box(0, k*25, 0, 22.2, 7.4, .08, "c5bfb3", bottom=False)
    # Lift core behind both halls, once for each half of the plan.
    for x in (-1, 1):
        m.quad((x*13.6, k*21.4, 0), (x*13.6, k*26.6, 0), (x*13.6, k*26.6, LOBBY), (x*13.6, k*21.4, LOBBY), washed("b9ad98"))
    m.box(0, k*27.55, LOBBY-.22, 22.3, 2.8, .3, STEEL)
    for x in (-11.1, 11.1):
        m.box(x, k*28, 0, .16, 1.9, LOBBY, STEEL, bottom=False)
    across(-11.05, 11.05, front, .1, LOBBY-.2, clear_glass("b9d2d6"))
    for x in (-7.4, 0, 7.4):
        m.column(x, k*26.2, .08, .62, LOBBY-.3, STEEL, 12 if m.detail else 6, cap=False)
    # One plain escalator flight crosses the hall.
    a, b = (-8.4, 6.2) if k < 0 else (8.4, -6.2)
    slope = [(a, .1), (a+(b-a)*.12, .1), (b, 7), (b, 8.3), (b-(b-a)*.1, 8.3), (a, 1.3)]
    y = k*23.6
    pts = [(x, y, z) for x, z in slope]
    for i in range(1, len(pts)-1):
        m.tri(pts[0], pts[i], pts[i+1], washed("96a583"))
    if m.detail:
        for i in range(1, 9):
            x = -11.05+i*22.1/9
            across(x-.035, x+.035, front+k*.03, .1, LOBBY-.2, STEEL)
        for z in (3.4, 6.9, 10.4):
            across(-11.05, 11.05, front+k*.035, z-.035, z+.035, STEEL)
        for x in (-4.9, 4.9):
            m.box(x, k*29, 0, 2.3, .5, 2.9, DARK, bottom=False)
            across(x-1, x+1, k*29.28, .12, 2.7, glass("7f8b8a"))
    m.light(0, k*31.5, 4.5, 15, "ffd9a0")
    m.light(0, k*25.5, 9, 9, "ffe3b5")


def crown(m):
    ring = frame(BAY_TOP)
    m.prism(ring, BAY_TOP, DECK, WHITE, cap=False)
    # A shadow gap runs between the piers under the white band.
    for side in range(4):
        half, d = (13.68, 25.08) if side in (0, 2) else (22.84, 16)
        a, b = [[(-half, -d), (half, -d)], [(d, -half), (d, half)],
                        [(half, d), (-half, d)], [(-d, half), (-d, -half)]][side]
        m.wall(a, b).panel(half, BAY_TOP, 2*half, 1.15, DARK, .03)

    # Wells for the plant, open to the sky.
    west = [(-12, 4.8), (-8.2, 4.8), (-8.2, 18.9), (6.9, 18.9), (6.9, 21.1), (-12, 21.1)]
    east = [(7.9, -21.2), (12, -21.2), (12, 21.1), (7.9, 21.1)]
    m.cap(ring, DECK, DECKING, holes=[west, east])
    for hole in (west, east):
        m.sides(hole[::-1], 256.3, hole[::-1], DECK, "6f7374")
        m.cap(hole, 256.3, "55585a")
    m.box(9.95, -5.2, 256.35, 4.0, 28.6, 2.35, "75736d", bottom=False)
    m.box(9.95, 13.1, 256.35, 4.0, 7.6, 1.5, "75736d", bottom=False)
    for y, r, z in ((-16.8, 1.75, 258.7), (-9.4, 1.75, 258.7), (-.8, 1.75, 258.7), (11.2, 1.2, 257.85), (15, 1.2, 257.85)):
        m.column(9.95, y, z, r, .5, STEEL, 16 if m.detail else 8, cap=DARK)
        if m.detail:
            for i in range(4):
                a = tau*i/8
                m.box(9.95, y, z+.52, 2*r*.93, .2, .07, STEEL, a, bottom=False)
    for x, y, w, d in ((9.95, -20, 4.1, .5), (9.95, -13.2, 4.1, .6), (9.95, -5, 4.1, .8), (9.95, 4.4, 4.1, .8),
                       (9.95, 18, 4.1, .6), (-10.1, 10, 3.8, .7), (-8.2, 20, .6, 2.2), (-3, 20, .6, 2.2), (2.2, 20, .6, 2.2)):
        m.box(x, y, DECK-.75, w, d, .72, DECKING)

    # Gravel field, helicopter deck and lift house.
    field = [(-7.7, -20.2), (7.4, -20.2), (7.4, 18.4), (-7.7, 18.4)]
    m.cap(field, DECK+.05, GRAVEL)
    m.box(-3.2, -14, DECK, 11.6, 11.2, .98, "d8d9d5", bottom=False)
    m.box(-3.2, -14, DECK+.98, 10.5, 10.1, .07, "7d8182", bottom=False)
    m.box(-5, 11, DECK, 6, 4.1, .92, "a5a097", bottom=False)
    if m.detail:
        for x, y, w, d in ((6.7, -1.5, .9, 32), (.4, 1.6, 11.6, .9), (.4, -5.6, 11.6, .9)):
            m.box(x, y, DECK+.05, w, d, .06, "dedfdb", bottom=False)
        rail = [(x*.985, y*.99) for x, y in ring]
        m.edge(rail, DECK+.95, .045, STEEL, 4)
        for (a, b), (c, d) in zip(rail, rail[1:]+rail[:1]):
            n = max(1, round(((a-c)**2+(b-d)**2)**.5/4))
            for i in range(n):
                x, y = a+(c-a)*i/n, b+(d-b)*i/n
                m.box(x, y, DECK, .09, .09, .95, STEEL, top=False, bottom=False)
        for x, y, w, d, h in ((-5.4, 3.8, 3, 1.8, 2), (-2.7, 5.4, 1.6, 1.4, 1.4), (1.2, 8.8, 1.3, 1.3, .9), (4.4, 12.4, .9, 3, .8)):
            m.box(x, y, DECK, w, d, h, STEEL, bottom=False)

    # Window washing crane, the highest point of the 2023 survey.
    m.box(-10, .2, DECK, 2.6, 3.4, 2.7, "8a9092", bottom=False)
    m.box(-9.8, 3.3, DECK, 1.1, 1.1, 4.2, "8a9092", bottom=False)
    m.box(-8.3, 3.4, DECK+4.2, 10.6, .7, .75, "a3a9aa")
    m.beam((-9.8, 3.3, DECK+4.3), (-10, -1.7, DECK+4.1), .3, "a3a9aa", 4)
    for x, y, h in ((2.6, 18, 4.1), (5, 18.8, 3.1), (-8, 15.2, 3.2), (-7.2, 17.3, 2.5), (-13.9, -23, 2.3), (13.9, 22.8, 2.3)):
        m.wire((x, y, DECK), (x, y, DECK+h), .07, STEEL)


def grounds(m):
    # Skylit garden court on the northwest side.
    m.box(-22.7, -.3, 0, 9.2, 30.9, 5.35, "a9a79f", top=False, bottom=False)
    m.quad((-27.3, -15.75, 5.35), (-18.1, -15.75, 5.95), (-18.1, 15.15, 5.95), (-27.3, 15.15, 5.35), glass("6f8a86"))
    for y in (-15.75, 15.15):
        a, b = (-27.3, -18.1) if y < 0 else (-18.1, -27.3)
        za, zb = (5.35, 5.95) if y < 0 else (5.95, 5.35)
        m.quad((a, y, 5.3), (b, y, 5.3), (b, y, zb), (a, y, za), "a9a79f")
    m.box(-28.8, 7.3, 0, 3, 15.4, 3.6, "8f8d86", bottom=False)
    if m.detail:
        for i in range(13):
            y = -15.6+i*30.6/12
            m.beam((-27.3, y, 5.42), (-18.1, y, 6.02), .09, WHITE, 4)
        for x in (-27.2, -22.7):
            z = 5.45+(x+27.3)*.6/9.2
            m.beam((x, -15.7, z), (x, 15.1, z), .08, WHITE, 4)
    # Terrace paving and low granite seats, kept inside the property line.
    for y, d in ((-33.2, 8.2), (33, 7.8)):
        m.box(0, y, 0, 36.4, d, .07, pavers("aaa69e"), bottom=False)
    for x, y, w, d in ((-11.5, -35.7, 7.5, 2.2), (-1.5, -35.7, 6, 2.2), (-12.5, 35.2, 5.5, 2), (12.6, 35, 5.5, 2.2)):
        m.box(x, y, 0, w, d, .62, "6d6d6b", top="53684b", bottom=False)
        if m.detail:
            n = int(w/1.9)
            for i in range(n):
                m.tree(x-w/2+(i+.5)*w/n, y, .5, 1.5+.5*noise(i, int(x)+20))
    if m.detail:
        # Panel joints on the cut corners of the piers.
        for i in (1, 3, 5, 7):
            for z in range(8, 254, 8):
                r = frame(z)
                (ax, ay), (bx, by) = r[i], r[(i+1) % 8]
                nx, ny = (by-ay), (ax-bx)
                n = (nx*nx+ny*ny)**.5/.03
                nx, ny = nx/n, ny/n
                m.quad((ax+nx, ay+ny, z), (bx+nx, by+ny, z), (bx+nx, by+ny, z+.12), (ax+nx, ay+ny, z+.12), JOINT)


def build(m):
    shaft(m)
    crown(m)
    grounds(m)
