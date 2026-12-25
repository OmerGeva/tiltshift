"""One Bishopsgate Plaza, London. A bronze-finned tower stepping down to the east.

Local axes: -X faces Bishopsgate and the plaza, -Y faces Houndsditch.
"""
from zlib import crc32

from art import clear_glass, glass, metal, warm, washed

FOOT = [(-18, -10.9), (-15.2, -10.9), (-15.2, -15.3), (-10.5, -15.3), (-10.5, -16.3),
        (18, -16.3), (18, -2.9), (26.6, -2.9), (26.6, 13.05), (11, 13.05), (11, 16.3),
        (-10.5, 16.3), (-10.5, 15.3), (-15.2, 15.3), (-15.2, 10.9), (-18, 10.9)]

LOT = [(-19, -16.4), (19, -16.4), (19, -3.9), (27.6, -3.9), (27.6, 14.1), (12, 14.1),
       (12, 17.3), (-19, 17.3)]

PLACE = dict(name="One Bishopsgate Plaza", at=[-0.080404, 51.516538], group="attraction",
             angle=-28.7, view=[0, 0, 64, 17.2, 58, 146], detail=70,
             replace=[[list(p) for p in FOOT]],
             lot=dict(ground=[list(p) for p in LOT], surface="plaza"))

BRONZE = metal("7d5a43")
FIN = metal("94694b")
DARK = metal("49382f")
GOLD = metal("b78a5c")
PANE = glass("9a8f80")
CORNER = glass("8aa39d")
STONE = "cfc6b6"
ROOF = "77736c"
RAIL = clear_glass("a9c8ca")
LIT = warm("d8c4a0")

BASE, LOW, MID, TOP, PEAK = 15.0, 74.9, 102.5, 129.4, 135.9
STOREY = (TOP-BASE)/37

# Each tier is one ring. Letters give the skin of each edge, in order:
# b bronze fins, g glazed corner, c blank gold core, r short return.
WEST = [((-10.5, 16.3), "r"), ((-10.5, 15.3), "g"), ((-15.2, 15.3), "g"),
        ((-15.2, 10.9), "r"), ((-18, 10.9), "b"), ((-18, -10.9), "r"),
        ((-15.2, -10.9), "g"), ((-15.2, -15.3), "g"), ((-10.5, -15.3), "r")]
TIERS = [
    (BASE, LOW, WEST + [((-10.5, -16.3), "b"), ((18, -16.3), "b"), ((18, -2.9), "b"),
                        ((26.6, -2.9), "b"), ((26.6, 13.05), "b"), ((11, 13.05), "r"), ((11, 16.3), "b")]),
    (LOW, MID, WEST + [((-10.5, -16.3), "b"), ((3, -16.3), "r"), ((3, -14.2), "b"),
                       ((16.15, -14.2), "b"), ((16.15, 10.5), "b"), ((11, 10.5), "b"), ((11, 16.3), "b")]),
    (MID, TOP, WEST + [((-10.5, -16.3), "b"), ((-1.5, -16.3), "r"), ((-1.5, -15.3), "g"),
                       ((3, -15.3), "g"), ((3, -9.5), "r"), ((4.5, -9.5), "b"),
                       ((4.5, 6), "c"), ((-2.5, 6), "c"), ((-2.5, 16.3), "b")]),
]


def occupied(j, i, f):
    return crc32(f"{j}/{i}/{f}/plaza".encode()) % 100 < 8


def bronze(m, w, j, z, top, crown):
    n = max(2, round(w.length/1.36))
    step = w.length/n
    first, last = round((z-BASE)/STOREY), round((top-BASE)/STOREY)
    for f in range(first, last):
        at = BASE + f*STOREY
        plant = f in (15, 16)          # louvred plant floors
        if m.detail or f % 2 == 0 or plant:
            h = STOREY-.1 if plant else .98
            w.panel(w.length/2, at, w.length, h, DARK if plant else BRONZE, .1)
        if plant:
            continue
        i = 0
        while i < n:
            if occupied(j, i//3, f):
                k = min(2 if (i+f) % 2 else 3, n-i)
                w.panel((i+k/2)*step, at+1.02, k*step-.34, STOREY-1.1, LIT, .13)
            i += 3
    for i in range(0, n+1, 1 if m.detail else 2):
        s = min(max(i*step, .12), w.length-.12)
        fin(m, w, s, z, top+crown, .27 if m.detail else .4, .42)


def fin(m, w, s, z, top, width, depth):
    """Three outer faces. The back shows only where it rises above a roof."""
    a, b = w.xy(s-width/2), w.xy(s+width/2)
    c, d = w.xy(s+width/2, depth), w.xy(s-width/2, depth)
    m.prism([d, c, b, a], z, top, FIN)


def glazed(m, w, j, z, top):
    first, last = round((z-BASE)/STOREY), round((top-BASE)/STOREY)
    for f in range(first, last+1):
        if m.detail or f % 2 == 0:
            w.panel(w.length/2, BASE+f*STOREY-.22, w.length, .44, GOLD, .12)
        if f < last and occupied(j+5, 1, f):
            w.panel(w.length/2, BASE+f*STOREY+.35, w.length-.5, STOREY-.7, LIT, .07)
    for s in (.12, w.length-.12):
        w.panel(s, z, .24, top-z, FIN, .16)
    if m.detail:                         # slender wind braces outside the glass
        for k, f in enumerate(range(first, last-3, 4)):
            a, b = (.2, w.length-.2) if k % 2 else (w.length-.2, .2)
            m.wire(w.pt(a, BASE+f*STOREY, .3), w.pt(b, BASE+(f+4)*STOREY, .3), .07, GOLD)


def tier(m, z, top, spec, crown):
    ring = [p for p, _ in spec]
    for j, (w, (_, kind)) in enumerate(zip(m.walls(ring), spec)):
        skin = {"b": PANE, "g": CORNER, "c": GOLD, "r": BRONZE}[kind]
        m.quad(w.pt(0, z), w.pt(w.length, z), w.pt(w.length, top), w.pt(0, top), skin)
        if kind == "b":
            west = j == 4
            bronze(m, w, j, z, top, crown if not west or top < TOP else PEAK-TOP)
        elif kind == "g" and (w.length > 1):
            glazed(m, w, j, z, top)
        elif kind == "c" and m.detail:
            for i in range(1, int(w.length/1.7)):
                w.panel(i*1.7, z, .07, top-z, BRONZE, .05)
    m.cap(ring, top, ROOF)


def base(m):
    """Recessed double-height lobby behind stone columns."""
    core = [(-13.2, -13.4), (16.5, -14.6), (16.5, -1.6), (25.3, -1.6), (25.3, 11.6), (9.5, 11.6), (9.5, 14.8), (-13.2, 14.8)]
    m.prism(core, 0, BASE, CORNER, cap=False)
    m.cap([p for p, _ in TIERS[0][2]][::-1], BASE, DARK)
    for w in m.walls(core):
        for z in (4.6, 9.8):
            w.panel(w.length/2, z, w.length, .5, BRONZE, .08)
        n = max(2, round(w.length/3))
        for i in range(n):
            if i % 3 != 1:
                w.panel((i+.5)*w.length/n, .3, w.length/n-.5, 3.9, LIT, .06)
            if m.detail:
                w.panel((i+1)*w.length/n-.1, 0, .2, BASE, DARK, .11)
    n = 12 if m.detail else 6
    for y in (-10, -6, -2, 2, 6, 10):
        m.column(-16.8, y, 0, .62, BASE, STONE, n, cap=False)
    for x in (-9.6, -3, 3.6, 10.2, 16.9):
        m.column(x, -15.4, 0, .55, BASE, STONE, n, cap=False)
    for x in (-9.6, -2, 5):
        m.column(x, 15.6, 0, .5, BASE, STONE, n, cap=False)
    # Entrance canopy of thin blades under the first bronze floor.
    m.box(-19.1, 0, 11.7, .28, 25, .3, "a5a196")
    if m.detail:
        for i in range(21):
            y = -12.2 + i*1.22
            m.box(-17.2, y, 11.95, 4.1, .16, .24, "b3afa4")
    else:
        m.box(-17.2, 0, 11.98, 3.7, 24.6, .16, "b3afa4")
    m.light(-17.5, 0, 3, 13, "ffd097")
    m.light(2, -16.6, 3, 8, "ffd097")


def rooftop(m):
    m.box(-7.2, 0, TOP, 14.5, 15, 3.6, DARK, top=ROOF)
    m.box(-6.7, 11.4, TOP, 5.2, 5.4, 2.4, DARK, top=ROOF)
    if m.detail:
        for y in (-4.6, 0, 4.6):
            m.column(-7.2, y, TOP+3.6, 1.5, .45, "55524e", 12)
        for x in (-12, -2.4):
            m.box(x, 0, TOP+3.6, .9, 11, .55, "8b8881")
    # Terraces on the two lower steps.
    for x, y, z, w, d in ((21.4, 5, LOW, 8.6, 14), (10.4, -3, MID, 9.6, 16)):
        m.box(x, y, z, w, d, .22, "a39a88")
        if m.detail:
            m.box(x+w/2-.7, y, z+.22, .9, d-1, .7, "64764f")
    # Glass guard at the open corners of the top roof.
    for a, b in (((-15.1, 15.2), (-15.1, 11)), ((-15.1, -11), (-15.1, -15.2))):
        w = m.wall(a, b)
        w.panel(w.length/2, TOP, w.length, 1.3, RAIL, 0)


def build(m):
    m.prism(LOT, 0, .06, "aaa59b")
    base(m)
    for (z, top, spec), crown in zip(TIERS, (2.4, 2.6, 4.6)):
        tier(m, z, top, spec, crown)
    rooftop(m)
