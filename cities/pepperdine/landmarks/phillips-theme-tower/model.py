"""Phillips Theme Tower: two tapered stucco slabs with a cross in the slot between.

Local +X points southeast and +Y northeast after rotation. The southeast and
northwest faces carry the slot and the cross. Heights are above the tower's
own foot, 105.8 m in the USGS survey.
"""

PLACE = dict(name="Phillips Theme Tower", at=[-118.7037557, 34.0391882],
             angle=-44.5, group="attraction",
             view=[0, 0, 18, 19.75, 62, -30], detail=14, replace=[])

STUCCO = "ece3d2"              # Plain paint, since masonry() draws windows
SHADE = "d3c8b5"               # Reveals inside the slot and the groove
PANEL = "594e46"               # Dark unlit inlay behind the cross

# Lidar measurements in metres
FACE = 1.56                    # Half the depth between the two cross faces
SLOT = (-.33, .19)             # Inner faces of the slabs
OUTER = ((-2.33, .0174), (2.06, -.0144))   # Offset and taper of each long side
EAVE, RIDGE = 37.75, 38.3      # Each roof rises toward the slot
INLAY = (15.2, 31.6)           # Foot and top of the inlay
# Lidar finds the groove near 27.7 m. Its height and arm ends are estimates.
BAR = (27.4, 28.0)
ARMS = (-1.42, 1.28)
BACK = 1.18
FOOT = -1.5                    # Buried skirt for the sloping ground


def slab(m, side):
    s = -1 if side == 0 else 1
    inner, arm = SLOT[side], ARMS[side]
    base, lean = OUTER[side]
    out = lambda z: base+lean*z
    lo, hi = BAR

    def face(points, paint, flip=False):
        """A convex polygon. The first winding suits the northeast slab."""
        if (s < 0) != flip:
            points = points[::-1]
        for b, c in zip(points[1:], points[2:]):
            m.tri(points[0], b, c, paint)

    for x, back in ((FACE, BACK), (-FACE, -BACK)):
        flip = x < 0
        # Wall around the crossbar groove
        face([(x, arm, lo), (x, inner, lo), (x, inner, FOOT),
              (x, out(FOOT), FOOT), (x, out(lo), lo)], STUCCO, flip)
        face([(x, arm, lo), (x, out(lo), lo), (x, out(hi), hi), (x, arm, hi)], STUCCO, flip)
        face([(x, arm, hi), (x, out(hi), hi), (x, out(EAVE), EAVE),
              (x, inner, RIDGE), (x, inner, hi)], STUCCO, flip)
        # Groove
        face([(back, inner, lo), (back, arm, lo), (back, arm, hi), (back, inner, hi)], PANEL, flip)
        face([(x, inner, lo), (x, arm, lo), (back, arm, lo), (back, inner, lo)], SHADE, flip)
        face([(back, inner, hi), (back, arm, hi), (x, arm, hi), (x, inner, hi)], SHADE, flip)
        face([(x, arm, lo), (x, arm, hi), (back, arm, hi), (back, arm, lo)], SHADE, flip)
    # Long outer side, roof, and the wall facing the slot
    face([(FACE, out(FOOT), FOOT), (-FACE, out(FOOT), FOOT),
          (-FACE, out(EAVE), EAVE), (FACE, out(EAVE), EAVE)], STUCCO)
    face([(FACE, inner, RIDGE), (FACE, out(EAVE), EAVE),
          (-FACE, out(EAVE), EAVE), (-FACE, inner, RIDGE)], STUCCO)
    for x, z, w, top in ((FACE, FOOT, -FACE, lo), (BACK, lo, -BACK, hi), (FACE, hi, -FACE, RIDGE)):
        face([(x, inner, z), (x, inner, top), (w, inner, top), (w, inner, z)], SHADE)


def build(m):
    slab(m, 0)
    slab(m, 1)
    a, b = SLOT
    z, top = INLAY
    m.quad((BACK, a, z), (BACK, b, z), (BACK, b, top), (BACK, a, top), PANEL)
    m.quad((-BACK, b, z), (-BACK, a, z), (-BACK, a, top), (-BACK, b, top), PANEL)
    m.quad((-BACK, a, top), (BACK, a, top), (BACK, b, top), (-BACK, b, top), SHADE)
    m.quad((-BACK, b, z), (BACK, b, z), (BACK, a, z), (-BACK, a, z), SHADE)
    if m.detail:
        # Narrow stucco sills at both ends of the inlay
        for x in (BACK+.13, -BACK-.13):
            for h in (z-.12, top):
                m.box(x, (a+b)/2, h, .26, b-a, .12, STUCCO)
