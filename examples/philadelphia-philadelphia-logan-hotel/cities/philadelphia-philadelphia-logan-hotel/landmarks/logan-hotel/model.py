"""The Logan Hotel on Logan Square, Philadelphia. Granite wings around a garden court."""
from art import ashlar, glass, metal, warm

W, N, E, S = -52.7, 29.6, 51.4, -31.0            # street faces
TURN = (30.25, N), (E, 15.0)                      # cut corner facing the Parkway
COURT_N, WEST_E, WEST_S, EAST_W = 7.7, -30.75, -8.9, 29.4
LOW_S, LOW_E = -30.4, -22.5                       # low wing stops short of the office tower

PLACE = dict(name="The Logan Hotel", at=[-75.17012431, 39.95679797], angle=-9.2,
             group="attraction", view=[4, 2, 11, 18.05, 57, 214], detail=70,
             replace=[[[W, LOW_S], [LOW_E, LOW_S], [LOW_E, -6.3], [EAST_W, -6.3],
                       [EAST_W, -27.2], [34.8, S], [E, S], [E, 15], [30.25, N], [W, N]]],
             lot=dict(ground=[[W-.8, LOW_S-.2], [-9, LOW_S-.2], [28.6, -28.3], [34.4, S-.8], [E+.8, S-.8],
                              [E+.8, 15.4], [30.5, N+.8], [W-.8, N+.8]], surface="plaza"))

GRANITE = ashlar("b6b0a6")
SHADE = ashlar("98938a")      # recessed bays
TRIM = ashlar("c8c2b7")
ROOF = "b9bbbb"
LOWROOF = "a39b8e"
GLASS = glass("61777a")
DARK = glass("2b3337")
FRAME = metal("c3c7c4")
CURTAIN = ashlar("b7c6bd")
STEEL = metal("8d9294")
ROOM = warm("979386")
LOBBY = warm("7d7364")

BASE, SILL, HEAD = 7.35, 10.1, 18.35               # base, foot and head of the tall recesses
TERRACE, BEAM, ROOFLINE, PARAPET = 21.2, 23.85, 27.1, 27.35
FLOOR = 2.75
DEEP = .62
ROWS = [BASE+.55+FLOOR*k for k in range(5)]


def window(m, w, s, z, out, key, wide=1.9, high=1.72):
    """One guest room: a fixed pane, a narrow side light and drawn curtains."""
    lit = (key*37+key*key*11) % 29 < 4
    if not m.detail:
        w.panel(s, z, wide, high, ROOM if lit else GLASS, out+.05)
        return
    w.panel(s, z-.08, wide+.2, high+.16, FRAME, out+.03)
    w.panel(s+.23, z, wide-.46, high, ROOM if lit else GLASS, out+.06)
    w.panel(s-wide/2+.18, z, .36, high, GLASS, out+.06)
    if not lit and key % 3:
        w.panel(s+(.62 if key % 2 else -.12), z, .44, high, CURTAIN, out+.08)
    w.box(s, z-.2, wide+.3, .2, .12, TRIM, out+.06)


def recess(m, w, a, b, z0, z1, deep, back, soffit=GRANITE):
    """A pocket in the wall: back, two cheeks, sill and head."""
    p = w.pt
    m.quad(p(a, z0, -deep), p(b, z0, -deep), p(b, z1, -deep), p(a, z1, -deep), back)
    m.quad(p(a, z0, 0), p(a, z0, -deep), p(a, z1, -deep), p(a, z1, 0), GRANITE)
    m.quad(p(b, z0, -deep), p(b, z0, 0), p(b, z1, 0), p(b, z1, -deep), GRANITE)
    m.quad(p(a, z0, 0), p(b, z0, 0), p(b, z0, -deep), p(a, z0, -deep), TRIM)
    m.quad(p(a, z1, -deep), p(b, z1, -deep), p(b, z1, 0), p(a, z1, 0), soffit)


def street(m, w, plan, seed):
    """Street wall. In `plan`, F is a flush bay and R a bay in a three-storey recess."""
    n, bay = len(plan), w.length/len(plan)
    groups, i = [], 0
    while i < n:
        j = i
        while plan[i] == "R" and j+1 < n and plan[j+1] == "R":
            j += 1
        groups.append((plan[i], i, j))
        i = j+1
    for kind, i, j in groups:
        a, b = i*bay, (j+1)*bay
        mid = (a+b)/2
        if kind == "F":
            w.panel(mid, 0, b-a, TERRACE, GRANITE, 0)
            if m.detail:
                for z, h in ((.05, .5), (3.55, .16), (3.95, .16)):
                    w.box(mid, z, b-a, .16, h, TRIM, .07)
        else:
            # The pocket stops at a corner pier where the wall turns.
            l = a+(1.05 if i == 0 else .1)
            r = b-(1.05 if j == n-1 else .1)
            c = (l+r)/2
            for s0, s1 in ((a, l), (r, b)):
                w.panel((s0+s1)/2, 0, s1-s0, TERRACE, GRANITE, 0)
            for z0, z1 in ((0, .3), (5.2, 5.85), (6.95, SILL), (HEAD, TERRACE)):
                w.panel(c, z0, r-l, z1-z0, GRANITE, 0)
            recess(m, w, l, r, .3, 5.2, 1.1, DARK)
            recess(m, w, l, r, 5.85, 6.95, .8, DARK)
            recess(m, w, l, r, SILL, HEAD, DEEP, SHADE)
            if j > i:
                w.box(c, .3, 1.05, 1.0, 4.9, GRANITE, -.5)
                w.box(c, 5.85, 1.5, .8, 1.1, GRANITE, -.4)
                w.box(c, SILL, .95, DEEP, HEAD-SILL, GRANITE, -DEEP/2)
                if m.detail:
                    w.box(c, HEAD-.5, 1.3, DEEP, .5, TRIM, -DEEP/2+.06)
            if m.detail:
                w.box(c, SILL-.2, r-l+.2, .22, .2, TRIM, .09)
                w.box(c, 5.35, r-l+.1, .24, .3, TRIM, .09)
            for k in range(i, j+1):
                s = (k+.5)*bay
                if (seed+k*5) % 4 != 1:
                    w.panel(s, .75, 1.7, 3.4, LOBBY, -1.04)
                if m.detail:
                    for t in (-.95, .95):
                        w.box(s+t, .3, .09, .09, 4.9, STEEL, -1.0)
                    w.box(s, 4.2, bay*.8, .09, .09, STEEL, -1.0)
        for k in range(i, j+1):
            s = (k+.5)*bay
            if kind == "R" and i == j:
                s += .4 if i == 0 else -.4 if j == n-1 else 0
            for f, z in enumerate(ROWS):
                inside = kind == "R" and 1 <= f <= 3
                window(m, w, s, z, -DEEP if inside else 0, seed+k*7+f*13)


def terrace(m, outer, inner, plan, seed):
    """Set-back seventh and eighth floors behind an open stone frame."""
    n, bay = len(plan), outer.length/len(plan)
    mid = outer.length/2
    outer.box(mid, 23.15, outer.length, 1.3, BEAM-23.15, GRANITE, -.65, TRIM)
    outer.box(mid, TERRACE, outer.length, .3, .28, TRIM, -.15)
    for k in range(n+1):
        s = min(max(k*bay, .5), outer.length-.5)
        outer.box(s, TERRACE, .95, 1.25, 1.95, GRANITE, -.65, False)
        if m.detail and 0 < k < n:
            outer.box(s, 23.3, .5, 1.1, .5, GRANITE, -1.8)
    if m.detail:
        for k in range(n):
            s = (k+.5)*bay
            for z in (21.75, 21.98, 22.2):
                outer.box(s, z, bay-1, .05, .05, STEEL, -.2)
            for t in (-1, 0, 1):
                outer.box(s+t*.9, 21.48, .05, .05, .75, STEEL, -.2)
    for k in range(n):
        s = (k+.5)/n*inner.length
        window(m, inner, s, TERRACE+.25, 0, seed+k*7+71, 2.1, 1.75)
        window(m, inner, s, 24.35, 0, seed+k*11+97)
    if m.detail:
        inner.box(inner.length/2, 26.98, inner.length, .3, .37, TRIM, .02)


def plain(m, w, n, z0, floors, seed, skip=()):
    """Court and end walls: one window to each room, all in one plane."""
    bay = w.length/n
    for k in range(n):
        for f in range(floors[0], floors[1]):
            if (k, f) not in skip:
                window(m, w, (k+.5)*bay, z0+FLOOR*f+(.12 if f > 5 else 0), 0, seed+k*7+f*13)


def low_wing(m):
    """Ballrooms beside the court. The south edge meets the neighboring tower."""
    top, west = 6.6, 7.2
    # The glazed bay in the middle of the garden front steps back.
    ring = [(WEST_E, LOW_S), (LOW_E, LOW_S), (LOW_E, -6.3), (-10.3, -6.3), (-10.3, -2.2),
            (8.8, -2.2), (8.8, -6.3), (EAST_W, -6.3), (EAST_W, COURT_N), (WEST_E, COURT_N)]
    m.prism(ring, 0, top, GRANITE, LOWROOF)
    m.prism([(W, LOW_S), (WEST_E, LOW_S), (WEST_E, WEST_S), (W, WEST_S)], 0, west, GRANITE, LOWROOF)
    for a, b, n in (((LOW_E, LOW_S+1), (LOW_E, -6.3), 6), ((LOW_E, -6.3), (-10.3, -6.3), 3),
                    ((-10.3, -2.2), (8.8, -2.2), 5), ((8.8, -6.3), (EAST_W, -6.3), 5)):
        w = m.wall(a, b)
        for k in range(n):
            s = (k+.5)*w.length/n
            tint = LOBBY if k % 3 == 1 else DARK
            w.panel(s, .35, 2.5, 4.3, tint, .06)
            if m.detail:
                w.box(s, .35, .1, .1, 4.3, STEEL, .1)
                w.box(s, 3.3, 2.5, .1, .1, STEEL, .1)
        if m.detail:
            w.box(w.length/2, top-.45, w.length, .24, .45, TRIM, .08)
    w = m.wall((W, WEST_S), (W, LOW_S))
    for k in range(5):
        s = (k+.5)*w.length/5
        w.panel(s, .5, 2.9, 4.4, DARK, .06)
        if m.detail:
            w.box(s, 5.1, 3.3, .2, .25, TRIM, .08)


def canopy(m):
    """Carriage entrance on 18th Street. The fascia is left blank."""
    x0, x1, y0, y1 = E+.02, 62.1, -18.8, -1.0
    cx, cy = (x0+x1)/2, (y0+y1)/2
    m.box(cx, cy, 3.75, x1-x0, y1-y0, 1.5, GRANITE, top=LOWROOF)
    if m.detail:
        m.box(cx, cy, 3.72, x1-x0-1, y1-y0-1, .02, warm("8f7450"), top=False)
        m.box(cx+.06, cy, 4.98, x1-x0+.12, y1-y0+.24, .2, TRIM, top=False)
    for y in (y0+.8, cy-3.1, cy+3.1, y1-.8):
        m.box(x1-.8, y, 0, .95, .95, 3.75, GRANITE, top=False, bottom=False)
    for y in (y0+4, cy, y1-4):
        m.light(x1-4.5, y, 1.3, 3.6, "ffcf96")


def roof(m):
    m.prism([(-45.7, 4.2), (-31, 4.2), (-31, 18.3), (-45.7, 18.3)], ROOFLINE, 30.75, SHADE, "d3d4d1")
    m.box(-33.1, 5.4, ROOFLINE, 4.2, 4.5, 32-ROOFLINE, SHADE, top="c4c5c3")
    m.prism([(EAST_W, -1.8), (40.25, -1.8), (40.25, 9.1), (33, 13.6), (EAST_W, 13.6)],
            ROOFLINE, 30.75, SHADE, "c6c7c5")
    # Open cooling enclosure beside the west penthouse.
    m.box(-37.4, 21.2, ROOFLINE, 10.8, 5.5, 2.8, STEEL, top="5b6063")
    if m.detail:
        for x in (-41, -37.4, -33.8):
            m.column(x, 21.2, 29.9, 1.25, .22, metal("6b7174"), 12)
        for k in range(7):       # paired shaft vents between rooms
            x = -23.3+8.22*k
            for y in (17.2, 19.6):
                m.box(x, y, ROOFLINE, .75, .75, .85, STEEL)
        for y in (-26.3, -18.2, -9.8):
            for x in (39.2, 41.6):
                m.box(x, y, ROOFLINE, .75, .75, .85, STEEL)
        for x in range(9, 25, 4):
            for y in (11, 13.4):
                m.box(x, y, ROOFLINE, 1.7, 1.1, .3, STEEL)
        # Low window-cleaning rail, measured 4.8 m inside the edge.
        rail = [(-46, 22.5), (27.8, 22.5), (44.3, 11), (44.3, -26.5)]
        m.rail([(*p, 27.38) for p in rail], .1, STEEL, 4)


def garden(m):
    for x, y, w, d in ((-1, -9.3, 18, 2.2), (21, -11.4, 12, 3.2), (-8, -21, 9, 6), (8, -19, 9, 6)):
        m.box(x, y, .02, w, d, .5, TRIM, top="6f8a55", bottom=False)
    m.column(0, -12.6, .02, 2.3, .55, TRIM, 16, cap=glass("4f7884"))
    for x, y, h in ((-8, -9, 12.5), (-.4, -9.2, 12), (6.5, -9.1, 11.7), (-6, -20.5, 11.4), (5.7, -18.8, 18.5),
                    (11.9, -17.3, 13.3), (-1.4, -21.7, 13.5), (-11.4, -22.1, 9.6), (16, -10.6, 7),
                    (19.8, -11.6, 7), (23, -12.4, 6.7)):
        m.tree(x, y, .1, h, "honeylocust")


def build(m):
    inset = 2.3
    run, drop = TURN[1][0]-TURN[0][0], TURN[0][1]-TURN[1][1]
    length = (run*run+drop*drop)**.5
    nx, ny = drop/length, run/length
    # Offset the three street walls inward and intersect them.
    px, py = TURN[0][0]-nx*inset, TURN[0][1]-ny*inset
    top_y, right_x = N-inset, E-inset
    t0 = (px-(top_y-py)*run/drop, top_y)
    t1 = (right_x, py-(right_x-px)*drop/run)

    tail = [(W, WEST_S), (WEST_E, WEST_S), (WEST_E, COURT_N), (EAST_W, COURT_N), (EAST_W, -27.2), (34.8, S)]
    outer = tail+[(E, S), TURN[1], TURN[0], (W, N)]
    upper = tail+[(right_x, S), t1, t0, (W, top_y)]
    # Plain walls run full height; street walls are built bay by bay.
    count = len(tail)
    for k, (a, b) in enumerate(zip(upper, upper[1:]+upper[:1])):
        w = m.wall(a, b)
        z = 0 if k < count or k == len(upper)-1 else TERRACE
        w.panel(w.length/2, z, w.length, PARAPET-z, GRANITE, 0)
    # End walls below the terrace, then its floor and the main roof.
    for a, b in (((right_x, S), (E, S)), ((W, N), (W, top_y))):
        w = m.wall(a, b)
        w.panel(w.length/2, 0, w.length, TERRACE, GRANITE, 0)
    m.cap([(right_x, S), (E, S), TURN[1], TURN[0], (W, N), (W, top_y), t0, t1], TERRACE, LOWROOF)
    m.cap(upper, PARAPET-.22, ROOF)

    east, turn, north = (m.wall((E, S), TURN[1]), m.wall(TURN[1], TURN[0]), m.wall(TURN[0], (W, N)))
    street(m, east, "FRRFRRFRRFR", 3)
    street(m, turn, "RFRRFR", 40)
    street(m, north, "R"+"FRR"*6+"F", 90)
    terrace(m, east, m.wall((right_x, S), t1), "."*11, 5)
    terrace(m, turn, m.wall(t1, t0), "."*6, 47)
    terrace(m, north, m.wall(t0, (W, top_y)), "."*20, 101)

    low = BASE+.55
    plain(m, m.wall((W, top_y), (W, WEST_S)), 9, low, (0, 7), 11)
    plain(m, m.wall((W, WEST_S), (WEST_E, WEST_S)), 5, low, (0, 7), 23)
    plain(m, m.wall((WEST_E, WEST_S), (WEST_E, COURT_N)), 4, low, (0, 7), 31)
    plain(m, m.wall((WEST_E, COURT_N), (EAST_W, COURT_N)), 14, low, (0, 7), 61)
    plain(m, m.wall((EAST_W, COURT_N), (EAST_W, -27.2)), 8, low, (0, 7), 83)
    plain(m, m.wall((34.8, S), (right_x, S)), 3, low, (0, 7), 19)
    west = m.wall((W, top_y), (W, WEST_S))
    for k in range(9):
        west.panel((k+.5)*west.length/9, .5, 2.6, 4.4, LOBBY if k in (2, 5) else DARK, .06)
    if m.detail:
        west.box(west.length/2, 5.35, west.length, .2, .3, TRIM, .08)

    for a, b, n in (((EAST_W, -6.3), (EAST_W, -27.2), 5), ((34.8, S), (E, S), 4)):
        w = m.wall(a, b)
        for k in range(n):
            w.panel((k+.5)*w.length/n, .4, 2.5, 4.4, LOBBY if k == 1 else DARK, .06)

    low_wing(m)
    canopy(m)
    roof(m)
    garden(m)
