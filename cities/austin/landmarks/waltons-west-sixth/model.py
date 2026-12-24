"""Walton's, 609 West 6th Street · Austin, Texas.

Local +Y faces West 6th Street and +X faces the parking lot. Z = 0 is the
sidewalk in front of the building.
"""
from art import brick, glass, leaf, lit, metal, standing_seam, warm
from details import cafe, shrub

PLACE = {'name': "Walton's on West Sixth",
 'at': [-97.7490144, 30.2695472],
 'angle': -18.6,
 'group': 'building',
 'view': [1, 1, 4, 20.0, 54, -109],
 'detail': 67,
 'replace': [[0, 0, 3, 3]],
 'anchor': [1.3, 6, 10.4],
 'clear': [[.6, -.3, 13.4, 35.8]]}

BASE = -1.6
BUFF = brick("dccaa6")
REAR = brick("cdb992")
CREAM = "eee4cb"
COPING = "b9b3a5"
ROOF = "aaa7a0"
IRON = metal("37383a")
STEEL = metal("b4babb")
DARK = glass("3c474c")
ON = warm("6b5a40")

# Main block, alley wing, link and kitchen, from the 2017 survey returns.
W, E, S, N = -2.8, 5.4, -3.4, 15.5
ALLEY = -5.85
KITCHEN = (-.9, 7.25, -17.3, -7.7)


def box(m, a, b, c, d, z, top, paint, cap=None, bottom=False):
    """A box from its plan limits (west, east, south, north)."""
    m.box((a+b)/2, (c+d)/2, z, b-a, d-c, top-z, paint, top=cap, bottom=bottom)


def sashes(m, w, s, z, width, h, lights, on=()):
    """A grouped window. The same panes glow at both detail levels."""
    w.panel(s, z, width, h, CREAM, .05)
    step = (width-.12)/lights
    if m.detail:
        for i in range(lights):
            x = s-width/2+.06+step*(i+.5)
            w.panel(x, z+.1, step-.09, h-.2, ON if i in on else DARK, .085)
            w.panel(x, z+h*.68, step-.09, .06, CREAM, .11)
        w.box(s, z-.13, width+.26, .22, .13, COPING, .08)
        w.panel(s, z+h, width+.24, .2, REAR, .05)
        return
    w.panel(s, z+.1, width-.2, h-.2, DARK, .085)
    for i in on:
        w.panel(s-width/2+.06+step*(i+.5), z+.1, step-.09, h-.2, ON, .12)


def main_block(m):
    # Ground storey, notched behind the street piers for the open porch.
    a, b, back, head = W+.5, E-.55, 13.5, 3.75
    ring = [(W, S), (E, S), (E, N), (b, N), (b, back), (a, back), (a, N), (W, N)]
    m.sides(ring, BASE, ring, head, BUFF)
    m.cap([(a, back), (b, back), (b, N), (a, N)], .2, "a9a297")
    box(m, W, E, S, N, head, 8.3, BUFF, cap=False, bottom=True)

    # Low gable roof inside the parapets.
    ridge = 1.2
    m.quad((W, S, 8.27), (ridge, S, 9.05), (ridge, N, 9.05), (W, N, 8.27), ROOF)
    m.quad((ridge, S, 9.05), (E, S, 8.27), (E, N, 8.27), (ridge, N, 9.05), "b7b5ae")
    for lo, hi in ((W, W+.3), (E-.3, E)):
        box(m, lo, hi, S+.32, N-.36, 8.1, 8.69, BUFF, COPING)
    box(m, W, E, N-.36, N, 8.3, 9.18, BUFF, COPING)
    box(m, W, E, S, S+.32, 8.3, 9.3, BUFF, COPING)
    # Raised returns at the street corners.
    for lo, hi in ((W, W+.3), (E-.3, E)):
        box(m, lo, hi, N-1.35, N-.36, 8.69, 9.18, BUFF, COPING)

    street = m.wall((E, N), (W, N))
    sashes(m, street, 2.2, 5.55, 2.35, 1.72, 4)
    sashes(m, street, 5.95, 5.55, 2.35, 1.72, 4, (1,))

    # Recessed shopfront, with a transom above paired doors.
    shop = m.wall((b, back), (a, back))
    n, step = 4, shop.length/4
    shop.panel(shop.length/2, .2, shop.length, head-.2, CREAM, .03)
    for i in range(n):
        s = step*(i+.5)
        shop.panel(s, .48, step-.2, 1.95, ON if i in (0, 2) else DARK, .07)
        shop.panel(s, 2.64, step-.2, .82, ON if i == 1 else DARK, .07)
        if m.detail:
            shop.panel(s, .48, .08, 1.95, CREAM, .1)
            for t in (-1, 0, 1):
                shop.panel(s+t*step/4, 2.64, .05, .82, CREAM, .1)
    m.light((a+b)/2, 14.5, 3.3, 4.2, "ffbe78")
    if m.detail:
        for x in (-.5, 1.3, 3.1):
            m.column(x, 14.5, 3.32, .13, .2, lit("ffd9a0"), 6)

    # Shallow metal canopy over the sidewalk.
    lo, hi = -5.7, 4.75
    m.quad((hi, N, 4.52), (lo, N, 4.52), (lo, 16.75, 4.05), (hi, 16.75, 4.05), IRON)
    m.quad((lo, 16.75, 4.05), (lo, N, 4.52), (hi, N, 4.52), (hi, 16.75, 4.05), metal("7d8586"))
    box(m, lo, hi, 16.7, 16.78, 3.93, 4.08, IRON, bottom=True)
    if m.detail:
        for x in (-5.5, -2.7, .9, 4.5):
            m.wire((x, 16.7, 4.1), (x, N, 5.3), .025, IRON)

    lot = m.wall((E, S), (E, N))
    def at(v): return v-S
    for v, width, on in ((-.7, 1.8, ()), (2.7, 2.1, (2,)), (8.0, 2.1, ()), (13.0, 2.4, (0,))):
        sashes(m, lot, at(v), 5.55, width, 1.72, 3 if width < 2.3 else 4, on)
    sashes(m, lot, at(13.1), .75, 2.2, 2.35, 2, (1,))
    lot.panel(at(5.25), 4.2, 1.05, 2.2, CREAM, .05)
    lot.panel(at(5.25), 4.28, .82, 2.02, DARK, .08)
    lot.panel(at(4.6), .1, 1.15, 2.4, IRON, .05)
    sign(m, lot, at(10.45))

    # Estimated clerestory openings above the alley wing.
    alley = m.wall((W, N), (W, S))
    for s, on in ((4, ()), (9.4, (1,)), (14.8, ())):
        sashes(m, alley, s, 5.75, 1.7, 1.45, 3, on)


def sign(m, w, s):
    """A blank painted board with clipped corners and three hooded lamps."""
    def board(k, out, paint):
        x, y, c = 1.95-k, 1.17-k, .3
        p = [(-x, -y+c), (-x+c, -y), (x-c, -y), (x, -y+c),
             (x, y-c), (x-c, y), (-x+c, y), (-x, y-c)]
        p = [w.pt(s+a, 4.3+b, out) for a, b in p]
        for i in range(1, 7):
            m.tri(p[0], p[i], p[i+1], paint)
    board(0, .16, CREAM)
    board(.1, .2, "2c2a28")
    for d in (-1.2, 0, 1.2):
        if m.detail:
            m.wire(w.pt(s+d, 5.75, .04), w.pt(s+d, 6.0, .75), .025, IRON)
            m.wire(w.pt(s+d, 6.0, .75), w.pt(s+d, 5.72, .85), .025, IRON)
        m.light(*w.pt(s+d, 5.62, .8), 1.9, "ffc988")


def stair(m):
    """Outside flight to the upper floor, falling toward the street."""
    lo, hi = 5.52, 6.82
    runs = [(4.35, 4.2, 6.0, 4.2), (6.0, 4.2, 9.2, 2.12),
            (9.2, 2.12, 10.25, 2.12), (10.25, 2.12, 13.2, .22)]
    for a, z, b, t in runs:
        m.quad((lo, a, z), (hi, a, z), (hi, b, t), (lo, b, t), "bcb6a9")
        m.quad((lo, b, t-.24), (hi, b, t-.24), (hi, a, z-.24), (lo, a, z-.24), CREAM)
        # Solid outer guard, seen from both sides.
        m.quad((hi, a, z-.3), (hi, b, t-.3), (hi, b, t+.72), (hi, a, z+.72), CREAM)
        m.quad((hi-.06, b, t-.3), (hi-.06, a, z-.3), (hi-.06, a, z+.72), (hi-.06, b, t+.72), CREAM)
        if m.detail:
            m.beam((hi-.03, a, z+1), (hi-.03, b, t+1), .035, IRON, 4)
            for k in range(3):
                q = (k+.5)/3
                y, h = a+(b-a)*q, z+(t-z)*q
                m.wire((hi-.03, y, h+.7), (hi-.03, y, h+1), .02, IRON)
        if m.detail and z != t:
            count = 12
            for k in range(count):
                q = (k+.5)/count
                m.box((lo+hi)/2, a+(b-a)*q, z+(t-z)*q, hi-lo-.12, .2, .07, "d8d1c0", bottom=False)
    box(m, lo, hi, 4.29, 4.35, 3.9, 5.0, CREAM)
    for y, top in ((4.5, 3.96), (5.85, 3.96), (9.7, 1.88)):
        box(m, hi-.24, hi-.04, y-.1, y+.1, BASE, top, CREAM, cap=False)


def alley_wing(m):
    """Narrow lean-to range. Its roof falls gently to the rear."""
    n, s, hi, lo = 15.35, -17.3, 4.76, 3.84
    east = W+.02
    def z(v): return lo+(hi-lo)*(v-s)/(n-s)
    # The wing broadens beside the kitchen, behind the link.
    m.quad((ALLEY, s, lo), (KITCHEN[0], s, lo), (KITCHEN[0], S, z(S)), (ALLEY, S, z(S)), "bab7af")
    m.quad((ALLEY, S, z(S)), (east, S, z(S)), (east, n, hi), (ALLEY, n, hi), "bab7af")
    # Party wall with a low coping.
    box(m, ALLEY, ALLEY+.42, s, n-.3, BASE, 5.0, REAR, COPING)
    box(m, ALLEY, W, n-.3, n, BASE, 5.24, BUFF, COPING)
    w = m.wall((W, n), (ALLEY, n))
    w.panel(1.55, .2, 2.2, 3.2, CREAM, .04)
    w.panel(1.0, .34, .9, 2.25, DARK, .08)
    w.panel(2.1, .34, .9, 2.25, ON, .08)
    w.panel(1.55, 2.75, 2.0, .52, DARK, .08)


def link(m):
    box(m, -3.5, E, KITCHEN[3], S, BASE, 4.96, REAR, "b1aea6")
    if m.detail:
        for i in range(9):
            box(m, -3.38+i*.98, -3.26+i*.98, KITCHEN[3]+.3, S-.1, 4.96, 5.01, "c2bfb7")
    w = m.wall((E, KITCHEN[3]), (E, S))
    sashes(m, w, 2.2, 1.6, 1.5, 1.5, 3)


def kitchen(m):
    a, b, c, d = KITCHEN
    top, roof, t = 5.8, 4.82, .28
    box(m, a, b, c, d, BASE, roof, REAR, "c9c6bd")
    box(m, a, b, c, c+t, roof, top, REAR, COPING)
    box(m, a, b, d-t, d, roof, top, REAR, COPING)
    box(m, a, a+t, c+t, d-t, roof, top, REAR, COPING)
    box(m, b-t, b, c+t, d-t, roof, top, REAR, COPING)
    # Parapet continued behind the alley wing.
    box(m, ALLEY+.42, a, c, c+t, BASE, 5.0, REAR, COPING)

    # Exhausts, condensers and ducts keep their surveyed heights.
    for k, (x0, x1, y0, y1, z) in enumerate([
            (1.0, 2.6, -14.1, -11.4, 6.2), (.4, 2.1, -9.3, -8.15, 6.24),
            (5.3, 6.2, -13.3, -12.5, 6.0), (5.3, 6.1, -10.1, -9.4, 6.05),
            (3.4, 4.2, -13.6, -11.5, 5.4), (4.4, 5.2, -9.3, -8.7, 5.5),
            (.8, 2.7, -16.3, -15.7, 5.55), (-.45, .35, -15.4, -14.6, 5.75)]):
        box(m, x0, x1, y0, y1, roof+(.1 if m.detail else 0), z, STEEL, "d3d5d1")
        if m.detail:
            x, y, r = (x0+x1)/2, (y0+y1)/2, min(x1-x0, y1-y0)*.34
            m.column(x, y+(.55 if k == 0 else 0), z, r, .05, "555b5d", 10)
            if k == 0:
                m.column(x, y-.65, z, r, .05, "555b5d", 10)
            w = m.wall((x1, y0), (x1, y1))
            for j in range(3):
                w.panel(w.length/2, roof+.25+j*(z-roof-.3)/3, w.length-.16, .06, "7c8485", .02)
    if m.detail:
        m.beam((2.6, -12.4, 5.15), (5.3, -12.8, 5.15), .09, STEEL, 6)
        m.beam((2.1, -8.8, 5.12), (4.4, -9.0, 5.12), .08, STEEL, 6)

    # Covered service deck at the back, supported on slim posts.
    m.quad((ALLEY, -18.9, 2.82), (3.6, -18.9, 2.82), (3.6, c, 3.72), (ALLEY, c, 3.72), standing_seam("8c9697"))
    m.quad((3.6, -18.9, 2.76), (ALLEY, -18.9, 2.76), (ALLEY, c, 3.66), (3.6, c, 3.66), IRON)
    box(m, ALLEY, 3.6, -18.93, -18.87, 2.66, 2.84, IRON, bottom=True)
    for x in (ALLEY+.12, -2.7, .5, 3.45):
        box(m, x-.06, x+.06, -18.86, -18.74, BASE, 2.7, IRON, cap=False)
    w = m.wall((ALLEY, c), (b, c))
    for x, on in ((2.2, False), (6.4, True), (11.1, False)):
        w.panel(x, -.3, 1.1, 2.3, CREAM, .04)
        w.panel(x, -.22, .88, 2.1, ON if on else IRON, .07)


def planting(m):
    # Wall vines beneath the stair, followed by a narrow bed.
    green = leaf("5f7d3f")
    w = m.wall((E, S), (E, N))
    # Uneven strands keep the climbing cover from reading as a painted panel.
    for i, h in enumerate((2.1, 3.3, 3.9, 3.2, 3.6, 2.7, 2.9, 1.9, 0, 1.5, 2.1, 1.3)):
        if h:
            w.panel(.5+.82*i, -.4, .86, h, green if i % 2 else leaf("6f8d49"), .1+.012*(i % 2))
            if m.detail:
                x, y = w.xy(.5+.82*i, .12)
                m.ellipsoid(x, y, h-.45, .2, .5, .42, green, 6, 4)
    for i, y in enumerate((-2.7, -1.5, -.2, 1.0, 2.2, 3.4, 7.0, 8.2, 11.2)):
        if m.detail or i % 2 == 0:
            shrub(m, 6.1+.12*(i % 3), y, -.25, .5+.08*(i % 2),
                  ("5b7c40", "6f8c4a", "4f6e3b")[i % 3], 7 if m.detail else 5)
    if m.detail:
        with m.drape():
            cafe(m, .4, 14.55, .1, None)
            cafe(m, 3.2, 14.55, .1, None, 1)


def build(m):
    main_block(m)
    alley_wing(m)
    link(m)
    kitchen(m)
    stair(m)
    planting(m)
