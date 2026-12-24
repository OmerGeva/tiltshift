"""A blank retail screen on Fulton Mall: dark panels in a white surround."""
from art import brick, glass, metal, warm, washed, window

PLACE = dict(name="460 Fulton Street", at=[-73.98471494, 40.69017493], angle=-26.593,
             group="building", view=[0, 5, 9, 19.6, 50, -148], anchor=[0, 0, 19.6],
             detail=52, replace=[[0, 0, 3, 3]])

# Measured lot rectangle and roof. +Y faces Fulton Street, -X the Namm store.
W, D, ROOF = 15.94, 21.68, 18.07
SHOP, HEAD = 5.4, 19.0
TAUPE, JOINT = "6f6962", "57524d"
WHITE, STEEL = "eeece5", metal("a9afaf")
CLOTH, SEAM = "587a90", "4b6b80"


def shopfront(w):
    c = w.length/2
    w.panel(c, .12, w.length-1.2, 3.85, glass("26323a"), .05)
    # Four show windows around a central door. One end bay stays dim.
    bays = [(2.35, 2.95), (5.5, 2.75), (10.44, 2.75), (13.59, 2.95)]
    for i, (s, width) in enumerate(bays):
        w.panel(s, .55, width, 2.95, glass("41525b") if i == 3 else warm("71808a"), .1)
    w.panel(c, .12, 1.7, 3.0, warm("7c8a92"), .1)
    # Blank sign board: no lettering or logo.
    w.box(c, 4.02, w.length-1.1, .34, 1.2, washed("eeeae2"), .17)
    if not w.model.detail:
        return
    for s in (.68, 3.98, 7.02, 8.92, 11.96, 15.26):
        w.box(s, .1, .16, .2, 3.9, metal("393d40"), .12)
    w.panel(c, .12, .07, 3.0, metal("393d40"), .15)
    for s, width in bays:
        w.box(s, .1, width+.15, .2, .42, metal("4b4e50"), .1)
    for s in (1.05, w.length-1.05):
        w.box(s, 5.75, .2, .95, 1.25, washed("e5e2da"), .72)


def screen(w):
    m, c = w.model, w.length/2
    w.box(c, SHOP, w.length, .3, HEAD-SHOP, TAUPE, .02)
    # White returns and coping frame the whole upper front.
    for s in (.2, w.length-.2):
        w.box(s, SHOP, .4, .46, HEAD-SHOP, WHITE, .1)
    w.box(c, HEAD, w.length, .52, .3, WHITE, .07)
    # A blank cloth panel stands off the wall. Changing adverts are left out.
    w.box(c, 6.75, 12.7, .12, 11.0, CLOTH, .27)
    if m.detail:
        for t in (1/3, 2/3):
            w.panel(c+12.7*(t-.5), 6.75, .07, 11.0, SEAM, .37)
        for z in (9.4, 13.5):
            for s in (.99, w.length-.99):
                w.panel(s, z, 1.17, .07, JOINT, .2)
        w.panel(c, 6.05, w.length-.85, .07, JOINT, .2)


def rear(w):
    # The rear is not visible in the references. These openings are estimates.
    # They start above the raised garden of 11 Hoyt, which meets this wall.
    for floor in range(2):
        for bay in range(4):
            s, z = 2.3+bay*3.78, 10.2+floor*3.9
            lit = (floor, bay) in ((0, 2),)
            w.panel(s, z, 1.45, 1.9, window("59656a") if lit else glass("39464d"), .05)
            if w.model.detail:
                w.box(s, z-.16, 1.75, .2, .16, "b4aca0", .08)
                w.panel(s, z+.93, 1.45, .08, "a9a49b", .09)


def packaged_unit(m, x, y, z, w, d, h):
    m.box(x, y, z, w, d, h, metal("c3c6c1"), top="d3d4ce")
    if m.detail:
        m.column(x, y+d*.2, z+h, min(w, d)*.29, .16, metal("5b6467"), 10)
        m.box(x, y-d*.29, z+h, w*.62, d*.2, .13, STEEL, bottom=False)


def roof(m):
    for x in (-W/2+.16, W/2-.16):
        m.box(x, -.1, ROOF, .32, D-.5, .42, "a39a8f", bottom=False)
    m.box(0, -D/2+.16, ROOF, W, .32, .42, "a39a8f", bottom=False)
    # Three units and one empty bay share a raised steel frame.
    for x in (-1.0, 2.25, 5.5):
        packaged_unit(m, x, 3.9, ROOF+.72, 1.75, 2.75, 1.45)
    for y in (2.65, 5.15):
        m.box(.25, y, ROOF+.5, 13.4, .2, .22, STEEL)
    # Smaller equipment gathers at the rear, with a low hatch on the west side.
    packaged_unit(m, 5.2, -8.5, ROOF+.15, 1.7, 1.9, 1.15)
    m.box(-3.6, -8.6, ROOF, 3.5, 2.1, .65, "aaa8a2", bottom=False)
    if not m.detail:
        return
    m.box(2.9, -9.35, ROOF, 1.0, .95, .8, metal("b0b5b2"), bottom=False)
    for x in (-6.35, -4.65, -2.95, .62, 3.87, 6.85):
        m.box(x, 3.9, ROOF+.5, .14, 2.3, .2, STEEL)
        for y in (2.65, 5.15):
            m.box(x, y, ROOF, .16, .16, .5, STEEL, top=False, bottom=False)
    m.column(3.7, -1.9, ROOF, .3, .55, metal("8c9290"), 10)
    # Broad membrane seams run from front to back.
    for x in (-5.2, -2.6, 0, 2.6, 5.2):
        for y, length in ((7.95, 4.6), (-2.7, 9.2)):
            m.quad((x-.05, y-length/2, ROOF+.04), (x+.05, y-length/2, ROOF+.04),
                   (x+.05, y+length/2, ROOF+.04), (x-.05, y+length/2, ROOF+.04), "b9b6ae")


def build(m):
    m.box(0, 0, -3, W, D, ROOF+3, brick("9b8574"), top="cbc8c1", bottom=False)
    front = m.wall((W/2, D/2), (-W/2, D/2))
    m.box(0, D/2-.16, ROOF, W, .28, HEAD-ROOF, "a39a8f", bottom=False)
    shopfront(front)
    screen(front)
    rear(m.wall((-W/2, -D/2), (W/2, -D/2)))
    roof(m)
