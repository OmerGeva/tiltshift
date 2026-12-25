"""Aggregate-concrete library with ranks of deep window slots, a splayed
entrance on the quad and a solar roof. X runs from the back to the quad front,
Y across it. Elevations are above local ground."""
from math import cos, sin, tau
from art import curtain, edges, glass, metal, standing_seam, window

PLACE = dict(
    name='Bender Library',
    at=[-77.08893974, 38.93597749],
    angle=56.195,
    group='civic',
    detail=58,
    replace=[[0, 0, 8, 8]],
    view=[4, 0, 6, 18.85, 57, 220],
)

stone = "c9beb1"
face = "cfc5b8"
splay = "d8ccb9"
joint = "a99f94"
coping = "ddd5c8"
gravel = "aaa49b"
upper = "b5afa5"
bronze = metal("41382f")
pane = glass("35404a")
rooms = curtain("4b4a47")
panel = metal("2b394f")
steel = metal("a7adae")

TOP, ROOF = 13.17, 12.45      # parapet and main roof
HEAD, SILL, BAND = 11.75, 9.25, 7.35
BACK = .72                    # depth of the window slots


def plan(inset):
    """Symmetric survey outline. Only its eight window faces take the inset."""
    x, y = 33.33-inset, 21-inset
    q = [(x, 12.69), (30.93, 12.69), (25.03, 18.58), (25.03, y),
         (16.06, y), (16.06, 19.2), (8.58, 19.2), (8.58, y)]
    r = q + [(-a, b) for a, b in q[::-1]]
    return r + [(-a, -b) for a, b in r]


def bays(m, a, b, slots, openings, occupied):
    """One projecting face: a rank of narrow slots over tall ground openings."""
    w = m.wall(a, b)
    L, mid = w.length, -BACK/2

    def solid(s, z, width, h):
        w.box(s, z, width, BACK, h, face, mid)
    solid(L/2, HEAD, L, TOP-HEAD-.04)
    solid(L/2, BAND, L, SILL-BAND)
    end, pitch = .42, (L-.84)/slots
    pier = pitch*.4
    for i in range(slots+1):
        # End piers run out to meet the return walls.
        u = 0 if i == 0 else end+pitch*i-pier/2
        v = L if i == slots else end+pitch*i+pier/2
        solid((u+v)/2, SILL, v-u, HEAD-SILL)
    w.panel(L/2, SILL, L-.4, HEAD-SILL, pane, -BACK+.03)
    for i in occupied:
        w.panel(end+pitch*(i+.5), SILL+.1, pitch-pier, HEAD-SILL-.1,
                window("a18a64"), -BACK+.09)
    # Ground openings are (start, end) pairs. Whatever remains is pier.
    edge = 0
    for u, v in openings + [(L, L)]:
        if u > edge:
            solid((u+edge)/2, -3, u-edge, BAND+3)
        edge = v
    for u, v in openings:
        if v-u > 7:
            continue           # the entrance is modelled separately
        c, width = (u+v)/2, v-u
        w.panel(c, .3, width, BAND-.3, rooms, -BACK+.03)
        solid(c, -3, width, 3.3)
        if m.detail:
            n = max(2, round(width/1.35))
            for i in range(1, n):
                w.panel(u+width*i/n, .3, .09, BAND-.3, bronze, -BACK+.1)
            for z in (2.55, 4.0):
                w.panel(c, z, width, .1, bronze, -BACK+.11)
    if m.detail:
        for i in range(1, slots//2):
            w.panel(L*i/(slots//2), HEAD+.1, .035, TOP-HEAD-.2, joint, .015)


def entrance(m):
    x, half = 33.33-BACK, 6.75
    inner = 27.8
    # Pale splayed walls lead into the glazed lobby under a flat soffit.
    for a, b in (((x, half), (inner, 3.3)), ((inner, -3.3), (x, -half))):
        m.quad((*b, -3), (*a, -3), (*a, BAND), (*b, BAND), splay)
        if m.detail:
            w = m.wall(b, a)
            for z in (2.45, 4.9):
                w.panel(w.length/2, z, w.length, .05, joint, .02)
            w.panel(w.length/2, 0, .05, BAND, joint, .025)
    m.quad((inner, -3.3, BAND), (inner, 3.3, BAND), (x, half, BAND),
           (x, -half, BAND), splay)
    m.quad((inner, -3.3, 4.3), (inner, 3.3, 4.3), (inner, 3.3, BAND),
           (inner, -3.3, BAND), rooms)
    # Bronze vestibule with a low, spreading metal hood.
    front, wide = 32.25, 5.35
    lobby = [(inner, -3.25), (front, -wide), (front, wide), (inner, 3.25)]
    m.prism(lobby, -.6, 3.0, curtain("5a544b"), cap=False)
    eave = [(inner, -3.3), (32.75, -5.75), (32.75, 5.75), (inner, 3.3)]
    m.prism(eave, 2.95, 3.3, bronze, bottom=True)
    hood = standing_seam("574a40")
    a, b, c, d = [(*p, 3.31) for p in eave]
    e, f = (inner, 3.3, 4.65), (inner, -3.3, 4.65)
    m.quad(b, c, e, f, hood)
    m.tri(a, b, f, hood)
    m.tri(c, d, e, hood)
    m.light(31.8, 0, 2.8, 7, "ffc98a")
    if m.detail:
        w = m.wall((front, -wide), (front, wide))
        for i in range(9):
            w.box(w.length*i/8, 0, .1, .1, 3, bronze, .04)
        w.panel(w.length/2, 2.25, w.length, .09, bronze, .07)
        for s in (-.8, .8):
            w.panel(w.length/2+s, .05, 1.35, 2.15, glass("272c30"), .06)
            w.box(w.length/2+s*.3, .9, .05, .06, .55, steel, .13)
        for i in range(1, 4):
            m.box(inner+.06, -3.3+6.6*i/4, 4.6, .08, .1, BAND-4.6, bronze)


def shell(m):
    core, outer = plan(BACK), plan(0)
    n = len(core)
    for i, (a, b) in enumerate(edges(core)):
        slot = abs(abs(a[0])-(33.33-BACK)) < .01 and abs(a[0]-b[0]) < .01
        slot |= abs(abs(a[1])-(21-BACK)) < .01 and abs(a[1]-b[1]) < .01
        if slot:
            continue           # bays() owns the projecting faces
        # Return walls reach the outer face, where the end piers begin.
        p, q = outer[i], outer[(i+1) % n]
        m.quad((*p, -3), (*q, -3), (*q, TOP-.04), (*p, TOP-.04), stone)
        w = m.wall(p, q)
        if m.detail and w.length > 6:
            w.panel(w.length/2, 0, .05, TOP-.1, joint, .02)
            for z in (4.0, 8.3):
                w.panel(w.length/2, z, w.length, .05, joint, .02)
    # A continuous coping, its inside face and the gravel roof.
    t = .46
    x, y = 33.33-t, 21-t
    q = [(x, 12.69-t), (30.93-.2, 12.69-t), (25.03-t, 18.58-.2), (25.03-t, y),
         (16.06+t, y), (16.06+t, 19.2-t), (8.58-t, 19.2-t), (8.58-t, y)]
    r = q + [(-a, b) for a, b in q[::-1]]
    inner = r + [(-a, -b) for a, b in r]
    m.cap(outer, TOP, coping, holes=[inner])
    m.sides(outer, TOP-.04, outer, TOP, coping)
    for a, b in edges(inner):
        m.quad((*b, ROOF), (*a, ROOF), (*a, TOP), (*b, TOP), stone)
    m.cap(inner, ROOF, gravel)

    o = outer
    quad_front = [(1.0, 4.85), (5.95, 19.43), (20.53, 24.38)]
    for i, (a, b) in enumerate(edges(o)):
        L = abs(a[0]-b[0])+abs(a[1]-b[1])
        if a[0] == b[0] and abs(a[0]) == 33.33:
            if a[0] > 0:
                bays(m, a, b, 15, quad_front, (3, 11))
            else:
                bays(m, a, b, 15, [(1.0, 5.4), (7.0, 11.9), (13.48, 18.38), (19.98, 24.38)], (2, 7, 8))
        elif a[1] == b[1] and abs(a[1]) == 21:
            if L > 12:
                bays(m, a, b, 10, [(1, 5.32), (6.42, 10.74), (11.84, 16.16)],
                     (1, 6) if a[1] > 0 else (4, 8))
            else:
                bays(m, a, b, 5, [(1, 7.47)], (3,) if a[0]*a[1] > 0 else ())
    entrance(m)
    # Low area walls carry the outer line across the notches.
    if m.detail:
        for sx in (-1, 1):
            for sy in (-1, 1):
                m.box(sx*12.32, sy*20.86, -2, 7.44, .28, 2.9, stone, top=coping)


def monitor(m, x0, x1, y0, y1, low, high):
    """White lean-to roof monitor. The tall side faces the garden (+Y)."""
    a, b, c, d = (x0, y0), (x1, y0), (x1, y1), (x0, y1)
    m.quad((*a, ROOF), (*b, ROOF), (*b, low), (*a, low), stone)
    m.quad((*c, ROOF), (*d, ROOF), (*d, high), (*c, high), upper)
    m.quad((*b, ROOF), (*c, ROOF), (*c, high), (*b, low), stone)
    m.quad((*d, ROOF), (*a, ROOF), (*a, low), (*d, high), stone)
    m.quad((*a, low), (*b, low), (*c, high), (*d, high), "e9e9e5")
    if m.detail:
        m.wall(c, d).panel((x1-x0)/2, high-1.5, x1-x0-1, 1.1, pane, .04)


def solar(m, x0, y0, rows, cols, z, skip=lambda r, c: False):
    """Rows of tilted dark modules, separated by narrow service gaps."""
    for r in range(rows):
        x = x0+1.52*r
        use = [c for c in range(cols) if not skip(r, c)]
        runs = [(c, c) for c in use] if m.detail else [(use[0], use[-1])]
        for a, b in runs:
            u, v = y0+1.72*a, y0+1.72*b+1.62
            m.quad((x, u, z+.18), (x+1.02, u, z+.42), (x+1.02, v, z+.42),
                   (x, v, z+.18), panel)
            if m.detail:
                m.quad((x+1.02, v, z+.42), (x+1.02, u, z+.42),
                       (x+1.02, u, z+.04), (x+1.02, v, z+.04), steel)


def roof(m):
    # Penthouse, notched for the cooling tower on the garden side.
    top = 16.85
    house = [(-16.06, -14), (16.06, -14), (16.06, 10), (-5, 10),
             (-5, 2), (-16.06, 2)]
    inside = [(-15.7, -13.64), (15.7, -13.64), (15.7, 9.64), (-4.64, 9.64),
              (-4.64, 1.64), (-15.7, 1.64)]
    m.prism(house, ROOF, top, upper, cap=False)
    m.cap(house, top, coping, holes=[inside])
    for a, b in edges(inside):
        m.quad((*b, top-.25), (*a, top-.25), (*a, top), (*b, top), stone)
    m.cap(inside, top-.25, "bbb5ab")
    if m.detail:
        w = m.wall((16.06, 10), (-5, 10))
        w.panel(w.length/2, 14.4, w.length-1, 1.7, metal("77817c"), .04)
        for i in range(1, 12):
            w.panel(w.length*i/12, 14.4, .12, 1.7, metal("59635f"), .07)
    solar(m, -13.4, -11.8, 17, 9, top-.25,
          lambda r, c: (r > 14 and c > 5) or (r < 6 and c > 6))
    solar(m, -26.6, -11.6, 6, 6, ROOF, lambda r, c: r < 2 and c > 3)
    monitor(m, 16.08, 28.2, -11, -6, 14.7, 16.8)
    monitor(m, -27.5, -16.08, -1.5, 3, 14.7, 16.8)

    # Screened cooling tower with two broad fans.
    cx, cy = -10.4, 6.3
    m.box(cx, cy, ROOF, 9.2, 6.8, 4.2, metal("717a7b"), top=metal("7d8586"), bottom=False)
    for s in (-1, 1):
        x = cx+2.25*s
        n = 20 if m.detail else 10
        m.column(x, cy, ROOF+4.2, 1.95, .55, steel, n, cap="3a4144")
        if m.detail:
            for k in range(5):
                a = tau*k/5+.3*s
                tip = (x+1.7*cos(a), cy+1.7*sin(a), ROOF+4.86)
                m.beam((x, cy, ROOF+4.86), tip, .16, "c4c9c8", 4)
            m.column(x, cy, ROOF+4.75, .34, .3, steel, 8)
    if m.detail:
        # Galvanized rail around the tower and insulated pipes at the back.
        ring = [(-15.7, 2.3), (-5.2, 2.3), (-5.2, 10.4), (-15.7, 10.4)]
        for a, b in ((ring[2], ring[3]), (ring[3], ring[0])):
            for z in (ROOF+.6, ROOF+1.15):
                m.beam((*a, z), (*b, z), .05, steel, 4)
        for k in range(3):
            y = 9.0+.42*k
            m.rail([(-15.9, y, ROOF+.5), (-24.5-.42*k, y, ROOF+.5),
                    (-24.5-.42*k, 13.5, ROOF+.5)], .15, "d9dad6", 6)
        for x, y in ((20.2, 1.2), (19, 5.2), (27.5, 8.6), (-22, 15.5)):
            m.box(x, y, ROOF, 1.1, 1.1, .7, steel, bottom=False)


def build(m):
    shell(m)
    roof(m)
