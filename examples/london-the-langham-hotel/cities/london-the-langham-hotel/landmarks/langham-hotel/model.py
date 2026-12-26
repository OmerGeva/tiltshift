"""The Langham, London. The grand hotel of 1865 at the foot of Portland Place.

Local -Y is the Portland Place front, so +X runs west. The Ordnance Survey
shape is generalized: it sets the place, angle and main corners only.
"""
from math import cos, sin, pi, hypot
from art import (ashlar, brick, edges, glass, metal, rectangle, shingle,
                 standing_seam, window, pavers)

OUTER = [(-46.5, 3), (-46.5, -19.5), (-42.3, -19.5), (-42.3, -25), (-39, -28.3),
         (-33.5, -28.3), (-33.5, -35.2), (-26.8, -35.2), (-26.8, -37.6), (-17.3, -37.6),
         (-17.3, -36.4), (-1.2, -36.4), (-1.2, -37.6), (8.3, -37.6), (8.3, -36.6),
         (21.4, -36.6), (21.4, 3)]
COURT = [(-24, -21.5), (6.5, -21.5), (6.5, -9.5), (-24, -9.5)]
# The narrow yard behind joins the hotel's lot to the corner block's.
GROUND = [(-31.5, -42.8), (37.3, -42.8), (37.3, 4.6), (-13.5, 4.6), (-39.8, 12.3), (-39.8, 31.3),
          (-59.4, 31.3), (-59.4, 4.6), (-53.6, 4.6), (-53.6, -20.5), (-37.5, -37.5)]

PLACE = dict(name="The Langham, London", at=[-.1440, 51.51755], angle=195.9,
             group="attraction", view=[-9, -18, 13, 17.75, 57, 205], detail=60,
             # The third mask is the open forecourt at the door, where the map draws the porch.
             replace=[OUTER, [(22, -37.2), (36.3, -37.2), (36.3, 1.9), (22, 1.9)],
                      [(-16.8, -42.5), (-5.2, -42.5), (-5.2, -36.4), (-16.8, -36.4)],
                      [(-58.8, 5.2), (-40.2, 5.2), (-40.2, 30.7), (-58.8, 30.7)]],
             lot=dict(ground=GROUND, surface="plaza"))

BRICK = brick("cbad78")
ARCH = brick("b8965f")
STONE = ashlar("e0d6c1")
TRIM = ashlar("d2c6ad")
SHADE = ashlar("aa9a7c")
CARVED = ashlar("c4b089")
SLATE = shingle("5d6670")
LEAD = standing_seam("7e8a92")
FLAT = metal("8b8f90")
IRON = metal("2f3336")
DARK = glass("46535d")
PANE = glass("5b6a74")
ROOM = window("e6c088")
STACK = brick("9d8259")

# String courses, then windows as (sill, width, height, arched).
COURSES = (6.8, 11.0, 15.0, 18.8, 22.5)
FLOORS = ((1.9, 1.62, 4.1, True), (7.7, 1.35, 2.75, True), (12.0, 1.3, 2.2, False),
          (15.75, 1.3, 2.35, True), (19.6, 1.3, 2.3, True), (22.95, 1.15, 1.0, False))
EAVES, ROOF = 25.3, 29.0


def offset(ring, d):
    """Move each edge of a counterclockwise ring outwards by d."""
    out = []
    for i, (x, y) in enumerate(ring):
        (a, b), (u, v) = ring[i-1], ring[(i+1) % len(ring)]
        p, q = hypot(x-a, y-b), hypot(u-x, v-y)
        n, m = ((y-b)/p, (a-x)/p), ((v-y)/q, (x-u)/q)
        k = d/(1+n[0]*m[0]+n[1]*m[1])
        out.append((x+k*(n[0]+m[0]), y+k*(n[1]+m[1])))
    return out


def course(m, ring, z, h, out, tint, inside=0):
    """A projecting ring with a top, and no hidden back."""
    a = offset(ring, out)
    m.sides(a, z, a, z+h, tint)
    if m.detail or h > .6:
        m.cap(a, z+h, tint, [offset(ring, inside)])


def occupied(face, bay, floor):
    return (face*13+bay*7+floor*11+bay*floor*3) % 17 < 2


def pane(m, w, s, z, wide, h, arched, lit, fancy=True, out=.1):
    tint = ROOM if lit else DARK if z < 6 else PANE
    if not m.detail:
        if not (lit or fancy):
            return
        w.panel(s, z, wide, h-(.2 if arched else 0), tint, out)
        return
    if arched:
        if fancy:
            w.arch(s, z+h-wide*.5-.3, wide+.62, wide*.5+.61, ARCH, out-.045, 6)
        w.arch(s, z, wide, h, tint, out, 6)
    else:
        if fancy:
            w.panel(s, z+h, wide+.4, .28, ARCH, out)
        w.panel(s, z, wide, h, tint, out)
    if fancy:
        w.panel(s, z+h*.5, wide, .09, STONE, out+.03)
        w.panel(s, z, .08, h-.1, STONE, out+.03)
        w.panel(s, z-.2, wide+.3, .2, STONE, out)


def bays(w, n, margin=.7):
    return [margin+(w.length-2*margin)*(i+.5)/n for i in range(n)]


def storeys(m, w, n, key, skip=(), fancy=True, margin=.7):
    for f, (z, wide, h, arched) in enumerate(FLOORS):
        if f in skip:
            continue
        if m.detail and fancy and arched:
            w.panel(w.length/2, z+h-wide*.5-.18, w.length, .34, CARVED, .03)
        for b, s in enumerate(bays(w, n, margin)):
            pane(m, w, s, z, wide, h, arched, occupied(key, b, f), fancy)
            if m.detail and fancy and f == 5:
                w.panel(s-w.length*.5/n, 22.8, .85, 1.25, STONE, .1)


def balcony(m, w, s, z, wide, deep=1.0, iron=False):
    tint = IRON if iron else STONE
    if not m.detail:
        w.model.box(*w.xy(s, deep/2), z-.3, wide, deep, .3 if iron else 1.2, STONE, w.angle, bottom=False)
        return
    w.box(s, z-.3, wide, deep, .3, STONE, deep/2)
    if iron:
        w.box(s, z+.86, wide, .09, .09, IRON, deep-.09)
        w.box(s, z+.08, wide, .07, .07, IRON, deep-.09)
        k = round(wide/.36)
        for i in range(k+1):
            w.panel(s-wide/2+wide*i/k, z, .07, .9, IRON, deep-.05)
    else:
        w.box(s, z, wide, .14, .92, tint, deep-.09)
        w.panel(s, z+.2, wide-.4, .45, SHADE, deep+.02)
    if m.detail:
        for t in (-wide/2+.35, wide/2-.35):
            w.box(s+t, z-.85, .3, deep*.7, .55, STONE, deep*.35)


def dormer(m, w, s):
    w.box(s, EAVES, 1.75, 1.7, 2.35, STONE, -1.25)
    w.box(s, EAVES+2.35, 2.15, 1.9, .24, STONE, -1.25)
    w.box(s, EAVES+2.59, 1.35, 1.7, .3, STONE, -1.25)
    pane(m, w, s, EAVES+.55, .95, 1.6, True, int(s*7) % 9 == 1, False, -.33)


def stack(m, x, y, z, h, w=1.35, d=1.35):
    m.box(x, y, z, w, d, h, STACK, bottom=False)
    if m.detail:
        m.box(x, y, z+h-.45, w+.35, d+.35, .45, SHADE)


def main_block(m):
    m.prism(OUTER, 0, EAVES, BRICK, cap=False)
    court = COURT[::-1]
    m.sides(court, 5, court, ROOF, brick("c6b48f"))
    m.cap(COURT, 5, FLAT)
    # Rusticated ground floor, strings, bracketed cornice and pierced parapet.
    course(m, OUTER, 0, 1.25, .24, STONE)
    for z in COURSES:
        course(m, OUTER, z-.18, .32, .2, STONE)
    course(m, OUTER, 24.45, EAVES-24.45, 1.05, STONE, -1.4)
    if m.detail:
        course(m, OUTER, 24.12, .33, .4, TRIM)
    a, b = offset(OUTER, .4), offset(OUTER, .05)
    m.sides(a, EAVES, a, EAVES+1.15, STONE)
    m.sides(b[::-1], EAVES, b[::-1], EAVES+1.15, TRIM)
    m.cap(a, EAVES+1.15, STONE, [b])
    lo, hi = offset(OUTER, -1.4), offset(OUTER, -4.2)
    m.sides(lo, EAVES, hi, ROOF, SLATE)
    m.cap(hi, ROOF, FLAT, [COURT])

    # windows across each length of wall, and dormers above it
    plan = ((8, 6), (1, 0), (2, 1), (1, 1), (2, 1), (2, 0), (2, 0), (0, 0), (3, 1),
            (0, 0), (7, 3), (0, 0), (3, 1), (0, 0), (4, 3), (10, 5), (13, 6))
    walls = m.walls(OUTER)
    for i, (w, (n, top)) in enumerate(zip(walls, plan)):
        back = i >= 15
        if m.detail:
            k = round(w.length/1.15)
            for s in (bays(w, k, 0) if k > 1 else ()):
                w.box(s, 23.95, .34, .85, .5, STONE, .5, False)
            if not back:
                for s in (bays(w, max(1, n or 1), 0)):
                    w.panel(s, EAVES+.3, w.length/max(1, n or 1)-.7, .55, SHADE, .43)
        if n:
            skip = {8: (0, 1), 12: (0, 1), 15: (0,), 16: (0,)}.get(i, ())
            storeys(m, w, n, i, skip, not back)
        for s in (bays(w, top, 1.2) if top else ()):
            dormer(m, w, s)

    # stone balconies on the two lower strings, iron ones on the third floor
    centre, west = walls[10], walls[14]
    for z in (6.8, 11.0):
        balcony(m, centre, centre.length/2, z, centre.length-.1, 1.05)
        balcony(m, west, west.length/2, z, west.length-.5, 1.0)
    balcony(m, centre, centre.length/2, 15.0, 6.9, 1.1, True)
    for i in (8, 12):
        balcony(m, walls[i], walls[i].length/2, 15.0, 2.9, 1.1, True)
    for i in (2, 4, 5, 6):
        for z in (6.8, 11.0):
            balcony(m, walls[i], walls[i].length/2, z, walls[i].length*.68, .8)
    for z in (6.8, 11.0):
        balcony(m, walls[3], walls[3].length/2, z, 2.4, .8)
    balcony(m, walls[3], walls[3].length/2, 15.0, 2.2, .9, True)

    for i, (w, n) in enumerate(zip(m.walls(court), (4, 9, 4, 9))):
        for z in (6.5, 10.6, 14.6, 18.4, 22.2, 25.7):
            for b, s in enumerate(bays(w, n, 1)):
                lit = occupied(i+20, b, int(z))
                if m.detail or lit:
                    w.panel(s, z, 1.2, 1.9, ROOM if lit else PANE, .06)


def canted_bay(m, x, y):
    """Two-storey stone bay below each pavilion."""
    ring = [(x-3.7, y), (x-2.1, y-2.3), (x+2.1, y-2.3), (x+3.7, y)]
    m.prism(ring, 0, 11.0, STONE, FLAT)
    faces = [m.wall(a, b) for a, b in zip(ring, ring[1:])]
    for z in (1.0, 6.65, 10.75):
        wide = [(x-4.05, y), (x-2.25, y-2.65), (x+2.25, y-2.65), (x+4.05, y)]
        m.prism(wide, z, z+.32, TRIM, STONE)
    top = [(x-3.75, y), (x-2.12, y-2.35), (x+2.12, y-2.35), (x+3.75, y)]
    for a, b in zip(top, top[1:]):
        m.wall(a, b).box(hypot(b[0]-a[0], b[1]-a[1])/2, 11.07, hypot(b[0]-a[0], b[1]-a[1]), .2, .9, STONE)
    for f, (z, h) in enumerate(((1.9, 3.9), (7.6, 2.75))):
        for i, w in enumerate(faces):
            pane(m, w, w.length/2, z, 1.9 if i == 1 else 1.15, h, True,
                 occupied(int(x)+40, i, f), False)
            if m.detail:
                for s in (.22, w.length-.22):
                    w.box(s, z-.5, .3, .22, h+.95, TRIM, .1)


def pavilion(m, x):
    """Steep French roof with iron cresting."""
    y0, y1 = -36.2, -27.2
    low = [(x-4.4, y0), (x+4.4, y0), (x+4.4, y1), (x-4.4, y1)]
    top = [(x-2.2, y0+2.5), (x+2.2, y0+2.5), (x+2.2, y1-2.5), (x-2.2, y1-2.5)]
    m.prism(low, EAVES, 33.6, SLATE, FLAT, top)
    m.edge(top, 34.55, .07, IRON, 3)
    for px, py in top:
        m.beam((px, py, 33.6), (px, py, 34.9), .08, IRON, 3)
    if m.detail:
        for a, b in zip(low, top):
            m.beam((*a, EAVES), (*b, 33.6), .13, LEAD, 4)
        for a, b in edges(top):
            for t in (0, .5):
                p = (a[0]+(b[0]-a[0])*t, a[1]+(b[1]-a[1])*t)
                q = (a[0]+(b[0]-a[0])*(t+.5), a[1]+(b[1]-a[1])*(t+.5))
                m.wire((*p, 33.65), (*q, 34.5), .04, IRON)
                m.wire((*q, 33.65), (*p, 34.5), .04, IRON)
        for u in (-1.45, 1.45):
            m.box(x+u, y0+1.15, 29.1, 1.0, 1.3, 1.6, LEAD)
            m.wall((x-4, y0+.5), (x+4, y0+.5)).panel(4+u, 29.35, .65, 1.05, PANE, .03)


def tower(m):
    """The square belvedere at the north-east corner and its lead dome."""
    x, y, w, d = -30.15, -31.75, 6.7, 6.9
    base = rectangle(x, y, w, d)
    m.prism(base, 24.4, 34.6, BRICK, cap=False)
    course(m, base, 31.5, .3, .18, STONE)
    course(m, base, 33.75, .85, .95, STONE, -.9)
    a, b = offset(base, .3), offset(base, -.05)
    m.sides(a, 34.6, a, 35.7, STONE)
    m.sides(b[::-1], 34.6, b[::-1], 35.7, TRIM)
    m.cap(a, 35.7, STONE, [b])
    for j, f in enumerate(m.walls(base)):
        for i, s in enumerate((1.55, 3.35, 5.15)):
            s *= f.length/6.7
            pane(m, f, s, 26.9, 1.15, 4.2, True, (i+j) % 5 == 1)
            pane(m, f, s, 32.25, .95, 1.1, False, (i+j*2) % 7 == 3)
        if j == 0:
            # blank sign board, no lettering
            f.panel(f.length/2, 31.83, 5.6, .32, IRON, .23)
        if m.detail:
            f.panel(f.length/2, 30.15, f.length, .3, CARVED, .03)
            for s in bays(f, 7, 0):
                f.box(s, 33.3, .3, .75, .48, STONE, .42, False)
            f.panel(f.length/2, 34.9, f.length-2, .55, SHADE, .33)
        f.box(f.length/2, 34.6, 1.7, 1.5, 2.3, STONE, -.75)
        f.box(f.length/2, 36.9, 2.1, 1.7, .3, STONE, -.75)
        pane(m, f, f.length/2, 35.1, .9, 1.6, True, j == 1, False, .04)
    # Four curved sides rise to a small flat crown.
    steps = 7 if m.detail else 3
    prev = None
    for i in range(steps+1):
        t = i/steps*1.28
        ring = rectangle(x, y, 5.9*cos(t), 6.1*cos(t))
        z = 34.7+7.0*sin(t)/sin(1.28)
        if prev:
            m.sides(prev[0], prev[1], ring, z, LEAD)
            if m.detail:
                for a, b in zip(prev[0], ring):
                    m.beam((*a, prev[1]), (*b, z), .11, metal("9aa4aa"), 4)
        prev = ring, z
    m.cap(prev[0], prev[1], LEAD)
    m.box(x, y, 41.7, .9, .9, .3, LEAD)
    for px, py in rectangle(x, y, w-.7, d-.7):
        stack(m, px, py, 34.6, 4.7, 1.05, 1.05)


def bow(m):
    """Two-storey bow of the great room towards Langham Place."""
    cx, cy = -46.5, -8.4

    def arc(r, n=14):
        return [(cx+r*cos(pi/2+pi*i/n), cy+r*sin(pi/2+pi*i/n)) for i in range(n+1)]
    m.prism(arc(5.3), 0, 11.0, BRICK, FLAT)
    m.prism(arc(5.5), 0, 1.25, STONE)
    m.prism(arc(6.4), 6.35, 6.8, STONE)
    m.prism(arc(5.65), 10.7, 11.0, STONE, FLAT)
    for r, z in ((6.3, 6.8), (5.5, 11.0)):
        a, b = arc(r), arc(r-.22)
        for i in range(14):
            m.quad((*a[i], z), (*a[i+1], z), (*a[i+1], z+.9), (*a[i], z+.9), STONE)
            m.quad((*b[i+1], z), (*b[i], z), (*b[i], z+.9), (*b[i+1], z+.9), TRIM)
            m.quad((*a[i], z+.9), (*a[i+1], z+.9), (*b[i+1], z+.9), (*b[i], z+.9), STONE)
    p = arc(5.3, 7)
    for i, (a, b) in enumerate(zip(p, p[1:])):
        w = m.wall(a, b)
        for f, (z, h) in enumerate(((1.9, 4.0), (7.7, 2.6))):
            pane(m, w, w.length/2, z, 1.35, h, True, i in (2, 5) and f == 0 or i == 3 and f == 1, True, .2)


def portico(m):
    """Open stone carriage porch, with a blank frieze."""
    x, y0, y1 = -9.25, -36.4, -42.2
    for px in (-3.1, 3.1):
        for py in (y1+.65, y0-.65):
            m.box(x+px, py, 0, 1.25, 1.3, 6.1, STONE, top=False)
            if m.detail:
                m.box(x+px, py, 0, 1.5, 1.55, 1.2, TRIM)
                m.box(x+px, py, 4.0, 1.5, 1.55, .28, TRIM)
    # spandrels leave round-headed openings on three sides
    ring = [(x-3.72, y0), (x-3.72, y1), (x+3.72, y1), (x+3.72, y0)]
    for a, b in zip(ring, ring[1:]):
        w = m.wall(a, b)
        half, mid, n = w.length/2-1.25, w.length/2, 8 if m.detail else 4
        rise = min(half, 2.1)
        for back in (False, True):
            for i in range(n):
                t = [pi*k/n for k in (i, i+1)]
                (s1, z1), (s2, z2) = [(mid-half*cos(k), 3.95+rise*sin(k)) for k in t]
                q = [w.pt(s1, z1, -.9*back), w.pt(s2, z2, -.9*back),
                     w.pt(s2, 6.3, -.9*back), w.pt(s1, 6.3, -.9*back)]
                m.quad(*(q[::-1] if back else q), STONE)
        w.panel(mid, 6.36, w.length-2.6, .5, IRON, .06)
    m.box(x, (y0+y1)/2, 6.3, 7.5, 5.85, .68, STONE)
    m.box(x, (y0+y1)/2-.15, 6.98, 8.2, 6.2, .3, TRIM)
    for a, b in zip(ring, ring[1:]):
        w = m.wall(a, b)
        w.box(w.length/2, 7.28, w.length, .24, .95, STONE)
        if m.detail:
            w.panel(w.length/2, 7.5, w.length-1.2, .5, SHADE, .15)
    m.wall((x-3, y0), (x+3, y0)).panel(3, .1, 3.0, 4.6, window("dfae70"), .08)
    m.light(x, -39.5, 4.6, 7, "ffcf91")
    # three plain flags on raked poles
    for t, tint in ((-2.4, "dfb9b8"), (0, "3d4f7d"), (2.4, "e8dfd0")):
        a, b = (x+t, y1+.3, 8.1), (x+t, y1-1.4, 11.2)
        m.beam(a, b, .06, metal("d8d6cd"), 4 if m.detail else 3)
        for s in (1, -1):
            q = [(b[0], b[1], b[2]), (b[0]+.25, b[1]+.05, b[2]-2.5),
                 (a[0]+.25, a[1]-.55, a[2]-1.2+1.2), (a[0], a[1]-.35, a[2]+.7)]
            m.quad(*(q if s > 0 else q[::-1]), tint)


def annex(m):
    """The low former smoking-room and billiard wing, joined at the west."""
    front = rectangle(29.2, -31.7, 14.2, 10.6)
    m.prism(front, 0, 7.4, BRICK, FLAT)
    course(m, front, 0, 1.2, .2, STONE)
    course(m, front, 6.9, .5, .4, STONE)
    course(m, front, 7.4, .85, .15, STONE, -.2)
    canted = [(27.5, -37), (28.7, -38.9), (32.3, -38.9), (33.5, -37)]
    m.prism(canted, 0, 7.4, BRICK, FLAT)
    m.prism([(27.2, -37), (28.5, -39.2), (32.5, -39.2), (33.8, -37)], 6.9, 7.4, STONE)
    for i, (a, b) in enumerate(zip(canted, canted[1:])):
        w = m.wall(a, b)
        pane(m, w, w.length/2, 1.7, 1.5 if i != 1 else 2.0, 4.2, True, i == 1)
    w = m.wall((22.1, -37), (36.3, -37))
    for s in (1.7, 3.8, 12.9):
        pane(m, w, s, 1.7, 1.35, 4.1, True, s == 3.8)
    side = m.wall((36.3, -37), (36.3, -26.4))
    for b, s in enumerate(bays(side, 4)):
        pane(m, side, s, 1.7, 1.35, 4.1, True, b == 2)
    # slate hip behind the parapet, then the longer rear wing
    m.prism(rectangle(29.4, -31.2, 11.6, 7.8), 7.4, 12.3, SLATE, FLAT, rectangle(29.4, -31.2, 5.4, 1.6))
    rear = rectangle(31.2, -12.3, 10.2, 28.2)
    m.prism(rear, 0, 9.4, BRICK, cap=False)
    course(m, rear, 9.0, .5, .35, STONE, -.1)
    m.prism(rectangle(31.2, -12.3, 10.2, 28.2), 9.4, 13.4, SLATE, FLAT, rectangle(31.2, -12.3, 3.2, 21))
    for key, (a, b) in enumerate((((36.3, -26.4), (36.3, 1.8)), ((26.1, 1.8), (26.1, -26.4)))):
        w = m.wall(a, b)
        for f, (z, h) in enumerate(((1.8, 2.8), (5.9, 2.2))):
            for i, s in enumerate(bays(w, 9)):
                pane(m, w, s, z, 1.2, h, True, occupied(key+50, i, f), key == 0)


def corner_block(m):
    """The hotel's plain stone building at the Regent Street corner.

    Survey and map both join it to the hotel. It stays deliberately simple.
    """
    pale, trim = ashlar("d9d5ca"), ashlar("c6c1b4")
    main = rectangle(-49.5, 17.95, 18.6, 25.5)
    m.prism(main, 0, 21.6, pale, cap=False)
    for z, h, out in ((6.6, .45, .35), (18.2, .3, .3), (21.0, .6, .7)):
        course(m, main, z, h, out, trim, -.8)
    m.prism(offset(main, -.7), 21.6, 25.4, standing_seam("69736f"), FLAT, offset(main, -2.6))
    for i, (w, n) in enumerate(zip(m.walls(main), (0, 0, 5, 6))):
        if not n:
            continue
        for f, (z, h) in enumerate(((1.0, 4.6), (7.8, 2.4), (11.2, 2.4), (14.6, 2.2), (18.9, 1.5))):
            for b, s in enumerate(bays(w, n, .9)):
                lit = occupied(i+60, b, f)
                pane(m, w, s, z, 2.4 if f == 0 else 1.5, h, f == 0, lit, False)
                if m.detail and f:
                    w.panel(s, z-.25, 1.9, .22, trim, .1)
                    w.panel(s, z+h*.5, 1.5, .09, DARK, .13)
        for s in bays(w, n, 1.5):
            w.box(s, 21.6, 1.4, 1.3, 1.8, SLATE, -1.7)


def rooftop(m):
    # tall party-wall stacks along the parapets
    for x in (-15.6, -5.2, 10.0, 15.0, 20.0):
        stack(m, x, -34.6, EAVES, 6.1)
    for x, y in ((-40.7, -24.9), (-38.2, -26.6), (-44.6, -18.0), (-44.6, 1.2)):
        stack(m, x, y, EAVES, 4.7)
    for x, y, w, d in ((-38, -18.2, 7.2, 1.4), (-38, -2.2, 6.4, 1.4), (13.8, -20, 1.4, 5.5),
                       (13.8, -6, 1.4, 5.5)):
        stack(m, x, y, ROOF-.6, 3.6, w, d)
    for x in (-18, -8, 2):
        stack(m, x, -1.4, EAVES, 5.7, 2.2, 1.2)
    # plant and lift housings, estimated
    for x, y, w, d, h in ((-29.5, -23.8, 6, 5, 2.6), (11.5, -26, 5.5, 4.2, 2.3), (-9, -4.8, 9, 3.2, 1.8)):
        m.box(x, y, ROOF, w, d, h, metal("b9bbb7"), bottom=False)
        if m.detail:
            m.box(x, y, ROOF+h, w-1.2, d-1.2, .3, metal("7f8586"), bottom=False)


def forecourt(m):
    m.cap(GROUND, .04, pavers("b9b2a4"))
    runs = [((-49.2, -24.2), (-37, -37)), ((-37, -37), (-29.5, -41.5)), ((-29.5, -41.5), (-15, -41.5)),
            ((-3.5, -41.5), (36.6, -41.5)), ((-53, 4), (-53, -20.2)), ((-53, -20.2), (-49.2, -24.2))]
    for a, b in runs:
        w = m.wall(a, b)
        w.box(w.length/2, 0, w.length, .4, 1.1, STONE)
        if m.detail:
            w.box(w.length/2, 1.1, w.length, .55, .14, TRIM)
            w.box(w.length/2, .1, w.length-.8, .9, 1.2, "4f6844", -.85)
    for x, y in ((-46.5, -25.5), (-37.5, -35.3), (-30, -41), (4, -41), (14, -41), (25, -41)):
        if m.detail:
            m.beam((x, y, 0), (x, y, 3.3), .07, IRON, 4)
        m.light(x, y, 3.5, 4.5, "ffcf91", True)
    # clipped evergreens beside the porch and below the tower
    for x, y in ((-15.2, -39.3), (-3.3, -39.3), (-29.5, -38), (11, -39.2), (18, -39.2), (-41, -31)):
        m.column(x, y, 0, 1.0, 3.2, "50693f", 7 if m.detail else 4, .55)


def build(m):
    main_block(m)
    for x in (-22.05, 3.55):
        canted_bay(m, x, -37.6)
        pavilion(m, x)
    tower(m)
    bow(m)
    portico(m)
    annex(m)
    corner_block(m)
    rooftop(m)
    forecourt(m)
