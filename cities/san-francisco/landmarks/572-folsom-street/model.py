"""572 Folsom Street, the J. E. Bier Building, San Francisco. See source.json.

Metres. +x runs northeast along Folsom Street and -y faces the street.
z = NAVD88 elevation minus 15.4 m, which puts the front sidewalk at z = .55.
"""
from art import brick, glass, metal, window

PLACE = dict(name="572 Folsom Street", at=[-122.3963013, 37.7861679], angle=44.3,
             group="building", view=[0, -4, 7.5, 20.75, 54, -56], detail=56,
             replace=[[0, 0, 10, 14]])

W, D = 7.6, 11.1            # Half width and half depth
STREET, FOOT = .55, -1.6
RECESS = .28                # Depth of the window openings
ROOF_FRONT, ROOF_REAR = 13.2, 12.8
PARAPET, GABLE, POLE = 14.27, 15.1, 24.2
BAYS, OPEN = (-4.62, 0, 4.62), 3.72
FLOORS = ((6.1, 8.55), (10.05, 12.4))   # Sill and head of the upper windows
SHOP_HEAD, SHOP_L, SHOP_R = 4.65, -6.75, 6.75

RED, SPANDREL, PARTY = brick("9a4a3c"), brick("8c4236"), brick("a3695a")
PALE, TRIM, TRIM_LIGHT = "d8d0c3", "4c5964", "5f6d78"
PANE, SHADE, LIT = glass("4f6470"), glass("3b4a53"), window("8a7a60")
TAR, COPING, STEEL, DARK = "bcbab2", "c9c5bc", metal("a3abae"), "4b5256"

# Separate rooms with lights on: (floor, bay, sash). The same at both scales.
ROOMS = {(0, 0, 1), (0, 2, 0), (1, 1, 1), (1, 1, 2), (1, 2, 1)}
SHOPS = {3, 6}
REAR = {(0, 1), (1, 3)}


def build(m):
    fine = m.detail

    def block(x0, x1, y0, y1, z0, z1, paint, top=None):
        m.box((x0+x1)/2, (y0+y1)/2, z0, x1-x0, y1-y0, z1-z0, paint, top=top, bottom=False)

    # Walls behind the face brick. The roof falls gently toward the rear.
    face = -D + RECESS
    m.quad((-W, D, FOOT), (-W, face, FOOT), (-W, face, ROOF_FRONT), (-W, D, ROOF_REAR), PARTY)
    m.quad((W, face, FOOT), (W, D, FOOT), (W, D, ROOF_REAR), (W, face, ROOF_FRONT), PARTY)
    m.quad((W, D, FOOT), (-W, D, FOOT), (-W, D, ROOF_REAR), (W, D, ROOF_REAR), PARTY)
    m.quad((-W, face, ROOF_FRONT), (W, face, ROOF_FRONT), (W, D, ROOF_REAR), (-W, D, ROOF_REAR), TAR)

    parapets(m, block)
    front(m, block, face)
    rear(m)
    rooftop(m, block)


def parapets(m, block):
    """Party wall parapets step down toward the rear, as surveyed."""
    t = .3
    for x0, x1, steps in (
            (-W, -W+t, ((-D+.35, -.4, 14.26), (-.4, 7.9, 14.07), (7.9, D, 13.65))),
            (W-t, W, ((-D+.35, -7.2, 14.23), (-7.2, -3.2, 14.06), (-3.2, 1.8, 13.89),
                      (1.8, 7.8, 13.65), (7.8, D, 13.38)))):
        for y0, y1, top in steps:
            block(x0, x1, y0, y1, 12.75, top, PARTY, COPING)
    block(-W+t, W-t, D-t, D, 12.75, 13.65, PARTY, COPING)


def front(m, block, face):
    w = m.wall((-W, -D), (W, -D))
    s = lambda x: x + W
    edge = [-W] + [q for c in BAYS for q in (c-OPEN/2, c+OPEN/2)] + [W]

    def skin(x0, x1, z0, z1, paint=RED):
        block(x0, x1, -D, face, z0, z1, paint)

    # Brick surround of the shopfront, then piers and recessed spandrels.
    skin(-W, SHOP_L, FOOT, SHOP_HEAD)
    skin(SHOP_R, W, FOOT, SHOP_HEAD)
    skin(-W, W, SHOP_HEAD, FLOORS[0][0])
    for i in range(0, len(edge), 2):
        skin(edge[i], edge[i+1], FLOORS[0][0], FLOORS[1][1])
    skin(-W, W, FLOORS[1][1], PARAPET - .02)
    for c in BAYS:
        block(c-OPEN/2, c+OPEN/2, -D+.09, face, FLOORS[0][1], FLOORS[1][0], SPANDREL)
        # Pale diamond set into each spandrel.
        z, r, y = (FLOORS[0][1]+FLOORS[1][0])/2, .25, -D+.06
        m.quad((c, y, z-r), (c+r, y, z), (c, y, z+r), (c-r, y, z), PALE)
        # Rusticated jack arch over the third floor.
        a, z0, z1, y = OPEN/2, FLOORS[1][1]-.02, FLOORS[1][1]+.36, -D-.05
        m.quad((c-a, y, z0), (c+a, y, z0), (c+a+.2, y, z1), (c-a-.2, y, z1), PALE)
        if m.detail:
            w.box(s(c), z0-.02, .42, .14, .46, PALE, .07)
            for k in (-3, -2, -1, 1, 2, 3):
                x = c + k*a/3.6
                lean = .055*k
                m.quad((x-.02, y-.012, z0), (x+.02, y-.012, z0),
                       (x+lean+.02, y-.012, z1), (x+lean-.02, y-.012, z1), "a89f93")

    for f, (z0, z1) in enumerate(FLOORS):
        for b, c in enumerate(BAYS):
            window_group(m, w, s, f, b, c, z0, z1)

    shopfront(m, w, s)

    # Belt cornice between the shops and the offices.
    w.box(s(0), 5.0, 2*W+.12, .34, .42, TRIM, .17)
    w.box(s(0), 5.3, 2*W+.24, .48, .12, TRIM_LIGHT, .24)

    # Dentil frieze, bracketed cornice and low gabled parapet.
    w.box(s(0), 12.92, 2*W, .16, .36, TRIM, .08)
    w.box(s(0), 13.28, 2*W+.16, .62, .2, TRIM, .31)
    w.box(s(0), 13.48, 2*W+.24, .78, .2, TRIM_LIGHT, .39)
    if m.detail:
        for i in range(38):
            w.box(s(-W+.2+i*(2*W-.4)/37), 13.0, .17, .1, .16, TRIM_LIGHT, .21)
        for i in range(16):
            w.box(s(-W+.25+i*(2*W-.5)/15), 13.1, .17, .4, .18, TRIM_LIGHT, .3)
    x0, x1, peak = -3.15, 2.85, -.15
    ring = [(x0, PARAPET-.02), (x1, PARAPET-.02), (x1, 14.6), (peak, GABLE), (x0, 14.6)]
    y0, y1 = -D, -D+.35
    m.quad(*[(x, y0, z) for x, z in (ring[0], ring[1], ring[2], ring[4])], TRIM)
    m.tri(*[(x, y0, z) for x, z in (ring[4], ring[2], ring[3])], TRIM)
    m.quad(*[(x, y1, z) for x, z in (ring[1], ring[0], ring[4], ring[2])], PARTY)
    m.tri(*[(x, y1, z) for x, z in (ring[2], ring[4], ring[3])], PARTY)
    for (xa, za), (xb, zb) in zip(ring[1:], ring[2:]+ring[:1]):
        m.quad((xa, y0, za), (xa, y1, za), (xb, y1, zb), (xb, y0, zb), COPING)
    block(-W, W, -D+RECESS, -D+.35, 13.0, PARAPET-.02, PARTY, COPING)

    # Flagpole on the centre line, just behind the parapet.
    m.beam((peak, -10.45, 13.1), (peak, -10.45, POLE-.12), .075, "e3e2dc", 6, .04)
    m.box(peak, -10.45, POLE-.14, .18, .18, .14, "d9c48c")


def window_group(m, w, s, f, b, c, z0, z1):
    """One wide and two narrow double hung sashes in a timber frame."""
    w.panel(s(c), z0, OPEN, z1-z0, TRIM, -RECESS+.03)
    w.box(s(c), z0-.12, OPEN+.1, .4, .14, PALE if not m.detail else SPANDREL, -.12)
    for k, (x, width) in enumerate(((-1.33, .82), (0, 1.56), (1.33, .82))):
        u = s(c+x)
        on = (f, b, k) in ROOMS
        w.panel(u, z0+.14, width, z1-z0-.26, LIT if on else PANE, -RECESS+.07)
        if m.detail:
            mid = z0 + .14 + (z1-z0-.26)*.52
            w.panel(u, mid, width, .09, TRIM_LIGHT, -RECESS+.11)
            if k == 1:
                w.panel(u, z0+.14, .045, mid-z0-.14, TRIM_LIGHT, -RECESS+.1)
            # Small lights in the upper sash.
            top = z1-.12
            n = 4 if k == 1 else 3
            for i in range(1, n):
                w.panel(u-width/2+i*width/n, mid+.09, .035, top-mid-.09, TRIM_LIGHT, -RECESS+.1)
            for i in (1, 2):
                w.panel(u, mid+.09+i*(top-mid-.09)/3, width, .035, TRIM_LIGHT, -RECESS+.1)


def shopfront(m, w, s):
    """Timber shopfront: doors at both ends, seven sashes and a transom row."""
    out = -RECESS+.04
    w.panel(s(0), FOOT, SHOP_R-SHOP_L, SHOP_HEAD-FOOT, TRIM, out)
    left, right = -2.32, 2.32
    # Low panelled plinth between the doors.
    w.box(s(0), FOOT, 9.7, .12, STREET+.98-FOOT, TRIM_LIGHT, -RECESS+.1)
    glazing = (-4.02, -2.95, -1.5, 0, 1.5, 2.98, 4.05)
    for i, x in enumerate(glazing):
        width = 1.24 if 2 <= i <= 4 else .92
        lit = i in SHOPS
        w.panel(s(x), STREET+1.08, width, 1.72, LIT if lit else SHADE, out+.05)
        if m.detail:
            w.panel(s(x), STREET+1.08, .045, 1.72, TRIM_LIGHT, out+.08)
            w.panel(s(x), STREET+1.92, width, .045, TRIM_LIGHT, out+.08)
            w.panel(s(x), STREET+.25, width-.12, .5, TRIM, -RECESS+.18)
    for i, (x, width) in enumerate(((-5.62, 1.84), (-3.48, 1.98), (-1.5, 1.24), (0, 1.24),
                                    (1.5, 1.24), (2.98, .92), (4.05, .92), (5.62, 1.84))):
        w.panel(s(x), STREET+3.05, width, .86, SHADE, out+.05)
        if m.detail:
            for k in range(1, 4):
                w.panel(s(x-width/2+k*width/4), STREET+3.05, .03, .86, TRIM_LIGHT, out+.07)
    for x in (-5.62, 5.62):
        w.panel(s(x), FOOT, 1.84, STREET+2.72-FOOT, DARK, out+.02)
        for side in (-1, 1):
            w.panel(s(x+side*.44), STREET+.1, .8, 2.5, TRIM_LIGHT, out+.05)
            w.panel(s(x+side*.44), STREET+.85, .5, 1.55, SHADE, out+.08)
    for x in (left, right):
        w.box(s(x), FOOT, .3, .3, SHOP_HEAD-FOOT, TRIM_LIGHT, -.13)
        if m.detail:
            w.box(s(x), SHOP_HEAD-.3, .4, .38, .28, TRIM_LIGHT, -.1)
    if m.detail:
        w.box(s(0), STREET+2.86, SHOP_R-SHOP_L, .12, .12, TRIM_LIGHT, -RECESS+.12)


def rear(m):
    """Plain brick rear wall. Its openings are illustrative."""
    w = m.wall((W, D), (-W, D))
    for f, z in enumerate((6.2, 10.1)):
        for i in range(4):
            x = w.length*(i+.5)/4
            w.panel(x, z, 1.7, 2.1, "6f6a63", .03)
            for side in (-1, 1):
                on = (f, i) in REAR and side == 1
                w.panel(x+side*.4, z+.1, .7, 1.9, LIT if on else SHADE, .06)
            if m.detail:
                w.panel(x, z+1.02, 1.6, .07, "6f6a63", .09)
                w.box(x, z-.14, 1.9, .2, .14, PALE, .06)


def rooftop(m, block):
    def deck(y):
        return ROOF_FRONT + (ROOF_REAR-ROOF_FRONT)*(y+D)/(2*D)

    # Eight condensing units in two rows near the west corner.
    for x in (-4.55, -2.4):
        for y in (3.65, 5.25, 6.85, 8.35):
            z = deck(y)
            if m.detail:
                m.box(x, y, z-.05, 1.0, 1.0, .22, DARK, bottom=False)
                m.box(x, y, z+.17, .95, .95, .93, STEEL, bottom=False)
                m.column(x, y, z+1.1, .36, .03, DARK, 10)
            else:
                m.box(x, y, z-.05, .95, .95, 1.15, STEEL, bottom=False)
    # Slim duct on a curb from the units to a square hood, a flat hatch and
    # a small vent housing by the northeast parapet.
    block(-3.95, -3.35, -3.2, 2.6, 12.8, 14.45, STEEL, "aab1b3")
    block(-4.3, -3.0, -4.4, -3.2, 12.8, 14.5, STEEL, "aab1b3")
    block(5.35, 6.4, -5.4, -4.4, 12.8, 14.7, COPING, "aab1b3")
    if m.detail:
        m.box(-3.65, -3.8, 14.5, .8, .75, .04, DARK, bottom=False)
        m.box(-5.4, 1.5, 12.9, 1.25, 1.1, .28, "c2ab92", bottom=False)
        for x, y in ((1.2, -7.6), (3.6, 1.5), (.4, 5.4), (4.7, 7.2)):
            m.column(x, y, deck(y)-.03, .09, .5, STEEL, 7)
        m.rail([(-2.4, 2.9, deck(2.9)+.12), (-2.4, -.8, deck(-.8)+.12), (-3.1, -.8, deck(-.8)+.12)],
               .06, STEEL, 4)
