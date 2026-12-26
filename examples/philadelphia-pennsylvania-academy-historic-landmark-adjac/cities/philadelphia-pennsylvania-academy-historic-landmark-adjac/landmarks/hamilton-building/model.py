"""Samuel M.V. Hamilton Building, Pennsylvania Academy of the Fine Arts."""
from zlib import crc32
from art import ashlar, brick, glass, clear_glass, metal, pavers, standing_seam, warm, window

# Local X runs north along Broad Street. Broad Street is on the -Y side.
# Helpers below take (east, north) offsets from the building centre.
HE, HN = 27.43, 21.02          # surveyed half extents
PIER = 1.65
STEP_E = (2*HN-PIER)/5         # five bays on Broad Street
STEP_S = 7.85                  # six bays on Cherry Street, then a stair bay

PLACE = dict(name="Hamilton Building", at=[-75.16342951, 39.95563922], angle=80.55,
             group="attraction", view=[-3, -4, 21, 18.15, 57, -47], detail=58,
             replace=[[-HN, -HE, HN, HE]],
             lot=dict(ground=[-HN-2.9, -HE-1.1, HN+.12, HE+.8], surface="plaza"))

BUFF = brick("cbb693")
BUFF_DARK = brick("b7a07e")
STONE = ashlar("d9d0bd")
TRIM = ashlar("e6dfcf")
GRANITE = ashlar("a49f97")
PANE = glass("4d6677")
SHOP = glass("395059")
BLIND = metal("a9b7bb")
BRONZE = metal("8d7f6b")
MAROON = metal("78303a")
RED = brick("b9523a")
RED_DARK = brick("a3442f")
CREAM = ashlar("d3cab2")
GRAVEL = "aca391"
ROOF = "a09c93"
WHITE = standing_seam("e9ebe8")
STEEL = metal("98a3a8")
DARK = metal("4b5256")

LEDGE = 11.85
SILL = 12.35
FLOOR = 4.0
GLASS_H = 2.62
EVES = 43.2
CREST = 45.45


def P(e, n):
    return n, -e


def block(m, w, e, s, n, z, top, tint, cap=None):
    """A box from east/north limits, without an unseen underside."""
    ring = [P(w, s), P(e, s), P(e, n), P(w, n)]
    m.prism(ring, z, top, tint, cap)


def slab(w, s, z, width, h, back, front, tint, ends=False, top=True, under=True):
    """A projecting strip on a wall, open at the back."""
    a, b, q = s-width/2, s+width/2, w.model.quad
    q(w.pt(a, z, front), w.pt(b, z, front), w.pt(b, z+h, front), w.pt(a, z+h, front), tint)
    if top:
        q(w.pt(a, z+h, front), w.pt(b, z+h, front), w.pt(b, z+h, back), w.pt(a, z+h, back), tint)
    if under:
        q(w.pt(a, z, back), w.pt(b, z, back), w.pt(b, z, front), w.pt(a, z, front), tint)
    if ends:
        q(w.pt(a, z, back), w.pt(a, z, front), w.pt(a, z+h, front), w.pt(a, z+h, back), tint)
        q(w.pt(b, z, front), w.pt(b, z, back), w.pt(b, z+h, back), w.pt(b, z+h, front), tint)


def sweep(m, profile, tint):
    """Run a moulding around the two street fronts, returning at the alley."""
    def path(o):
        return [P(-HE-o, -HN+2.1), P(-HE-o, -HN-o), P(HE+o, -HN-o), P(HE+o, HN)]
    for (o, z), (p, y) in zip(profile, profile[1:]):
        a, b = path(o), path(p)
        for i in range(3):
            m.quad((*a[i], z), (*a[i+1], z), (*b[i+1], y), (*b[i], y), tint)
        # Close both ends back to the wall.
        inner = path(0)
        m.quad((*inner[0], z), (*a[0], z), (*b[0], y), (*inner[0], y), tint)
        m.quad((*a[3], z), (*inner[3], z), (*inner[3], y), (*b[3], y), tint)


def rooms(side, bay, floor):
    """Occupied run of panes in one bay, the same at both detail levels."""
    r = crc32(f"{side}/{bay}/{floor}/hamilton".encode())
    if r % 100 > 27:
        return None
    count = 1+(r >> 8) % 3
    return (r >> 12) % (5-count), count, ("f3c889", "e9b978", "f7dba8")[(r >> 16) % 3]


def upper_bay(m, w, side, bay, c, width):
    """Eight storeys of four tall sashes between brick piers."""
    d, back = m.detail, -.34
    w.panel(c, LEDGE, width, EVES-LEDGE, PANE, back)
    for f in range(8):
        z = SILL+f*FLOOR if f < 7 else 40.55
        h = GLASS_H if f < 7 else 2.45
        lit = rooms(side, bay, f)
        for i in range(4):
            s = c+(i-1.5)*width/4
            on = lit and lit[0] <= i < lit[0]+lit[1]
            if on:
                w.panel(s, z+.1, width/4-.22, h-.2, window(lit[2]), back+.05)
            elif d and crc32(f"b{side}{bay}{f}{i}".encode()) % 5 < 2:
                w.panel(s, z+h*.5, width/4-.22, h*.46, BLIND, back+.04)
        # Brick spandrel, stopping under the main band.
        if f < 6:
            slab(w, c, z+h, width, FLOOR-h, back, -.12, BUFF, under=d)
            if d:
                slab(w, c, z+FLOOR-.14, width, .14, -.12, .0, STONE, under=True)
                slab(w, c, z+h, width, .13, -.12, -.02, BUFF_DARK)
                for t in (-1, 1):
                    w.panel(c+t*(width/2-.28), z+h+.24, .12, .9, BUFF_DARK, -.095)
        if d:
            slab(w, c, z+h*.485, width, .09, back, back+.09, BRONZE, top=False, under=False)
    if d:
        for i in range(1, 4):
            slab(w, c+(i-2)*width/4, SILL, .19, EVES-SILL, back, -.17, BRONZE,
                 ends=True, top=False, under=False)


def shop_bay(m, w, c, width, glow, kind="shop"):
    """Two tall storeys of maroon framed glass at street level."""
    d, back = m.detail, -.3
    w.panel(c, 0, width, 10.35, SHOP, back)
    slab(w, c, 0, width, .5, back, .02, GRANITE, under=False)
    slab(w, c, 6.45, width, .85, back, -.02, MAROON)
    if glow:
        # A few lit rooms behind the display glass, never the whole width.
        for i in glow:
            w.panel(c+(i-1)*width/3, 3.75, width/3-.3, 2.5, warm("d9a669"), back+.05)
    if d:
        for i in range(4):
            slab(w, c+(i-1.5)*(width-.2)/3, .5, .2, 9.85, back, -.08, MAROON,
                 ends=True, top=False, under=False)
        slab(w, c, 3.45, width, .2, back, -.1, MAROON)
        slab(w, c, 10.15, width, .2, back, -.1, MAROON)
        for i in (-1, 0, 1):
            w.panel(c+i*(width/2-.35), 6.7, .34, .34, metal("96505a"), .01)
        if kind == "doors":
            slab(w, c, 2.55, width, .16, back, -.1, MAROON)
            for i in range(6):
                slab(w, c+(i-2.5)*width/6, .5, .09, 2.1, back, -.12, MAROON,
                     top=False, under=False)


def stone_pier(m, w, c, width=PIER):
    d = m.detail
    slab(w, c, 0, width, 10.4, -.3, .16, STONE, ends=True, top=False, under=False)
    slab(w, c, 0, width+.14, 1.15, .16, .27, GRANITE, ends=True, under=False)
    if d:
        slab(w, c, 9.55, width+.1, .16, .16, .24, TRIM, ends=True)
        slab(w, c, 10.05, width+.24, .35, .16, .34, TRIM, ends=True)
        for t in (-.42, .42):
            w.panel(c+t, 9.75, .22, .22, BUFF_DARK, .19)
        w.panel(c, 1.75, width-.6, 7.5, TRIM, .19)
        # Frieze swag, reduced to three plain facets.
        for t in (-.42, 0, .42):
            slab(w, c+t, 10.72-.1*(t == 0), .4, .28, .2, .3, TRIM)
        # Bracket and globe lamp.
        x, y = w.xy(c, .52)
        m.box(*w.xy(c, .36), 3.05, .16, .4, .14, DARK, w.angle)
        m.column(x, y, 2.45, .05, .72, DARK, 5, .11)
        m.ellipsoid(x, y, 3.45, .23, .23, .25, warm("fff0d2"), 7, 4)


def brick_pier(m, w, c, width=PIER):
    d = m.detail
    slab(w, c, LEDGE, width, EVES-LEDGE, -.34, .1, BUFF, ends=True, top=False, under=False)
    slab(w, c, 38.45, width+.12, .82, .1, .27, TRIM, ends=True)
    if d:
        slab(w, c, 12.0, width+.12, .55, .1, .2, BUFF_DARK, ends=True, under=False)
        slab(w, c, 42.5, width+.1, .7, .1, .22, TRIM, ends=True)
        w.panel(c, 38.62, width-.65, .42, BUFF_DARK, .29)


def street_fronts(m):
    d = m.detail
    south = m.wall(P(-HE, -HN), P(HE, -HN))
    east = m.wall(P(HE, -HN), P(HE, HN))
    # Broad Street.
    for i in range(6):
        c = PIER/2+i*STEP_E
        stone_pier(m, east, c)
        brick_pier(m, east, c)
    for i in range(5):
        c = PIER/2+(i+.5)*STEP_E
        shop_bay(m, east, c, STEP_E-PIER, {0: (0, 1), 2: (1,), 3: (2,)}.get(i))
        upper_bay(m, east, "e", i, c, STEP_E-PIER)
    # Central portal with a blank name panel.
    c = 2*HN/2
    slab(east, c, .06, 3.7, 3.7, -.3, .22, MAROON, ends=True)
    for t in (-1, 1):
        east.panel(c+t*.72, .1, 1.28, 2.75, warm("b9824f") if t < 0 else SHOP, .26)
    slab(east, c, 4.02, STEP_E-PIER, .42, -.1, .42, metal("aeb6b6"), ends=True)
    if d:
        slab(east, c, 4.6, 2.8, .32, -.1, .3, MAROON, ends=True)
        for t in (-1.2, -.4, .4, 1.2):
            slab(east, c+t, 4.92, .36, .28, 0, .28, MAROON, ends=True)

    # Cherry Street, now Lenfest Plaza. Bays count back from Broad Street.
    length = 2*HE
    for i in range(7):
        c = length-PIER/2-i*STEP_S
        stone_pier(m, south, c)
        brick_pier(m, south, c)
    for i in range(6):
        c = length-PIER/2-(i+.5)*STEP_S
        shop_bay(m, south, c, STEP_S-PIER, {0: (2,), 2: (0,), 4: (1, 2), 5: (0,)}.get(i),
                 "doors" if 0 < i < 5 else "shop")
        upper_bay(m, south, "s", i, c, STEP_S-PIER)
    # Narrow stair bay beside the alley.
    end = length-PIER-6*STEP_S
    south.panel(end/2, 0, end, EVES, BUFF, 0)
    stone_pier(m, south, .6, 1.2)
    slab(south, .6, LEDGE, 1.2, EVES-LEDGE, 0, .1, BUFF, ends=True, top=False, under=False)
    for f in range(10):
        z = 3.1+f*4.05 if f < 2 else (SILL+(f-2)*FLOOR if f < 9 else 40.55)
        on = f in (3, 8)
        south.panel(end/2+.62, z, 1.75, 2.3, window("eebc7c") if on else PANE, .04)
        if d:
            slab(south, end/2+.62, z-.16, 2.0, .16, 0, .14, STONE, ends=True)
            slab(south, end/2+.62, z, .1, 2.3, .04, .11, BRONZE, top=False, under=False)
            slab(south, end/2+.62, z+1.1, 1.75, .09, .04, .1, BRONZE, top=False, under=False)
    # Green glass canopy over the plaza entrance.
    c = length-PIER/2-5.5*STEP_S
    south.box(c, 4.05, STEP_S-1.2, 2.0, .12, clear_glass("8fb9ae"), 1.1)
    if d:
        for i in range(5):
            south.box(c+(i-2)*1.45, 3.9, .12, 1.9, .15, DARK, 1.05)
    # Low plaza terrace and two steps under the five eastern bays.
    a, b = HE-5*STEP_S-.4, HE-.6
    block(m, a, b, -HN-1.75, -HN-.02, 0, .36, GRANITE)
    block(m, a+.2, b-.2, -HN-2.15, -HN-1.75, 0, .18, GRANITE)
    if d:
        w = m.wall(P(a, -HN-1.6), P(b, -HN-1.6))
        for i in range(5):
            s = (i+.5)*w.length/5
            m.beam(w.pt(s-2.2, 1.25), w.pt(s+2.2, 1.25), .035, STEEL, 4)
            for t in (-2.2, 0, 2.2):
                m.beam(w.pt(s+t, .36), w.pt(s+t, 1.25), .03, STEEL, 4)

    # Mouldings: street cornice, upper band and the main cornice.
    sweep(m, [(-.1, 10.38), (.26, 10.38), (.26, 11.2), (.8, 11.5), (.86, LEDGE), (-.34, LEDGE+.06)], STONE)
    sweep(m, [(.1, 39.35), (.34, 39.5), (.34, 40.1), (.55, 40.3), (-.34, 40.42)], TRIM)
    sweep(m, [(-.34, EVES-.06), (.2, EVES-.06), (.2, 43.95), (.55, 44.1), (1.15, 44.55),
              (1.25, 44.72), (.62, 45.3), (.5, CREST), (-.35, CREST), (-.35, 44.1)], TRIM)
    if d:
        for w, n in ((south, 66), (east, 50)):
            for i in range(n):
                s = (i+.5)*w.length/n
                slab(w, s, 11.13, .3, .27, .26, .62, STONE, ends=True, top=False)
        # The roof rail behind the south-east parapet.
        m.rail([(*P(12.2, -HN+.75), 45.75), (*P(HE-.8, -HN+.75), 45.75)], .035, DARK, 4)
        for i in range(8):
            q = P(12.2+i*2.05, -HN+.75)
            m.beam((*q, 44.6), (*q, 45.75), .03, DARK, 4)


def alley_and_party_walls(m):
    d = m.detail
    west = m.wall(P(-HE, HN), P(-HE, -HN))
    north = m.wall(P(HE, HN), P(-HE, HN))
    north.panel(HE, 0, 2*HE, 44.75, BUFF_DARK, 0)
    # Painted rear wall: higher at the plant platform.
    split = 16.9
    west.panel(split/2, 0, split, 51.4, RED, 0)
    west.panel((split+40)/2, 0, 40-split, 45.7, RED, 0)
    west.panel(41.02, 0, 2.04, EVES, BUFF, 0)
    stone_pier(m, west, 41.44, 1.2)
    if d:
        for f in range(11):
            slab(west, 20, 3.95+f*4.0, 40, .34, 0, .07, RED_DARK)
        for s in (.5, 8.2, 16.4, 23.0, 30.6, 39.4):
            slab(west, s, 0, .8, 45.6, 0, .1, RED_DARK, ends=True, top=False, under=False)
    # One bay of broad windows, a column of louvres and small stair lights.
    for f in range(9):
        z = 8.55+f*4.0
        west.panel(27.0, z, 6.2, 2.25, PANE, .05)
        for i in range(4):
            if crc32(f"w{f}{i}".encode()) % 11 < 2:
                west.panel(27+(i-1.5)*1.55, z+.1, 1.3, 2.05, window("eec083"), .1)
        west.panel(12.2, z+.5, 1.7, 1.35, DARK, .05)
        west.panel(3.6, z, 1.4, 2.2, PANE, .05)
        if d:
            for i in (-1, 0, 1):
                slab(west, 27+i*1.55, z, .12, 2.25, .05, .13, BRONZE, top=False, under=False)
            for i in range(3):
                west.panel(12.2, z+.72+i*.38, 1.6, .1, RED_DARK, .09)
    west.panel(24, 1.9, 6, 1.7, PANE, .05)
    for s in (9.5, 14.2):
        west.panel(s, 0, 1.5, 2.6, metal("8c3b2d"), .05)


def unit(m, w, e, s, n, z, top, fans=0):
    block(m, w, e, s, n, z, top, STEEL)
    if fans and m.detail:
        for i in range(fans):
            m.column(*P((w+e)/2-.5, s+(i+.5)*(n-s)/fans), top, .78, .22, DARK, 10)


def roof(m):
    d = m.detail
    block(m, -HE+.3, HE-.3, -HN+.3, HN-.05, 43.0, 44.05, BUFF_DARK, ROOF)
    block(m, 13.0, HE-.34, -HN+.34, HN-.1, 44.05, 44.6, STONE, ROOF)
    # South penthouse, one storey, over the western four bays.
    s0, s1, top = -HN+.42, -9.55, 48.85
    block(m, -19.9, 11.73, s0, s1, 44.05, top, BUFF, ROOF)
    block(m, -27.1, -19.9, s0, -15.5, 44.05, 45.85, BUFF, ROOF)
    w = m.wall(P(-19.9, s0), P(11.73, s0))
    for i in range(4):
        for j in (-1, 1):
            c = w.length-(i+.5)*STEP_S+j*1.72
            on = (i, j) in ((1, 1), (3, -1))
            w.panel(c, 45.75, 2.7, 2.15, window("efc68c") if on else PANE, .05)
            if d:
                slab(w, c, 45.6, 2.9, .15, 0, .12, STONE, ends=True)
                slab(w, c, 45.75, .14, 2.15, .05, .12, BRONZE, top=False, under=False)
                slab(w, c, 46.75, 2.7, .08, .05, .1, BRONZE, top=False, under=False)
    if d:
        slab(w, w.length/2, top-.2, w.length, .28, 0, .14, STONE, ends=True)
    # Cream rear penthouse and its lower link.
    block(m, -HE+.02, -20.05, -15.5, 4.1, 44.05, 54.0, CREAM, ROOF)
    block(m, -20.05, -18.3, -6.0, 4.1, 44.05, 47.45, CREAM, ROOF)
    # Raised plant platform with coolers.
    block(m, -HE+.02, -21.4, 4.1, HN-.05, 44.05, 51.4, RED, DARK)
    block(m, -21.4, -19.5, 4.1, HN-.1, 44.05, 46.5, STEEL)
    unit(m, -26.0, -22.6, 4.9, 10.1, 51.7, 56.4, 3)
    unit(m, -26.0, -22.6, 10.4, 15.8, 51.7, 56.4, 3)
    block(m, -26.0, -22.2, 16.9, 19.6, 51.4, 55.1, metal("6fa08d"))
    # The tallest surveyed return, a slim vent.
    m.column(*P(-24.6, 18.3), 55.1, .28, 3.2, STEEL, 6)
    if d:
        q = [P(-27.2, 4.4), P(-21.6, 4.4), P(-21.6, HN-.3), P(-27.2, HN-.3)]
        m.edge(q, 52.5, .06, DARK, 4)
        for a in q:
            m.beam((*a, 51.4), (*a, 52.5), .06, DARK, 4)
    # Two north-light monitors, roofs falling south.
    for lo, hi, zlo, zhi in ((4.25, 13.0, 46.1, 49.65), (-6.1, 3.75, 45.7, 49.75)):
        a, b = -14.3, 4.35
        A, B, C, D = P(a, lo), P(b, lo), P(b, hi), P(a, hi)
        m.quad((*A, zlo), (*B, zlo), (*C, zhi), (*D, zhi), WHITE)
        m.quad((*A, 44.05), (*B, 44.05), (*B, zlo), (*A, zlo), STEEL)
        m.quad((*B, 44.05), (*C, 44.05), (*C, zhi), (*B, zlo), STEEL)
        m.quad((*D, 44.05), (*A, 44.05), (*A, zlo), (*D, zhi), STEEL)
        w = m.wall(C, D)
        w.panel(w.length/2, 44.05, w.length, zhi-44.05, STEEL, 0)
        w.panel(w.length/2, 46.7, w.length-.8, 2.5, glass("6f8b96"), .05)
        if d:
            for i in range(1, 9):
                slab(w, i*w.length/9, 46.7, .1, 2.5, .05, .12, STEEL, top=False, under=False)
    # White studio penthouse along Broad Street, with its bent south end.
    ring = [P(7.8, -7.4), P(21.4, -7.4), P(21.4, 20.7), P(12.3, 20.7), P(12.3, -1.2), P(7.8, -1.2)]
    m.prism(ring, 44.05, 49.45, CREAM, WHITE)
    w = m.wall(P(21.4, -7.4), P(21.4, 20.7))
    for i in range(6):
        w.panel(2.6+i*4.55, 45.6, 2.9, 2.3, window("eebf82") if i == 4 else PANE, .05)
    # Covered porch and brick screens at its south end.
    block(m, 10.6, 21.2, -9.1, -7.4, 45.75, 46.0, STEEL)
    block(m, 14.0, 21.3, -9.4, -9.1, 44.6, 48.5, BUFF_DARK)
    # Circular planted gravel bed on the corner terrace.
    x, y = P(22.0, -12.3)
    m.column(x, y, 44.6, 4.35, .32, STONE, 24 if d else 12, cap=GRAVEL)
    # Stair and lift head, pipe runs and low hatches.
    block(m, -4.7, 1.5, 17.0, 20.9, 44.05, 47.75, CREAM, ROOF)
    block(m, -18.0, -5.4, 18.0, 19.6, 44.05, 45.2, STEEL)
    block(m, 2.2, 11.6, 18.3, 20.2, 44.05, 45.4, STEEL)
    if d:
        for i in range(5):
            block(m, 3+i*1.75, 4+i*1.75, 16.8, 17.8, 44.05, 44.9, CREAM)
        for n in (17.4, 20.1):
            m.beam((*P(-16.5, n), 45.9), (*P(-5, n), 45.9), .24, STEEL, 6)
        m.column(*P(-3.2, 16.0), 44.05, .75, 1.9, STEEL, 10)
        for e, n in ((7.9, 9.5), (7.3, 1.2)):
            block(m, e-1.7, e+1.7, n-1.6, n+1.6, 44.05, 44.65, CREAM)
        for e, n in ((-13, -12), (-8, -11.4), (-2, -13.2), (-7, -16.6), (8.5, -11.7)):
            block(m, e-.5, e+.5, n-.4, n+.4, 48.85, 49.5, STEEL)
        # Terrace tables.
        for e, n in ((13.6, -13.0), (16.2, -14.3), (13.4, -17.6), (18.2, -18.4)):
            m.column(*P(e, n), 44.6, .09, .72, DARK, 5, cap=False)
            m.column(*P(e, n), 45.32, .75, .06, TRIM, 10)


def build(m):
    street_fronts(m)
    alley_and_party_walls(m)
    roof(m)
