"""The former Monte Sano, a narrow 1901 apartment house between two tall lofts."""
from art import ashlar, brick, glass, metal, warm, window

# Local axes: +x east-southeast along the street, +y north toward West 27th.
PLACE = dict(name="26 West 27th Street", at=[-73.98978655, 40.74470993],
             angle=-28.99, group="building", detail=60,
             view=[0, 12.2, 13.6, 20.7, 48, 161], anchor=[0, 8, 26],
             replace=[[0, 0, 5, 12]])

W, D = 3.93, 12.21              # half width and half depth of the surveyed plan
TOP, DECK = 24.69, 24.05        # surveyed roof height, estimated roof deck
BASE = 7.75                     # top of the two limestone storeys
PITCH = 3.03                    # five equal brick storeys
RETURN = 1.6                    # street materials on the side walls
WELL, CUT = 3.0, 1.3            # light wells on both lot lines

STONE, TRIM = ashlar("d6cab2"), "e0d6c1"
BUFF, RED = brick("cbb491"), brick("96604b")
JOINT, IRON, CORNICE = "b3a78f", metal("2d3032"), metal("4a433d")
SASH, DARK, NAVY = metal("393a39"), glass("4d5f6b"), glass("33434d")

PLAN = [(-W, -D), (W, -D), (W, -WELL), (W-CUT, -WELL), (W-CUT, WELL), (W, WELL),
        (W, D), (-W, D), (-W, WELL), (-W+CUT, WELL), (-W+CUT, -WELL), (-W, -WELL)]
FRONT = 6                       # edge that runs from east to west on the street
BAYS = (2.13, 5.73)             # distance from the east lot line

# Occupied rooms by storey (2 to 7) and bay. Shared by both detail levels.
STREET_LIT = {(2, 1): 0, (3, 0): 1, (4, 1): 1, (6, 0): 0, (7, 1): 0}
REAR_LIT = {(2, 0), (4, 1), (5, 0), (7, 1)}


def storey(n):
    """Window sill height of a storey, counted from the street."""
    return 4.95 if n == 2 else BASE+.62+(n-3)*PITCH


def shell(m):
    for i, wall in enumerate(m.walls(PLAN)):
        if i == FRONT:
            wall.panel(W, -.5, 2*W, BASE+.5, STONE, 0)
            wall.panel(W, BASE, 2*W, TOP-BASE-.1, BUFF, 0)
        else:
            # The street stone and brick turn the corner for a short return.
            back = RETURN if i in (5, 7) else 0
            start = RETURN if i == 7 else 0
            wall.panel(start+(wall.length-back)/2, -.5, wall.length-back, DECK+.5, RED, 0)
            if back:
                s = wall.length-back/2 if i == 5 else back/2
                wall.panel(s, -.5, back, BASE+.5, STONE, 0)
                wall.panel(s, BASE, back, DECK-BASE, BUFF, 0)
            # Low brick parapet with a pale coping around the lot lines and wells.
            wall.box(wall.length/2, DECK, wall.length, .24, .34, RED, -.12)
            if m.detail:
                wall.box(wall.length/2, DECK+.34, wall.length, .28, .06, "aaa39a", -.12)
    m.cap(PLAN, DECK, "85888a")


def paired_window(m, wall, n, bay, s):
    """Two sashes either side of a slender fluted column."""
    z, h = storey(n), 1.95 if n > 2 else 2.05
    lit = STREET_LIT.get((n, bay))
    if m.detail:
        wall.panel(s, z, 2.02, h, SASH, .025)
        for k in (0, 1):
            u = s-.53+1.06*k
            wall.panel(u, z+.07, .78, h-.14,
                       window("c3a16f") if lit == k else DARK, .05)
            wall.panel(u, z+h*.5, .78, .06, SASH, .07)
        wall.box(s, z, .17, .14, h, TRIM, .1)
        wall.box(s, z+h-.14, .26, .2, .14, TRIM, .11)
        wall.box(s, z, .26, .2, .12, TRIM, .11)
        wall.box(s, z-.16, 2.5, .3, .16, TRIM, .12)
    else:
        wall.panel(s, z, 2.02, h, DARK, .03)
        if lit is not None:
            wall.panel(s-.53+1.06*lit, z+.07, .78, h-.14, window("c3a16f"), .05)
        wall.panel(s, z, .17, h, TRIM, .08)
        wall.panel(s, z-.16, 2.5, .16, TRIM, .08)
    if n == 2:
        # Blocky Gibbs surround in the limestone storey.
        if m.detail:
            for side in (-1, 1):
                wall.box(s+side*1.13, z, .22, .16, h, TRIM, .06)
                for k in range(3):
                    wall.box(s+side*1.17, z+.1+k*.7, .34, .24, .36, TRIM, .08)
            wall.box(s, z+h, 2.56, .16, .3, TRIM, .07)
            wall.box(s, z+h-.03, .34, .3, .42, TRIM, .11)
    else:
        # Splayed flat lintel with a scrolled keystone.
        wall.model.quad(wall.pt(s-1.02, z+h, .06), wall.pt(s+1.02, z+h, .06),
                        wall.pt(s+1.2, z+h+.36, .06), wall.pt(s-1.2, z+h+.36, .06), TRIM)
        if m.detail:
            wall.box(s, z+h-.04, .28, .26, .5, TRIM, .1)
            if n == 7:
                # A plain cartouche shape and swags stand in for the festoons.
                wall.box(s, z+h+.44, .46, .2, .4, TRIM, .08)
                for side in (-1, 1):
                    m.beam(wall.pt(s+side*.23, z+h+.74, .08),
                           wall.pt(s+side*.6, z+h+.5, .08), .06, TRIM, 4)
                    m.beam(wall.pt(s+side*.6, z+h+.5, .08),
                           wall.pt(s+side*.98, z+h+.74, .08), .06, TRIM, 4)


def street_base(m, wall):
    """Doorway on the east side, blank shopfront on the west."""
    # Rusticated courses.
    if m.detail:
        for k in range(1, 15):
            z = k*.5
            if not 3.8 < z < 4.7:
                for s, w in ((.42, .84), (3.93, .78), (7.44, .84)):
                    wall.panel(s, z, w, .045, JOINT, .02)
    # Doorway.
    wall.arch(2.13, 0, 1.95, 3.35, SASH, .04, 10 if m.detail else 6)
    wall.panel(2.13, 2.38, 1.55, .5, warm("d6ad74"), .06)
    if m.detail:
        for side in (-1, 1):
            wall.panel(2.13+side*.41, .15, .7, 2.1, NAVY, .06)
            wall.box(2.13+side*1.12, 0, .26, .22, 3.0, TRIM, .08)
            for k in range(4):
                wall.box(2.13+side*1.17, .3+k*.75, .4, .3, .38, TRIM, .11)
            wall.box(2.13+side*1.62, 2.55, .16, .2, .34, IRON, .13)
        wall.box(2.13, 3.3, .42, .34, .5, TRIM, .14)
        wall.box(2.13, -.1, 2.0, .5, .2, "a9a196", .2)
    # Rounded entrance hood and the plain sloping shop awning.
    canopy(m, wall, 2.13, 2.0, 2.94, 3.3, .75, metal("3a4744"))
    wall.panel(5.73, 0, 2.95, 3.55, SASH, .04)
    wall.panel(5.18, .55, 1.62, 1.95, NAVY, .07)
    wall.panel(6.6, .12, .88, 2.38, DARK, .07)
    canopy(m, wall, 5.73, 3.05, 2.72, 3.5, .95, "3f6350")
    # Carved band, simplified, and its projecting ledge.
    wall.box(W, 3.86, 2*W, .2, .4, TRIM, .06)
    wall.box(W, 4.26, 2*W, .56, .17, CORNICE, .24)
    if m.detail:
        for k in range(19):
            wall.box(.31+k*.4025, 3.93, .2, .12, .24, JOINT, .18)


def canopy(m, wall, s, w, low, high, reach, tint):
    a, b = s-w/2, s+w/2
    m.quad(wall.pt(a, low, reach), wall.pt(b, low, reach),
           wall.pt(b, high, .07), wall.pt(a, high, .07), tint)
    m.quad(wall.pt(b, low, reach), wall.pt(a, low, reach),
           wall.pt(a, high, .06), wall.pt(b, high, .06), tint)
    for u, turn in ((a, 1), (b, 0)):
        p = [wall.pt(u, low, reach), wall.pt(u, high, .07), wall.pt(u, low, .07)]
        m.tri(*(p if turn else p[::-1]), tint)
        m.tri(*(p[::-1] if turn else p), tint)
    wall.box(s, low-.16, w, .03, .16, tint, reach-.015)


def fire_escape(m, wall):
    """Wrought-iron balconies at storeys 2 to 7. Every flight rises to the west."""
    left, right, reach = .72, 7.14, 1.12
    mid = (left+right)/2
    for n in range(2, 8):
        z = storey(n)-.27
        wall.box(mid, z, right-left, reach-.14, .06, IRON, .14+(reach-.14)/2)
        if m.detail:
            for h in (.48, .92):
                m.rail([wall.pt(left, z+h, .05), wall.pt(left, z+h, reach),
                        wall.pt(right, z+h, reach), wall.pt(right, z+h, .05)], .022, IRON, 4)
            for k in range(9):
                s = left+k*(right-left)/8
                m.beam(wall.pt(s, z, reach), wall.pt(s, z+.92, reach), .02, IRON, 4)
            for s in (left+.1, right-.1):
                m.beam(wall.pt(s, z, reach-.1), wall.pt(s, z-.7, .04), .03, IRON, 4)
        else:
            wall.box(mid, z+.89, right-left, .05, .05, IRON, reach)
        if n < 7:
            up = storey(n+1)-.27
            low, high = (3.25, z+.06), (4.65, up)
            for out in ((.45, .95) if m.detail else (.7,)):
                m.beam(wall.pt(*low, out), wall.pt(*high, out),
                       .035 if m.detail else .07, IRON, 4)
            if m.detail:
                for k in range(1, 9):
                    t = k/9
                    wall.box(low[0]+1.4*t, low[1]+(up-low[1])*t, .2, .5, .03, IRON, .7)
                m.beam(wall.pt(low[0], low[1]+.8, .95),
                       wall.pt(high[0], high[1]+.8, .95), .02, IRON, 4)


def crown(m, wall):
    """Bands, quoins and the deep bracketed metal cornice."""
    wall.box(W, BASE-.3, 2*W, .5, .3, TRIM, .2)
    band = storey(7)-.68
    wall.box(W, band, 2*W, .36, .24, CORNICE, .14)
    if m.detail:
        for s in (.3, 2*W-.3):
            for k in range(38):
                z = BASE+.06+k*.405
                if z+.35 < TOP-1.45 and not band-.35 < z < band+.24:
                    wide = .6 if k % 2 else .42
                    wall.box(wide/2 if s < W else 2*W-wide/2, z, wide, .12, .35, TRIM, .03)
    wall.box(W, TOP-1.35, 2*W, .24, .72, CORNICE, .1)
    wall.box(W, TOP-.63, 2*W, .8, .2, CORNICE, .38)
    wall.box(W, TOP-.43, 2*W, 1.3, .43, CORNICE, .4)
    for k in range(8 if m.detail else 0):
        s = .28+k*(2*W-.56)/7
        wall.box(s, TOP-.95, .22, .6, .32, CORNICE, .42)
        wall.box(s, TOP-1.3, .18, .3, .35, CORNICE, .3)
    if m.detail:
        for k in range(28):
            wall.box(.15+k*.28, TOP-.71, .13, .16, .08, metal("6a6057"), .28)


def back(m):
    """Plain rear elevation and sparse windows inside the light wells."""
    rear = m.wall(PLAN[0], PLAN[1])
    for n in range(1, 8):
        z = 1.2 if n == 1 else storey(n)
        for bay, s in enumerate((2.0, 5.86)):
            tint = window("b99a6e") if (n, bay) in REAR_LIT else DARK
            rear.panel(s, z, 1.15, 1.75, tint, .04)
            if m.detail:
                rear.panel(s, z+.86, 1.15, .06, SASH, .06)
                rear.box(s, z-.12, 1.4, .18, .12, "b7ab97", .06)
                rear.box(s, z+1.75, 1.4, .12, .16, "b7ab97", .03)
    if m.detail:
        for edge in (3, 9):
            well = m.wall(PLAN[edge], PLAN[edge+1])
            for n in range(2, 8):
                for s in (1.6, 4.4):
                    well.panel(s, storey(n), .85, 1.6, DARK, .03)


def roof(m):
    # Seams mark the narrow neck between the wells. Fittings are estimates.
    for y in (-WELL-.15, WELL+.15):
        m.box(0, y, DECK, 2*(W-.3), .16, .1, "9b9d9c", bottom=False)
    m.box(-.35, 1.1, DECK, 1.5, 1.2, .5, metal("737a7c"), bottom=False)
    m.box(1.35, -4.6, DECK, .75, .75, .62, RED, top="4a4643", bottom=False)
    if m.detail:
        m.box(-.35, 1.1, DECK+.5, 1.62, 1.32, .06, metal("9aa1a3"))
        for x, y in ((-1.6, -6.2), (.4, -7.6), (1.9, 6.0)):
            m.column(x, y, DECK, .09, .5, metal("b8bcbc"), 7)


def build(m):
    shell(m)
    street = m.wall(PLAN[FRONT], PLAN[FRONT+1])
    street_base(m, street)
    for n in range(2, 8):
        for bay, s in enumerate(BAYS):
            paired_window(m, street, n, bay, s)
    crown(m, street)
    fire_escape(m, street)
    back(m)
    roof(m)
