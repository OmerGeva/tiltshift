"""345 Montgomery Street, the granite and glass former banking hall.

Local metres. z=0 is the map's ground at the centre, 8.0 m in the survey datum.
Each side is drawn in (t, d): t runs along it, d is the distance from the centre.
"""
from art import glass, lit, metal

PLACE = dict(name="345 Montgomery Street", at=[-122.4030401, 37.7925382], angle=8.65,
             group="building", order=90, detail=54,
             view=[0, 0, 11, 19.1, 36, 110],
             replace=[[[-19.7, -19.4], [19.4, -19.4], [19.4, 19.4], [-19.7, 19.4]]])

GRANITE = "5f4f4c"
SHADE = "514441"
JOINT = "443936"
FRAME = metal("2f3034")
PANE = glass("4c5a62")
SILL = glass("3a444b")
SKYLIGHT = glass("76868d")
WOOD = "a87b4d"
ROOM = lit("eeb27c")
SLOT = lit("f0c98c")

TIP = 19.25        # outer corner of each pier
FACE = 17.4        # hanging granite band
GLASS = 15.3       # recessed hall window
EAVE = 18.9        # low wall below the sloping glass
TOP = 23.1
SOFFIT = 19.5
SPRING, DROP = 7.4, 5.3
FLOOR = 1.7        # underside of the low wall
HALF = 13.75       # the window stops at the splayed piers
BAYS = 10


def side(k, t, d):
    """East, north, west, south for k = 0, 1, 2, 3."""
    return [(d, t), (-t, d), (-d, -t), (t, -d)][k]


def build(m):
    def quad(k, points, paint):
        m.quad(*[(*side(k, t, d), z) for t, d, z in points], paint)

    def pane(k, a, b, lo, hi, d, paint):
        quad(k, [(a, d, lo), (b, d, lo), (b, d, hi), (a, d, hi)], paint)

    def post(k, t, w, lo, hi, d, depth, paint):
        """A vertical fin with its two returns. The back is never visible."""
        a, b = t - w/2, t + w/2
        pane(k, a, b, lo, hi, d + depth, paint)
        quad(k, [(a, d, lo), (a, d + depth, lo), (a, d + depth, hi), (a, d, hi)], paint)
        quad(k, [(b, d + depth, lo), (b, d, lo), (b, d, hi), (b, d + depth, hi)], paint)

    def level(k, a, b, near, far, z, paint, down=False):
        ring = [(a, near, z), (a, far, z), (b, far, z), (b, near, z)]
        quad(k, ring if down is False else ring[::-1], paint)

    # Diagonal piers. Their inner ends stand behind the window line.
    for sx, sy in ((1, 1), (-1, 1), (-1, -1), (1, -1)):
        ring = [(TIP, 17.55), (TIP, TIP), (17.55, TIP), (13.7, 15.4), (15.4, 13.7)]
        ring = [(x*sx, y*sy) for x, y in ring]
        if sx*sy < 0:
            ring.reverse()
        m.prism(ring, -4, TOP, GRANITE)

    # Roof slab above a perimeter gutter. Four shallow drains leave a raised X.
    e, z = 15.1, TOP + .6
    slab = [(-e, -e), (e, -e), (e, e), (-e, e)]
    m.sides(slab, 22.05, slab, z, "8b8780")
    for k in range(4):
        a, b, c = (*side(k, -e, e), z), (*side(k, e, e), z), (0, 0, z - .05)
        low = (*side(k, 0, 4), z - .35)
        for tri, tint in (((a, b, low), "b3ada0"), ((b, c, low), "aaa498"), ((c, a, low), "aaa498")):
            m.tri(*tri, tint)
    m.beam((16.3, 16.5, TOP - .1), (16.3, 16.5, TOP + 1.4), .09, FRAME, 4)

    for k in range(4):
        # Hanging band, parapet and gutter. The coping stops where the piers begin.
        w = 16.2
        pane(k, -w, w, SOFFIT, TOP, FACE, GRANITE)
        quad(k, [(-15, FACE - .7, TOP), (-15.7, FACE, TOP),
                 (15.7, FACE, TOP), (15, FACE - .7, TOP)], "6b5b57")
        quad(k, [(w, FACE - .7, 22.05), (-w, FACE - .7, 22.05),
                 (-w, FACE - .7, TOP), (w, FACE - .7, TOP)], SHADE)
        level(k, -w, w, 15.1, FACE - .7, 22.05, "77736d")
        level(k, -w, w, GLASS - .1, FACE, SOFFIT, WOOD, True)

        # Tall hall window, in a high light, main pane and lower strip.
        step = 2*HALF/BAYS
        pane(k, -HALF, HALF, SPRING, 9.5, GLASS, SILL)
        pane(k, -HALF, HALF, 9.5, 17.35, GLASS, PANE)
        pane(k, -HALF, HALF, 17.35, SOFFIT, GLASS, SILL)
        for i in range(BAYS):
            t = -HALF + (i + .5)*step
            seed = (i*7 + k*5) % 11
            if seed in (0, 3, 4, 8):      # parts of the coffered hall ceiling
                pane(k, t - 1.12, t + 1.12, 12.3, 14.9, GLASS + .05, ROOM)
                if m.detail:
                    for s in (-.38, .38):
                        pane(k, t + s - .05, t + s + .05, 12.3, 14.9, GLASS + .1, FRAME)
                    pane(k, t - 1.12, t + 1.12, 13.55, 13.67, GLASS + .1, FRAME)
        for i in range(BAYS + 1):
            t = -HALF + i*step
            if m.detail:
                post(k, t, .3, SPRING, SOFFIT, GLASS, .42, FRAME)
            else:
                pane(k, t - .17, t + .17, SPRING, SOFFIT, GLASS + .2, FRAME)
        for lo in (9.42, 17.27):
            pane(k, -HALF, HALF, lo, lo + .2, GLASS + .15, FRAME)

        # Sloping glass, clipped against the splayed sides of the piers.
        near, far = HALF, 17.3
        quad(k, [(-far, EAVE, DROP), (far, EAVE, DROP),
                 (near, GLASS, SPRING), (-near, GLASS, SPRING)], SKYLIGHT)
        ribs = 2*BAYS
        for i in range(ribs + 1):
            if not m.detail and i % 2:
                continue
            f = -1 + 2*i/ribs
            a, b, r, up = f*near, f*far, .09 if m.detail else .13, .14
            quad(k, [(b - r, EAVE, DROP + up), (b + r, EAVE, DROP + up),
                     (a + r, GLASS, SPRING + up), (a - r, GLASS, SPRING + up)], FRAME)

        # Projecting low wall: metal fins, narrow windows and granite base.
        far = 18.9
        pane(k, -far, far, FLOOR, DROP, EAVE, SHADE)
        pane(k, -17.3, 17.3, FLOOR + 1.05, DROP - .22, EAVE + .04, SILL)
        level(k, -far, far, 16.6, EAVE, FLOOR, SHADE, True)
        cells = 24
        pitch = 34.6/cells
        for i in range(cells):
            t = -17.3 + (i + .5)*pitch
            if (i*5 + k*3) % 9 in (0, 4):
                pane(k, t - .42, t + .42, 3.2, 4.85, EAVE + .08, SLOT)
        for i in range(cells + 1):
            t = -17.3 + i*pitch
            if m.detail:
                post(k, t, .16, FLOOR + .6, DROP + .1, EAVE, .3, FRAME)
            elif i % 2 == 0:
                pane(k, t - .13, t + .13, FLOOR + .6, DROP, EAVE + .14, FRAME)

        # Recessed street windows between solid ends, below the overhang.
        pane(k, -17.6, 17.6, -4, FLOOR, 16.7, SHADE)
        pane(k, -11.8, 11.8, -2.6, 1.45, 16.75, PANE)
        for i in range(9):
            t = -10.4 + i*2.6
            if k in (0, 1) and i in (1, 3, 4, 7):
                pane(k, t - 1.15, t + 1.15, .55, 1.25, 16.8, SLOT)
            if m.detail:
                pane(k, t - 1.38, t - 1.22, -2.6, 1.45, 16.85, FRAME)

        if m.detail:
            # Panel joints in the polished granite band and pier faces.
            for i in range(1, 12):
                t = -FACE + i*2*FACE/12
                pane(k, t - .025, t + .025, SOFFIT, TOP, FACE + .03, JOINT)
            for lo in (3.2, 7.2, 11.2, 15.2, 19.2):
                for a, b in ((-TIP, -17.55), (17.55, TIP)):
                    pane(k, a, b, lo, lo + .06, TIP + .03, JOINT)

    # Plaza vestibule, projecting through the west canopy.
    x0, x1, y0, y1 = -19.6, -GLASS - .02, -8, 8.5
    ring = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    m.prism(ring, 1.5, 11, SHADE, "8d8780")
    a, b = -y1, -y0        # t runs southward on this side
    pane(2, a + .6, b - .6, 6.8, 10.2, 19.65, PANE)
    for i in range(7):
        t = a + .6 + i*(b - a - 1.2)/6
        pane(2, t - .1, t + .1, 6.8, 10.2, 19.72, FRAME)
        if i in (2, 3):
            pane(2, t + .25, t + 2.3, 9.2, 9.9, 19.7, SLOT)

    # Two soft entrance pools on Montgomery Street.
    for y in (-4, 4):
        m.light(18.3, y, 1.4, 5, "ffc98a")
