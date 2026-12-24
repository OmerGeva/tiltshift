"""Eight-story 1915 loft building. Local +Y faces East 46th Street, +X is east."""
from math import sqrt

from art import ashlar, brick, glass, metal, window, warm

PLACE = dict(name="12 East 46th Street", at=[-73.97821427, 40.75546086],
             angle=-28.97, group="building", detail=60,
             replace=[[0, 0, 5, 5]], anchor=[0, 6, 31],
             view=[0, 7, 18, 20.15, 36, 166])

WIDTH, DEPTH, ROOF = 14.92, 27.44, 29.74   # surveyed rectangle and roof
W, F = WIDTH/2, DEPTH/2
REVEAL = .5
CREST = ROOF+.75
OUTER, MIDDLE = 1.15, 1.35
OPEN = (WIDTH-2*OUTER-MIDDLE)/2
BAYS = (-(MIDDLE+OPEN)/2, (MIDDLE+OPEN)/2)
PIERS = ((-W+OUTER/2, OUTER), (0, MIDDLE), (W-OUTER/2, OUTER))
SHOP, THIRD, TOP = 4.55, 8.65, 25.35
STEP = (TOP-THIRD)/5

STONE = ashlar("d8d4c8")
TRIM = "c9c3b4"
SHADE = "8f897d"
IRON = metal("45464a")
SASH = metal("303338")
PANE = glass("4f626e")
SIDE = brick("ab9c88")
DECK = "a5a29b"
CURB = "bdbab2"
PLANT = metal("a3a8aa")
RUST = "80604f"

# Occupied panes: floor (0 is the third), bay, light from west to east.
OCCUPIED = {(0, 1, 0), (0, 1, 1), (1, 0, 2), (2, 1, 3), (3, 0, 0),
            (3, 0, 1), (4, 1, 2)}
REAR_LIT = {(1, 4), (3, 1), (4, 2), (6, 5)}


def front(m, x, z, w, h, paint, y=F):
    """One street-facing rectangle."""
    m.quad((x+w/2, y, z), (x-w/2, y, z), (x-w/2, y, z+h), (x+w/2, y, z+h), paint)


def slab(m, x, z, w, h, paint, out=0., back=REVEAL):
    """A front member running from the glass line to `out` beyond the lot face."""
    m.box(x, F+(out-back)/2, z, w, back+out, h, paint)


def upper_bay(m, floor, bay):
    x, z = BAYS[bay], THIRD+floor*STEP
    glassline, low, high = F-REVEAL+.04, z+.12, STEP-.86
    pitch = OPEN/4
    if not m.detail:
        front(m, x, low, OPEN, high, PANE, glassline)
    for i in range(4):
        px = x+(i-1.5)*pitch
        lit = (floor, bay, i) in OCCUPIED
        if m.detail or lit:
            front(m, px, low+.08, pitch-.2, high-.16,
                  window("8d8a78") if lit else PANE, glassline+.03)
        if m.detail:
            front(m, px, low+high*.52, pitch-.18, .09, SASH, glassline+.08)
            front(m, px, low+.34, pitch-.18, .06, SASH, glassline+.08)
    if m.detail:
        front(m, x, low, OPEN, high, SASH, glassline)
    for i, width in ((1, .24), (2, .13), (3, .24)):
        mx = x+(i-2)*pitch
        if m.detail:
            m.box(mx, F-REVEAL+.15, low, width, .3, high, IRON)
        else:
            front(m, mx, low, width, high, IRON, glassline+.09)
    # The spandrel over this row carries a projecting sill for the next floor.
    top = z+STEP
    if floor < 4:
        slab(m, x, top-.74, OPEN, .86, STONE, -.12, REVEAL)
        if m.detail:
            slab(m, x, top-.06, OPEN, .18, TRIM, .06, .18)
            slab(m, x, top-.17, OPEN, .1, SHADE, -.04, .1)
            slab(m, x, top-.72, OPEN, .13, TRIM, -.02, .12)
    else:
        slab(m, x, top-.74, OPEN, .74, STONE, -.04, REVEAL)


def arched_floor(m, bay):
    """The wide segmental opening over each shop, set in dark-painted metal."""
    x = BAYS[bay]
    base, spring, rise, top = SHOP+.18, 6.95, .62, THIRD-.35
    half = OPEN/2-.12
    glassline = F-REVEAL+.04
    pitch = 2*half/5
    front(m, x, base, OPEN, top-base, PANE, glassline)
    for i in range(5):
        if (bay, i) in {(1, 0), (1, 1), (0, 3)}:
            front(m, x+(i-2)*pitch, base+.06, pitch-.14, 1.78,
                  warm("8c7a62"), glassline+.04)
    for i in range(1, 5):
        front(m, x+(i-2.5)*pitch, base, .11, top-base, SASH, glassline+.09)
    if m.detail:
        front(m, x, base+1.88, 2*half, .1, SASH, glassline+.12)
    n = 12 if m.detail else 6
    radius = (half*half+rise*rise)/(2*rise)

    def at(i):
        u = half*(2*i/n-1)
        return x+u, spring+rise-radius+sqrt(radius*radius-u*u)
    y = F-.08
    for i in range(n):
        (a, za), (b, zb) = at(i), at(i+1)
        m.quad((b, y, zb), (a, y, za), (a, y, top), (b, y, top), IRON)
        if m.detail:   # shaded underside of the arch
            m.quad((a, y, za), (b, y, zb), (b, glassline, zb), (a, glassline, za), SASH)
    for side in (-1, 1):
        front(m, x+side*(OPEN/2-.06), base, .12, top-base, IRON, y)
    if m.detail:
        slab(m, x, spring+rise+.02, .42, .42, IRON, .08, .16)


def shop(m, bay):
    x = BAYS[bay]
    y = F-REVEAL+.06
    front(m, x, .0, OPEN, 3.45, SASH, y-.02)
    slab(m, x, 3.45, OPEN, SHOP-3.45+.18, metal("323338"), -.1)
    widths = (1.95, 1.15, 1.95) if bay == 0 else (1.55, 2.1, 1.4)
    left = x-sum(widths)/2-.16
    for i, w in enumerate(widths):
        cx = left+w/2
        left += w+.16
        door = (bay, i) in ((0, 1), (1, 2))
        low = .08 if door else .5
        lit = (bay, i) in ((0, 0), (1, 1))
        front(m, cx, low, w, 2.55-low, warm("9a7750") if lit else glass("53636a"), y+.03)
        front(m, cx, 2.67, w, .66, glass("5c6d74"), y+.03)
        if m.detail and door:
            front(m, cx+.32, .95, .06, .6, PLANT, y+.08)
    if m.detail:
        slab(m, x, .08, OPEN, .3, IRON, -.22, REVEAL)


def arcade(m, bay):
    x, pitch = BAYS[bay], OPEN/4
    wall = m.wall((x+OPEN/2, F-.12), (x-OPEN/2, F-.12))
    for i in range(4):
        s = (i+.5)*pitch
        lit = (bay, i) in {(0, 1), (1, 3)}
        if m.detail:
            wall.arch(s, TOP+.48, 1.2, 2.62, TRIM, .03, 8)
            wall.arch(s, TOP+.48, 1.04, 2.5, SASH, .06, 8)
        wall.arch(s, TOP+.54, .9, 2.34, window("8d8a78") if lit else PANE, .09,
                  8 if m.detail else 4)
        if m.detail:
            wall.panel(s, TOP+1.62, .9, .07, SASH, .12)
    if m.detail:
        for i in range(5):
            s = min(max(i*pitch, .1), OPEN-.1)
            wall.box(s, TOP+.3, .2, .16, 3.05, STONE)
            wall.box(s, TOP+3.35, .32, .28, .2, TRIM)
        wall.box(OPEN/2, CREST-.16, OPEN, .3, .17, TRIM)


def street(m):
    for x, w in PIERS:
        slab(m, x, 0, w, THIRD-.35, IRON)
        slab(m, x, THIRD, w, TOP-THIRD, STONE)
        slab(m, x, TOP+.3, w*.88, CREST-TOP-.05, STONE)
        slab(m, x, CREST+.25, w+.02, .2, TRIM, .16, REVEAL+.1)
        if m.detail:
            slab(m, x, CREST-.42, w*.56, .5, SHADE, .1, .12)
            slab(m, x, TOP-.72, w*.8, .56, TRIM, .12, .14)
            slab(m, x, THIRD+.02, w*.62, .6, TRIM, .09, .12)
            slab(m, x, 5.65, w*.52, 1.75, metal("55565a"), .07, .1)
            slab(m, x, 0, w+.02, .5, SASH, .05, .1)
    # Dark cornice over the arches, then the pale one below the arcade.
    slab(m, 0, THIRD-.35, WIDTH, .35, IRON, .3)
    slab(m, 0, TOP, WIDTH, .3, TRIM, .38)
    for bay, x in enumerate(BAYS):
        slab(m, x, TOP+.3, OPEN+.2, CREST-TOP-.3, STONE, -.12, REVEAL)
        shop(m, bay)
        arched_floor(m, bay)
        for floor in range(5):
            upper_bay(m, floor, bay)
        arcade(m, bay)
    if m.detail:
        for z, count, tint, out in ((THIRD-.47, 44, SASH, .16), (TOP-.12, 44, SHADE, .2)):
            for i in range(count):
                front(m, -W+(i+.5)*WIDTH/count, z, .17, .12, tint, F+out-.12)


def rear(m):
    """Plain back wall. Its opening pattern is illustrative."""
    wall = m.wall((-W, -F), (W, -F))
    for floor in range(7):
        z = SHOP+.9 if not floor else THIRD+(floor-1)*STEP+.85
        for i in range(6):
            s = WIDTH*(i+.5)/6
            wall.panel(s, z, 1.35, 1.85,
                       window("8d8a78") if (floor, i) in REAR_LIT else PANE, .05)
            if m.detail:
                wall.panel(s, z+.9, 1.35, .08, SASH, .09)
                wall.box(s, z-.14, 1.55, .24, .14, TRIM)


def roof(m):
    inner = F-REVEAL
    length = inner+F
    mid = (inner-F)/2
    for x, w, h in ((-W+.16, .32, .62), (.05, .34, .5), (W-.16, .32, .62)):
        m.box(x, mid, ROOF, w, length, h, CURB, bottom=False)
    for x, w in ((-W/2+.1, W-.45), (W/2, W-.45)):
        m.box(x, -F+.15, ROOF, w, .3, .45, CURB, bottom=False)
    # Low curbs and hatches in the west half.
    for x, y, w, d, h in ((-5.3, 8.2, 1.5, 1.4, .35), (-2.2, 7.2, 1.6, 1.4, .35),
                          (-5.3, 1.0, 2.1, 2.1, .7), (-2.1, .9, 2.1, 2.1, .7),
                          (-5.6, -6.1, 2., 3., .8), (-2.4, -6.7, 2.5, 3.1, .8)):
        m.box(x, y, ROOF, w, d, h, CURB, top="c6c4bd", bottom=False)
    # Condensers and pipe run across the middle of the roof.
    for x, y, w, d, h in ((-3.4, -2.4, 1.1, .9, 1.05), (-1.6, -2.5, 1.1, .9, 1.05),
                          (1.7, .5, 1.7, 1.5, 1.35), (1.8, -2.1, 1.7, 1.8, 1.35),
                          (4.2, 5.7, .7, .7, .8), (4.6, 4.5, .7, .7, .8)):
        m.box(x, y, ROOF+.18, w, d, h, PLANT, bottom=False)
        if m.detail:
            m.column(x, y, ROOF+.18+h, min(w, d)*.36, .06, SASH, 10)
            m.box(x, y, ROOF, w*.8, d*.8, .18, SASH, bottom=False)
    # Two small round vessels at the front of the east half.
    m.column(2.1, 6.6, ROOF, .95, 1.1, CURB, 12)
    if m.detail:
        for dx in (-.65, .65):
            for dy in (-.65, .65):
                m.box(1.5+dx, 3.9+dy, ROOF, .12, .12, .5, SASH, bottom=False)
    m.column(1.5, 3.9, ROOF+.5, 1.1, 1.7, RUST, 12, cap=False)
    m.column(1.5, 3.9, ROOF+2.2, 1.18, .45, "6b5447", 12, upper=.05)
    if not m.detail:
        m.column(1.5, 3.9, ROOF, .8, .5, SASH, 6, cap=False)
    if m.detail:
        m.beam((-7, -3.4, ROOF+.22), (-.4, -3.4, ROOF+.22), .07, PLANT)
        m.beam((-7, -3.7, ROOF+.22), (-.4, -3.7, ROOF+.22), .07, PLANT)
        for x, y in ((-.9, 3.6), (-2.9, 2.6), (3.6, 7.8)):
            m.column(x, y, ROOF, .18, .55, PLANT, 8)


def build(m):
    m.box(0, -REVEAL/2, 0, WIDTH, DEPTH-REVEAL, ROOF, SIDE, top=DECK, bottom=False)
    street(m)
    rear(m)
    roof(m)
