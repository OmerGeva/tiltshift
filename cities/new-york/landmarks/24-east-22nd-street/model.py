"""24 East 22nd Street. A red brick loft with a two-story stone frame and copper crown."""
from art import brick, ashlar, glass, metal, window, warm

PLACE = dict(name="24 East 22nd Street", at=[-73.988329, 40.7399213],
             angle=-29.44, group="building", view=[0, 11, 22, 19.68, 59, 139],
             detail=60, replace=[[(-3.6, -13.85), (3.6, -13.85), (3.6, 13.85), (-3.6, 13.85)]])

# Survey footprint, fitted as a rectangle. The street is at +y.
W, D, ROOF = 7.41, 27.96, 34.14
F = D / 2
BRICK = "a24c42"
STONE = "e3d3b8"
TRIM = "f2e6cf"
COPPER = "86b9a2"
VERDIGRIS = "a3cdb7"
PANEL = "e9ede8"
FRAME = "e6e3d6"
STUCCO = "cdc4a8"
PANE = glass("536b78")
IRON = "71877b"
# x and width of the three bays, west to east.
BAYS = [(-2.44, 1.27), (0, 2.42), (2.44, 1.27)]
FLOOR, RISE = 10.95, 3.53
LOGGIA = FLOOR + 5 * RISE      # sill of the eighth story, 28.6 m
CROWN = 32.05
LIT = {(0, 0), (1, 2), (3, 1), (4, 0)}


def slab(m, x0, x1, y0, y1, z0, z1, paint, top=None, bottom=False):
    m.box((x0 + x1) / 2, (y0 + y1) / 2, z0, x1 - x0, y1 - y0, z1 - z0, paint,
          top=top, bottom=bottom)


def build(m):
    red = brick(BRICK) if m.detail else BRICK
    party = brick(STUCCO) if m.detail else STUCCO
    h = W / 2
    # The rear block stops short of the facade so the windows and loggia are recessed.
    slab(m, -h, h, -F, F - .38, 0, LOGGIA, party, top=STONE)
    slab(m, -h, h, -F, F - 1.45, LOGGIA, ROOF, party, top=False)
    m.cap([(-h, -F), (h, -F), (h, F - 1.45), (-h, F - 1.45)], ROOF, "8f8a80")
    base(m, h)
    shaft(m, h, red)
    crown(m, h)
    sides(m, h)
    roof(m, h)


def base(m, h):
    stone = ashlar(STONE) if m.detail else STONE
    y = F - .38
    for s in (-1, 1):
        a, b = sorted((s * h, s * (h - .82)))
        slab(m, a, b, y, F + .05, 0, 10.05, stone, top=False)
        a, b = sorted((s * (h - .82), s * (h - 1.27)))
        slab(m, a, b, y, F - .1, 0, 9.0, PANEL, top=False)
    slab(m, -h, h, y, F + .05, 9.45, 10.05, stone, top=False, bottom=True)
    slab(m, -h + .82, h - .82, y, F - .1, 9.0, 9.45, PANEL, top=False, bottom=True)
    slab(m, -h, h, y, F + .2, 10.05, 10.5, TRIM, bottom=True)
    slab(m, -h, h, y, F + .42, 10.5, 10.85, STONE, bottom=True)
    # Plain white infill between the shop and the large second-story window.
    q = h - 1.27
    slab(m, -q, q, y, F - .14, 4.05, 5.75, PANEL, bottom=True)
    w = m.wall((q, y), (-q, y))
    w.panel(q, 5.75, 2 * q, 3.25, glass("5d747c"), .05)
    w.panel(q, .15, 2 * q, 3.9, glass("4c5553"), .05)
    # A single occupied pane upstairs, two low display lights in the shop.
    w.panel(q - 1.22, 5.95, 1.1, 2.75, window("9b9c89"), .09)
    for s in (-1.5, .75):
        w.panel(q + s, .4, 1.05, 2.35, warm("a28b6b"), .09)
    if m.detail:
        for s in (-1.82, -.62, .62, 1.82):
            w.box(q + s, 5.75, .09, .1, 3.25, FRAME, .1)
        w.box(q, 2.95, 2 * q, .12, .14, FRAME, .12)
        for s in (-2.05, -.9, .15, 1.35, 2.1):
            w.box(q + s, .15, .1, .12, 2.8, FRAME, .12)
        for s in (-1, 1):
            for i in range(13):
                m.box(s * (h - .4), F + .07, .7 + i * .72, .2, .1, .2, TRIM)
        for i in range(7):
            m.box(-2.4 + i * .8, F + .07, 9.66, .2, .1, .2, TRIM)
        for i in range(15):
            m.box(-3.43 + i * .49, F + .28, 10.32, .22, .2, .18, TRIM)
        m.light(0, F + 1.6, 3.2, 5, "ffc880")


def lintel(m, w, s, z, width):
    """Splayed flat arch with a stepped keystone."""
    lo, hi, d, t = width / 2 + .07, width / 2 + .23, .13, .44
    if not m.detail:
        w.panel(s, z, width + .4, t, TRIM, d)
        return
    a, b = w.pt(s - lo, z, d), w.pt(s + lo, z, d)
    c, e = w.pt(s + hi, z + t, d), w.pt(s - hi, z + t, d)
    m.quad(a, b, c, e, TRIM)
    m.quad(e, c, w.pt(s + hi, z + t), w.pt(s - hi, z + t), TRIM)
    m.quad(w.pt(s - lo, z), a, e, w.pt(s - hi, z + t), TRIM)
    m.quad(b, w.pt(s + lo, z), w.pt(s + hi, z + t), c, TRIM)
    w.box(s, z + .02, .3, .24, .72, TRIM, .1)
    w.box(s, z + .3, .72, .17, .28, TRIM, .09)


def shaft(m, h, red):
    y, face = F - .38, F
    # Continuous piers and short spandrels leave real openings.
    cuts = [-h]
    for x, width in BAYS:
        cuts += [x - width / 2, x + width / 2]
    cuts.append(h)
    for a, b in zip(cuts[::2], cuts[1::2]):
        slab(m, a, b, y, face, 10.85, LOGGIA, red, top=False)
    w = m.wall((h, face), (-h, face))
    pane_wall = m.wall((h, y), (-h, y))
    for level in range(5):
        z = FLOOR + level * RISE
        sill, head = z + .35, z + 2.72
        for bay, (x, width) in enumerate(BAYS):
            low = 10.85 if level == 0 else sill - (RISE - 2.37)
            slab(m, x - width / 2, x + width / 2, y, face, low, sill, red, top=TRIM, bottom=True)
            s = h - x
            pane_wall.panel(s, sill, width, head - sill,
                            window("a3a18e") if (level, bay) in LIT else PANE, .06)
            if m.detail:
                pane_wall.panel(s, (sill + head) / 2 - .04, width, .09, FRAME, .11)
                for e in (-1, 1):
                    pane_wall.panel(s + e * (width / 2 - .045), sill, .09, head - sill, FRAME, .11)
                pane_wall.panel(s, head - .1, width, .1, FRAME, .11)
            if bay == 1:
                pane_wall.panel(s, sill, .16, head - sill, FRAME, .12)
            if level == 0 and bay == 1:
                pedimented(m, w, s, sill, head, width)
            elif level < 4:
                lintel(m, w, s, head, width)
        # Pale sill courses tie the bays together.
        if level:
            slab(m, -h, h, face, face + .1, sill - .14, sill, TRIM, bottom=True)
    # Close the wall over the top windows.
    for x, width in BAYS:
        slab(m, x - width / 2, x + width / 2, y, face, FLOOR + 4 * RISE + 2.72, LOGGIA,
             red, top=False, bottom=True)


def pedimented(m, w, s, sill, head, width):
    half = width / 2 + .2
    for e in (-1, 1):
        w.box(s + e * half, sill - .35, .36, .3, head - sill + .35, TRIM, .12)
        if m.detail:
            w.box(s + e * half, head - .5, .3, .5, .5, STONE, .25)
    w.box(s, head, 2 * half + .5, .5, .26, TRIM, .2)
    out, base_z, tip = .45, head + .26, head + .98
    p, q, r = (w.pt(s - half - .3, base_z, out), w.pt(s + half + .3, base_z, out),
               w.pt(s, tip, out))
    m.tri(p, q, r, STONE)
    back = [w.pt(s - half - .3, base_z), w.pt(s + half + .3, base_z), w.pt(s, tip)]
    m.quad(q, back[1], back[2], r, TRIM)
    m.quad(r, back[2], back[0], p, TRIM)
    if m.detail:
        m.rail([p, r, q], .07, TRIM, 5)


def crown(m, h):
    back = F - 1.45
    slab(m, -h, h, F - .38, F + .3, LOGGIA - .3, LOGGIA + .12, STONE, bottom=True)
    # Recessed eighth story behind two stout columns.
    w = m.wall((h, back), (-h, back))
    for bay, (x, width) in enumerate(BAYS):
        w.panel(h - x, LOGGIA + .3, width + .1, 2.6,
                window("a3a18e") if bay == 2 else PANE, .05)
        if m.detail:
            w.panel(h - x, LOGGIA + 1.5, width + .1, .09, FRAME, .09)
    for s in (-1, 1):
        a, b = sorted((s * h, s * (h - .66)))
        slab(m, a, b, back, F, LOGGIA + .12, CROWN, STONE, top=False)
        n = 12 if m.detail else 7
        m.column(s * 1.28, F - .32, LOGGIA + .12, .3, CROWN - LOGGIA - .42, "d3b99a", n, .27, cap=False)
        m.column(s * 1.28, F - .32, CROWN - .34, .28, .34, "c9ab88", n, .42, cap=False)
    # Patinated entablature, coved up to the deep cornice.
    slab(m, -h, h, back, F + .06, CROWN, CROWN + .95, VERDIGRIS, top=False, bottom=True)
    z0, z1 = CROWN + .95, CROWN + 1.6
    slab(m, -h, h, back, F + .16, z0, z1, COPPER, top=False)
    slab(m, -h, h, back, F + 1.05, z1, z1 + .3, COPPER, bottom=True)
    slab(m, -h, h, back, F + 1.22, z1 + .3, 34.9, VERDIGRIS, bottom=True)
    y = F + .16
    rail_y = F + .16
    if m.detail:
        for i in range(8):
            x = -h + .2 + i * (W - .4) / 7
            m.box(x, y + .36, z0 + .22, .2, .72, z1 - z0 - .22, VERDIGRIS)
        for i in range(19):
            m.box(-h + .25 + i * (W - .5) / 18, F + .08, CROWN + .3, .1, .08, .52, COPPER)
        # Fine cast-iron balcony, kept open.
        for i in range(27):
            x = -h + .12 + i * (W - .24) / 26
            m.box(x, rail_y, LOGGIA + .12, .035, .035, .85, IRON, top=False, bottom=False)
        slab(m, -h, h, rail_y - .03, rail_y + .03, LOGGIA + .5, LOGGIA + .55, IRON, bottom=True)
    slab(m, -h, h, rail_y - .04, rail_y + .04, LOGGIA + .93, LOGGIA + 1.02, IRON, bottom=True)


def sides(m, h):
    # Lot-line windows above the five-story neighbor, stepped back from the street.
    west = m.wall((-h, F), (-h, -F))
    for level, places in [(2, (12.2, 17.5)), (3, (8.3, 10.6, 12.9, 18.0)), (4, (7.7, 11.9, 17.2))]:
        z = FLOOR + level * RISE + .6
        for i, s in enumerate(places):
            pane = window("9b9c89") if (level, i) in {(3, 1), (4, 2)} else PANE
            if m.detail:
                west.panel(s, z - .1, 1.12, 2.05, FRAME, .035)
                west.box(s, z - .18, 1.25, .16, .1, STONE, .05)
            west.panel(s, z, .92, 1.85, pane, .07)
    rear = m.wall((-h, -F), (h, -F))
    for level in range(8):
        z = 1.1 if level == 0 else 5.6 if level == 1 else FLOOR + (level - 2) * RISE + .55
        for bay in range(3):
            s = 1.35 + bay * 2.355
            lit = (level * 2 + bay * 3) % 7 == 1
            rear.panel(s, z, 1.35, 2.05, window("9b9c89") if lit else PANE, .06)
            if m.detail:
                rear.box(s, z - .15, 1.6, .16, .14, STONE, .05)


def roof(m, h):
    top = ROOF
    # Parapets on the party walls and rear edge, stopping at the crown.
    for a, b in ((-h, -h + .26), (h - .26, h)):
        slab(m, a, b, -F, F - 1.45, top, top + .8, STUCCO, top="b98a73")
    slab(m, -h + .26, h - .26, -F, -F + .26, top, top + .8, STUCCO, top="b98a73")
    # Raised wood water tank just ahead of the glasshouse.
    x, y = .55, 3.0
    for dx in (-.95, .95):
        for dy in (-.95, .95):
            m.box(x + dx, y + dy, top, .16, .16, 2.7, "5d5852", top=False, bottom=False)
    m.box(x, y, top + 2.7, 2.6, 2.6, .2, "5d5852")
    n = 20 if m.detail else 12
    m.column(x, y, top + 2.9, 1.5, 3.0, "93704f", n, 1.42, cap=False)
    m.column(x, y, top + 5.84, 1.62, .95, "c9a67a", n, 0)
    if m.detail:
        for z in (.35, .95, 1.55, 2.2, 2.75):
            r = 1.52 - z * .027
            m.column(x, y, top + 2.9 + z, r, .06, "57504a", n, cap=False)
        for dx in (-.95, .95):
            m.beam((x + dx, y - .95, top + .1), (x + dx, y + .95, top + 2.6), .04, "5d5852", 4)
            m.beam((x + dx, y + .95, top + .1), (x + dx, y - .95, top + 2.6), .04, "5d5852", 4)
    glasshouse(m, top)
    # Mechanical units along the east side, and the stair bulkhead by the front.
    for y0, d, z in ((8.1, 3.0, 1.75), (4.95, 2.3, 1.5)):
        m.box(2.05, y0, top + .3, 2.3, d, z, "7d8486", top="555d61")
        if m.detail:
            for dy in (-d / 4, d / 4):
                m.column(2.05, y0 + dy, top + .3 + z, .52, .12, "454c50", 12, cap="2f3538")
            m.box(2.05, y0, top, 2.0, d - .3, .3, "5d5852", bottom=False, top=False)
    m.box(-2.1, 9.6, top, 2.0, 3.0, 2.35, "c6bba4", top="aaa294")
    if m.detail:
        m.box(-2.1, 8.07, top, .85, .08, 2.0, "596264")
        for dx in (-.6, .2, 1.0):
            m.column(dx, 11.7, top, .15, .95, "969a98", 8)
    # Planted terrace behind the glasshouse.
    slab(m, -h + .3, h - .3, -F + .3, -8.4, top + .02, top + .12, "a98d6c")
    for i in range(6):
        y = -13.1 + i * 1.55
        m.box(-3.0, y, top + .1, .7, 1.25, .5, "6f5a48")
        m.ellipsoid(-3.0, y, top + .92, .48, .66, .5, "648c4c" if i % 2 else "527b42",
                    8 if m.detail else 5, 4 if m.detail else 3)
    m.box(1.9, -10.0, top + .12, 1.5, 1.8, .55, metal("b7bfbf"), top=glass("8ba3a8"))
    if m.detail:
        m.box(.3, -11.6, top + .7, 1.5, .85, .08, "8a6a4b")
        for s in (-.55, .55):
            m.box(.3 + s, -11.6, top + .12, .08, .7, .58, "8a6a4b")


def glasshouse(m, top):
    """Lean-to of ribbed glass, high beside the tank and low toward the terrace."""
    a, b, y0, y1, lo, hi = -2.55, 3.4, -7.2, .3, 2.2, 3.4
    pane = glass("5f8583")
    z = lambda y: top + lo + (hi - lo) * (y - y0) / (y1 - y0)
    m.quad((a, y0, top), (b, y0, top), (b, y0, z(y0)), (a, y0, z(y0)), pane)
    m.quad((b, y1, top), (a, y1, top), (a, y1, z(y1)), (b, y1, z(y1)), "bcb5a2")
    m.quad((b, y0, top), (b, y1, top), (b, y1, z(y1)), (b, y0, z(y0)), "bcb5a2")
    m.quad((a, y1, top), (a, y0, top), (a, y0, z(y0)), (a, y1, z(y1)), pane)
    m.quad((a, y0, z(y0)), (b, y0, z(y0)), (b, y1, z(y1)), (a, y1, z(y1)), pane)
    n = 8 if m.detail else 4
    for i in range(n + 1):
        x = a + (b - a) * i / n
        m.beam((x, y0, z(y0) + .03), (x, y1, z(y1) + .03), .055, "b9cbc5", 4)
        if m.detail:
            m.beam((x, y0 - .03, top), (x, y0 - .03, z(y0)), .05, "b9cbc5", 4)
    for y in (y0, -3.4, y1) if m.detail else (y0, y1):
        m.beam((a, y, z(y) + .03), (b, y, z(y) + .03), .06, "b9cbc5", 4)
