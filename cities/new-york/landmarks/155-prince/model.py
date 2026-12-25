"""155 Prince Street. A narrow painted front on a deep brick loft.

Local X runs from Prince Street to the rear yard, Y across the 7.8 m front.
Plan and roof height are surveyed. Openings, parapets and tubs are by eye.
"""
from art import brick, glass, leaf, metal, rectangle, warm

L, W = 22.9, 7.8
ROOF, SHOULDER, PEAK = 7.37, 8.3, 8.65
X0, X1, Y0, Y1 = -L/2, L/2, -W/2, W/2
BACK = X1-1.0                      # the upper floor stops short of the lot edge
FRONT = X0+1.45                    # depth of the raised strip behind the front

PLACE = dict(name="155 Prince Street", at=[-73.98233131, 40.69265565], angle=-2.75,
             group="building", detail=52, view=[-3, 0, 4.2, 20.1, 53, 52],
             anchor=[-6, 0, 9.4], replace=[rectangle(0, 0, 20, 6)])

PAINTED = "c6c5c1"
TRIM = "aaa9a5"
BRICK = brick("79594b")
COPING = "b9b2a6"
DECK = "b9aa91"
DARK = metal("3b4144")
PANE = glass("35444d")


def sash(m, wall, s, z, w, h, lit):
    """A small two-light window. The unlit pane stays dark after sunset."""
    wall.panel(s, z, w+.2, h+.2, "dedcd5", .03)
    wall.panel(s, z+.1, w, h, warm("6d6251") if lit else PANE, .06)
    wall.box(s, z-.1, w+.34, .2, .13, TRIM, .08)
    if m.detail:
        wall.panel(s, z+.07+h/2, w, .07, "dedcd5", .09)


def front(m):
    # Low shoulders and a shallow central gable, one slab with a straight back.
    outline = [(Y1, SHOULDER), (1.5, SHOULDER), (0, PEAK), (-1.5, SHOULDER), (Y0, SHOULDER)]
    for (a, z), (b, t) in zip(outline, outline[1:]):
        m.quad((X0, a, -.6), (X0, b, -.6), (X0, b, t), (X0, a, z), PAINTED)
        m.quad((X0, a, z), (X0, b, t), (FRONT, b, t), (FRONT, a, z), COPING)
        m.quad((FRONT, b, ROOF), (FRONT, a, ROOF), (FRONT, a, z), (FRONT, b, t), TRIM)
    for y, flip in ((Y0, False), (Y1, True)):
        a, b = (FRONT, X0) if flip else (X0, FRONT)
        m.quad((a, y, -.6), (b, y, -.6), (b, y, SHOULDER), (a, y, SHOULDER), BRICK)

    wall = m.wall((X0, Y1), (X0, Y0))
    wall.box(W/2, SHOULDER-.24, W, .16, .12, TRIM, .06)
    for i in range(4):
        sash(m, wall, W/2+(i-1.5)*1.63, 4.05, .82, 1.3, i == 2)
    # The street floor was hidden in every usable photo. Kept deliberately plain.
    wall.box(W/2, 3.12, W, .2, .16, TRIM, .08)
    for s, w in ((1.75, 2.1), (6.05, 2.1)):
        wall.panel(s, .75, w+.2, 1.95, DARK, .03)
        wall.panel(s, .85, w, 1.75, PANE, .06)
        if m.detail:
            for k in (-1, 1):
                wall.panel(s+k*w/6, .85, .07, 1.75, DARK, .09)
    wall.panel(3.9, 0, 1.3, 2.7, DARK, .03)
    wall.panel(3.9, .1, .95, 2.05, glass("46545a"), .06)
    wall.panel(3.9, 2.25, .95, .35, warm("8a7450"), .06)
    if m.detail:
        wall.box(W/2, -.1, W, .16, .5, "8d8b87", .06)


def body(m):
    a, b = FRONT, BACK
    # Three open sides, then the deck. The painted front closes the fourth.
    m.quad((a, Y0, -.6), (b, Y0, -.6), (b, Y0, ROOF), (a, Y0, ROOF), BRICK)
    m.quad((b, Y0, -.6), (b, Y1, -.6), (b, Y1, ROOF), (b, Y0, ROOF), BRICK)
    m.quad((b, Y1, -.6), (a, Y1, -.6), (a, Y1, ROOF), (b, Y1, ROOF), BRICK)
    m.quad((a, Y0, ROOF), (b, Y0, ROOF), (b, Y1, ROOF), (a, Y1, ROOF), DECK)
    # Low walls around the deck.
    mid, run = (a+b)/2, b-a
    for y in (Y0+.14, Y1-.14):
        m.box(mid, y, ROOF, run, .28, .42, BRICK, top=COPING, bottom=False)
    m.box(b-.14, 0, ROOF, .28, W-.56, .42, BRICK, top=COPING, bottom=False)
    # A lower strip fills the last metre of the surveyed plan.
    m.box((b+X1)/2, 0, -.6, X1-b, W, 4.1, BRICK, top="77746e", bottom=False)
    rear = m.wall((b, Y0), (b, Y1))
    for i, s in enumerate((1.6, 3.9, 6.2)):
        sash(m, rear, s, 4.3, .95, 1.35, i == 0)


def terrace(m):
    # Shadowed gutter behind the raised front.
    m.box(FRONT+.2, 0, ROOF, .4, W-.56, .04, "625b52", bottom=False)
    # Partition between the open west deck and the planted east deck.
    m.box(.75, -.7, ROOF, .1, 5.8, .75, "8a7a63", bottom=False)
    # Four rows of dark tubs, each stopping where the overhead photos show.
    for x, y0, n in ((4.05, -3.1, 6), (6.75, -3.1, 5), (8.2, -3.1, 7), (9.7, -3.1, 6)):
        if m.detail:
            for i in range(n):
                y = y0+i*.86
                m.box(x, y, ROOF, .68, .68, .46, "3d4443", top="4b4437", bottom=False)
                if (i*3+n+int(x)) % 4:
                    m.ellipsoid(x, y, ROOF+.58, .27, .27, .23, leaf("63704a"), 6, 3)
        else:
            m.box(x, y0+(n-1)*.43, ROOF, .68, n*.86-.18, .5, "3d4443", top="4d5140",
                  bottom=False)
    # Handrail on the alley side.
    if m.detail:
        path = [(FRONT+.5, Y0+.42, ROOF+.95), (.7, Y0+.42, ROOF+.95)]
        m.rail(path, .025, DARK, 4)
        for i in range(6):
            x = path[0][0]+(path[1][0]-path[0][0])*i/5
            m.beam((x, Y0+.42, ROOF), (x, Y0+.42, ROOF+.95), .025, DARK, 4)


def build(m):
    body(m)
    front(m)
    terrace(m)
