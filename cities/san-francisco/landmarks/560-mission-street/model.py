"""560 Mission Street. Local metres, +Y runs away from Mission. See source.json."""
from math import cos, sin, tau
from hashlib import blake2b
from art import glass, metal, rectangle, turf, warm, water, window

S, N = -28.35, 27.35                     # both ends rise straight through
TIERS = [(-22.95, 20.35, 5.7, 31.1),     # west, east, bottom, top
         (-20.2, 17.65, 29.8, 108.86),
         (-18.4, 15.85, 108.86, 124.7)]
FLOOR, FIRST, CROWN = 3.96, 5.9, 127.9
MID = -1.3                               # shared centre line of the short sides
BAY, LONG = 4.73, 4.79

PLACE = dict(name="560 Mission Street", at=[-122.3994455, 37.7888066], angle=44.788,
             group="building", order=82, view=[0, 0, 60, 17.4, 50, -150], detail=54,
             anchor=[-1.3, -0.5, 129],
             replace=[[(-17.1, -27.7), (17.1, -27.7), (17.1, 27.7), (-17.1, 27.7)]],
             clear=[[(-25, -31), (22.5, -31), (22.5, 29), (-25, 29)],
                    [(26, -26), (41.5, -26), (41.5, 2), (39, 2), (39, 27), (26, 27)]])

PANE = glass("8da19b")
BLIND = glass("bcc5bd")
ROOM = window("8c9688")
STEEL = metal("26352f")
RAIL = metal("33443c")
COPING = metal("9da59f")
ROOF = "c9c0ae"
PLANT = metal("c3c6c2")
DARK = metal("4b5352")


def noise(*key):
    return int.from_bytes(blake2b(bytes(key), digest_size=4).digest(), "big")/2**32


def faces(m, west, east):
    """South, east, north and west walls, each with its pilaster positions."""
    ring = [(west, S), (east, S), (east, N), (west, N)]
    short = [MID + BAY*(k+.5) for k in range(-4, 4)]
    short = [x for x in short if west+2 < x < east-2]
    long = [(S+N)/2 + LONG*k for k in range(-5, 6)]
    marks = ([x-west for x in short], [y-S for y in long],
             [east-x for x in reversed(short)], [N-y for y in reversed(long)])
    return ring, list(zip([m.wall(a, b) for a, b in zip(ring, ring[1:]+ring[:1])], marks))


def across(m, w, z, h, out, tint, solid):
    """A rail running the whole wall and meeting its neighbour at the corner."""
    a, b = -out, w.length+out
    m.quad(w.pt(a, z, out), w.pt(b, z, out), w.pt(b, z+h, out), w.pt(a, z+h, out), tint)
    if solid:
        m.quad(w.pt(a, z+h, out), w.pt(b, z+h, out), w.pt(w.length, z+h), w.pt(0, z+h), tint)
        m.quad(w.pt(0, z), w.pt(w.length, z), w.pt(b, z, out), w.pt(a, z, out), tint)


def fin(m, w, s, z, top, width, out, tint, solid):
    a, b = s-width/2, s+width/2
    m.quad(w.pt(a, z, out), w.pt(b, z, out), w.pt(b, top, out), w.pt(a, top, out), tint)
    if solid:
        m.quad(w.pt(a, z), w.pt(a, z, out), w.pt(a, top, out), w.pt(a, top), tint)
        m.quad(w.pt(b, z, out), w.pt(b, z), w.pt(b, top), w.pt(b, top, out), tint)


def lattice(m, walls, base, levels, out):
    """Open rails above a cornice. They pass one another at the corners."""
    for w, marks in walls:
        for z in levels:
            m.beam(w.pt(-out-.45, z, out), w.pt(w.length+out+.45, z, out), .1, RAIL, 4)
        for s in [0, *marks, w.length]:
            m.box(*w.xy(s, out-.05), base, .3, .4, levels[-1]+.25-base, STEEL, w.angle, bottom=False)


def facade(m, tier):
    west, east, low, high = TIERS[tier]
    ring, walls = faces(m, west, east)
    m.sides(ring, low, ring, high, PANE)
    for side, (w, marks) in enumerate(walls):
        stops = [0, *marks, w.length]
        floors = [k for k in range(31) if low-.3 < FIRST+FLOOR*k < high-1]
        for k in floors:
            z = FIRST+FLOOR*k
            heavy = k in (9, 10)
            across(m, w, z-.22, .62 if heavy else .44, .3 if heavy else .2, STEEL, m.detail)
            if m.detail:
                across(m, w, z+.72, .13, .12, RAIL, False)
                across(m, w, z-.62, .13, .12, RAIL, False)
            if z+3.2 > high:
                continue                     # solid parapet, no room behind it
            for bay, (a, b) in enumerate(zip(stops, stops[1:])):
                parts = 3 if b-a > 3 else 2
                step = (b-a)/parts
                busy = noise(side, k, bay//3) < .3
                for i in range(parts):
                    r = noise(tier, side, k, bay, i)
                    # The same rooms stay lit at both levels of detail.
                    if r < (.34 if busy else .045):
                        w.panel(a+step*(i+.5), z+.9, step-.3, 2.3, ROOM, .05)
                    elif m.detail and r > .87:
                        w.panel(a+step*(i+.5), z+1.5, step-.3, 1.7, BLIND, .05)
        for s in marks:
            fin(m, w, s, low, high, .46, .34, STEEL, m.detail)
        if m.detail:
            for a, b in zip(stops, stops[1:]):
                parts = 3 if b-a > 3 else 2
                for i in range(1, parts):
                    fin(m, w, a+(b-a)*i/parts, low, high, .12, .1, RAIL, False)
        for s in (.12, w.length-.12):
            w.panel(s, low, .24, high-low, RAIL, .08)
        across(m, w, high-.4, .4, .34, STEEL, True)
    return ring, walls


def street(m):
    west, east, low, _ = TIERS[0]
    ring, walls = faces(m, west, east)
    inner = [(west+2.6, S+2.6), (east-2.6, S+2.6), (east-2.6, N-2.6), (west+2.6, N-2.6)]
    m.sides(inner, -1.2, inner, low, glass("56655f"))
    m.cap(ring[::-1], low, STEEL)
    corners = [(west+.5, S+.5), (east-.5, S+.5), (east-.5, N-.5), (west+.5, N-.5)]
    for i, (w, marks) in enumerate(walls):
        for s in marks:
            m.box(*w.xy(s, -.5), -1.2, .85, .85, low+1.2, STEEL, w.angle, top=False, bottom=False)
            if m.detail:
                m.box(*w.xy(s, -.5), -1.2, 1.05, 1.05, 1.75, "aaa79e", w.angle, bottom=False)
        stops = [0, *marks, w.length]
        lobby = m.wall(inner[i], inner[(i+1) % 4])
        for bay, (a, b) in enumerate(zip(stops, stops[1:])):
            mid, size = (a+b)/2-2.6, b-a
            if size < 3.5 or mid < 1.5 or mid > lobby.length-1.5:
                continue
            if (i == 0 and bay in (2, 4, 6)) or (i == 1 and bay in (2, 3, 6, 9)):
                lobby.panel(mid, .5, 3.1, 3.4, warm("d9b98a"), .06)
            if m.detail:
                for s in (mid-size/2, mid-size/6, mid+size/6):
                    lobby.panel(s, -1, .14, low+1, STEEL, .09)
                lobby.panel(mid, 4.15, size, .2, STEEL, .1)
        # Survey returns show canopies in alternate bays on Mission, all on the plaza.
        for bay, (a, b) in enumerate(zip(stops, stops[1:])):
            keep = bay in (1, 3, 5, 7) if i == 0 else 0 < bay < len(stops)-2 if i == 1 else \
                3 < bay < len(stops)-2 if i == 3 else False
            if keep:
                w.box((a+b)/2, 4.55, 3.7, 2.3, .16, metal("a9b9b3"), 1.15)
                if m.detail:
                    for s in (-1.75, 0, 1.75):
                        m.beam(w.pt((a+b)/2+s, 4.78, 0), w.pt((a+b)/2+s, 4.78, 2.25), .06, STEEL, 4)
    for x, y in corners:
        m.box(x, y, -1.2, .95, .95, low+1.2, STEEL, top=False, bottom=False)


def terraces(m):
    for (west, east, _, top), (w2, e2, low, _), z in ((TIERS[0], TIERS[1], 29.9),
                                                    (TIERS[1], TIERS[2], 108.86)):
        for a, b in ((west, w2), (e2, east)):
            m.quad((a, S, z), (b, S, z), (b, N, z), (a, N, z), "aaa89d")
        if top > z+.5:
            for x in (west+.2, east-.2):
                m.box(x, (S+N)/2, z, .4, N-S, top-z+.06, COPING, bottom=False)
            for y in (S+.2, N-.2):
                for a, b in ((west, w2), (e2, east)):
                    m.box((a+b)/2, y, z, b-a, .4, top-z+.06, COPING, bottom=False)


def fan(m, x, y, z, r):
    m.column(x, y, z, r, .55, DARK, 16, cap=metal("30383a"))
    if m.detail:
        for i in range(6):
            a = tau*i/6
            p, q = (cos(a), sin(a)), (-sin(a)*.24, cos(a)*.24)
            m.quad((x+q[0], y+q[1], z+.62), (x-q[0], y-q[1], z+.62),
                   (x+p[0]*r*.86-q[0], y+p[1]*r*.86-q[1], z+.62),
                   (x+p[0]*r*.86+q[0], y+p[1]*r*.86+q[1], z+.62), COPING)


def crown(m, ring, walls):
    west, east, _, z = TIERS[2]
    m.cap(ring, z, ROOF)
    # The double open screen, one metre apart, reads as a ladder from above.
    top = (125.6, 126.35, 127.1, CROWN) if m.detail else (126.2, CROWN)
    lattice(m, walls, z, top, .35)
    inner = [(west+1.1, S+1.1), (east-1.1, S+1.1), (east-1.1, N-1.1), (west+1.1, N-1.1)]
    m.edge(inner, CROWN, .11, RAIL, 4)
    if m.detail:
        for w, marks in walls:
            for s in marks:
                m.beam(w.pt(s, CROWN, .3), w.pt(s, CROWN, -1.1), .08, RAIL, 4)
                m.beam(w.pt(s, z, -1.1), w.pt(s, CROWN, -1.1), .09, RAIL, 4)
    # Elevator house, cooling tower with two fans, and a smaller house behind.
    m.box(-1.4, -10.2, z, 10.4, 16.2, 5.1, PLANT, top="d6d4cc", bottom=False)
    m.box(-1.4, 2.7, z, 9.6, 9.6, 3.6, DARK, top=metal("5b6261"), bottom=False)
    for x in (-6.35, 3.55):
        m.box(x, 2.7, z, .4, 9.8, 5.0, PLANT, bottom=False)
    m.box(-1.4, 7.6, z, 10.3, .4, 5.0, PLANT, bottom=False)
    fan(m, -1.4, .55, z+3.6, 1.9)
    fan(m, -1.4, 4.85, z+3.6, 1.9)
    m.box(-1.6, 14.9, z, 6.8, 7.2, 5.0, PLANT, top="d6d4cc", bottom=False)
    m.box(-7.7, 6.8, z, 1.9, 15.5, 1.4, PLANT, bottom=False)
    m.box(-8.6, -17.8, z, 3.6, 5.2, 2.0, PLANT, bottom=False)
    if m.detail:
        m.box(-1.0, -20.3, z, 6.5, 2.4, 1.9, DARK, bottom=False)
        m.box(-9.4, 14.6, z, 2.0, 1.6, 3.3, PLANT, bottom=False)
        m.box(-8.4, -10.0, z, 2.2, 1.6, 1.8, DARK, bottom=False)
        m.box(1.6, 9.4, z, 3.0, 2.0, 4.6, DARK, bottom=False)
        for x, y in ((-1.2, -7.2), (-1.8, 14.9)):
            m.box(x, y, z+5, 1.5, 1.5, .5, DARK, bottom=False)
        m.column(.8, -15.6, z+5.1, .6, .5, COPING, 10)
        for y in (-13, -7.3, -1.8):
            m.box(3.83, y, z, .12, .18, 5.0, DARK, bottom=False)


def plaza(m):
    """Simplified public garden. The sculpture on the site is left out."""
    stone = "bdbab0"
    m.box(33, -19, -.8, 12.5, 12.5, 1.35, stone, bottom=False)
    m.quad(*[(*p, .58) for p in rectangle(33, -19, 11.4, 11.4)], water("26383a"))
    for x, y, w, d, z in ((33.2, -7.2, 12, 10, .75), (34, 2.2, 10.2, 7.6, 1.05)):
        m.box(x, y, -.8, w, d, z+.8, stone, bottom=False)
        m.quad(*[(*p, z+.03) for p in rectangle(x, y, w-1, d-1)], turf("5f7c46"))
        if m.detail:
            for i in (-1, 0, 1):
                m.box(x+i*w/4, y, z, .5, d-1, .07, stone, bottom=False)
    m.box(33.3, 16.4, -.8, 10.6, 19.4, 1.75, "57594f", bottom=False)
    for i in range(6):
        for j in range(3):
            m.tree(29.8+j*3.4+(i % 2)*.7, 8.6+i*3.1, .9, 5.2+noise(i, j)*1.3)
    for i in range(8):
        m.tree(40.6, -23+i*3.1, 0, 5+noise(i, 9))


def build(m):
    street(m)
    walls = [facade(m, i) for i in range(3)]
    terraces(m)
    lattice(m, [walls[1][1][1], walls[1][1][3]], 108.86,
            (109.5, 110.2, 110.9) if m.detail else (110.9,), .3)
    crown(m, *walls[2])
    plaza(m)
