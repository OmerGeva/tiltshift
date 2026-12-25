"""Red metal grid over a glazed-brick arcade at Livingston Street and Hanover Place."""
from art import brick, glass, metal, pavers, rectangle, warm, window

PLACE = dict(name="Hanover House", at=[-73.9821957, 40.6885736], angle=-27.0,
             group="tower", order=139, detail=84, view=[-3, -2, 50, 18.15, 56, 92],
             anchor=[-3, -2, 111], replace=[[0, 0, 9, 9]])

# Survey outline, turned to the street grid. +X follows Livingston Street east.
SITE = [(-23.9, -17.6), (25.9, -17.5), (25.9, 5.85), (19.9, 5.8), (20.1, 18.4), (-24.1, 18.5)]
# A broad western wing around a longer, narrower slab.
TOWER = [(-22.4, -13.9), (-3, -13.9), (-3, -10.9), (16, -10.9),
         (16, 5), (-3, 5), (-3, 8), (-22.4, 8)]
CROWN = [(-18.4, -10.9), (16, -10.9), (16, 5), (-18.4, 5)]
BAYS = [5, 1, 5, 4, 5, 1, 5, 6]
DECK, ROOF, TOP = 7.9, 100.6, 104.5
FLOORS = 32
H = (ROOF-DECK)/FLOORS

RED, DARK, EDGE = metal("9d4338"), metal("7f352f"), metal("b45243")
BRICK, GREY = brick("6f4035"), metal("a5a7a8")
PANE, RAIL = glass("66889a"), metal("4a4245")
ROOMS = [warm("8f8372"), window("87857b"), warm("857a6a")]


def ring(m, plan, z, h, paint, out=.0, depth=.25):
    for w in m.walls(plan):
        w.box(w.length/2, z, w.length+depth, depth, h, paint, out)


def tower(m):
    m.prism(TOWER, DECK, ROOF, PANE, pavers("8b8480"))
    for side, (w, n) in enumerate(zip(m.walls(TOWER), BAYS)):
        step = w.length/n
        # Solid panels narrow toward the sky. The top six floors are nearly all glass.
        for low, high, share in ((0, 7, .48), (7, 14, .40), (14, 20, .32), (20, 26, .24), (26, 32, .09)):
            z, h = DECK+low*H, (high-low)*H
            for j in range(n):
                part = share
                if n > 1 and j in (0, n-1):
                    part *= .45            # corner rooms have the widest glazing
                if side == 3 and low < 20:
                    part = .72             # blank side toward the neighboring tower
                left = j*step if j else step*(1-part)
                if j == n-1:
                    left = j*step
                w.panel(left+step*part/2, z, step*part, h, RED if low < 14 else EDGE, .10)
                if m.detail and n > 1:
                    a, b = (j*step, (j+1)*step-step*part) if j == 0 else (left+step*part, (j+1)*step)
                    w.panel(a+(b-a)*.36, z, .09, h, RAIL, .065)
        for f in range(FLOORS):
            z = DECK+f*H
            pair = f >= 26
            thick = (.74 if f < 14 else .56 if f < 26 else .34)
            if not pair or f % 2 == 0:
                w.panel(w.length/2, z, w.length, thick, DARK if f < 14 else RED, .14)
                if m.detail:
                    w.box(w.length/2, z+thick-.12, w.length+.3, .34, .15, EDGE, .13)
            elif m.detail:
                w.panel(w.length/2, z, w.length, .12, RAIL, .065)
            # Occupied rooms use the same positions in the close and distant meshes.
            for j in range(n):
                key = (f*37+j*53+side*71+f*j*11) % 101
                if key < 20 and not (side == 3 and f < 20):
                    w.panel((j+.5)*step, z+thick, step*.93, H-thick, ROOMS[key % 3], .035)
        if m.detail:
            for j in range(n+1):
                w.box(min(max(.07, j*step), w.length-.07), DECK, .14, .34, ROOF-DECK, EDGE, .13)
    ring(m, TOWER, ROOF, .42, EDGE, -.02, .32)
    if m.detail:
        ring(m, TOWER, ROOF+1.05, .07, GREY, -.05, .07)


def podium(m):
    m.prism(SITE, -2.5, DECK, BRICK, pavers("9a928b"))
    faces = m.walls(SITE)
    shop = [warm("b39265"), warm("9f8058"), glass("5a6569"), warm("aa8a60")]
    for side, n in ((0, 7), (5, 5)):
        w = faces[side]
        step = w.length/n
        for j in range(n):
            s = (j+.5)*step
            w.arch(s, .2, 6.25, 6.65, RED, .06, 12 if m.detail else 6)
            w.arch(s, .55, 5.55, 5.95, shop[(j*3+side) % 4], .11, 12 if m.detail else 6)
            if m.detail:
                for x in (-1.35, 1.35):
                    w.panel(s+x, .55, .10, 5.25, RAIL, .16)
                w.panel(s, 3.35, 5.5, .13, RAIL, .17)
                w.box(s, 0, 5.6, .24, .55, "4c4341", .12)
                m.light(*w.xy(s, 1.6), .6, 3.6, "ffc27e")
        if side == 5:
            # Residential entrance below a plain canopy. No lettering.
            s = 1.5*step
            w.box(s, 3.15, 5.4, 2.1, .4, metal("3e3a3b"), 1.05)
            if m.detail:
                w.panel(s, .55, 2.1, 2.5, glass("33424a"), .20)
    ring(m, SITE, DECK, .38, brick("80503f"), -.17, .34)
    if m.detail:
        ring(m, SITE, DECK+1.12, .07, RAIL, -.2, .07)
        for w in faces:
            n = max(2, round(w.length/2.1))
            for j in range(n):
                w.panel((j+.5)*w.length/n, DECK+.38, .08, .78, RAIL, -.2)
    # Planted terrace, with the main garden on the quieter north side.
    green = "5f7d4d"
    for x, y, a, b in ((-1, 16.6, 34, 1.7), (18, -15.6, 13, 1.6), (6, -15.7, 7, 1.4), (-14, -16.2, 15, 1)):
        m.box(x, y, DECK, a, b, .72, green, bottom=False)
    m.box(4, 11.4, DECK, 15, 4.4, .12, "6f8c55", bottom=False)
    for x, y, h in ((-15, 15.8, 3.4), (-7, 16.4, 3.8), (2, 16, 3.3), (11, 16.3, 3.7),
                    (14, -15.3, 3.1), (22, -14.9, 3.5)):
        m.tree(x, y, DECK+.3, h, "maple")
    if m.detail:
        for x in (-16, -12, -8):
            m.box(x, 12.3, DECK, 2.4, .8, .45, "b89a77", bottom=False)
            m.box(x, 10.7, DECK, 1.1, 1.1, .4, "d3c7b4", bottom=False)


def roof(m):
    m.prism(CROWN, ROOF, TOP, PANE, pavers("918881"))
    for side, (w, n) in enumerate(zip(m.walls(CROWN), (9, 4, 9, 4))):
        step = w.length/n
        w.panel(w.length/2, TOP-.5, w.length, .5, EDGE, .14)
        for j in range(n+1):
            w.panel(min(max(.18, j*step), w.length-.18), ROOF, .36, TOP-ROOF, RED, .10)
        for j in range(n):
            if (j*5+side*3) % 7 == 1:
                w.panel((j+.5)*step, ROOF+.45, step*.86, TOP-ROOF-.95, ROOMS[j % 3], .035)
    ring(m, CROWN, TOP, .45, EDGE, -.02, .3)
    if m.detail:
        ring(m, CROWN, TOP+1.05, .07, GREY, -.05, .07)
    # Lift house, with ducts on its lid.
    m.box(-7, -.8, TOP, 8.6, 7.4, 6.5, GREY, top="77736f", bottom=False)
    if m.detail:
        for w in m.walls(rectangle(-7, -.8, 8.6, 7.4)):
            for j in range(1, 5):
                w.panel(w.length*j/5, TOP, .06, 6.5, "85898b", .05)
            w.panel(w.length/2, TOP+3.2, w.length, .06, "85898b", .05)
        for x in (-9, -6.6):
            m.beam((x, -3.3, TOP+6.9), (x+1.4, -.7, TOP+6.9), .36, "c4c9ca", 6)
        m.box(-4.7, .9, TOP+6.5, 1.8, 1.8, .7, "d3d3ce", bottom=False)
    # Two round tanks beside the equipment yard.
    for x in (.1, 4.8):
        m.column(x, 1.5, TOP, 2.1, 3.3, "9d8262", 16 if m.detail else 9, cap=False)
        m.column(x, 1.5, TOP+3.3, 2.25, .8, "c0a27c", 16 if m.detail else 9, .12)
    # An open-topped grey screen wraps the north and east of the yard.
    for x, y, a, b in ((6.1, 4.3, 17.4, .3), (14.65, -1.75, .3, 11.8), (11.2, -7.5, 6.6, .3)):
        m.box(x, y, TOP, a, b, 4.5, GREY, bottom=False)
    if m.detail:
        for y in (-5.5, -3.2, -.9, 1.4):
            for x in (8.7, 10.7, 12.7):
                m.box(x, y, TOP+.5, 1.7, 1.25, 1.7, "bfc5c5", bottom=False)
                m.box(x, y, TOP+2.2, 1.0, .8, .12, "4f595d", bottom=False)
        m.box(-14.6, -3, TOP, 3, 1, .5, "b39776", bottom=False)
    else:
        m.box(10.7, -2, TOP, 5.7, 8.2, 2.2, "9fa6a6", bottom=False)


def build(m):
    podium(m)
    tower(m)
    roof(m)
