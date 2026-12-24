"""505 Ninth Street: a precast office block that breaks down along 8th Street.

Hartman-Cox wrapped an atrium in ten storeys of cream precast, then gave the
E Street corner a six-storey brick house and 8th Street a silver glass front.
"""
from math import hypot
from zlib import crc32
from art import (rectangle, edges, ashlar, brick, glass, metal, warm,
                 pavers, clear_glass)

PLACE = dict(
    name="505 Ninth Street",
    at=[-77.0234741, 38.8965048],
    angle=0,
    group="building",
    detail=62,
    replace=[[0, 0, 4, 4]],
    anchor=[0, 0, 41],
    view=[2, -2, 15, 18.45, 55, -42],
)

CAST = "e4d6bc"
TRIM = "efe4cd"
SHADE = "cdbd9f"
STONE = ashlar("ddceb2")
TAN = brick("c9ac86")
SAND = "dcc6a2"
SILVER = "98a1ab"
PALE = "b3bbc3"     # painted metal, kept matt so it stays quiet at night
FRAME = "55605f"
GRAVEL = "cbb791"
GREY = metal("8f979c")
PANES = [glass("3f5558"), glass("4a6262"), glass("374b50")]
SHOP = [glass("4d6b68"), glass("41595a"), glass("587a74")]
ROOMS = [warm("5d6660"), warm("667068")]

BASE = -2.5     # below the pavement, so sloping kerbs never show a gap
ARCADE = 6.9    # two storeys of shops and lobby
STOREY = 3.5    # eight more reach the surveyed 34.89 m roof
ROOF = 34.89


def level(k):
    """Floor height of storey k. The third storey sits on the arcade."""
    return ARCADE+(k-3)*STOREY


def pane(tag, k, i, dark=PANES, odds=17):
    """The same rooms are occupied at both detail levels."""
    h = crc32(f"{tag}/{k}/{i}".encode())
    return ROOMS[h//256 % 2] if h % 100 < odds else dark[h//4096 % len(dark)]


def inset(ring, d):
    """Offset a counterclockwise outline inward by d."""
    out = []
    n = len(ring)
    for i in range(n):
        (ax, ay), (bx, by), (cx, cy) = ring[i-1], ring[i], ring[(i+1) % n]
        u, v = hypot(bx-ax, by-ay), hypot(cx-bx, cy-by)
        p, q = ((ay-by)/u, (bx-ax)/u), ((by-cy)/v, (cx-bx)/v)
        k = d/(1+p[0]*q[0]+p[1]*q[1])
        out.append((bx+k*(p[0]+q[0]), by+k*(p[1]+q[1])))
    return out


def parapet(m, ring, z, top, paint, t=.38, cap=TRIM):
    """An upstand with a visible coping and inner face."""
    inner = inset(ring, t)
    m.sides(ring, z, ring, top, paint)
    m.sides(inner[::-1], z, inner[::-1], top, paint)
    for (a, b), (c, d) in zip(edges(ring), edges(inner)):
        m.quad((*a, top), (*b, top), (*d, top), (*c, top), cap)


def windows(m, w, tag, floors, n, a=0, b=None, *, width=1.72, sill=.72,
            height=2.2, dark=PANES, trim=TRIM, out=.05, pair=False):
    b = w.length if b is None else b
    step = (b-a)/n
    for k in floors:
        z = level(k)+sill
        for i in range(n):
            s = a+step*(i+.5)
            for j in ((-1, 1) if pair else (0,)):
                x = s+j*(width/2+.17)
                w.panel(x, z, width, height, pane(tag, k, 3*i+j, dark), out)
                if m.detail and pair:
                    w.panel(x, z+height*.72, width, .08, trim, out+.03)
            if not m.detail:
                continue
            span = 2*width+.7 if pair else width+.34
            w.box(s, z-.2, span, .24, .2, trim, out+.05)
            if pair:
                w.panel(s, z+height, span, .32, trim, out+.03)
            else:
                w.panel(s, z, .09, height, FRAME, out+.03)
                w.panel(s, z+.5, width, .07, FRAME, out+.04)


def shops(m, w, tag, n, a, b, *, width, z=.2, top=5.9, odds=34, trim=GREY):
    step = (b-a)/n
    for i in range(n):
        s = a+step*(i+.5)
        w.panel(s, z, width, 3.1, pane(tag, 1, i, SHOP, odds), .05)
        w.panel(s, z+3.75, width, top-z-3.75, pane(tag, 2, i, PANES, 18), .05)
        if m.detail:
            w.box(s, z+3.1, width, .22, .65, trim, .06)
            w.panel(s, z, .1, top-z, trim, .09)


def order(m, w, tag, n):
    """Eight-storey classical front: arcade, attic row, giant piers, loggia."""
    c, step = w.length/2, w.length/n
    for i in range(n+1):
        edge = i in (0, n)
        s = min(max(i*step, .62), w.length-.62)
        w.box(s, BASE, 1.24 if edge else .95, .88, 6.4-BASE, STONE, -.46)
        if m.detail:
            w.box(s, 5.8, 1.34 if edge else 1.17, .98, .34, TRIM, -.43)
            w.box(s, BASE, 1.32 if edge else 1.07, .96, .5-BASE, "aaa294", -.44)
        # Paired-storey piers with little capitals above and below the belt.
        wide = 1.24 if edge else .74
        w.box(s, 10.95, wide, .4, (24.15 if m.detail else 26.8)-10.95, TRIM, .16)
        if m.detail:
            w.box(s, 24.75, wide+.1, .42, 2.0, TRIM, .17)
            for z in (16.65, 23.6):
                w.box(s, z, wide+.22, .56, .3, TRIM, .2)
    windows(m, w, tag, [3], n, sill=.75, height=2.3)
    windows(m, w, tag, [4, 5, 6, 7], n, sill=.78, height=2.32)
    for i in range(n):          # the open loggia reads as deep shadow
        w.panel(step*(i+.5), 24.85, step-.8, 1.85,
                pane(tag, 8, i, [glass("2c393c")], 13), .05)
    for z, h, d in ((6.35, .5, .3), (10.3, .55, .42), (17.35, .42, .5),
                    (24.2, .5, .56), (26.8, .4, .7), (27.2, .5, 1.25)):
        if not m.detail and d < .55 and z > 7:
            continue
        w.box(c, z, w.length+d, d, h, TRIM, d*.35)


def precast(m):
    main = [(-30.1, -25.6), (10.6, -25.6), (10.6, 26.9), (-16.9, 27.5),
            (-29.4, 27.8), (-30.1, 27.8)]
    m.prism(main, BASE, ROOF, CAST, GRAVEL)
    parapet(m, main, ROOF, 35.95, CAST)
    south, east, n1, n2, _, west = m.walls(main)

    # The giant order wraps 9th and E Streets, standing clear of the shops.
    shell = [(-31, -27.2), (4.7, -27.2), (4.7, -25.5), (-30.0, -25.5),
             (-30.0, 26.1), (-31, 26.1)]
    m.prism(shell, 6.4, 27.65, CAST, TRIM, bottom=True)
    faces = m.walls(shell)
    order(m, faces[0], "E", 12)
    order(m, faces[5], "9", 18)
    shops(m, south, "shopE", 12, -.9, 34.8, width=2.0)
    shops(m, west, "shop9", 18, 1.7, 55.0, width=2.0)

    # Quiet square windows above the cornice, and down the recessed link.
    windows(m, south, "E", [9, 10], 14, .3, 41.0)
    windows(m, south, "Elink", range(3, 9), 2, 34.8, 40.7)
    shops(m, south, "link", 2, 34.8, 40.7, width=2.0)
    windows(m, west, "9", [9, 10], 18, .3, 53.1)
    windows(m, east, "8s", range(7, 9), 4, .3, 11.2, width=2.0)
    windows(m, east, "8s", [9, 10], 7, .3, 21.8, width=2.0)
    windows(m, east, "8n", [9, 10], 7, 31.3, 52.2, width=2.0)
    windows(m, n1, "N", [9, 10], 9, .4, 27.1)
    windows(m, n2, "N2", [8, 9, 10], 4, .3, 12.2)
    for w in (south, east, n1, n2, west):
        for z in (31.05, 34.25) if m.detail else (34.25,):
            w.box(w.length/2, z, w.length, .22, .28, TRIM, .06)
        n = round(w.length/2.93)
        if m.detail:
            for i in range(n+1):    # rhythm of blocks along the coping
                s = min(max(i*w.length/n, .3), w.length-.3)
                w.box(s, 34.5, .5, .5, 1.6, TRIM, -.1)
    # Glazed end of the atrium in the middle of the 8th Street side.
    east.panel(26.55, 28.5, 8.3, 7.4, glass("5f8fae"), .14)
    if m.detail:
        for i in range(6):
            east.panel(22.4+i*1.66, 28.5, .1, 7.4, PALE, .19)
        for z in (30.6, 33.2):
            east.panel(26.55, z, 8.3, .1, PALE, .2)


def corner(m):
    """Six-storey tan brick house on the corner of 8th and E."""
    plan = [(11.5, -27), (31.15, -27), (31.15, -14.5), (11.5, -14.5)]
    m.prism(plan, BASE, 20.9, TAN, GRAVEL)
    # The garden runs on north without a break, so only the streets get an upstand.
    m.prism([(11.5, -27), (31.15, -27), (31.15, -14.5), (30.7, -14.5),
             (30.7, -26.55), (11.5, -26.55)], 20.9, 21.7, TAN, SAND)
    m.box(11, -20, BASE, 1.2, 11.2, 20.9-BASE, CAST, top=GRAVEL)
    for w, n, tag in zip(m.walls(plan), (5, 3), ("cE", "c8")):
        c, step = w.length/2, (w.length-1.5)/n
        for i in range(n):
            s = .75+step*(i+.5)
            w.panel(s, .25, 2.55, 2.85, pane(tag, 1, i, SHOP, 34), .05)
            if m.detail:
                w.panel(s, 3.1, 2.75, .9, SAND, .07)
                w.panel(s, .25, .1, 2.85, SAND, .08)
        windows(m, w, tag, [2], n, .75, w.length-.75, width=1.08, sill=.7,
                height=2.1, trim=SAND, pair=True)
        windows(m, w, tag, [3, 4, 5, 6], n, .75, w.length-.75, width=1.0,
                sill=.75, height=2.2, trim=SAND, pair=True)
        for i in range(n+1):
            s = min(max(.75+step*i, .5), w.length-.5)
            w.box(s, BASE, 1.0, .3, 20.3-BASE, TAN, .1)
        w.box(c, BASE, w.length+.2, .4, .3-BASE, "aaa294", .14)
        for z, h, d in ((6.75, .36, .5), (10.45, .17, .42), (13.95, .17, .42),
                        (17.45, .17, .42), (20.45, .35, .62), (20.8, .42, 1.1)):
            if h < .2 and not m.detail:
                continue
            w.box(c, z, w.length+d*.8, d, h, SAND, d*.32)
        if m.detail:
            for i in range(round(w.length/.62)):
                w.box(.3+i*.62, 20.2, .28, .34, .26, SAND, .36)
            for z in (1.4, 2.4, 3.4, 4.4, 5.4):   # rusticated base
                for i in range(n+1):
                    s = min(max(.75+step*i, .5), w.length-.5)
                    w.panel(s, z, 1.0, .07, "a98f6d", .27)


def eighth(m):
    """Silver curtain wall, its set-back top floor and a slim precast end."""
    m.box(19.55, 6.05, BASE, 18.3, 41.1, 20.6-BASE, CAST, top=GRAVEL)
    back = m.wall((28.7, -14.5), (28.7, 15.5))
    n, step = 9, 30/9
    m.box(29.85, .5, 6.4, 2.3, 30, 11.0, SILVER, top=GRAVEL)
    front = m.wall((31, -14.5), (31, 15.5))
    for i in range(n):
        s = step*(i+.5)
        back.panel(s, .2, step-.25, 3.2, pane("lob", 1, i, SHOP, 48), .05)
        back.panel(s, 3.75, step-.25, 2.45, pane("lob", 2, i, SHOP, 30), .05)
        for j in (-1, 1):
            for k in (3, 4, 5):
                front.panel(s+j*.8, level(k)+.75, 1.5, 2.05,
                            pane("8", k, 2*i+j, SHOP, 21), .05)
            back.panel(s+j*.8, level(6)+.6, 1.5, 2.1,
                       pane("8", 6, 2*i+j, SHOP, 15), .05)
    for k in (3, 4, 5, 6):
        front.box(15, level(k)-.32, 30, .42, .16, GREY, .2)
        if m.detail:
            front.panel(15, level(k)+.3, 30, .08, GREY, .06)
            if k < 6:
                front.panel(15, level(k)+3.0, 30, .07, GREY, .06)
    front.box(15, 18.05, 30, .3, .14, PALE, -.05)
    for i in range(n+1):
        s = min(max(i*step, .12), 29.88)
        front.box(s, 6.4, .22, .5, 11.9, PALE, .16)
        if m.detail:
            back.box(s, 17.4, .18, .3, 3.3, PALE, .1)
    for i in (0, 3, 6, 9):
        s = min(max(i*step, .6), 29.4)
        m.column(*back.xy(s, 1.5), BASE, .48, 6.4-BASE, PALE, 14 if m.detail else 6, cap=False)

    # Precast bays beside the brick neighbour.
    m.box(29.85, 21, BASE, 2.5, 11, 20.1-BASE, CAST, top=GRAVEL)
    end = m.wall((31.1, 15.5), (31.1, 26.5))
    for i in range(4):
        s = .4+2.55*(i+.5)
        end.panel(s, .3, 1.4, 4.6, "4d5350", .05)
        if m.detail:
            for z in (1.1, 1.9, 2.7, 3.5, 4.3):
                end.panel(s, z, 1.4, .1, SHADE, .08)
    windows(m, end, "8p", [3, 4, 5], 4, .4, 10.6, width=1.35, sill=.65, height=2.25)
    for i in range(5):
        end.box(.4+2.55*i, 6.9, .72, .36, 10.2, TRIM, .14)
    for z, h, d in ((6.4, .45, .4), (17.1, .5, .9), (19.7, .45, .5)):
        end.box(5.5, z, 11, d, h, TRIM, d*.32)


def terraces(m):
    # Eight-storey middle step.
    plan = [(10.4, -14.4), (17.6, -14.4), (17.6, 26.6), (10.4, 26.6)]
    m.prism(plan, 20.6, 27.65, CAST, GRAVEL)
    parapet(m, plan, 27.65, 28.45, CAST, .34)
    s, e, n, _ = m.walls(plan)
    windows(m, s, "t", [7, 8], 2, .4, 6.9)
    windows(m, e, "t", [7, 8], 14, .4, 40.6, width=1.9)
    windows(m, n, "t", [8], 2, .4, 6.9)
    for w in (s, e, n):
        w.box(w.length/2, 27.3, w.length+.2, .3, .3, TRIM, .1)
    # Long paved garden along 8th Street, then the lawn over the corner house.
    deck = [(17.6, -14.5), (12.6, -14.5), (12.6, -25.4), (28.1, -25.4), (28.1, 26.0), (17.6, 26.0)]
    m.cap(deck, 21.0, pavers("8b7d74"))
    m.sides(deck, 20.5, deck, 21.0, SHADE)
    m.box(28.35, 6, 20.6, .16, 40.6, 1.25, clear_glass("9fb9bd"))
    m.box(19.6, -19.7, 21.0, 8.8, 6.6, .12, "5c7449")
    m.box(27.3, 1.8, 21.0, 1.0, 22, .5, SHADE, top="667a50")
    m.box(14.2, 11.8, 27.65, 4.4, 12, .1, pavers("bd8f6c"))
    if m.detail:
        for x, y in ((22, 14), (21.4, -10)):
            m.box(x, y, 21, 1.1, 2.1, .55, "e9e6dd")
            for dx, dy, w, d in ((-1.6, 0, .8, 2.1), (1.6, 0, .8, 2.1), (0, 2, 2.2, .8), (0, -2, 2.2, .8)):
                m.box(x+dx, y+dy, 21, w, d, .6, "4a5560")
        for x, y in ((13.4, 9), (15.2, 13), (13.6, 16)):
            m.box(x, y, 27.75, 1.2, 1.2, .7, "ded8cc")
        for x, y, r in ((15.8, -3, 1.6), (12, -4.5, 1.2), (16, -6, .9)):
            m.box(x, y, 27.65, r, r, 1.1, GREY)
    # Services at the north end of the garden sit in an open steel frame.
    for x, y in ((20.6, 22), (24, 20.8), (22.8, 23.2)):
        m.box(x, y, 21, 2.2, 1.3, 1.5, "dfe2e0")
    if m.detail:
        for x in (18.9, 25.7):
            m.box(x, 21.9, 23.2, .14, 6, .14, "e8eae7")
        for y in (18.9, 20.9, 22.9, 24.9):
            m.box(22.3, y, 23.2, 6.8, .14, .14, "e8eae7")
            for x in (18.9, 25.7):
                m.box(x, y, 21, .14, .14, 2.2, "e8eae7")


def rooftop(m):
    # Plant rooms make a C around the glazed atrium.
    pent = [(-21.7, -15.2), (-4.2, -15.2), (-4.2, -8), (-10.3, -8),
            (-10.3, 5.2), (-4.2, 5.2), (-4.2, 20.5), (-21.7, 20.5)]
    m.prism(pent, ROOF, 39.3, "d9ccb4", GRAVEL)
    for w in m.walls(pent):
        w.box(w.length/2, 39.1, w.length+.2, .24, .4, TRIM, .02)
    m.box(-15, -14, 39.32, 7.8, 1.9, .06, "3d4346")
    m.box(-22.9, -5, ROOF, 2.4, 20, 1.9, SHADE, top="d8d1c2")
    m.column(-24.1, -.3, ROOF, 1.9, 2.3, SHADE, 16 if m.detail else 8, cap="55595a")
    # Cooling towers sit down inside the tallest, surveyed screen.
    yard = rectangle(.4, 12.85, 9.2, 15.3)
    parapet(m, yard, ROOF, 40.9, "c9c5bb", .4, PALE)
    m.cap(inset(yard, .4), 36.6, "5c5f5f")
    m.box(.9, 12.4, 36.6, 6.2, 6.4, 3.0, metal("b4babb"))
    for x in (-.7, 2.5):
        m.column(x, 12.4, 39.6, 1.45, .35, "d5d9d8", 18 if m.detail else 8, cap="2f3639")
        if m.detail:
            for a in (0, 1.05, 2.09):
                m.box(x, 12.4, 39.97, 2.6, .24, .05, "c9cecd", a)
    # Atrium: a shallow glass gable, ridge running north to south.
    x0, x1, y0, y1, eave, top, xm = -10.2, 9.4, -8, 5.2, 38.4, 40.0, -.4
    aqua = glass("6f9fbd")
    box = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    m.prism(box, ROOF, eave, aqua, cap=False)
    m.quad((x0, y0, eave), (xm, y0, top), (xm, y1, top), (x0, y1, eave), glass("82acc4"))
    m.quad((xm, y0, top), (x1, y0, eave), (x1, y1, eave), (xm, y1, top), aqua)
    # Counterclockwise from outside on both gables.
    m.tri((x0, y0, eave), (x1, y0, eave), (xm, y0, top), aqua)
    m.tri((x1, y1, eave), (x0, y1, eave), (xm, y1, top), aqua)
    m.beam((xm, y0, top), (xm, y1, top), .13, PALE, 4)
    for i in range(0, 9, 1 if m.detail else 2):
        y = y0+(y1-y0)*i/8
        m.beam((x0, y, eave), (xm, y, top), .085, PALE, 4)
        m.beam((xm, y, top), (x1, y, eave), .085, PALE, 4)
    if m.detail:
        for w in m.walls(box)[:2]:
            k = round(w.length/1.65)
            for i in range(k+1):
                w.panel(.06+(w.length-.12)*i/k, ROOF, .1, eave-ROOF, PALE, .05)
            w.panel(w.length/2, 36.7, w.length, .1, PALE, .06)
    # Five condensers, and the roof terrace at 9th and E.
    for i in range(5):
        m.box(-2.7+2.0*i, -10.2, ROOF, 1.3, 2.5, 1.5, "c4c8c7")
    m.box(-19.6, -20, ROOF, 20.6, 8.4, .14, pavers("cfc9bd"))
    if m.detail:
        for x, y, w, d in ((-19.6, -24.2, 20.6, .08), (-9.3, -20, .08, 8.4), (-29.9, -20, .08, 8.4)):
            m.box(x, y, 35.03, w, d, 1.1, clear_glass("9fb9bd"))
        for i in range(4):
            m.column(-22.9+2.4*i, -20, 35.03, .75, .72, "7a5545", 10)
        for x in (-28, -25.2, -13.3, -10.4):
            m.box(x, -20, 35.03, .9, 2.4, .65, "6d6461")
        for x, y in ((-19, 23), (-26, 10), (2, 23), (3.5, 22)):
            m.column(x, y, ROOF, .3, .9, "e6e4dc", 8)


def entrances(m):
    # Survey bumps on each frontage are the three thin entrance canopies.
    for x, y, w, d, z in ((-32.3, -.65, 2.6, 8.1, 4.9), (32.05, -.5, 2.1, 7.6, 4.3),
                          (21.4, -28.1, 4.0, 2.2, 3.5)):
        m.box(x, y, z, w, d, .3, metal("727c7e"), top=glass("8fb0b4"))
        m.light(x, y, z-.25, 5.5, "ffd9a0")


def build(m):
    precast(m)
    corner(m)
    eighth(m)
    terraces(m)
    rooftop(m)
    entrances(m)
