"""750 Third Avenue, Manhattan. Local east faces Third Avenue, north is 47th Street."""
from math import cos, sin, tau
from art import brick, glass, metal, pavers, warm, window

PLACE = dict(name="750 Third Avenue", at=[-73.97276, 40.75387], angle=-28.9,
             group="attraction", view=[2, -6, 63, 17.85, 60, 6], detail=70,
             replace=[[-6, -2, 24, 24]])

# Survey roof tiers: west, south, east, north, deck height above the street.
TIERS = [
    (-50.5, 14, -34, 23.45, 7.4), (-50.5, -6.65, -34, 14, 17.8),
    # Avenue block and its wraparound terraces.
    (-4.8, -37.2, 27.2, 23.45, 41.1), (-6.1, 9.9, 27.2, 23.45, 41.1),
    (-4.8, -34.4, 24.65, 21, 47.8), (-6.1, 9.9, 24.65, 21, 47.8),
    (-4.8, -30.35, 20.05, 16.4, 57.9), (-6.1, 9.9, 20.05, 16.4, 57.9),
    # Six narrow steps toward 46th Street.
    (-18.4, -37.2, -4.8, -6.65, 23.2), (-18.4, -34.4, -4.8, -6.65, 29.5),
    (-18.4, -30.4, -4.8, -6.65, 40.8), (-18.4, -27.55, -4.8, -6.65, 47.4),
    (-18.4, -23.7, -4.8, -6.65, 57.3), (-18.4, -20.85, -4.8, -6.65, 64.2),
    (-18.4, -18.2, -4.8, -6.65, 71.1),
    # Seven steps toward 47th Street.
    (-34, -6.65, -6.1, 23.45, 23.8), (-34, -6.65, -6.1, 20.3, 30.9),
    (-34, -6.65, -6.1, 16.9, 42.3), (-34, -6.65, -6.1, 14, 47.8),
    (-34, -6.65, -6.1, 9.9, 57.9), (-34, -6.65, -4.8, 7.2, 64.6),
    (-34, -6.65, -4.8, 4.05, 71.1),
    # Tower shoulders, then the taller mechanical crown.
    (-4.8, -24.9, 14.6, 11.25, 120.6),
    (-4.8, -18.2, 15.9, 4.75, 133), (-12.95, -16.25, -4.8, 2.7, 133),
]
CROWN, WELL = 133, 124.6
FLOOR, FIRST = 3.34, 7.4

VISION = glass("3c515e")
SPANDREL = glass("b4ccd3")
FIN = metal("69767b")
FASCIA = "23292d"
GRANITE = "938f8d"
COPING = "c3c8c5"
DECK = pavers("b7a68f")
REAR = brick("b1b2aa")
SKY = [glass("66889b"), glass("4c6676"), glass("7f9cab")]
ROOM = [window("8c9b9e"), window("7f9299"), warm("8f938f")]


def grid():
    xs = sorted({v for t in TIERS for v in (t[0], t[2])})
    ys = sorted({v for t in TIERS for v in (t[1], t[3])})
    high = {}
    for i, (a, b) in enumerate(zip(xs, xs[1:])):
        for j, (c, d) in enumerate(zip(ys, ys[1:])):
            x, y = (a+b)/2, (c+d)/2
            high[i, j] = max([t[4] for t in TIERS
                              if t[0] < x < t[2] and t[1] < y < t[3]], default=0)
    return xs, ys, high


def steps():
    """Visible vertical faces between unequal roofs, joined along each line."""
    xs, ys, high = grid()
    runs = []
    for vertical in (True, False):
        lines, spans = (xs, ys) if vertical else (ys, xs)
        for i, at in enumerate(lines):
            last = None
            for j in range(len(spans)-1):
                before = high.get((i-1, j) if vertical else (j, i-1), 0)
                after = high.get((i, j) if vertical else (j, i), 0)
                if before == after:
                    last = None
                    continue
                if last and last[4:] == [before, after]:
                    last[3] = spans[j+1]
                else:
                    last = [vertical, at, spans[j], spans[j+1], before, after]
                    runs.append(last)
    for vertical, at, lo, hi, before, after in runs:
        base, top = sorted((before, after))
        if vertical:
            side = "east" if before > after else "west"
            a, b = (at, lo), (at, hi)
        else:
            side = "north" if before > after else "south"
            a, b = (lo, at), (hi, at)
        if side in ("west", "north"):
            a, b = b, a
        yield side, a, b, base, top


def rooms(seed, floor, n):
    """Neighboring bays share an office. Identical at both detail levels."""
    i = 0
    while i < n:
        key = (seed*37+floor*71+i*29+floor*i*13+floor*floor*7) % 97
        wide = min(1+key % 3, n-i)
        yield i, wide, key
        i += wide


def curtain_wall(m, a, b, base, top, seed, crown=False, louver=False):
    wall = m.wall(a, b)
    n = max(1, round(wall.length/1.56))
    pitch = wall.length/n
    mid = wall.length/2
    lip = top if crown else top+.9
    low = max(base, 6.65)
    wall.panel(mid, low, wall.length, lip-low, VISION, 0)
    first = max(0, int((low-FIRST)/FLOOR)-1)
    slabs = [FIRST+FLOOR*k for k in range(first, 40)]
    slabs = [z for z in slabs if z+.95 > low+.1 and z-.75 < lip-1]
    for z in slabs:
        start, end = max(low, z-.75), min(lip, z+.95)
        if z == slabs[-1]:
            end = lip
        wall.panel(mid, start, wall.length, end-start, SPANDREL, .06)
    for z in slabs[:-1]:
        floor = round((z-FIRST)/FLOOR)
        start, height = max(z+.95, low), FLOOR-1.7
        if louver and floor == 35:
            wall.panel(mid+pitch, start, wall.length-2*pitch, height, "8a7469", .08)
            continue
        if z+.95 < low:
            continue
        for i, wide, key in rooms(seed, floor, n):
            s = (i+wide/2)*pitch
            if key < 15 and not (crown and floor > 34):
                wall.panel(s, start+.05, wide*pitch-.12, height-.1,
                           ROOM[key % 3], .08)
            elif m.detail and key > 66:
                wall.panel(s, start, wide*pitch, height, SKY[key % 3], .06)
    crest = lip+(.12 if crown else .4)
    for i in range(n+1):
        s = i*pitch
        if m.detail:
            l, r, out = s-.075, s+.075, .3
            p = [wall.xy(l, 0), wall.xy(l, out), wall.xy(r, out), wall.xy(r, 0)]
            for u, v in zip(p, p[1:]):
                m.quad((*u, low), (*v, low), (*v, crest), (*u, crest), FIN)
        elif lip-low > 5:
            wall.panel(s, low, .15, crest-low, FIN, .16)


def rear_wall(m, a, b, base, top):
    wall = m.wall(a, b)
    lip = top if top == CROWN else top+.9
    wall.panel(wall.length/2, base, wall.length, lip-base, REAR, 0)
    n = int(wall.length/3.1)
    for k in range(40):
        z = FIRST+FLOOR*k+.95
        if z < base+.4 or z+1.7 > min(top, 121):
            continue
        for i in range(n):
            key = (k*31+i*47+k*i*11+round(b[1])*5) % 89
            if key < 9 or m.detail:
                wall.panel((i+.5)*wall.length/n, z, 1.35, 1.6,
                           ROOM[key % 3] if key < 9 else VISION, .05)


def parapet(m, a, b, deck, lip):
    wall = m.wall(a, b)
    p, q = wall.pt(0, lip), wall.pt(wall.length, lip)
    u, v = wall.pt(0, lip, -.34), wall.pt(wall.length, lip, -.34)
    m.quad(p, q, v, u, COPING)
    m.quad((v[0], v[1], deck), (u[0], u[1], deck), u, v, COPING)


def shops(m, a, b, docks=False):
    """Black storefront base with separate lit shop windows."""
    wall = m.wall(a, b)
    mid = wall.length/2
    wall.panel(mid, 0, wall.length, 6.65, FASCIA, 0)
    n = max(1, round(wall.length/4.7))
    pitch = wall.length/n
    for i in range(n):
        s = (i+.5)*pitch
        if docks and i % 3 != 2:
            wall.panel(s, .1, pitch*.78, 4.2, metal("6b7274"), .06)
            if m.detail:
                for j in range(1, 7):
                    wall.panel(s, .1+j*.58, pitch*.78, .06, "464d50", .09)
            continue
        wall.panel(s, .45, pitch-.55, 4, glass("40545d"), .06)
        if (i*5+round(a[0]+b[1])) % 4 != 1:
            wall.panel(s-pitch*.21, .6, pitch*.38, 3.1, warm("a39c8d"), .1)
        if m.detail:
            wall.panel(s, 3.65, pitch-.55, .1, FIN, .13)
            wall.panel(s, .45, .09, 4, FIN, .13)
            wall.box(s, 4.75, pitch-.5, .5, .16, metal("4a5357"), .25)


def tank(m, x, y, z, r, h):
    m.column(x, y, z, r, h, "a99c8b", 16 if m.detail else 8, cap=False)
    m.column(x, y, z+h, r*1.06, r*.42, "c9c4b8", 16 if m.detail else 8, upper=0)


def entrance(m):
    """Four-storey granite portal in front of a recessed glass atrium."""
    x, back, lo, hi, top = 27.2, 21.8, -16.7, 3.3, 17.4
    mid = (lo+hi)/2
    m.quad((back, lo, .06), (x+.9, lo, .06), (x+.9, hi, .06), (back, hi, .06),
           pavers("aaa69f"))
    m.quad((back, lo, 0), (back, hi, 0), (back, hi, top), (back, lo, top), glass("34464f"))
    m.quad((back, lo, 0), (back, lo, top), (x, lo, top), (x, lo, 0), GRANITE)
    m.quad((back, hi, 0), (x, hi, 0), (x, hi, top), (back, hi, top), GRANITE)
    m.quad((back, lo, top), (back, hi, top), (x, hi, top), (x, lo, top), "5d5c5b")
    # Sloping atrium roof, with fine ribs, visible through the opening.
    m.quad((x-1, lo, 8.2), (x-1, hi, 8.2), (back+.05, hi, 14.2), (back+.05, lo, 14.2),
           glass("9bb6bd"))
    m.box(x-1, mid, 7.75, .4, hi-lo, .45, GRANITE)
    wall = m.wall((x-1.1, lo), (x-1.1, hi))
    wall.panel(wall.length/2, .1, wall.length, 7.65, glass("405862"), 0)
    for i in range(10):
        s = (i+.5)*2
        if i in (2, 3, 6, 7):
            wall.panel(s, .25, 1.75, 4.6, warm("aaa292"), .04)
        if m.detail:
            wall.panel(i*2+1, .1, .1, 7.6, FIN, .08)
            y = lo+i*2+1
            m.beam((x-1, y, 8.28), (back+.05, y, 14.28), .07, FIN, 3)
    # Broad frame, two inner piers and the crossbeam over the doors.
    for y in (lo+1, hi-1):
        m.box(x+.1, y, 0, 2, 2, 18.7, GRANITE, bottom=False)
    m.box(x+.1, mid, 16, 2, hi-lo-4, 2.7, GRANITE)
    for y in (mid-3.6, mid+3.6):
        m.box(x+.05, y, 0, 1.3, 1.3, 16, "a29e9b", top=False, bottom=False)
    for y in (lo+3.88, hi-3.88):
        m.box(x+.05, y, 7.7, 1, 3.76, .9, "a29e9b")
    if m.detail:
        for z in (4.6, 9.2, 13.8):
            for y in (lo+1, hi-1):
                m.wall((x+1.1, y-1), (x+1.1, y+1)).panel(1, z, 2, .07, "716e6d", .03)
        for y in (mid-6, mid, mid+6):
            m.light(x+1.5, y, 4.5, 7, "ffd29a", False)


def rooftop(m):
    # Cooling-tower pair at the surveyed positions, four fans in one line.
    for y in (-12.03, -1.65):
        m.box(7, y, WELL, 6.7, 8.35, 5.6, "8c9391", top="a9adaa", bottom=False)
        for dy in (-2.05, 2.05):
            n = 16 if m.detail else 8
            m.column(7, y+dy, WELL+5.6, 1.72, .75, metal("a9b0af"), n, cap="343b3d")
            if m.detail:
                for i in range(5):
                    t = tau*i/5
                    m.beam((7, y+dy, WELL+6.42),
                           (7+1.5*cos(t), y+dy+1.5*sin(t), WELL+6.42), .13, "aab1af", 3)
        if m.detail:
            for x in (3.6, 10.4):
                for j in range(1, 5):
                    m.box(x, y, WELL+j, .12, 8, .13, "5d6564", bottom=False)
    # Lift housing with its enclosed water tank on the southwest platform.
    m.box(-6.75, -2.14, WELL, 11.4, 8.9, 7.6, "a5a69d", top="b3a592", bottom=False)
    m.box(-9.9, -11.4, WELL, 5.2, 8.7, 4.1, "7f817c", bottom=False)
    tank(m, -9.8, -11.8, 128.7, 2, 3.1)
    # Second tank in the low western enclosure.
    for x, y, w, d in ((-30.2, -1.4, 7.5, .3), (-26.6, -3.9, .3, 4.7)):
        m.box(x, y, 71.1, w, d, 1, COPING, bottom=False)
    tank(m, -30.2, -3.9, 71.12, 1.95, 1.9)
    if m.detail:
        m.box(-5, -1, 132.2, 2.2, 2.8, .7, "8d918c", bottom=False)
        m.box(-9.5, -4.2, 132.2, 1.6, 1.6, .5, "777c78", bottom=False)
        for x, y in ((-22, 1), (-15, -11)):
            m.box(x, y, 71.1, 2.8, 2, 1.1, "8f9691", bottom=False)
    m.wire((12.8, -3, WELL), (12.8, -3, 138.5), .06, "80898b")


def roofs(m):
    xs, ys, high = grid()
    left = {cell for cell, z in high.items() if z}
    while left:
        i, j = min(left)
        z, e, n = high[i, j], i+1, j+1
        while (e, j) in left and high[e, j] == z:
            e += 1
        while all((k, n) in left and high[k, n] == z for k in range(i, e)):
            n += 1
        left -= {(k, l) for k in range(i, e) for l in range(j, n)}
        m.cap([(xs[i], ys[j]), (xs[e], ys[j]), (xs[e], ys[n]), (xs[i], ys[n])],
              WELL if z == CROWN else z, "70716d" if z == CROWN else DECK)


def build(m):
    roofs(m)
    for number, (side, a, b, base, top) in enumerate(steps()):
        crown = top == CROWN
        lip = top if crown else top+.9
        # The adjoining Lexington Avenue building hides these party walls.
        if side == "west" and a[0] < -50 or side == "south" and a[0] < -50:
            continue
        if a[0] == b[0] == -18.4 or side == "south" and a[0] == -34:
            base = max(base, 18)
        parapet(m, a, b, WELL if crown else top, lip)
        if side == "west":
            rear_wall(m, a, b, base, top)
            continue
        if base == 0 and side == "east" and a[0] == 27.2:
            for p, q, low in ((-37.2, -16.7, 0), (-16.7, 3.3, 17.4), (3.3, 23.45, 0)):
                if low == 0:
                    shops(m, (27.2, p), (27.2, q))
                curtain_wall(m, (27.2, p), (27.2, q), low, top, number+round(p))
            continue
        if base == 0:
            shops(m, a, b, side == "north" and b[0] < -30)
        curtain_wall(m, a, b, base, top, number, crown, crown and side == "east")
    entrance(m)
    rooftop(m)
