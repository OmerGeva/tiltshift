"""505 Howard Street, Foundry Square III. Local metres. See source.json.

+X follows Howard Street northeast to First Street. +Y points at Howard.
Heights are above the ground at the pin.
"""
from art import clear_glass, glass, leaf, pavers, standing_seam, warm

PLACE = dict(name='505 Howard Street', at=[-122.3961175, 37.7879721], angle=44.45,
             group='building', order=70, view=[4, 2, 19, 18.5, 52, 186], detail=54,
             replace=[[[-32.8, -23.1], [37.3, -23.1], [37.3, 4.9], [24.9, 4.9],
                       [24.9, 26.6], [-32.8, 26.6]]])

FLOORS = [5, 9.4, 13.6, 17.8, 22.1, 26.3, 30.6]
DECK = 30.9
W, E, S, N = -30, 22.5, -22.9, 26.1      # main block, glass line
FIRST, NOTCH = 36.85, 3.0                # low wing toward First Street

stone = 'dedbd2'
pane = glass('426873')
teal = glass('5b919b')
dark = glass('344c58')
room = warm('6b8990')
white = 'd9ddda'
steel = 'a9b1b2'
roof = standing_seam('b7b9b5')
soffit = 'c9cac5'
deck = pavers('d2d0c8')


def occupied(*key):
    """A repeatable scatter of used rooms. Most stay dark."""
    n = 17
    for k in key:
        n = (n*31 + int(k)*47 + 11) % 1009
    return n % 100 < 21


def build(m):
    def bar(w, s, z, width, height, tint, depth=.32):
        # A raised frame member, or its front face alone from far away.
        if m.detail:
            w.box(s, z, width, depth, height, tint, depth/2)
        else:
            w.panel(s, z, width, height, tint, depth)

    def rooms(w, s0, s1, floors, side, step=3.05, top=None):
        n = max(1, round((s1-s0)/step))
        for i, (a, b) in enumerate(zip(floors, floors[1:])):
            for j in range(n):
                if occupied(side, i, j):
                    c = (s1-s0)/n
                    w.panel(s0+c*(j+.5), a+.95, c-.35, b-a-1.45, room, .05)

    def lines(w, s0, s1, zs, tint=white, h=.22, depth=.16):
        for z in zs:
            w.panel((s0+s1)/2, z-h/2, s1-s0, h, tint, depth)

    def mullions(w, s0, s1, z0, z1, step, tint=white, width=.09, out=.13):
        if m.detail:
            n = max(1, round((s1-s0)/step))
            for i in range(n+1):
                w.panel(s0+(s1-s0)*i/n, z0, width, z1-z0, tint, out)

    def fins(w, s0, s1, z0, z1):
        n = round((z1-z0)/.95)
        for i in range(n+1):
            z = z0+(z1-z0)*i/n
            if m.detail:
                w.box((s0+s1)/2, z, s1-s0, .34, .24, white, .17)
            elif not i % 2:
                w.panel((s0+s1)/2, z, s1-s0, .42, white, .1)

    # Office block above an open corner. Lower walls sit behind the arcade.
    lobby_e, lobby_n = 19.15, -.4
    block = [(W, S), (FIRST, S), (FIRST, NOTCH), (E, NOTCH), (E, N), (W, N)]
    m.sides([(W, S), (FIRST, S), (FIRST, lobby_n), (lobby_e, lobby_n), (lobby_e, N), (W, N)],
            -3, [(W, S), (FIRST, S), (FIRST, lobby_n), (lobby_e, lobby_n), (lobby_e, N), (W, N)],
            9.4, dark)
    m.sides([(E, lobby_n), (FIRST, lobby_n), (FIRST, NOTCH), (E, NOTCH)], 5,
            [(E, lobby_n), (FIRST, lobby_n), (FIRST, NOTCH), (E, NOTCH)], 9.4, teal)
    m.quad((lobby_e, NOTCH, 9.38), (lobby_e, N, 9.38), (E, N, 9.38), (E, NOTCH, 9.38), soffit)
    m.quad((lobby_e, lobby_n, 5), (lobby_e, NOTCH, 5), (FIRST, NOTCH, 5), (FIRST, lobby_n, 5), soffit)
    m.sides(block, 9.4, block, DECK, pane)
    m.cap(block, DECK, deck)

    howard = m.wall((E, N), (W, N))          # s = 22.5 - x
    first = m.wall((FIRST, S), (FIRST, NOTCH))   # s = y + 22.9
    tehama = m.wall((W, S), (FIRST, S))      # s = x + 30
    west = m.wall((W, N), (W, S))            # s = 26.1 - y
    plaza = m.wall((E, NOTCH), (E, N))
    notch = m.wall((FIRST, NOTCH), (E, NOTCH))

    # Pale punched frame shared by Howard and First. Five office floors.
    def frame(w, s, side):
        a, b = s[0]-.7, s[-1]+.7
        for q in s:
            bar(w, q, 8.4, 1.55, 23.4, stone)
        for i, f in enumerate(FLOORS[1:]):
            z, h = (f-1, 1.45) if i else (8.4, 1.85)
            if i == 5:
                z, h = 29.4, 2.4
            for p, q in zip(s, s[1:]):
                bar(w, (p+q)/2, z, q-p-1.55, h, stone, .28)
        rooms(w, s[0]+.77, s[-1]-.77, FLOORS[1:], side, (s[-1]-s[0])/4)
        if m.detail:
            for p, q in zip(s, s[1:]):
                w.panel((p+q)/2, 10, .09, 19.5, steel, .1)

    piers = [4.4, 9, 13.5, 18.0, 23.0]
    frame(howard, piers, 1)
    for q in piers[:-1]:
        bar(howard, q, -1.5, 1.15, 9.9, stone, .28)
    # Tall glazed bays with heavy piers on the west part of Howard.
    for s, width in ((23.0, 1.5), (32.0, 1.5), (51.65, 1.7)):
        bar(howard, s, -1.5, width, 33.3, stone, .36)
    for a, b in ((23.75, 31.25), (32.75, 50.8)):
        for z, h in ((8.1, 1.5), (21.2, 1.1), (30, 1.8)):
            bar(howard, (a+b)/2, z, b-a, h, stone, .3)
        lines(howard, a, b, [5, 13.6, 17.8, 26.3])
        rooms(howard, a, b, FLOORS[1:], round(a))
        mullions(howard, a, b, -.5, 30, 1.52)
    fins(howard, 0, 3.5, 9.5, 31)
    if m.detail:
        howard.panel(11.2, 1, 8.6, .16, steel, .05)
    howard.box(9.3, 5.1, 7.9, 2.6, .26, steel, 1.5)

    frame(first, [3.2, 8.0, 12.45, 16.9, 21.7], 2)
    bar(first, .85, -1, 1.7, 32.8, stone, .36)
    for q in (3.2, 8, 12.45, 16.9, 21.7):
        bar(first, q, -1, 1.1, 9.4, stone, .28)
    lines(first, 1.7, 22, [5])
    fins(first, 22.5, 25.9, 5, 31)

    # Tehama has long glass bays, a low four-bay frame and a pier at First.
    lines(tehama, 0, 61, [5, 9.4, 13.6, 17.8, 22.1, 26.3, 30.6], h=.3)
    mullions(tehama, 0, 29.6, 2, 30.6, 1.52)
    mullions(tehama, 48.4, 61, 2, 30.6, 1.52)
    mullions(tehama, 30, 48, 21, 30.6, 1.52)
    rooms(tehama, 0, 61, FLOORS[1:], 3)
    for q in (30.3, 34.8, 39.3, 43.8, 48.1):
        bar(tehama, q, 0, .95, 20.9, stone)
    for z in (8.4, 12.6, 16.8):
        bar(tehama, 39.2, z, 17.6, 1, stone, .26)
    for s, width in ((62, 1.6), (66.2, 1.3)):
        bar(tehama, s, 0, width, 31.8, stone, .36)
    for z, h in ((8.1, 1.5), (21.2, 1.1), (30, 1.8)):
        bar(tehama, 64.15, z, 2.8, h, stone, .3)
    lines(tehama, 62.8, 65.5, [5, 13.6, 17.8, 26.3])

    # West party side. A projecting concrete grid stands on a two-storey base.
    m.box(-31.3, 1.6, -3, 2.6, 49, 12.45, 'c9c6bd', top=deck)
    m.box(-31.2, 2.6, 9.45, 2.4, 20.1, 21.45, dark, top=deck, bottom=False)
    grid = m.wall((-32.4, 12.65), (-32.4, -7.45))
    for i in range(5):
        bar(grid, .5+4.775*i, 9.45, 1.05, 22.1, stone, .3)
    for f in FLOORS[2:]:
        bar(grid, 10.05, f-.85, 20.1, 1.1 if f < 30 else 2.05, stone, .26)
    rooms(grid, 1, 19.1, FLOORS[1:], 4, 4.775)
    bar(west, .85, 9.4, 1.7, 22.4, stone, .3)
    for a, b, side in ((1.8, 13.4, 5), (33.6, 49, 6)):
        lines(west, a, b, FLOORS[2:], h=.3)
        rooms(west, a, b, FLOORS[1:], side)
        mullions(west, a, b, 9.5, 30.6, 3.05)

    # The two corner walls behind the free-standing glass.
    for w, low, side in ((plaza, 9.4, 7), (notch, 5, 8)):
        lines(w, 0, w.length, [f for f in FLOORS if f >= low], h=.42)
        rooms(w, .2, w.length-.2, [f for f in FLOORS if f >= low], side)
        mullions(w, 0, w.length, low, 30.9, 1.53)
        if m.detail:
            lines(w, 0, w.length, [f+q for f in FLOORS[:-1] if f >= low for q in (1.1, 3.1)], h=.1)

    # Hung glass screens. Joints are about 3.05 m apart in the survey.
    veil = clear_glass('8fd6d6')
    for a, b, low, n, side in (((24.9, 4.9), (24.9, 26.6), 8.4, 7, 1),
                               ((37.15, 4.9), (24.9, 4.9), 4.3, 4, -1)):
        w = m.wall(a, b)
        w.panel(w.length/2, low, w.length, 32.8-low, veil, 0)
        w.box(w.length/2, 32.68, w.length, .16, .16, white)
        w.box(w.length/2, low-.1, w.length, .14, .14, white)
        for i in range(n+1):
            s = w.length*i/n
            if m.detail or i in (0, n):
                w.box(s, low, .11, .13, 32.7-low, white)
        if m.detail:
            for f in FLOORS[1:]:
                w.box(w.length/2, f, w.length, .1, .09, white)
                for i in range(1, n):
                    q = w.length*i/n
                    m.beam(w.pt(q, f), w.pt(q, f, -(2.4 if side > 0 else 1.9)), .055, steel, 4)

    # White round columns carry the open corner. Lobby glass is set back.
    lobby = m.wall((lobby_e, lobby_n), (lobby_e, N))
    inner = m.wall((FIRST, lobby_n), (lobby_e, lobby_n))
    for w, top in ((lobby, 9.3), (inner, 4.9)):
        lines(w, 0, w.length, [2.6, 5] if top > 5 else [2.6], h=.13, depth=.08)
        mullions(w, 0, w.length, -.5, top, 1.55, width=.12)
        count = int(w.length/3.1)
        for i in range(count):
            if i % 3 != 1:
                w.panel((i+.5)*w.length/count, 1.0, 2.5, 1.45, room, .05)
                if top > 5:
                    w.panel((i+.5)*w.length/count, 5.4, 2.5, 3.2, room, .05)
    sides = 14 if m.detail else 6
    for y in (3.0, 7.6, 12.2, 16.8, 21.4, 25.5):
        m.column(21.7, y, -2, .42, 11.4, 'e7e7e1', sides, cap=False)
    for x in (26.2, 30.6, 35.8):
        m.column(x, 2.2, -2, .38, 7, 'e7e7e1', sides, cap=False)

    penthouse(m, bar, rooms, lines, mullions)
    canopy(m)
    terrace(m)
    corner(m)


# Folded roof sections, as (y, z), read from the laser survey.
NW = [(25.8, 43.45), (16.2, 46.25), (8, 43.95), (-2.8, 43.95)]
NE = [(25.8, 46.8), (16.2, 46.0), (8, 43.95), (-2.8, 43.95)]
SW = [(-2.8, 43.95), (-11.8, 45.4), (-23.3, 45.62)]
SE = [(-2.8, 43.95), (-11.6, 45.3), (-23.3, 43.0)]
CAP = [(16.2, 46.3), (7.4, 48.7), (-1.6, 48.7), (-11.7, 45.45)]


def height(section, y):
    for (a, p), (b, q) in zip(section, section[1:]):
        if b <= y <= a:
            return p+(q-p)*(y-a)/(b-a)


def penthouse(m, bar, rooms, lines, mullions):
    x0, x1, y0, y1 = -26.8, 18.75, -20.7, 23.3
    levels = [DECK, 35.1, 39.4, 43.2]
    t = .5

    def end(x, section, facing):
        for (a, p), (b, q) in zip(section, section[1:]):
            a, b = min(a, y1), max(b, y0)
            if a <= b:
                continue
            p, q = height(section, a)-t, height(section, b)-t
            v = [(x, a, DECK), (x, b, DECK), (x, b, q), (x, a, p)]
            m.quad(*(v if facing < 0 else v[::-1]), pane)

    end(x0, NW, -1)
    end(x0, SW, -1)
    end(x1, NE, 1)
    end(x1, SE, 1)

    # Howard and Tehama sides change height where the roof planes part.
    for a, b, y, section in ((x1, -1.6, y1, NE), (-1.6, x0, y1, NW),
                             (x0, -7.2, y0, SW), (-7.2, x1, y0, SE)):
        z = height(section, y)-t
        m.quad((a, y, DECK), (b, y, DECK), (b, y, z), (a, y, z), pane)

    walls = ((m.wall((x1, y1), (x0, y1)), 11), (m.wall((x0, y0), (x1, y0)), 12),
             (m.wall((x1, y0), (x1, y1)), 13), (m.wall((x0, y1), (x0, y0)), 14))
    for w, side in walls:
        lines(w, 0, w.length, [35.1, 39.4], h=.75)
        if m.detail:
            lines(w, 0, w.length, [31.8, 32.75, 33.7, 36.85, 37.8, 38.75, 40.85, 41.8, 42.5], h=.13)
        rooms(w, .4, w.length-.4, levels, side)
        # Uprights follow the sloping soffit all the way up.
        count = round(w.length/1.52)
        for i in range(count+1):
            major = i % 6 == 0 or i == count
            if not major and not m.detail:
                continue
            s = .2+(w.length-.4)*i/count
            x, y = w.xy(s)
            if side == 11:
                fold = NE if x > -1.6 else NW
            elif side == 12:
                fold = SW if x < -7.2 else SE
            elif side == 13:
                fold = NE if y > -2.8 else SE
            else:
                fold = NW if y > -2.8 else SW
            w.panel(s, DECK, .4 if major else .13, height(fold, y)-t-DECK, white,
                    .2 if major else .13)

    # Solid stair and lift bay beneath the west roof fold.
    m.box(-27.7, 2.6, DECK, 1.8, 10, 12.6, 'c3c5c0', top=False, bottom=False)


def canopy(m):
    t = .5

    def sheet(x0, x1, section):
        for (a, p), (b, q) in zip(section, section[1:]):
            m.quad((x0, b, q), (x1, b, q), (x1, a, p), (x0, a, p), roof)
            m.quad((x0, a, p-t), (x1, a, p-t), (x1, b, q-t), (x0, b, q-t), soffit)
            for x, turn in ((x0, 1), (x1, 0)):
                v = [(x, b, q-t), (x, a, p-t), (x, a, p), (x, b, q)]
                m.quad(*(v[::-1] if turn else v), white)
        for (y, z), turn in ((section[0], 1), (section[-1], 0)):
            v = [(x0, y, z-t), (x1, y, z-t), (x1, y, z), (x0, y, z)]
            m.quad(*(v[::-1] if turn else v), white)

    left, right = -29.4, 21.4
    sheet(left, -1.6, NW)
    sheet(-1.6, right, NE)
    sheet(left, -7.2, SW)
    sheet(-7.2, right, SE)

    # Raised centre. Its two gables stand on the lower folds.
    a, b = -25.5, 13.4
    wx0, wx1, wy0, wy1 = -21.6, -12.8, -1.2, 6.7
    top = 48.7
    for (p, h), (q, k) in ((CAP[0], CAP[1]), (CAP[2], CAP[3])):
        m.quad((a, q, k), (b, q, k), (b, p, h), (a, p, h), roof)
    ring = [(a, CAP[2][0]), (b, CAP[2][0]), (b, CAP[1][0]), (a, CAP[1][0])]
    well = [(wx0, wy0), (wx0, wy1), (wx1, wy1), (wx1, wy0)]
    m.cap(ring, top, roof, [well])
    m.sides(well, 43.2, well, top, '777f82')
    m.quad((wx0, wy0, 43.2), (wx1, wy0, 43.2), (wx1, wy1, 43.2), (wx0, wy1, 43.2), '596267')
    for x, turn in ((a, 1), (b, 0)):
        low = NW+SW[1:] if turn else NE+SE[1:]
        ys = sorted({y for y, _ in CAP} | {y for y, _ in low if CAP[-1][0] < y < CAP[0][0]})
        for p, q in zip(ys, ys[1:]):
            v = [(x, p, height(low, p)-.1), (x, q, height(low, q)-.1),
                 (x, q, height(CAP, q)), (x, p, height(CAP, p))]
            m.quad(*(v[::-1] if turn else v), 'a9aca9')

    # Twin cooling fans inside the open roof well.
    m.box(-17.2, 2.8, 43.2, 6.6, 4.6, 4.5, 'd4d6d1', bottom=False)
    for x in (-18.8, -15.6):
        m.column(x, 2.8, 47.7, 1.45, .5, 'eceeea', 16 if m.detail else 8, cap='4d565a')
        if m.detail:
            for k in range(2):
                m.box(x, 2.8, 48.21, 2.5, .3, .06, 'dfe2de', .5+1.571*k, bottom=False)
    if m.detail:
        # Raised roof seams continue over every fold.
        for x in (-22.8, -10.4, -4.2, 2, 8.2):
            for (p, h), (q, k) in zip(CAP, CAP[1:]):
                m.quad((x-.2, q, k+.14), (x+.2, q, k+.14), (x+.2, p, h+.14), (x-.2, p, h+.14), 'c8cac6')


def corner(m):
    # Public plaza trees, placed and sized from the open canopy in the survey.
    for x, y, h in ((28.4, 16.6, 11.5), (33.6, 15.9, 11), (29.2, 22.4, 11), (34.6, 22.8, 12)):
        m.tree(x, y, -.25, h)
    if m.detail:
        for x, y, w, d in ((28.9, 10.6, 7.5, .8), (31.2, 19.4, .8, 5.6)):
            m.box(x, y, -.6, w, d, .85, '8a5c41')


def terrace(m):
    # Roof garden over the First Street wing. Low curbs, lawn and lavender.
    curb = 'c8c6be'
    for x, y, w, d, tint in ((24.6, -7.6, 4.6, 7.8, leaf('6f9c4a')),
                             (25.6, -18.1, 6.6, 3.2, leaf('78a34f')),
                             (32.1, -8.2, 3.6, 17.4, leaf('917fa0'))):
        m.box(x, y, DECK, w+.6, d+.6, .4, curb, bottom=False)
        m.box(x, y, DECK+.4, w, d, .22, tint, bottom=False)
    # Edge guards at the survey parapet height.
    m.box(29.7, S+.1, DECK, 14.3, .12, 1.1, steel, bottom=False)
    m.box(-4, S+.1, DECK, 52, .12, 1.1, steel, bottom=False)
    if m.detail:
        for y in (-3.4, -8.4, -13.4):
            m.box(29.0, y, DECK, .75, 3.6, .46, '8a5c41', bottom=False)
        for x in (31, 32.1, 33.2):
            m.box(x, -8.2, DECK+.62, .55, 16.8, .2, leaf('9c89a8'), bottom=False)
