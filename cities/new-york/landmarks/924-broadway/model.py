"""924-926 Broadway. Two joined rowhouses behind one dark metal-panel front.

Local +X runs from Broadway to the rear, +Y north along the frontage.
"""
from art import brick, glass, masonry, metal, warm, window

PLACE = dict(name="924 Broadway", at=[-73.9892322, 40.7399455], angle=-29.44,
             view=[-11, 0, 8, 19.7, 47, 138],
             replace=[[0, 0, 24, 8]], detail=46)

PANEL = "363b3f"
PANEL_LIT = "444a4e"
JOINT = "1d2124"
FRAME = "aeb3b2"
BAND = "d3d5d0"
DARK = glass("3f525b")
ROOF = "8b8e8c"
UNIT = "b9bdba"
STEEL = "565c5e"

SW, SE, NE, NW = (-14, -5.77), (17.13, -5.77), (17.13, 5.77), (-17.28, 5.77)
SILLS = [(5.55, 2.62), (9.15, 2.4), (12.55, 2.2)]   # sill and opening height
BAYS = [(.42, 4.92), (6.66, 4.92)]                   # start and width, from the north
SHARES = (.2, .3, .3, .2)
OCCUPIED = {(0, 1, 1), (0, 1, 2), (1, 0, 0), (1, 0, 1), (2, 1, 2), (2, 1, 3)}


def deck(x):
    """The surveyed roof falls about 0.8 m from Broadway to the rear."""
    return 16.72 - .025*(x+15.6)


def shell(m):
    ring = [SW, SE, NE, NW]
    paints = [masonry("8d6a58"), brick("8d6a58"), masonry("8d6a58"), PANEL]
    for (a, b), paint in zip(zip(ring, ring[1:]+ring[:1]), paints):
        m.quad((*a, 0), (*b, 0), (*b, deck(b[0])), (*a, deck(a[0])), paint)
    m.quad(*[(*p, deck(p[0])) for p in ring], ROOF)


def office_windows(m, front):
    for floor, (sill, high) in enumerate(SILLS):
        for bay, (start, width) in enumerate(BAYS):
            mid = start+width/2
            front.panel(mid, sill, width, high, FRAME, .05)
            s = start
            for part, share in enumerate(SHARES):
                w = share*width
                paint = window("65777d") if (floor, bay, part) in OCCUPIED else DARK
                if m.detail:
                    main = high*.76
                    front.panel(s+w/2, sill+.09, w-.13, main-.13, paint, .085)
                    front.panel(s+w/2, sill+main+.05, w-.13, high-main-.13, paint, .085)
                    if part in (0, 3):
                        for k in (1, 2):
                            front.panel(s+w/2, sill+main*k/3, w-.1, .07, FRAME, .115)
                else:
                    front.panel(s+w/2, sill+.09, w-.13, high-.18, paint, .1)
                s += w
            if m.detail:
                front.box(mid, sill-.12, width+.14, .2, .12, FRAME, .08)


def panel_joints(front):
    """Seams of the thin metal cladding, held clear of the openings."""
    top = 16.4
    rows = [4.45]
    for sill, high in SILLS:
        rows += [sill-.16, sill+high+.04]
    rows += [15.65]
    for z in rows:
        front.panel(6, z, 11.94, .035, JOINT, .025)
    for s in (.38, 5.4, 6.0, 6.62, 11.62):
        front.panel(s, 4.4, .035, top-4.4, JOINT, .028)
    solid = [(4.45, 5.39), (8.21, 8.99), (11.59, 12.39), (14.79, top)]
    for start, width in BAYS:
        for k in (1, 2):
            for low, high in solid:
                front.panel(start+width*k/3, low, .035, high-low, JOINT, .028)
    front.panel(9.12, 14.83, 1.55, .78, PANEL_LIT, .02)


def fire_escape(m, front):
    """Solid-fronted landings across 926, joined by steep open stairs."""
    mid, width = 2.86, 5.3
    for i, (sill, _) in enumerate(SILLS):
        z = sill-.32
        front.box(mid, z, width, 1.02, .09, STEEL, .56)
        front.box(mid, z+.04, width, .07, 1.08, PANEL_LIT, 1.07)
        for s in (mid-width/2, mid+width/2):
            front.box(s, z+.04, .06, 1.0, 1.08, PANEL, .56)
        if not m.detail:
            continue
        for s in (.7, 2.86, 5.0):
            m.beam(front.pt(s, z-.55, .06), front.pt(s, z, .95), .035, STEEL, 4)
        if i == 2:
            continue
        # Flight up to the next landing, just inside the solid front.
        top = SILLS[i+1][0]-.32
        for out in (.42, .92):
            m.beam(front.pt(4.75, z+.09, out), front.pt(1.35, top, out), .045, STEEL, 4)
            m.beam(front.pt(4.75, z+.95, out), front.pt(1.75, top+.5, out), .025, STEEL, 4)
        for k in range(1, 12):
            t = k/12
            front.box(4.75-3.4*t, z+.09+(top-z-.09)*t, .24, .5, .035, STEEL, .67)
    if m.detail:
        # Counterbalanced drop stair, folded up above the shop.
        for out in (.45, .95):
            m.beam(front.pt(.5, 4.35, out), front.pt(6.35, 4.98, out), .06, STEEL, 4)


def storefront(m, front):
    front.panel(6, .02, 11.96, 4.3, "777d7d", .03)
    front.box(6, 4.28, 12, .16, .12, FRAME, .06)
    # Blank fascia. No tenant lettering.
    front.box(5.08, 3.18, 9.75, .16, .8, "4b5255", .1)
    panes = [(1.98, 3.4, warm("69767a")), (4.4, 1.05, DARK),
             (6.66, 3.03, warm("69767a")), (8.94, 1.52, DARK)]
    for s, w, paint in panes:
        low = .12 if s == 4.4 else .72
        front.panel(s, low, w, 3.05-low, paint, .09)
        if m.detail:
            for edge in (s-w/2, s+w/2):
                front.box(edge, low, .08, .1, 3.05-low, FRAME, .1)
            front.panel(s, 2.42, w, .06, FRAME, .125)
            if w > 2:
                n = round(w/1.5)
                for k in range(1, n):
                    front.panel(s-w/2+w*k/n, low, .06, 3.05-low, FRAME, .12)
    # Upstairs lobby door at the south end, below a small hood.
    front.panel(10.95, .1, 1.5, 3.0, "23282b", .07)
    front.panel(10.72, .16, .88, 2.3, warm("7b7f78"), .1)
    front.panel(11.44, .16, .42, 2.3, DARK, .1)
    front.panel(10.95, 2.56, 1.36, .42, DARK, .1)
    front.box(10.95, 3.18, 1.72, .5, .5, PANEL, .25)
    if m.detail:
        front.box(11.18, .16, .07, .08, 2.3, FRAME, .11)
        m.light(*front.pt(3, 2.7, .7), 5, "ffd29a")
        m.light(*front.pt(8.5, 2.7, .7), 5, "ffd29a")


def rooftop(m):
    # Party edges and the thin light band over Broadway.
    for y in (-5.62, 5.62):
        x0 = -13.9 if y < 0 else -17.1
        a, b = (x0, y), (17.0, y)
        ring = [(x0, y-.14), (17.0, y-.14), (17.0, y+.14), (x0, y+.14)]
        low = [(*p, deck(p[0])) for p in ring]
        high = [(x, q, z+.24) for x, q, z in low]
        for i in range(4):
            j = (i+1) % 4
            m.quad(low[i], low[j], high[j], high[i], "777b79")
        m.quad(*high, "a5a8a4")
    m.box(16.98, 0, deck(17), .28, 11.0, .24, "777b79", top="a5a8a4", bottom=False)

    # Stair and lift bulkhead along the south party wall.
    m.box(-1.5, -4.62, 16.2, 8.5, 1.9, 2.72, "9a8373", top="a9aaa5", bottom=False)
    m.box(-2.6, -3.35, 16.2, 2.2, .64, 2.55, "9a8373", top="a9aaa5", bottom=False)
    m.box(1.6, -3.35, 16.2, 1.6, .64, 2.35, "9a8373", top="a9aaa5", bottom=False)

    # Three packaged units on steel, surveyed near 19.2 m.
    for x, y, w, d, top in [(4.2, 3.2, 1.85, 2.4, 19.2), (5.65, .45, 2.05, 2.0, 19.25),
                            (7.75, 4.3, 1.9, 1.9, 19.3)]:
        base = deck(x)
        m.box(x, y, base+.85, w, d, top-base-.85, UNIT, top="cfd2ce")
        for sx in (-1, 1):
            for sy in (-1, 1):
                if m.detail:
                    m.box(x+sx*(w/2-.12), y+sy*(d/2-.12), base-.02, .1, .1, .88, STEEL, top=False, bottom=False)
        if m.detail:
            m.column(x, y, top, .62, .1, STEEL, 14, cap="3c4244")
            for k in range(4):
                m.box(x, y, base+1.15+k*.38, w+.05, d+.05, .06, "8e9492")
        else:
            m.box(x, y, base-.02, w*.7, d*.7, .88, STEEL, top=False, bottom=False)

    # Low cooling unit from the city's equipment survey.
    m.box(10.9, -3.05, deck(10.9), 2.1, 1.5, 1.22, UNIT, top="cfd2ce", bottom=False)
    # Service run crossing the roof between the units and the south wall.
    m.box(7.9, -.7, deck(7.9)+.18, .28, 6.4, .26, "a7aca9")
    if m.detail:
        m.column(10.9, -3.05, deck(10.9)+1.22, .55, .08, STEEL, 14, cap="3c4244")
        m.box(6.8, 2.6, deck(6.8)+.5, .5, 1.8, .5, "a7aca9")
        for y in (-3.4, -1.4, .8):
            m.box(7.9, y, deck(7.9)-.02, .5, .12, .22, STEEL)
        for x, y in [(-10.5, 2.8), (-6.2, -1.0), (1.2, 3.9), (13.8, 2.2)]:
            m.column(x, y, deck(x)-.02, .12, .62, STEEL, 8)
        for x in (-9.5, -3, 3.4, 13):
            ring = [(x-.07, -5.4), (x+.07, -5.4), (x+.07, 5.4), (x-.07, 5.4)]
            if x in (-3, 3.4):
                ring = [(px, max(py, -2.9)) for px, py in ring]
            m.quad(*[(*p, deck(p[0])+.06) for p in ring], "7d807e")


def build(m):
    front = m.wall(NW, SW)
    shell(m)
    office_windows(m, front)
    storefront(m, front)
    fire_escape(m, front)
    rooftop(m)
    front.box(6, 16.42, 12.1, .3, .46, BAND, .02)
    if m.detail:
        panel_joints(front)
