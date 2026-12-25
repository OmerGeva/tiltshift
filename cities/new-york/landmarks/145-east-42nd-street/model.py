"""145 East 42nd Street. The low west pavilion of the Chrysler Trylons.

Local +X runs east along 42nd Street and +Y runs away from it. The front is
one deep granite screen with two pairs of openings and a blank east pier.
"""
from art import ashlar, glass, metal, warm, window

# City footprint turned to the street grid. The slanting west side meets the
# Chrysler Building.
SITE = [(-9.09, -13.17), (7.15, -13.17), (7.18, 14.66), (-4.46, 14.68), (-6.63, 4.63)]
PLACE = dict(name="145 East 42nd Street", at=[-73.975147, 40.7513619], angle=-29,
             group="building", replace=[[0, 0, 8, 16]], anchor=[0, -4, 12],
             view=[0, -8, 5, 20.2, 40, 29], detail=52)

FRONT, BACK = -13.17, -12.05
WEST, MID, EAST = -7.45, -1.95, 3.55      # opening edges and shared column
HEAD, TOP, DECK = 8.2, 10.23, 9.5
GRANITE = ashlar("77716b")
TRIM = "88827b"
SOFFIT = "4b4845"
FRAME = metal("4a5053")
DUCT = metal("a3a8a8")
DARK = [glass("38505a"), glass("425b64"), glass("30464f")]
LIT = {(0, 1), (0, 4), (1, 2)}            # floor, pane


def slab(m, a, b, z, top, paint, cap=None):
    """Part of the granite screen, between two points along the street."""
    m.box((a+b)/2, (FRONT+BACK)/2, z, b-a, BACK-FRONT, top-z, paint, top=cap)


def front(m):
    slab(m, -9.03, WEST, -1, HEAD, GRANITE)
    slab(m, EAST, 7.15, -1, HEAD, GRANITE)
    slab(m, WEST, EAST, 3.75, 5.25, GRANITE, TRIM)
    slab(m, WEST, EAST, -1, .4, TRIM)
    m.quad((WEST, FRONT, HEAD), (WEST, BACK, HEAD), (EAST, BACK, HEAD),
           (EAST, FRONT, HEAD), SOFFIT)
    # Paving up to the surveyed sidewalk, following the slope of 42nd Street.
    with m.drape():
        m.quad((-8.3, FRONT-1.05, .05), (7.15, FRONT-1.05, .05),
               (7.15, FRONT+.1, .05), (-8.3, FRONT+.1, .05), "a5a19b")
    wall = m.wall((WEST, BACK), (EAST, BACK))
    pane = (MID-WEST)/3
    for floor, (z, h) in enumerate(((.4, 3.35), (5.25, HEAD-5.25))):
        for i in range(6):
            tint = DARK[(i*2+floor) % 3]
            if (floor, i) in LIT:
                tint = warm("7b7563") if floor == 0 else window("65777a")
            wall.panel((i+.5)*pane, z, pane, h, tint, .03)
        m.column(MID, FRONT+.6, z, .43, h, TRIM, 14 if m.detail else 6, cap=False)
        if not m.detail:
            continue
        for i in (1, 2, 4, 5):
            wall.box(i*pane, z, .09, .16, h, FRAME, .08)
        rail = 2.35 if floor == 0 else .95
        wall.box(wall.length/2, z+rail, wall.length, .13, .1, FRAME, .08)
        for s in (.05, wall.length-.05):
            wall.box(s, z, .1, .15, h, FRAME, .08)
    if m.detail:
        # Double entrance leaves in the western opening.
        for s in (pane*1.5-.05, pane*1.5+.05):
            wall.box(s, .42, .06, .12, 2.35, metal("8d9493"), .1)
        for x in (.18, -.18):
            wall.box(pane*1.5+x, 1.2, .05, .1, .75, metal("c0c6c4"), .2)


def roof(m):
    inner = [(-8.5, -12.6), (6.65, -12.6), (6.67, 14.15), (-4.05, 14.17), (-6.13, 4.58)]
    m.prism(SITE, HEAD, TOP, GRANITE, cap=False)
    m.cap(SITE, TOP, "a09a90", [inner[::-1]])
    m.prism(inner[::-1], DECK, TOP, TRIM, cap=False)
    m.cap(inner, DECK, "66686b")
    # Service strip beside the glass pyramids, plus the north roof hatch.
    m.box(4.6, .4, DECK, .28, 24.4, .42, "9c9a94", bottom=False)
    m.box(-1.9, 11.6, DECK, 2.9, 2.6, 1.15, "54575b", bottom=False)
    m.box(2.6, 5.0, DECK, 1.3, 1.5, 1.05, DUCT, bottom=False)
    m.box(5.65, -8.3, DECK, .95, .95, .9, DUCT, bottom=False)
    m.box(5.65, -2.7, DECK, .8, 7.2, .55, metal("7b8285"), bottom=False)
    m.box(5.65, 7.4, DECK, .8, 6.2, .55, metal("7b8285"), bottom=False)
    if not m.detail:
        return
    m.column(2.6, 5.0, DECK+1.05, .47, .1, "444a4d", 12)
    m.box(2.2, -.7, DECK, .5, 5.4, .3, "505458", bottom=False)
    m.box(1.2, 12.9, DECK, 7.8, .24, .3, "8b8983", bottom=False)
    for x, y in ((-1.8, 5.8), (1.4, 9.0), (.7, -6.8)):
        m.column(x, y, DECK, .16, .55, DUCT, 8)


def build(m):
    body = [(-9.03, BACK), (7.15, BACK)] + SITE[2:]
    m.prism(body, -1, HEAD, GRANITE, cap=False)
    front(m)
    roof(m)
