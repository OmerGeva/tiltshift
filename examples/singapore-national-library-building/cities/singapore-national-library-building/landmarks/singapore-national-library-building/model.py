"""National Library Building, 100 Victoria Street.

A deep rectangular library block (+X) and a slim curved block (-X) stand
either side of an open internal street, under one broad roof canopy.
Victoria Street is on -Y, Middle Road on -X, North Bridge Road on +Y.
"""
from math import cos, pi, sin, tau
from art import glass, metal, pavers, turf, warm, washed, window

FLOOR = 5.35
Z0 = 8.5
TOP = 102.8


def level(i):
    return Z0 + i*FLOOR


def outer(y):
    """Concave Middle Road face, flattening toward both ends."""
    t = min(1, max(0, (y + 43)/86))
    return -46.5 + 9*sin(pi*t)**2


def inner(y):
    t = min(1, max(0, (y + 43)/86))
    return -25 - 8*t + 3.5*sin(pi*t)


OUTLINE = [(outer(-43), -43), (47, -43), (47, 43), (outer(43), 43)] + \
          [(outer(y), y) for y in (28, 14, 0, -14, -28)]

PLACE = dict(name="National Library Building", at=[103.8543, 1.2975], angle=231.25,
             group="attraction", view=[0, 0, 44, 17.6, 60, 184], detail=60,
             replace=[OUTLINE],
             lot=dict(ground=[-48.6, -44.2, 48.2, 44.2], surface="plaza"))

WHITE = "eef0ed"
SHADE = metal("e2e5e3")
SOFFIT = washed("e9ebe6")
FRIT = "d3e2de"
GLASS = glass("587d80")
DEEP = glass("3e5b61")
PODGLASS = glass("3f8583")
MULLION = metal("5f7070")
ROOF = metal("d9dcda")
DECK = metal("ccd2d0")
PLANT = metal("aeb5b5")
PAVE = pavers("b9b4aa")
GREEN = turf("6f8f52")
LIT = [window("ffe0a6"), window("ffd391"), warm("f6e7c4")]


def slab(m, ring, z, h, tint=SHADE):
    m.prism(ring, z, z+h, tint, bottom=m.detail)


def facade(m, wall, floors, bay, seed, span=None, share=5):
    """White fritted spandrel, dark vision strip and a few occupied rooms."""
    a, b = span or (0, wall.length)
    n = max(1, round((b-a)/bay))
    w = (b-a)/n
    for i in floors:
        z = level(i)
        wall.panel((a+b)/2, z+.35, b-a, 2.75, FRIT, .12)
        for k in range(n):
            pick = (k*7 + i*11 + seed*5 + k*i) % 23
            if pick < share:
                wall.panel(a+(k+.5)*w, z+3.2, w-.5, 1.85, LIT[pick % 3], .16)
    if m.detail:
        z, top = level(floors[0]), level(floors[-1]+1)
        for k in range(n+1):
            wall.panel(a+k*w, z, .17, top-z, MULLION, .2)


def louvres(m, wall, floors, span=None, out=1.0):
    a, b = span or (0, wall.length)
    for i in floors:
        for k in range(4 if m.detail else 2):
            step = 1.05 if m.detail else 2.1
            wall.box((a+b)/2, level(i)+.6+k*step, b-a, 1.5, .22, SHADE, out)


# ---------------------------------------------------------------- curved block

COLS = [-40 + 80*i/9 for i in range(10)]


def curved_ring(m, grow=0, notch=0):
    """Counterclockwise plan. `notch` recesses the three central sky-court bays."""
    n = 18 if m.detail else 9
    ys = [-42 + 84*i/n for i in range(n+1)]
    out = []
    for y in reversed(ys):
        out.append((outer(y)-grow, y + (grow if y > 41 else -grow if y < -41 else 0)))
    if notch:
        lo, hi = COLS[4], COLS[6]
        left = [p for p in out if p[1] > hi]
        right = [p for p in out if p[1] < lo]
        out = left + [(outer(hi), hi), (outer(hi)+notch, hi),
                      (outer(lo)+notch, lo), (outer(lo), lo)] + right
    near = [(inner(y)+grow*.35, y + (grow if y > 41 else -grow if y < -41 else 0)) for y in ys]
    return out[::-1][::-1] + near


def curved_block(m):
    solid = curved_ring(m)
    cut = curved_ring(m, notch=8)
    # Recessed lobby, then a body with tall planted sky courts in the center.
    base = [(x+(1.6 if x < -34 else -1.2), y*.965) for x, y in solid]
    m.prism(base, 0, Z0, DEEP, cap=False)
    m.prism(solid, level(0), level(2), GLASS, cap=False, bottom=True)
    m.prism(cut, level(2), level(13), GLASS, cap=False)
    m.prism(solid, level(13), level(14), GLASS, cap=GREEN)
    # Continuous sunshade ledges. Only some bridge the sky courts.
    wide, thin = curved_ring(m, 1.7), curved_ring(m, 1.7, notch=9)
    for i in range(15):
        bridge = i in (0, 1, 2, 5, 8, 11, 13, 14)
        if m.detail or i % 2 == 0 or bridge:
            slab(m, wide if bridge else thin, level(i)-.15, .4)
    # Bays along Middle Road, between the round columns.
    for k in range(9):
        a, b = COLS[k+1], COLS[k]
        wall = m.wall((outer(a), a), (outer(b), b))
        if k in (4, 5):
            deep = m.wall((outer(COLS[6])+8, a), (outer(COLS[4])+8, b))
            facade(m, deep, range(2, 13), 4.5, k+3, share=9)
            facade(m, wall, (0, 1, 13), 9, k+1, share=8)
        else:
            facade(m, wall, range(14), 4.5, k+1, share=6)
            if m.detail:
                louvres(m, wall, (10,))
    for y in COLS:
        m.column(outer(y)-1.25, y, 0, .72, 87.4, WHITE, 10 if m.detail else 5, cap=False)
    # Internal-street face.
    ys = [-42 + 14*i for i in range(7)]
    for k, (a, b) in enumerate(zip(ys, ys[1:])):
        facade(m, m.wall((inner(a), a), (inner(b), b)), range(14) if m.detail else range(1, 14, 4),
               7, k+12, share=5)
    # Victoria Street end: glazed bay, deep slot, white core, glazed bay.
    end = m.wall((outer(-42), -42), (inner(-42), -42))
    L = end.length
    facade(m, end, range(14), 3.4, 21, (0, 6.9), share=5)
    facade(m, end, range(14), 3.4, 24, (14.6, L), share=6)
    louvres(m, end, (10,), (0, L), 1.3)
    end.panel(7.4, Z0, 1.0, 74.5, metal("4a5557"), .15)
    end.box(11.2, 0, 6.6, 1.9, 86.8, WHITE, .75)
    if m.detail:
        for i in range(1, 15):
            end.box(11.2, level(i)-.1, 7.2, 1.5, .26, SHADE, 2.1)
            for s, w in ((1.5, 3.2), (5.4, 3.0), (16.2, 3.0), (20, 3.0)):
                end.box(s, level(i)-.15, w, 1.4, .24, SHADE, 2.0)
    tip = m.wall((inner(42), 42), (outer(42), 42))
    facade(m, tip, range(14), 2.3, 33, share=5)
    louvres(m, tip, (10,), None, 1.3)
    # Trees held in the sky courts and on the roof terrace.
    for i in (2, 5, 8, 11):
        for k, y in enumerate((-.5, 5, 10.5)):
            m.tree(outer(y)+3.4, y, level(i)+.25, 8.4+(i+k*2) % 3*.9)
    for y in (-36, -29, -21, -12, -3, 7, 16):
        m.tree(outer(y)+4, y, level(14), 3.4)


# --------------------------------------------------------------- library block

W, E, S, N = -3, 47, -42, 42
G = 30          # west edge of the planted corner terraces
D = 14          # depth of those terraces


def library_block(m):
    full = [(W, S), (E, S), (E, N), (W, N)]
    cut = [(W, S), (G, S), (G, S+D), (E, S+D), (E, N-D), (G, N-D), (G, N), (W, N)]
    lo, a, b, top = level(1), level(3), level(9), level(12)
    # Open civic plaza below the suspended block, with a glazed lobby and cores.
    m.box(20, 3, 0, 32, 50, lo, DEEP, top=False, bottom=False)
    m.box(E-3.5, 0, 0, 7, N-S-2*D, lo, WHITE, top=False, bottom=False)
    m.box(W+5, 0, 0, 7, 24, lo, WHITE, top=False, bottom=False)
    for x in (0, 11, 22, 33, 44):
        for y in (-39, 39):
            m.column(x, y, 0, 1.05, lo, WHITE, 12 if m.detail else 6, cap=False)
    m.prism(full, lo, a, GLASS, cap=GREEN, bottom=True)
    m.prism(cut, a, b, GLASS, cap=False)
    m.prism(full, b, top, GLASS, cap=ROOF, bottom=True)
    # White service wall to the southwest.
    side = m.wall((E, S+D), (E, N-D))
    side.panel(side.length/2, 0, side.length, 87.4, WHITE, .3)
    if m.detail:
        for i in range(0, 15):
            side.panel(side.length/2, level(i), side.length, .12, metal("b9c0bf"), .36)
    for face, sign, seed in ((m.wall((W, S), (E, S)), -1, 2), (m.wall((E, N), (W, N)), 1, 9)):
        g0, g1 = ((0, G-W) if sign < 0 else (E-G, E-W))
        facade(m, face, (1, 2, 9, 10, 11), 5, seed, share=5)
        facade(m, face, range(3, 9), 5.5, seed+3, (g0, g1), share=6)
        louvres(m, face, (9, 10), out=1.1)
        for i in range(3, 9):
            face.box((g0+g1)/2, level(i)+5.05, g1-g0-3, 2.0, .28, SHADE, 1.05)
        for i in (1, 12):
            face.box((E-W)/2, level(i)-.2, E-W+3, 3, .4, SHADE, .3)
        y = sign*N
        # Corner gardens: three open trays, white columns, glazed balustrades.
        for i in (3, 5, 7):
            z, yc = level(i), sign*(N-D/2)
            if i > 3:
                m.box((G+E)/2, yc, z-.5, E-G, D, .6, WHITE, top=GREEN)
            m.box((G+E)/2, y-sign*.15, z-.5, E-G, .3, 2.3, FRIT)
            m.box(E-.15, yc, z-.5, .3, D, 2.3, FRIT)
            for j, (x, d) in enumerate(((33, 4), (38, 6), (42, 3), (44, 9))):
                m.tree(x, y-sign*d, z+.1, 4.8+(j*3+i) % 4*.7)
        for x, d in ((G+7.5, 1.2), (E-1.2, 1.2), (E-1.2, D-2)):
            m.box(x, y-sign*d, a, 1.1, 1.1, b-a, WHITE, top=False, bottom=False)
    for y0, y1 in ((S, S+D), (N-D, N)):
        w = m.wall((E, y0), (E, y1))
        facade(m, w, (1, 2, 9, 10, 11), 4.7, 5, share=4)
        louvres(m, w, (9, 10), out=1.1)
    court = m.wall((W, N), (W, S))
    facade(m, court, range(1, 12) if m.detail else range(1, 12, 3), 7, 16, share=8)
    # Planted roof terrace beneath the canopy, behind it the plant and lift core.
    m.box(20, -34, top, 42, 13, .3, GREEN, bottom=False)
    m.box(20, 35, top, 42, 11, .3, GREEN, bottom=False)
    m.box(27.5, 0, top, 39, 50, 87.4-top, WHITE, top=False, bottom=False)
    for x in (2, 11, 20, 29, 38, 45):
        for y in (S+2, N-2):
            m.column(x, y, top, .38, 87.4-top, WHITE, 6 if m.detail else 4, cap=False)
        m.tree(x+(3 if x < 40 else -2), -33, top+.3, 5.2+x % 3)
        m.tree(x-(3 if x > 8 else -4), 33, top+.3, 5+x % 4)


# --------------------------------------------------------------- street between

def street(m):
    n = 8 if m.detail else 3
    for sign, floors in ((-1, (3, 5, 7, 9, 11)), (1, (2, 4, 6, 8, 10, 12))):
        x0 = inner(42*sign) - 1
        x1 = W + 1.5
        y = 42*sign

        def arc(t, off):
            return (x0+(x1-x0)*t, y+sign*(off+4.6*sin(pi*t)**.8))
        front = [arc(i/n, 1.4) for i in range(n+1)]
        back = [arc(i/n, -4.6) for i in range(n+1)]
        ring = front+back[::-1] if sign < 0 else back+front[::-1]
        for i in floors:
            slab(m, ring, level(i)-.1, .42)
        # Glazed entrance canopy on slim posts.
        slab(m, ring, 7.2, .3, metal("cfdad8"))
        spots = [arc(t, -1.2) for t in (.33, .66)]
        for x, q in spots:
            m.column(x, q, 0, .3, level(floors[-1]), WHITE, 6 if m.detail else 4, cap=False)
        for i, j in zip(floors, floors[1:]):
            (ax, ay), (bx, by) = spots
            p, q = (x0+1.2, y+sign*.4), (x1-1.2, y+sign*.4)
            m.wire((*p, level(i)), (ax, ay, level(j)), .13, WHITE)
            m.wire((ax, ay, level(i)), (*p, level(j)), .13, WHITE)
            if m.detail:
                m.wire((*q, level(i)), (bx, by, level(j)), .13, WHITE)
                m.wire((bx, by, level(i)), (*q, level(j)), .13, WHITE)
    # Link bridges, kept inside the street.
    for i in (5, 7, 9, 11):
        for y in (-12, 16):
            a = inner(y)
            m.box((a+W)/2, y, level(i), W-a, 3.6, 3.3, GLASS, top=ROOF)


# ----------------------------------------------------------------------- roof

def quad_ring(x0, y0, x1, y1):
    return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]


def canopy(m):
    z0, z1 = 87.4, 88.9
    side = [(outer(y)-3.1, y) for y in ((36, 27, 18, 9, 0, -9, -18, -27, -36) if m.detail
                                       else (32, 16, 0, -16, -32))]
    ring = [(-47.5, -45), (-44.5, -46.6), (-24, -46.6), (-19, -45.6), (-9, -41.8), (-3, -42.6), (3, -45.8),
            (46.5, -45.8), (49.2, -44), (49.2, 44), (46.5, 45.8), (0, 45.8), (-8, 43), (-26, 43.2),
            (-32, 45.8), (-45, 45.8), (-48.6, 43.5)] + side
    holes = []
    for a, b in zip(COLS[1:], COLS):
        if a < 24:
            holes.append([(outer(b+1)-1.6, b+1), (outer(b+1)+1.8, b+1), (outer(a-1)+1.8, a-1), (outer(a-1)-1.6, a-1)])
    holes += [quad_ring(-43.5, -44.6, -35.5, -41), quad_ring(-34.5, -44.6, -26.5, -41)]
    holes.append([(-21, -43), (-11.5, -39.6), (-11.5, -34), (-21, -36)])
    for sign in (-1, 1):
        for k in range(5):
            x = 4 + k*8.5
            pair = (quad_ring(x, 40.8, x+7.6, 43.8), quad_ring(x, 27.4, x+7.6, 38.2))
            holes += [[(px, sign*py) for px, py in (r if sign > 0 else r[::-1])] for r in pair]
    m.sides(ring, z0, ring, z1, SOFFIT)
    m.cap(ring, z1, DECK, holes)
    if m.detail:
        m.cap(ring, z0, SOFFIT, holes)
    # White slats across the open bays.
    for h in holes:
        (ax, ay), (bx, by), (cx, cy), (dx, dy) = h
        long = abs(ay-cy) > 9
        n = (6 if long else 3) if m.detail else (3 if long else 1)
        for i in range(n):
            t, u = (i+.3)/n, (i+.68)/n
            if abs(cx-ax) >= abs(dx-ax) and abs(dy-ay) > 6 and not long:   # Middle Road bays
                m.quad((ax+(bx-ax)*t, ay, z1-.2), (ax+(bx-ax)*u, ay, z1-.2),
                       (dx+(cx-dx)*u, dy, z1-.2), (dx+(cx-dx)*t, dy, z1-.2), SHADE)
            else:
                m.quad((ax+(dx-ax)*t, ay+(dy-ay)*t, z1-.2), (bx+(cx-bx)*t, by+(cy-by)*t, z1-.2),
                       (bx+(cx-bx)*u, by+(cy-by)*u, z1-.2), (ax+(dx-ax)*u, ay+(dy-ay)*u, z1-.2), SHADE)
    if m.detail:
        m.edge(ring, (z0+z1)/2, .82, metal("d5d9d7"), 6)
    # Skylight over the internal street and low plant enclosures.
    m.box(-13, 2, z1, 12, 58, .5, metal("c3cac9"), top=glass("7fa3a6"), bottom=False)
    for y in range(-22, 31, 6 if m.detail else 12):
        m.box(-13, y, z1+.5, 12.2, .35, .28, WHITE, bottom=False)
    m.box(27, -8, z1, 27, 21, 3.1, WHITE, top=PLANT, bottom=False)
    m.box(27, 14, z1, 21, 15, 2.2, PLANT, top=ROOF, bottom=False)
    if m.detail:
        for x in (18.5, 24.2, 29.9, 35.6):
            m.column(x, -8, z1+3.1, 1.9, .55, metal("8d9696"), 12)
            m.box(x, 14, z1+2.2, 3.4, 9, .7, metal("959e9e"), bottom=False)
        for y in (-16, -11, -6, -1):
            m.box(27, y+1, z1+1, 27.3, .5, .9, PLANT, bottom=False)


def pod(m):
    """Glazed function room over the North Bridge Road corner."""
    cx, cy = -39.6, 34.5
    n = 32 if m.detail else 14

    def oval(k, grow=0):
        pts = []
        for i in range(n):
            a = tau*(i+.5)/n
            c, s = cos(a), sin(a)
            e = .72
            pts.append((cx+(9.4*k+grow)*abs(c)**e*(1 if c > 0 else -1),
                        cy+(14.2*k+grow)*abs(s)**e*(1 if s > 0 else -1)))
        return pts
    z = [88.9, 91.6, 94.6, 98.4]
    k = [.7, .94, 1, .95]
    m.sides(oval(k[0]), z[0], oval(k[1]), z[1], WHITE)
    m.sides(oval(k[1]), z[1], oval(k[2]), z[2], PODGLASS)
    m.sides(oval(k[2]), z[2], oval(k[3]), z[3], PODGLASS)
    rings = [oval(k[1], .12), oval(k[2], .12), oval(k[3], .12)]
    for i in range(0, n, 2 if m.detail else 3):
        j = (i+1) % n
        if (i*5) % 7 < 3:
            m.quad((*rings[1][i], z[2]), (*rings[1][j], z[2]), (*rings[2][j], z[3]-.5), (*rings[2][i], z[3]-.5), LIT[i % 3])
        if m.detail:
            m.wire((*rings[0][i], z[1]), (*rings[1][i], z[2]), .14, WHITE)
            m.wire((*rings[1][i], z[2]), (*rings[2][i], z[3]), .14, WHITE)
    brim, lip = oval(1, 3.2), oval(1, 3.5)
    m.sides(oval(.95), z[3], brim, 99.5, SOFFIT)
    m.sides(brim, 99.5, lip, 100.1, ROOF)
    m.sides(lip, 100.1, brim, 100.8, ROOF)
    m.prism(brim, 100.8, 101.9, ROOF, roof=oval(.62))
    m.box(cx, cy, 101.9, 6, 9, TOP-101.9, PLANT, top=ROOF, bottom=False)


def build(m):
    # Flat private forecourt.
    m.quad((-48.4, -44, .06), (48, -44, .06), (48, 44, .06), (-48.4, 44, .06), PAVE)
    curved_block(m)
    library_block(m)
    street(m)
    canopy(m)
    pod(m)
    for y in (-22, -13, 12, 22):
        m.tree(-47.2, y, 0, 6.5, "palm")
    for x in (-32, -14, 8, 34):
        for y in (-41, 41):
            m.light(x, y, 85.6, 9, "ffe2b4")
    for x, y in ((-14, -30), (-14, 0), (-16, 30), (18, -36), (18, 36), (38, -36)):
        m.light(x, y, 5.5, 13, "ffd9a2")
