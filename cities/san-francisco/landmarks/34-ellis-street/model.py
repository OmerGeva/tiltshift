"""24-34 Ellis Street, a cut-down 1907 store behind a 2000s street front.

Local axes follow the block. -y faces Ellis Street. Heights in this file are
written above the Ellis Street sidewalk (12.7 m NAVD88) and lowered by STREET,
because the map ground at the anchor is 13.38 m. See source.json.
"""
from art import ashlar, glass, metal, warm

PLACE = dict(name="34 Ellis Street", at=[-122.4067724, 37.7858971], angle=9.37,
             group="building", view=[0, -12.5, 6, 20.05, 36, -33], detail=54,
             replace=[[(-7.1, 18.5), (-7.3, 4.0), (-7.4, -17.9), (6.9, -17.9), (6.7, 1.5), (6.9, 18.5)]])

STREET = -.68
# Party walls meet the neighbouring survey outlines, so no slit shows between them.
W, REAR_W, E = -7.95, -7.3, 7.35
FACE, BACK, REAR = -18.15, -17.25, 18.7
LOW = 24.0                          # back of the one-storey rear part
LEFT, RIGHT = -1.95, 5.85           # the one large opening, under the canopy
RIDGE, HIGH, EAVE = -.4, 8.45, 7.05
SILL, HEAD = 6.4, 11.0              # tall upper glazing
BAND0, BAND1 = 4.4, 5.9             # transom band above the canopy

STONE = ashlar("b2b6b3")
REVEAL = "8d9290"
CAP = "a3a8a7"
PALE = "d3d5d1"
STUCCO = "bcbdb8"
ROOF = "d2d2cd"
PATCH = "bfc0bb"
UNIT = "dcddd9"
DUCT = "b9bdbb"
FAN = metal("6c7475")
FRAME = metal("6f7778")
PANE = glass("4c5d62")
DRAPE = glass("bcc6c3")
SHOP = glass("334046")
ROOM = warm("d2c3a3")
# Lights in use after dark, the same at both levels. Four bays of three panes.
UPPER_ON = {4, 9}
BAND_ON = {2}


def z(h):
    return h+STREET


def box(m, x0, x1, y0, y1, h0, h1, tint, top=None, bottom=False):
    m.box((x0+x1)/2, (y0+y1)/2, z(h0), x1-x0, y1-y0, h1-h0, tint, top=top, bottom=bottom)


def south(m, x0, x1, h0, h1, y, tint):
    m.quad((x0, y, z(h0)), (x1, y, z(h0)), (x1, y, z(h1)), (x0, y, z(h1)), tint)


def roof_at(x):
    run = RIDGE-W if x < RIDGE else E-RIDGE
    return HIGH-(HIGH-EAVE)*abs(x-RIDGE)/run


def shell(m):
    foot = -2.2
    for x, a, u, b in ((REAR_W, REAR, W, BACK), (E, BACK, E, REAR)):
        m.quad((x, a, z(foot)), (u, b, z(foot)), (u, b, z(EAVE)), (x, a, z(EAVE)), STUCCO)
    # Shallow gable, front to back, stopped by a kerb at the rear.
    m.quad((W, BACK, z(EAVE)), (RIDGE, BACK, z(HIGH)), (RIDGE, REAR, z(HIGH)), (REAR_W, REAR, z(EAVE)), ROOF)
    m.quad((RIDGE, BACK, z(HIGH)), (E, BACK, z(EAVE)), (E, REAR, z(EAVE)), (RIDGE, REAR, z(HIGH)), ROOF)
    m.quad((E, REAR, z(foot)), (REAR_W, REAR, z(foot)), (REAR_W, REAR, z(EAVE)), (E, REAR, z(EAVE)), STUCCO)
    m.tri((E, REAR, z(EAVE)), (REAR_W, REAR, z(EAVE)), (RIDGE, REAR, z(HIGH)), STUCCO)
    box(m, -4.4, 4.1, 18.1, 18.72, 7.3, 9.2, STUCCO, PALE)
    # One-storey part filling the back of the lot.
    box(m, -7.2, 5.9, REAR+.02, LOW, foot, 4.8, STUCCO, PATCH)
    if m.detail:
        box(m, 2.2, 4.6, 20.3, 21.9, 4.8, 6.1, UNIT)


def front(m):
    """A thick street wall with one deep opening and a projecting cornice."""
    foot = -2.2
    box(m, W, LEFT, FACE, BACK, foot, 12.45, STONE, top=False)
    box(m, RIGHT, E, FACE, BACK, foot, 12.45, STONE, top=False)
    south(m, LEFT, RIGHT, HEAD, 12.45, FACE, STONE)
    m.quad((RIGHT, BACK, z(6.5)), (LEFT, BACK, z(6.5)), (LEFT, BACK, z(12.45)), (RIGHT, BACK, z(12.45)), STUCCO)
    # Cornice: a sloping underside, a thin edge and a top falling to the roof.
    path = [(FACE, 12.4), (FACE-.8, 12.9), (FACE-.83, 13.15), (-18.0, 13.05), (BACK, 12.45)]
    for (a, h), (b, k) in zip(path, path[1:]):
        m.quad((W, a, z(h)), (E, a, z(h)), (E, b, z(k)), (W, b, z(k)), CAP)
    for x in (W, E):
        for p, q in zip(path[1:], path[2:]):
            ring = [(x, path[0][0], z(path[0][1])), (x, p[0], z(p[1])), (x, q[0], z(q[1]))]
            m.tri(*(ring if x == E else ring[::-1]), CAP)

    # Underside of the head, above the recessed glazing.
    inner = -17.72
    m.quad((LEFT, inner, z(HEAD)), (RIGHT, inner, z(HEAD)), (RIGHT, FACE, z(HEAD)), (LEFT, FACE, z(HEAD)), REVEAL)
    # Twelve narrow panes, with pale drapes behind most of them.
    n, step = 12, (RIGHT-LEFT)/12
    south(m, LEFT, RIGHT, SILL, HEAD, inner, PANE)
    for i in range(n):
        x = LEFT+i*step
        if i in UPPER_ON:
            south(m, x+.1, x+step-.1, SILL+.15, HEAD-.15, inner-.05, ROOM)
        elif i % 3 != 2:
            south(m, x+.1, x+step-.1, SILL+.15, HEAD-.15, inner-.05, DRAPE)
    for i in range(1, 4):
        x = LEFT+3*i*step
        box(m, x-.07, x+.07, inner-.2, inner, SILL, HEAD, FRAME, top=False)
    if m.detail:
        for i in range(1, n):
            if i % 3:
                south(m, LEFT+i*step-.035, LEFT+i*step+.035, SILL, HEAD, inner-.1, FRAME)
        box(m, LEFT, RIGHT, inner-.16, inner, HEAD-.12, HEAD-.01, FRAME)
    # Pale spandrel, then a low band of glass in four lights.
    box(m, LEFT, RIGHT, FACE+.08, BACK, BAND1, SILL, PALE, bottom=True)
    south(m, LEFT, RIGHT, BAND0, BAND1, inner, PANE)
    wide = (RIGHT-LEFT)/4
    for i in range(4):
        x = LEFT+i*wide
        if i in BAND_ON:
            south(m, x+.15, x+wide-.15, BAND0+.12, BAND1-.12, inner-.05, ROOM)
        if i:
            box(m, x-.06, x+.06, inner-.16, inner, BAND0, BAND1, FRAME, top=False)
    # Canopy, measured. Its thin edge is the strongest line at street level.
    box(m, LEFT, RIGHT, -19.1, BACK, 4.02, 4.3, CAP, PALE, bottom=True)

    shop(m)
    if m.detail:
        for x in (LEFT+1.3, LEFT+3.9, LEFT+6.5):
            box(m, x-.16, x+.16, -18.8, -18.48, 3.97, 4.01, warm("ffe2b0"), top=False, bottom=True)
        # Joints line up with the opening and the canopy.
        for h in (4.3, 6.4, 11.0):
            south(m, W, LEFT, h-.02, h+.02, FACE-.02, REVEAL)


def shop(m):
    """Recessed entrance. The west bay is a solid pale panel."""
    deep, panel = -16.6, LEFT+1.9
    south(m, LEFT, panel, -1.2, 4.02, FACE+.3, PALE)
    m.quad((panel, FACE+.3, z(-1.2)), (panel, deep, z(-1.2)), (panel, deep, z(4.02)), (panel, FACE+.3, z(4.02)), REVEAL)
    m.quad((RIGHT, deep, z(-1.2)), (RIGHT, BACK, z(-1.2)), (RIGHT, BACK, z(4.02)), (RIGHT, deep, z(4.02)), REVEAL)
    m.quad((panel, FACE, z(.02)), (RIGHT, FACE, z(.02)), (RIGHT, deep, z(.02)), (panel, deep, z(.02)), PATCH)
    south(m, panel, RIGHT, 0, 4.02, deep, SHOP)
    lane = (RIGHT-panel)/4
    south(m, panel+2*lane+.1, panel+3*lane-.1, .35, 2.6, deep-.04, ROOM)
    if m.detail:
        for i in range(1, 4):
            box(m, panel+i*lane-.04, panel+i*lane+.04, deep-.1, deep, 0, 4.02, FRAME, top=False)
        box(m, panel, RIGHT, deep-.1, deep, 2.75, 2.85, FRAME, bottom=True)
        for i in (.93, 1.07):
            x = panel+lane*i
            box(m, x-.02, x+.02, deep-.2, deep-.15, .8, 1.9, PALE, bottom=True)


def plant(m):
    """Rooftop units and ducts, placed from laser returns."""
    units = [(-5.0, -3.0, -8.5, -6.95, 9.65), (2.0, 5.3, -8.6, -7.0, 9.4),
             (-5.4, -3.2, 6.3, 7.5, 9.0), (2.0, 4.9, 5.95, 7.45, 9.65), (-2.95, -1.7, -8.0, -6.9, 10.15)]
    for x0, x1, y0, y1, top in units:
        base = min(roof_at(x0), roof_at(x1))-.05
        box(m, x0, x1, y0, y1, base, top, UNIT)
        if m.detail:
            for k in ((.28, .72) if x1-x0 > 1.6 else (.5,)):
                m.column(x0+(x1-x0)*k, (y0+y1)/2, z(top), .42, .1, FAN, 10)
    ducts = [(-1.75, -.95, -12.4, -8.0, 9.35), (1.5, 5.6, -6.2, -5.1, 9.3), (5.35, 6.3, -8.2, -5.1, 9.0),
             (-2.0, 0.3, 7.5, 8.0, 9.9), (.4, 2.0, 7.05, 7.45, 9.6), (1.45, 2.05, 3.7, 5.95, 9.25)]
    for x0, x1, y0, y1, top in ducts:
        box(m, x0, x1, y0, y1, min(roof_at(x0), roof_at(x1))-.05, top, DUCT)
    # Low kerbs near the back corner.
    for x0, x1, y0, y1, up in ((-5.4, -3.6, 14.0, 16.9, .45),):
        box(m, x0, x1, y0, y1, roof_at(x0)-.05, roof_at(x1)+up, PATCH)
    if m.detail:
        # A pipe runs from the rear units to the west wall.
        run = [(-5.6, 6.5), (-5.6, 8.8), (-5.1, 9.4), (-6.2, 11.1), (-6.9, 11.7), (-6.9, 16.0)]
        m.rail([(x, y, z(roof_at(x)+.8)) for x, y in run], .16, DUCT, 5)
        for x, y in ((-5.6, 7.9), (-6.2, 11.1), (-6.9, 14.0)):
            box(m, x-.08, x+.08, y-.08, y+.08, roof_at(x)-.05, roof_at(x)+.7, FAN)
        # Seams across the membrane.
        for y in (-13.5, -2.0, 2.0, 12.0):
            for a, b in ((-7.2, RIDGE), (RIDGE, E-.1)):
                m.quad((a, y, z(roof_at(a)+.02)), (b, y, z(roof_at(b)+.02)),
                       (b, y+.09, z(roof_at(b)+.02)), (a, y+.09, z(roof_at(a)+.02)), PATCH)


def build(m):
    shell(m)
    front(m)
    plant(m)
