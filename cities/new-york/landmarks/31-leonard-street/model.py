"""31 Leonard Street, also 196 West Broadway. Store and lofts of 1880-81,
converted by 2024 with a steel and glass bay in the chamfer on Finn Square.

The ring and roof height follow the city footprint record. Floor levels, bays,
trim, steelwork and rooftop rooms are drawn by eye.
"""
from math import hypot

from art import ashlar, brick, glass, metal, warm, window

PLACE = dict(name="31 Leonard Street", at=[-74.0072737, 40.7185773], angle=0,
             group="building", view=[0, 0, 11, 19.6, 58, -44],
             replace=[[0, .5, 3, 3]])

# Leonard Street front, blank east wall, chamfer, rear, party wall with No. 29.
A, B, C, D, E = RING = [(-9.74, -8.59), (-2.92, -12.70), (7.48, 4.54),
                        (8.21, 10.37), (3.44, 13.25)]
TOP = 24.51                                         # 80.4 ft
FLOORS = [4.45, 7.95, 11.3, 14.5, 17.55, 20.5]      # second to seventh
ROOF = 23.4
FOOT = -.4                                          # below the sloping pavement

RED, DARK, OLD = brick("bd8d78"), brick("93695b"), brick("b08472")
PARGE = "d6c6ae"
STONE = ashlar("b9ab90")
STEEL, SASH = metal("292b2e"), metal("22252a")
IRON = metal("b4b8b9")
WOOD = "9c6539"
PANE, DIM = glass("53656c"), glass("3b474d")
LIT = [window("8d7f66"), warm("87775e")]


def punched(m, w, columns, rows, width, tint, z, top, lit, reveal=.24):
    """One wall skin with real openings. rows holds (sill, height)."""
    cuts = [0]
    for s in columns:
        cuts += [s-width/2, s+width/2]
    cuts.append(w.length)
    levels = [z]
    for sill, h in rows:
        levels += [sill, sill+h]
    levels.append(top)
    for j, (lo, hi) in enumerate(zip(levels, levels[1:])):
        for i, (a, b) in enumerate(zip(cuts, cuts[1:])):
            if not (i % 2 and j % 2):
                m.quad(w.pt(a, lo), w.pt(b, lo), w.pt(b, hi), w.pt(a, hi), tint)
                continue
            r = -reveal
            m.quad(w.pt(a, lo), w.pt(a, lo, r), w.pt(a, hi, r), w.pt(a, hi), tint)
            m.quad(w.pt(b, lo, r), w.pt(b, lo), w.pt(b, hi), w.pt(b, hi, r), tint)
            m.quad(w.pt(a, hi, r), w.pt(b, hi, r), w.pt(b, hi), w.pt(a, hi), STONE)
            m.quad(w.pt(a, lo), w.pt(b, lo), w.pt(b, lo, r), w.pt(a, lo, r), STONE)
            sash(m, w, (a+b)/2, lo, b-a, hi-lo, r, lit.get((j//2, i//2)))


def sash(m, w, s, z, width, h, out, light):
    """Double-hung, six over six, in a black frame."""
    w.panel(s, z, width, h, SASH, out)
    paint = PANE if light is None else LIT[light]
    half = h/2
    for k in range(2):
        w.panel(s, z+k*half+.06, width-.16, half-.1, paint, out+.03+.02*k)
        if m.detail:
            o = out+.065+.02*k
            for t in (-1, 1):
                w.panel(s+t*(width-.16)/6, z+k*half+.06, .03, half-.1, SASH, o)
            w.panel(s, z+(k+.5)*half, width-.16, .03, SASH, o+.004)


def trim(m, w, columns, rows, width, lintel=True):
    for sill, h in rows:
        for s in columns:
            w.box(s, sill-.14, width+.28, .16, .14, STONE, .08)
            if lintel:
                w.panel(s, sill+h, width+.32, .3, STONE, .02)
            if m.detail:                            # iron shutter pintles
                for t in (-1, 1):
                    for u in (.17, .8):
                        w.panel(s+t*(width/2+.08), sill+h*u, .1, .07, STEEL, .05)


def front(m):
    w = m.wall(A, B)
    columns = [w.length*(i+.5)/4+(i-1.5)*-.06 for i in range(4)]
    rows = [(z+.62, h) for z, h in zip(FLOORS, (2.1, 1.98, 1.84, 1.7, 1.58, 1.42))]
    punched(m, w, columns, rows, 1.06, RED, FLOORS[0], 23.05,
            {(1, 2): 0, (3, 0): 1, (4, 3): 0})
    trim(m, w, columns, rows, 1.06)

    # Corbelled brick cornice with a band of square terracotta tiles.
    L = w.length
    w.box(L/2, 23.05, L, .2, .2, DARK, .02)
    w.box(L/2, 23.25, L, .14, .5, OLD, .0)
    w.box(L/2, 23.75, L, .36, .22, DARK, .06)
    w.box(L/2, 23.97, L, .46, .42, RED, .09, STEEL)
    if m.detail:
        n = 20
        for i in range(n):
            s = L*(i+.5)/n
            if i % 2:
                w.box(s, 23.3, .24, .08, .4, brick("a0705f"), .1)
                w.panel(s, 23.4, .12, .2, "c08d76", .15)
            else:
                w.box(s, 23.5, .2, .2, .25, DARK, .15)

    # Ground floor. Brick ends, two iron piers and deep dark shopfronts.
    deep = -1.0
    lo, hi, floor = FOOT, 3.55, .9
    ends = (.62, L-.72)
    for a, b in ((0, ends[0]), (ends[1], L)):
        w.box((a+b)/2, lo, b-a, 1.0, hi-lo-.35, DARK, -.5, False)
        w.box((a+b)/2, hi-.35, b-a+.04, 1.04, .35, STONE, -.5)
    a, b = ends
    m.quad(w.pt(a, floor, deep), w.pt(b, floor, deep), w.pt(b, hi, deep),
           w.pt(a, hi, deep), DIM)
    m.quad(w.pt(a, floor), w.pt(b, floor), w.pt(b, floor, deep), w.pt(a, floor, deep),
           metal("55585a"))
    m.quad(w.pt(a, lo), w.pt(b, lo), w.pt(b, floor), w.pt(a, floor), STEEL)
    bay = (b-a)/3
    for i in (1, 2):
        s = a+bay*i
        w.box(s, floor, .36, .6, hi-floor, IRON, -.32)
        if m.detail:
            w.box(s, floor, .46, .68, .22, IRON, -.32)
            w.box(s, hi-.28, .48, .74, .28, IRON, -.32)
    for i in range(3):
        s = a+bay*(i+.5)
        w.panel(s, 2.95, bay-.5, .08, WOOD, deep+.06)
        w.panel(s, floor, .09, hi-floor, WOOD, deep+.05)
        if i == 1:                                  # the lobby stays on
            w.panel(s-.45, floor+.1, .7, 1.8, warm("a78a62"), deep+.04)
    w.box(L/2, hi, L, .5, .5, IRON, -.2)            # iron lintel
    w.box(L/2, hi+.5, L, .66, .4, STONE, -.17)      # stone course
    m.quad(w.pt(a, hi, deep), w.pt(b, hi, deep), w.pt(b, hi), w.pt(a, hi), IRON)
    if m.detail:
        for i in range(4):
            w.box(a+bay*i, hi+.14, .2, .1, .22, IRON, .09)

    # Folded steel canopy, continuing the one next door.
    w.box(3.2, 4.2, 6.4, 2.3, .1, STEEL, 1.2)
    w.box(3.2, 4.3, 6.4, .1, .16, STEEL, 2.3)
    w.box(6.35, 4.3, .1, 2.2, .16, STEEL, 1.2)
    if m.detail:
        for s in (.5, 6.2):
            w.panel(s, 5.15, .34, .42, STEEL, .04)
            m.beam(w.pt(s, 5.35, .04), w.pt(s, 4.44, 1.9), .03, STEEL, 4)

    # Diamond-plate loading platform with steps at its west end.
    w.box(5.18, FOOT, 5.56, 1.55, .9-FOOT, metal("484b4d"), .775, metal("6a6d6e"))
    for i in range(4):
        w.box(2.4-.15-.3*i, FOOT, .3, 1.3, .9-.18*(i+1)-FOOT, metal("484b4d"), .72,
              metal("6a6d6e"))
    if m.detail:
        posts = [2.5, 4.2, 6.0, 7.86]
        for s in posts:
            m.beam(w.pt(s, .9, 1.48), w.pt(s, 1.85, 1.48), .03, STEEL, 4)
        m.beam(w.pt(posts[0], 1.85, 1.48), w.pt(posts[-1], 1.85, 1.48), .035, STEEL, 4)
        m.beam(w.pt(posts[-1], 1.85, 1.48), w.pt(posts[-1], 1.85, .1), .035, STEEL, 4)
        for out in (.1, 1.34):
            m.beam(w.pt(2.45, 1.8, out), w.pt(1.2, 1.0, out), .03, STEEL, 4)
            m.beam(w.pt(1.2, .1, out), w.pt(1.2, 1.0, out), .03, STEEL, 4)


def east(m):
    """Blank wall. Worn pale parging, bare brick and steel floor anchors."""
    w = m.wall(B, C)
    w.panel(w.length/2, FOOT, w.length, TOP-FOOT, OLD, 0)
    # Each patch is a strip whose rows share both edge points. (height, from, to)
    patches = [[(5.9, 3.1, 6.4), (6.6, 2.0, 8.3), (7.4, 1.5, 12.6), (8.3, .7, 17.5),
                (9.6, .5, 18.4), (10.7, 1.0, 18.1), (12.1, .4, 18.7), (13.5, .6, 18.0),
                (14.6, .4, 18.3), (15.7, 1.3, 17.2), (16.6, 1.1, 17.6), (17.4, 2.7, 16.4),
                (18.3, 8.9, 16.0), (19.4, 10.3, 14.2)],
               [(4.7, 13.0, 16.2), (5.6, 12.2, 17.3), (6.5, 13.4, 16.9), (7.1, 14.3, 16.1)],
               [(18.6, 2.4, 5.6), (19.5, 2.9, 6.3), (20.0, 3.8, 5.2)]]
    for rows in patches:
        for (z, a, b), (top, c, d) in zip(rows, rows[1:]):
            m.quad(w.pt(a, z, .03), w.pt(b, z, .03), w.pt(d, top, .03),
                   w.pt(c, top, .03), PARGE)
    for z in FLOORS+[ROOF-.15]:
        for s in (3.3, 8.4, 13.5):
            w.box(s, z-.1, 1.15, .1, .16, STEEL, .06)


def chamfer(m):
    """Seven stacked bays between brick piers, one steel channel per floor."""
    w = m.wall(C, D)
    L = w.length
    a, b = 1.0, L-1.05
    r = -.22
    m.quad(w.pt(0, FOOT), w.pt(a, FOOT), w.pt(a, TOP), w.pt(0, TOP), RED)
    m.quad(w.pt(b, FOOT), w.pt(L, FOOT), w.pt(L, TOP), w.pt(b, TOP), RED)
    m.quad(w.pt(a, FOOT), w.pt(a, FOOT, r), w.pt(a, TOP, r), w.pt(a, TOP), STEEL)
    m.quad(w.pt(b, FOOT, r), w.pt(b, FOOT), w.pt(b, TOP), w.pt(b, TOP, r), STEEL)
    w.panel((a+b)/2, FOOT, b-a, TOP-FOOT, STEEL, r)
    if m.detail:                                    # toothed brick at the corners
        for i in range(34):
            w.panel(L-.16, .3+i*.7, .3, .32, OLD, .02)
    side, mid = .55, (a+b)/2
    main = b-a-2*side
    levels = [.1]+FLOORS+[ROOF, TOP+.05]
    curtain = glass("a9b2ae")
    for i, (z, top) in enumerate(zip(levels, levels[1:])):
        z0, h = z+.1, top-z-.46
        if i == 7:
            z0, h = z+.1, top-z-.28
        for s in (a+side/2, b-side/2):
            w.panel(s, z0, side-.1, h, PANE, r+.03)
        if i == 7:
            w.panel(mid, z0, main-.06, h, PANE, r+.03)
            continue
        w.panel(mid, z0, main, h, WOOD, r+.04)
        if i == 0:                                  # shop door and transom
            for t in (-1, 1):
                w.panel(mid+t*main/4, z0+.1, main/2-.14, 2.5, DIM, r+.07)
                w.panel(mid+t*main/4, z0+2.72, main/2-.14, h-2.82,
                        warm("9d8562") if t < 0 else DIM, r+.07)
            continue
        inner = main-.18
        for t in (-1, 1):                           # drawn curtains, a few rooms lit
            paint = {(2, 1): LIT[0], (5, -1): LIT[1], (5, 1): LIT[1]}.get((i, t))
            w.panel(mid+t*inner/4, z0+.09, inner/2, h-.18,
                    paint or (curtain if i % 3 else PANE), r+.07)
    # Channels run past the glass and fold back along the east wall.
    e = m.wall(B, C)
    for z in FLOORS+[ROOF]:
        w.box((b+.02)/2, z-.24, b+.02, .2, .1, STEEL, .1)
        w.box((a+b)/2, z-.14, b-a, .12, .22, STEEL, .0)
        e.box(e.length-.5, z-.24, 1.0, .2, .1, STEEL, .1)


def rear(m):
    w = m.wall(D, E)
    columns = [1.55, 3.95]
    rows = [(z+.62, h) for z, h in zip(FLOORS, (2.0, 1.9, 1.8, 1.7, 1.55, 1.4))]
    m.quad(w.pt(0, FOOT), w.pt(w.length, FOOT), w.pt(w.length, FLOORS[0]),
           w.pt(0, FLOORS[0]), OLD)
    punched(m, w, columns, rows, 1.1, OLD, FLOORS[0], TOP, {(2, 0): 1, (4, 1): 0})
    trim(m, w, columns, rows, 1.1, False)


def inset(ring, d):
    """Move each edge in by d and meet the neighbours again."""
    out = []
    for p, q, r in zip(ring[-1:]+ring[:-1], ring, ring[1:]+ring[:1]):
        (ax, ay), (bx, by) = [((v[0]-u[0])/hypot(v[0]-u[0], v[1]-u[1]),
                               (v[1]-u[1])/hypot(v[0]-u[0], v[1]-u[1]))
                              for u, v in ((p, q), (q, r))]
        k = d/(1+ax*bx+ay*by)
        out.append((q[0]-k*(ay+by), q[1]+k*(ax+bx)))
    return out


def roof(m):
    # A coping around the parapet, with pale pavers on the terrace inside.
    w = m.wall(E, A)
    w.panel(w.length/2, FOOT, w.length, TOP-FOOT, OLD, 0)
    inner = inset(RING, .32)
    m.cap(RING, TOP, STEEL, [inner[::-1]])
    m.sides(inner[::-1], ROOF, inner[::-1], TOP, OLD)
    m.cap(inner, ROOF, "d0d0c8")
    # Coordinates below run back from the street and east from the party wall.
    p = m.wall(A, E)
    def block(s0, s1, d0, d1, z, h, tint, cap):
        p.box((s0+s1)/2, z, s1-s0, d1-d0, h, tint, (d0+d1)/2, cap)
    wall, lid = metal("8f9391"), "b9bbb5"
    block(8.6, 17.9, .4, 5.0, ROOF, 2.75, wall, lid)
    block(17.9, 19.4, 1.9, 4.2, ROOF, 2.75, wall, lid)
    block(11.0, 13.6, .5, 2.3, ROOF+2.75, 1.15, wall, "c9cac5")
    p.box(11.7, ROOF+2.75, 2.2, .75, .4, STEEL, 3.25, glass("4b5960"))
    # Terrace doors face the street and the rear.
    s = m.wall(p.xy(8.6, .4), p.xy(8.6, 5.0))
    s.panel(2.3, ROOF+.1, 3.0, 2.2, PANE, .04)
    if m.detail:
        for i in range(4):
            s.panel(.8+i, ROOF+.1, .06, 2.2, SASH, .07)
        for s0, d in ((14.2, 1.2), (15.6, 1.2)):
            block(s0, s0+.9, d, d+.9, ROOF+2.75, .75, metal("aeb2b0"), metal("5b5f60"))
        block(10.4, 12.4, 6.6, 7.1, ROOF, .5, "6b6a62", "6f7f55")
        for s0 in (16.2, 16.9):
            m.column(*p.xy(s0, 3.4), ROOF+2.75, .13, .7, metal("7d8283"), 8)


def build(m):
    front(m)
    east(m)
    chamfer(m)
    rear(m)
    roof(m)
