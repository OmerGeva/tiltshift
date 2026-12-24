"""145 Tremont Street, an eight-storey office block facing Boston Common.

Local +x runs southwest along Tremont, +y runs back from the street. The
survey joins 141, 146 and 147 Tremont to this block. Those stay generated.
"""
from math import sin, pi
from art import ashlar, brick, glass, metal, pavement, standing_seam, warm, rectangle

PLACE = dict(name="145 Tremont Street", at=[-71.06286674, 42.35527205], angle=234.66,
             group="building", detail=58, view=[0, -5, 15, 18.95, 56, 96],
             buildingCut=[[(-9.06, -13.1), (9.12, -13.1), (9.12, 12.86), (-9.06, 12.86)],
                          [(-9.25, -16.35), (9.25, -16.35), (9.25, -12.95), (-9.25, -12.95)]])

W, D = 9.05, 12.84          # half width, half depth
ROOF, PARAPET = 27.8, 30.0
STONE = ashlar("dcd3c4")
TRIM = "ebe3d3"
BAND = "c6baa5"
WARM = ashlar("e0c9a4")
PARTY = brick("b89c86")
FRAME = "2d3438"
PANE = glass("5b7f97")
ROOM = warm("66798a")
PATINA = "83a08d"
GRILLE = "5f7c6d"
WHITE = "eff0ea"
DECK = "c9c4b8"
TAR = "6f7477"
STEEL = metal("b9c0c2")
SEAM = standing_seam("7f878b")

BAYS = [-6.63, -2.21, 2.21, 6.63]
FLOORS = [11.55, 14.98, 18.41, 21.84, 25.27]     # sills of floors 3 to 7
LIT = {(0, 2), (0, 3), (1, 6), (2, 0), (2, 4), (3, 5), (4, 1), (4, 7)}


def opening(w, s, z, width, height, lit, trim=TRIM):
    w.panel(s, z, width, height, ROOM if lit else PANE, .09)
    if not w.model.detail:
        return
    for x in (s-width/2, s+width/2):
        w.panel(x, z-.05, .14, height+.1, FRAME, .13)
    for h in (0, height*.5, height):
        w.panel(s, z+h-.05, width, .1, FRAME, .125)
    w.box(s, z-.21, width+.3, .2, .16, trim, .1)


def street(m):
    w = m.wall((-W, -D), (W, -D))
    # Broad limestone piers frame four bays of paired windows.
    for x, size in [(-8.72, .66), (-4.42, .86), (0, .86), (4.42, .86), (8.72, .66)]:
        w.box(x+W, 10.9, size, .2, 17.75, STONE, .1)
    for j, z in enumerate(FLOORS):
        for i, bay in enumerate(BAYS):
            for k, dx in enumerate((-.88, .88)):
                opening(w, bay+dx+W, z, 1.32, 2.12, (j, 2*i+k) in LIT)
            if j == 4:
                w.panel(bay+W, 27.55, 3.3, .82, PATINA, .08)
                if m.detail:
                    for n in range(9):
                        w.panel(bay+W+(n-4)*.36, 27.68, .1, .56, GRILLE, .12)
    # Second-floor show windows, three lights below a transom.
    for i, bay in enumerate(BAYS):
        w.panel(bay+W, 6.35, 3.62, 3.35, FRAME, .07)
        for k in (-1, 0, 1):
            lit = (i, k) in ((1, -1), (1, 0), (3, 1))
            w.panel(bay+W+k*1.18, 6.47, 1.07, 2.2, ROOM if lit else PANE, .11)
            w.panel(bay+W+k*1.18, 8.8, 1.07, .78, PANE, .11)
        if m.detail:
            w.box(bay+W, 6.14, 3.95, .24, .18, TRIM, .12)
    for z, h, out in [(10.35, .28, .17), (28.65, .24, .19), (29.72, .28, .16)]:
        w.box(W, z, 2*W, 2*out, h, TRIM, 0)
    if m.detail:
        w.panel(W, 10.02, 2*W, .1, BAND, .05)
        for x in (-4.42, 0, 4.42):
            w.box(x+W, 27.55, .34, .3, .34, WHITE, .3)

    # Warm stone shopfronts, blank sign bands and small wall lanterns.
    w.panel(W, -.5, 2*W, 5.95, WARM, .04)
    for x, size, lit in [(-7.05, 2.35, 0), (-3.5, 3.05, 1), (.05, 2.95, 0),
                         (3.65, 3.05, 1), (7.15, 2.45, 0)]:
        w.panel(x+W, .12, size, 3.25, FRAME, .08)
        n = 2 if size < 2.6 else 3
        for k in range(n):
            step = (size-.12)/n
            u = x+W+(k-(n-1)/2)*step
            w.panel(u, .5, step-.1, 1.92, ROOM if lit and k != 1 else PANE, .12)
            if m.detail:
                w.panel(u, 2.53, step-.1, .7, PANE, .12)
    for x in (-5.45, -1.72, 1.82, 5.55):
        w.box(x+W, 2.35, .26, .24, .72, WHITE, .16)
        if m.detail:
            m.light(x, -D-.55, 2.7, 2.4, "ffc98a")


def canopy(m):
    """A shallow glazed bow hung from three brackets by paired struts."""
    n = 12 if m.detail else 6
    front, back = -16.18, -D-.05
    def z(x):
        return 4.42+1.08*sin(pi*(x+9.05)/18.1)
    xs = [-9.05+18.1*i/n for i in range(n+1)]
    for a, b in zip(xs, xs[1:]):
        p, q = z(a), z(b)
        m.quad((a, front, p), (b, front, q), (b, back, q), (a, back, p), "bcc7c8")
        m.quad((a, back, p-.16), (b, back, q-.16), (b, front, q-.16), (a, front, p-.16), "9a7c5d")
        m.quad((a, front, p-.26), (b, front, q-.26), (b, front, q+.06), (a, front, p+.06), FRAME)
    for x, s in ((-9.05, -1), (9.05, 1)):
        ends = [(x, back, z(x)-.26), (x, front, z(x)-.26), (x, front, z(x)+.06), (x, back, z(x)+.06)]
        m.quad(*(ends if s < 0 else ends[::-1]), FRAME)
    for x in (-4.42, 0, 4.42):
        m.box(x, -D-.22, 8.75, .48, .4, 1.05, WHITE)
        for side in (-1, 1):
            u = x+side*2.05
            m.beam((x, -D-.36, 9.05), (u, -15.6, z(u)+.05), .075, WHITE, 5 if m.detail else 3)
    if m.detail:
        for x in xs[1:-1]:
            m.beam((x, back, z(x)+.03), (x, front, z(x)+.03), .05, STEEL, 4)


def penthouse(m):
    y0, y1 = -8.72, 3.56
    # Survey roof points, with the crown just off centre.
    arch = [(-W, 36.0), (-5.1, 36.7), (-.13, 37.2), (4.5, 36.75), (W, 36.0)]
    base = ROOF
    for (a, p), (b, q) in zip(arch, arch[1:]):
        m.quad((a, y0-.35, p), (b, y0-.35, q), (b, y1, q), (a, y1, p), SEAM)
        m.quad((a, y0, base), (b, y0, base), (b, y0, q-.05), (a, y0, p-.05), STONE)
        m.quad((b, y1, base), (a, y1, base), (a, y1, p), (b, y1, q), PARTY)
        m.quad((a, y0-.35, p-.5), (b, y0-.35, q-.5), (b, y0-.35, q), (a, y0-.35, p), WHITE)
        m.quad((a, y0, p-.5), (b, y0, q-.5), (b, y0-.35, q-.5), (a, y0-.35, p-.5), WHITE)
    m.quad((W, y0, base), (W, y1, base), (W, y1, 36), (W, y0, 36), PARTY)
    m.quad((-W, y1, base), (-W, y0, base), (-W, y0, 36), (-W, y1, 36), PARTY)
    w = m.wall((-W, y0), (W, y0))
    for i in range(6):
        s = 1.75+i*2.92
        w.panel(s, 29.25, 2.3, 3.55, FRAME, .05)
        w.panel(s, 29.4, 2.06, 2.25, ROOM if i in (1, 4) else PANE, .09)
        w.panel(s, 31.8, 2.06, .87, PANE, .09)


def rooftop(m):
    # The outer rim ends at the surveyed 30 m level around the terrace.
    m.box(0, -10.6, ROOF, 2*W-.72, 3.76, 1.05, DECK, bottom=False)
    m.box(0, -D+.18, ROOF, 2*W, .36, PARAPET-ROOF, STONE, top=TRIM, bottom=False)
    for x in (-W+.18, W-.18):
        m.box(x, -10.6, ROOF, .36, 3.76, PARAPET-ROOF, STONE, top=TRIM, bottom=False)
    # Low coping around the mechanical roof behind the vault.
    for x in (-W+.14, W-.14):
        m.box(x, 8.2, ROOF, .28, 9.28, .42, PARTY, top=TRIM, bottom=False)
    m.box(0, D-.14, ROOF, 2*W-.56, .28, .42, PARTY, top=TRIM, bottom=False)
    # Six surveyed units, moved just inside the coping where needed.
    for x, y, w, d, top, paint in [
            (7.05, 6.93, 3.3, 2.4, 30.7, STEEL), (.13, 9.89, 1.4, 3.5, 30.7, STEEL),
            (7.2, 11.45, 3.05, 2.1, 31.1, PARTY), (3.83, 8.96, 3.1, 1.46, 28.7, STEEL),
            (-1.7, 5.1, 2.27, 1.3, 28.7, STEEL), (-4.7, 6.17, 2.6, 1.45, 28.7, STEEL)]:
        m.box(x, y, ROOF, w, d, top-ROOF, paint, bottom=False)
        if m.detail and paint is STEEL:
            for h in range(1, max(2, int((top-ROOF)/.6))):
                m.box(x, y, ROOF+h*.6, w+.1, d+.1, .09, "7d8789")
    if m.detail:
        m.column(7.05, 6.93, 30.7, .82, .16, "4d5659", 12)
        # Silver ducts bend toward the back of the penthouse.
        for x in (-5.4, -4.1):
            m.rail([(x, 6.8, 28.9), (x, 4.7, 28.95), (x, 3.6, 28.95)], .36, STEEL, 6)
        # The terrace rail sits inside the stone rim.
        for h in (30.3, 30.62):
            m.beam((-W+.4, -D+.3, h), (W-.4, -D+.3, h), .035, FRAME, 4)
        for i in range(9):
            m.beam((-W+.4+i*2.1625, -D+.3, 29.98), (-W+.4+i*2.1625, -D+.3, 30.62), .035, FRAME, 4)


def rear(m):
    w = m.wall((W, D), (-W, D))
    for j in range(6):
        z = 8.55+j*3.18
        for i in range(5):
            opening(w, 1.85+i*3.6, z, 1.5, 1.9, (i*3+j*2) % 11 == 0, BAND)


def sidewalk(m):
    # The survey canopy was solid, so the ground beneath it needs paving.
    with m.drape():
        m.quad((-9.2, -17.6, .2), (9.2, -17.6, .2), (9.2, -D, .2), (-9.2, -D, .2), pavement("b9b2a9"))


def build(m):
    plan = rectangle(0, 0, 2*W, 2*D)
    for i, (a, b) in enumerate(zip(plan, plan[1:]+plan[:1])):
        m.quad((*a, -2.5), (*b, -2.5), (*b, ROOF), (*a, ROOF), PARTY if i else STONE)
    m.cap(plan, ROOF, TAR)
    street(m)
    canopy(m)
    sidewalk(m)
    penthouse(m)
    rooftop(m)
    rear(m)
