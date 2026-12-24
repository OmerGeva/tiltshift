"""Austin Centre · two granite slabs joined by a full-height glass atrium."""
from art import (clear_glass, glass, leaf, metal,
                 standing_seam, warm, water)

PLACE = dict(name="Austin Centre", at=[-97.740389, 30.2689637], angle=0,
             group="building", order=93, view=[0, 0, 27, 17.75, 56, 152],
             detail=67, replace=[[0, 0, 6, 6]], anchor=[-4, 0, 68],
             clear=[[(-29.5, -28.5), (-41.0, -6.3), (-47.5, -9.7), (-36.0, -31.9)][::-1]])

# City footprint, counterclockwise. +X is east, +Y north.
NE1, NE2, N2 = (47.9, 20.3), (44.0, 26.8), (25.1, 33.1)
NW2, NW1, W0 = (-21.8, 48.8), (-32.7, 43.2), (-45.8, 2.1)
SW, S1, SE = (-24.9, -38.3), (15.9, -51.5), (27.0, -46.6)

FOOT, SILL, RIM = -4.0, 5.4, 61.1
OFFICE = [SILL+(60.6-SILL)*i/14 for i in range(15)]
HOTEL = [SILL+2.98*i for i in range(10)]+[35.2+(60.6-35.2)*i/7 for i in range(8)]

GRANITE, DARK = "83695f", "6b524a"
PINK, STRIPE = "a67c6d", "c4b5aa"
PANE, DEEP, BACK = glass("3d4d59"), glass("28333c"), glass("49606b")
SHEET, FRAME, STEEL = clear_glass("86b9ca"), "4d626c", "dfe5e3"
COLUMN, SCREEN, ROOF, RIDGE = "d5ccc4", "8b7d76", "c3c3bd", standing_seam("a9b0b0")
LAMP = warm("d9ac74")


def occupied(floor, bay, salt=0):
    n = (floor+1)*73856093 ^ (bay+1)*19349663 ^ (salt+1)*83492791
    return (n ^ n >> 13)*1274126177 % 1009 < 190


def rooms(m, w, bay, width, salt, out):
    """A few separate lit rooms between floor bands, the same at every scale."""
    n = int(w.length//bay)
    for i, z in enumerate(OFFICE[:-1]):
        for j in range(n):
            if occupied(i, j, salt+round(w.length)):
                w.panel(w.length*(j+.5)/n, z+1.35, width, 1.7, LAMP, out)


def cross(a, b, c, d):
    """Where two wall lines meet."""
    x, y, u, v = b[0]-a[0], b[1]-a[1], d[0]-c[0], d[1]-c[1]
    t = ((c[0]-a[0])*v-(c[1]-a[1])*u)/(x*v-y*u)
    return a[0]+t*x, a[1]+t*y


def atrium(m, walls, paths, low, columns=True):
    """Clear skin over a set-back room wall, with the white space frame between."""
    for path in paths:
        for a, b in zip(path, path[1:]):
            m.quad((*a, FOOT), (*b, FOOT), (*b, 60.3), (*a, 60.3), BACK)
            w = m.wall(a, b)
            rooms(m, w, 6.2, 2.1, 3, .05)
    for w in walls:
        L = w.length
        w.panel(L/2, low, L, 60.3-low, SHEET, -.12)
        w.panel(L/2, low-.35, L, .5, STEEL, .02)
        if low < 1:
            w.panel(L/2, FOOT, L, low-FOOT, DARK, 0)
        rows = [z for z in OFFICE if z >= low]
        n = max(2, round(L/6.2))
        for j in range(n+1):
            s = .3+(L-.6)*j/n
            m.beam(w.pt(s, low, -1.7), w.pt(s, 60.3, -1.7), .19, STEEL, 4)
            if columns and low > 1:
                m.column(*w.xy(s, -1.3), FOOT, .48, low-FOOT, COLUMN, 10 if m.detail else 5, cap=False)
        for i, z in enumerate(rows):
            if m.detail or i % 2 == 0:
                w.panel(L/2, z, L, .24, STEEL, -1.5)
            if m.detail:
                w.panel(L/2, z-.05, L, .1, FRAME, .03)
        if m.detail:
            count = round(L/1.55)
            for j in range(count+1):
                w.panel(.06+(L-.12)*j/count, low, .09, 60.3-low, FRAME, .04)
            for i, (z, top) in enumerate(zip(rows, rows[1:])):
                for j in range(n):
                    a, b = L*(j+(i+j) % 2)/n, L*(j+(i+j+1) % 2)/n
                    m.beam(w.pt(a, z, -1.7), w.pt(b, top, -2.6), .085, STEEL, 3)


def offices(m, w, start=None, end=None, ground=True):
    """Ribbon windows and pink granite spandrels. Bands may start past a glass corner."""
    L = w.length
    w.panel(L/2, FOOT, L, SILL-FOOT, DARK, .02)
    w.panel(L/2, SILL, L, 60.3-SILL, PANE, 0)
    rooms(m, w, 3.1, 2.8, 0, .04)
    if ground:
        n = round(L/6.1)
        for j in range(n):
            s = L*(j+.5)/n
            w.panel(s, 1.5, L/n-1.5, 2.9, LAMP if j % 4 == 1 else DEEP, .08)
    for i, z in enumerate(OFFICE[:-1]):
        a, b = start(i) if start else 0, end(i) if end else L
        if b-a < 1:
            continue
        w.panel((a+b)/2, z-.75, b-a, 1.95, PINK, .13)
        w.panel((a+b)/2, z+.05, b-a, .3, STRIPE, .17)
        if m.detail and (a or b < L):
            c, d = (0, a) if a else (b, L)
            w.panel((c+d)/2, z+.05, d-c, .14, "71818a", .06)
    if m.detail:
        n = round(L/1.55)
        for j in range(1, n):
            w.panel(L*j/n, SILL, .07, 60.3-SILL, "33424c", .05)


def hotel(m, w):
    """Eight open bays with a round column. Balconies fill the upper five floors."""
    L, first, pitch, wide, deep = w.length, 2.7, 7.95, 5.0, 1.7
    split, posts = HOTEL[12], [0]
    for k in range(8):
        a = first+pitch*k
        b, c = a+wide, a+wide/2
        posts += [a, b]
        for u, p, v, q in ((a, 0, a, -deep), (a, -deep, b, -deep), (b, -deep, b, 0)):
            m.quad(w.pt(u, FOOT, p), w.pt(v, FOOT, q), w.pt(v, 60.3, q), w.pt(u, 60.3, p),
                   DEEP if u != v else DARK)
        m.column(*w.xy(c, -.62), FOOT, .52, 60.3-FOOT, COLUMN, 10 if m.detail else 5, cap=False)
        # Bay windows leave the column exposed in a tapering slot.
        for sign in (-1, 1):
            edge, inner, back = c+sign*wide/2, c+sign*1.35, c+sign*.72
            lo, hi = sorted((edge, inner))
            w.panel((lo+hi)/2, SILL, hi-lo, split-SILL, PANE, -.1)
            pair = [(inner, -.1), (back, -deep)]
            if sign > 0:
                pair.reverse()
            (u, p), (v, q) = pair
            m.quad(w.pt(u, SILL, p), w.pt(v, SILL, q), w.pt(v, split, q), w.pt(u, split, p), DEEP)
        for i, (z, top) in enumerate(zip(HOTEL, HOTEL[1:])):
            for sign in (-1, 1):
                if occupied(i, 2*k+(sign > 0)):
                    if i < 12:
                        w.panel(c+sign*1.93, z+.55, 1.1, top-z-.75, LAMP, -.04)
                    else:
                        w.panel(c+sign*1.5, z+.4, 1.5, top-z-.8, LAMP, -deep+.06)
            if i >= 12:
                w.panel(c, z+.3, wide, 1.02, glass("65858f"), -.05)
            if m.detail or i >= 12:
                w.panel(c, z-.14, wide, .3, STRIPE, .03)
            if m.detail and i >= 12:
                m.quad(w.pt(a, z+.16, 0), w.pt(b, z+.16, 0), w.pt(b, z+.16, -deep), w.pt(a, z+.16, -deep), "a99f99")
                m.quad(w.pt(a, z-.14, -deep), w.pt(b, z-.14, -deep), w.pt(b, z-.14, 0), w.pt(a, z-.14, 0), "958b86")
                w.panel(c, z+1.32, wide, .07, STEEL, -.02)
        w.panel(c, SILL-.5, wide, .5, STRIPE, .03)
    posts.append(L)
    for a, b in zip(posts[::2], posts[1::2]):
        w.panel((a+b)/2, FOOT, b-a, SILL-FOOT, DARK, 0)
        w.panel((a+b)/2, SILL, b-a, 60.3-SILL, GRANITE, 0)
        for z in HOTEL[:-1]:
            w.panel((a+b)/2, z-.14, b-a, .3, STRIPE, .05)
    glazed_corner(m, w, L-1.3, 2.4, 9)


def glazed_corner(m, w, s, width, salt):
    for i, (z, top) in enumerate(zip(HOTEL, HOTEL[1:])):
        w.panel(s, z+.3, width, top-z-.55, LAMP if occupied(i, 3, salt) else PANE, .07)


def granite(m, w):
    L = w.length
    w.panel(L/2, FOOT, L, SILL-FOOT, DARK, 0)
    w.panel(L/2, SILL, L, 60.3-SILL, GRANITE, 0)
    for z in HOTEL[:-1]:
        w.panel(L/2, z-.14, L, .3, STRIPE, .05)


def entrance(m, w):
    """Granite portal at the diagonal front, between two open column bays."""
    c = w.length/2
    for sign in (-1, 1):
        s = c+sign*8.3
        w.panel(s, .8, 5.2, 11.2, DEEP, .21)
        m.column(*w.xy(s, .55), -1.2, .82, 13.3, COLUMN, 14 if m.detail else 6)
        w.box(s, 5.1, 5.2, 1.5, .55, STRIPE, .6)
        w.box(s, 12.0, 5.4, 1.5, .6, STRIPE, .6)
        w.box(c+sign*4.75, FOOT, 1.7, 3.1, 15.7, DARK, 1.35)
        w.box(c+sign*4.75, 7.3, 1.8, 3.2, .9, STRIPE, 1.35)
        w.box(c+sign*8.9, FOOT, 6.2, 2.6, 4.6, DARK, 2.5, top=leaf("5f8f50"))
        if m.detail:
            m.light(*w.pt(c+sign*4.75, 1.0, 3.4), 3.6, "ffb978")
    w.box(c, 9.9, 7.8, 3.1, 1.8, DARK, 1.35)
    w.box(c, 11.7, 11.2, 3.1, .85, STRIPE, 1.35)
    w.box(c, 5.1, 7.8, 1.2, 1.3, DARK, .6)
    w.panel(c, 6.4, 7.8, 3.5, PANE, .4)
    w.panel(c, 1.0, 7.8, 4.1, DEEP, .3)
    w.panel(c, 1.0, 4.2, 2.6, LAMP, .4)
    n = 9 if m.detail else 3
    for i in range(n):
        w.box(c, FOOT, 11.2 if i*2 > n else 7.8, 4.6/n, 5.0-2.0*(i+1)/n, "8d7a74", .3+4.6*(i+.5)/n)
    if m.detail:
        for s in (c-3.4, c, c+3.4):
            m.beam(w.pt(s, 1.9, .6), w.pt(s, .0, 4.7), .05, metal("a7adad"), 4)
            m.light(*w.pt(s, 4.7, 1.6), 3.8, "ffd39a", True)


def ridge(m, a, b, width, z, top):
    """A low, double-pitched metal roof light."""
    w = m.wall(a, b)
    L, h = w.length, width/2
    p, q = w.pt(0, top), w.pt(L, top)
    m.quad(w.pt(0, z, h), w.pt(L, z, h), q, p, RIDGE)
    m.quad(w.pt(L, z, -h), w.pt(0, z, -h), p, q, RIDGE)
    m.tri(w.pt(0, z, -h), w.pt(0, z, h), p, SCREEN)
    m.tri(w.pt(L, z, h), w.pt(L, z, -h), q, SCREEN)


def roof(m):
    tilt = -.3037
    main = [(15.6, -48.5), (24.3, -44.6), (37.8, -1.3), (25.5, 2.3), (32.4, 24.4),
            (-22.0, 42.5), (-27.9, 39.5), (-32.9, 23.8), (2.2, -44.1)]
    m.prism(main, RIM, 64.4, SCREEN, ROOF)
    m.prism([(-14.8, -38.6), (2.2, -44.1), (-32.9, 23.8), (-38.3, 6.8)], RIM, 66.8, "a89a92", "cbcbc5")
    m.prism([(-15.2, -14.8), (-9.4, -12.4), (-8.4, -7.0), (-12.2, -1.2), (-17.6, -2.6), (-17.9, -8.6)],
            64.4, 67.8, "a89a92", "b9b9b2")
    # Open plant well at the northeast, with one large cooling tower.
    m.cap([(26.2, 2.2), (37.8, -1.3), (44.4, 20.2), (32.4, 24.2)], RIM+.06, "5b5c5b")
    for a, b in (((37.8, -1.3), (44.4, 20.2)), ((44.4, 20.2), (43.0, 22.6)), ((43.0, 22.6), (32.4, 24.4))):
        w = m.wall(a, b)
        w.box(w.length/2, RIM, w.length, .3, 3.0, SCREEN)
    m.box(33.9, 7.6, RIM+.3, 6.0, 12.4, 5.3, metal("9fb0b0"), tilt, "b9c7c4")
    m.box(39.0, 16.6, RIM+.06, 3.0, 3.0, 2.3, metal("9aa5a5"), tilt)
    for k in (-1, 0, 1):
        x, y = 33.9+k*3.7*.2991, 7.6+k*3.7*.9542
        m.column(x, y, 66.7, 1.55, .35, "3f494c", 14 if m.detail else 6)
        if m.detail:
            m.column(x, y, 67.05, .4, .12, "c9b06a", 8)
    m.box(24.2, -4.9, 64.4, 9.6, 9.8, 5.1, "6a6461", tilt, "77736f")
    if m.detail:
        for k in range(4):
            m.column(20.8+k*1.9, -2.0-k*.6, 69.5, .5, .7, "e3e5e2", 8)
    # Pool terrace behind the San Jacinto parapet.
    m.prism([(17.6, -15.0), (31.4, -19.4), (24.1, -43.0), (22.6, -43.7)][::-1], 64.4, 64.75, "d8ccb6")
    m.box(28.9, -22.4, 64.75, 3.0, 11.6, .1, water("3fa9c4"), tilt)
    parapet = m.wall((23.5, -45.0), (37.8, -1.3))
    parapet.panel(parapet.length/2, 64.4, parapet.length, 1.9, glass("7fa3a8"), .05)
    parapet.panel(parapet.length/2, 66.25, parapet.length, .12, FRAME, .08)
    m.quad((37.0, -4, 66.4), (29.0, -1.6, 67.7), (27.4, -11.6, 66.6), (34.2, -13.2, 67.3), "f0eee6")
    m.quad((37.0, -4, 66.36), (34.2, -13.2, 67.26), (27.4, -11.6, 66.56), (29.0, -1.6, 67.66), "d9d7cf")
    m.tri((28.3, -29.5, 66.4), (22.0, -30.2, 67.1), (24.8, -39.8, 66.5), "f0eee6")
    m.tri((28.3, -29.5, 66.36), (24.8, -39.8, 66.46), (22.0, -30.2, 67.06), "d9d7cf")
    if m.detail:
        for x, y in ((37, -4), (29, -1.6), (27.4, -11.6), (34.2, -13.2), (28.3, -29.5), (22, -30.2), (24.8, -39.8)):
            m.beam((x, y, 64.5), (x, y, 66.8), .07, STEEL, 4)
        for row in range(2):
            for k in range(8):
                x, y = 24.2-row*3.1-k*.48, -18.2+row*.95-k*1.53
                m.box(x, y, 64.8, 1.75, .6, .35, "efe9dc", tilt)
        for k in range(3):
            m.light(27.2-k*1.4, -19-k*4.5, 65.4, 4.5, "9fe6ee")
    # Roof lights beside the diagonal slab and the hotel.
    ridge(m, (-20.6, 14.0), (-11.6, -2.6), 3.8, 64.4, 65.7)
    ridge(m, (-7.4, -12.0), (3.0, -31.2), 3.8, 64.4, 65.7)
    ridge(m, (26.3, 23.0), (21.7, 8.0), 3.8, 64.4, 65.7)
    ridge(m, (17.6, -14.5), (14.2, -25.5), 3.8, 64.4, 65.7)
    m.box(-31.8, -18.6, RIM, 4.6, 5.2, 3.5, metal("8c8f8d"), 1.095, "6f7473")


def build(m):
    outer = [NE1, NE2, N2, NW2, NW1, W0, SW, S1, SE]
    nec, n1, n2, nwc, west, diagonal, south, sec, east = m.walls(outer)
    m.prism(outer, 60.3, RIM, STRIPE, "b7b1a8", bottom=True)
    for w in (nec, n1):
        granite(m, w)
    glazed_corner(m, n1, 8.6, 2.0, 5)
    glazed_corner(m, nec, 1.3, 2.4, 7)
    offices(m, west, start=lambda i: 1.4+1.45*(13-i))
    offices(m, diagonal, ground=False)
    offices(m, south, end=lambda i: south.length-(8.6 if i < 12 else 0) if i < 13 else 0)
    hotel(m, east)
    entrance(m, diagonal)
    back = 5.0
    north = [n2.a, n2.xy(0, -back), cross(n2.xy(0, -back), n2.xy(9, -back), nwc.xy(0, -back), nwc.xy(9, -back)),
             nwc.xy(nwc.length, -back), nwc.b]
    atrium(m, [n2, nwc], [north], SILL)
    atrium(m, [sec], [[sec.a, sec.xy(0, -back), sec.xy(sec.length, -back), sec.b]], .6)
    for w, n in ((n2, 5), (nwc, 1), (sec, 1)):
        for j in range(n):
            m.light(*w.pt(w.length*(j+.5)/n, 4.2, -2.4), 6.5, "ffcf94")
    roof(m)
