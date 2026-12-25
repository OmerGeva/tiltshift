"""155 Sansome Street, the Stock Exchange Tower. Local metres, Sansome front along +X. See source.json."""
from zlib import crc32
from art import ashlar, glass, metal, warm, window

W, E, S, N = -23.85, 23.85, -6.12, 6.12     # survey rectangle
PLAN = [(W, S), (E, S), (E, N), (W, N)]
PLACE = dict(name="155 Sansome Street", at=[-122.4012502, 37.7916638], angle=9.203,
             group="building", view=[0, 2, 30, 18.45, 48, 152], detail=52,
             replace=[PLAN])

GRANITE, SMOOTH, TRIM, SHADE = ashlar("c9c8c5"), "cccbc8", "d5d4d0", "aaa9a6"
REVEAL, SPANDREL, SASH = "a3a29f", metal("3d474c"), "3a4247"
DARK, LIT = glass("40525e"), (window("53626a"), window("5a666b"), window("4d5e68"))
ROOF, DECK, PENT_WALL, UNIT = "a1948a", "b2a294", "cabda9", metal("a4a8a8")
BRONZE, GOLD, IRON = metal("a8743f"), metal("c79a55"), metal("4b4f50")

BELT, STOREY, ROWS, HEAD = 12.6, 4.08, 7, 2.7      # lower sills and window height
BAND, BAND_SILL, BAND_HEAD = 41.1, 41.8, 50.1      # two-storey club windows
LEDGE, ATTIC_ROOF, PARAPET = 52.1, 54.75, 55.7
PENT, PENT_TOP = 60.6, 61.3
SET = .5                                           # attic setback
DEEP = .28                                         # window reveal
AW, AE, AN = W + SET, E - SET, N - SET


def room(face, row, bay):
    """The same few rooms are lit at both detail levels."""
    k = crc32(f"155/{face}/{row}/{bay}".encode())
    return LIT[k // 100 % 3] if k % 100 < 17 else DARK


def rect(w, z0, z1, a, b, tint, out=0.):
    w.model.quad(w.pt(a, z0, out), w.pt(b, z0, out), w.pt(b, z1, out), w.pt(a, z1, out), tint)


def ledge(w, z, h, out, tint, under=SHADE, grow=0.):
    """Horizontal moulding without a back. Mitred ends let two walls meet at a corner."""
    a, b, q, m = -grow, w.length + grow, w.pt, w.model
    m.quad(q(a, z, out), q(b, z, out), q(b, z + h, out), q(a, z + h, out), tint)
    m.quad(q(a, z + h, out), q(b, z + h, out), q(w.length, z + h, 0), q(0, z + h, 0), tint)
    m.quad(q(0, z, 0), q(w.length, z, 0), q(b, z, out), q(a, z, out), under)


def pierced(m, w, z0, z1, rows, centers, width, stone):
    """Granite wall from z0 to z1. Rows are (key, sill, head). Openings are real recesses up close."""
    face = w.name
    if not m.detail:
        rect(w, z0, z1, 0, w.length, stone)
        for key, sill, head in rows:
            for b, s in enumerate(centers):
                rect(w, sill, head, s - width / 2, s + width / 2, room(face, key, b), .05)
        return
    z = z0
    for key, sill, head in rows:
        if sill > z:
            rect(w, z, sill, 0, w.length, stone)
        x = 0
        for b, s in enumerate(centers):
            a, c = s - width / 2, s + width / 2
            rect(w, sill, head, x, a, stone)
            x, q = c, w.pt
            m.quad(q(a, sill), q(a, sill, -DEEP), q(a, head, -DEEP), q(a, head), REVEAL)
            m.quad(q(c, sill, -DEEP), q(c, sill), q(c, head), q(c, head, -DEEP), REVEAL)
            m.quad(q(a, sill), q(c, sill), q(c, sill, -DEEP), q(a, sill, -DEEP), TRIM)
            m.quad(q(a, head, -DEEP), q(c, head, -DEEP), q(c, head), q(a, head), SHADE)
            rect(w, sill, head, a, c, room(face, key, b), -DEEP)
            mid = (sill + head) / 2
            rect(w, mid - .05, mid + .05, a, c, SASH, -DEEP + .06)
        rect(w, sill, head, x, w.length, stone)
        z = head
    rect(w, z, z1, 0, w.length, stone)


def club_band(m, w, centers, width):
    """Tall paired storeys joined by dark metal spandrels."""
    for b, s in enumerate(centers):
        a, c, q = s - width / 2, s + width / 2, w.pt
        out = -DEEP if m.detail else .05
        for key, lo, hi in (("c0", BAND_SILL, 45.05), ("c1", 46.4, BAND_HEAD)):
            rect(w, lo, hi, a, c, room(w.name, key, b), out)
        rect(w, 45.05, 46.4, a, c, SPANDREL, out)
        if m.detail:
            m.quad(q(a, BAND_SILL), q(a, BAND_SILL, out), q(a, BAND_HEAD, out), q(a, BAND_HEAD), REVEAL)
            m.quad(q(c, BAND_SILL, out), q(c, BAND_SILL), q(c, BAND_HEAD), q(c, BAND_HEAD, out), REVEAL)
            m.quad(q(a, BAND_SILL), q(c, BAND_SILL), q(c, BAND_SILL, out), q(a, BAND_SILL, out), TRIM)
            m.quad(q(a, BAND_HEAD, out), q(c, BAND_HEAD, out), q(c, BAND_HEAD), q(a, BAND_HEAD), SHADE)
            rect(w, BAND_SILL, BAND_HEAD, s - .04, s + .04, SASH, out + .06)
            for z in (43.4, 48.2):
                rect(w, z - .04, z + .04, a, c, SASH, out + .06)
    if m.detail:
        x = 0
        for s in [*centers, None]:
            a = w.length if s is None else s - width / 2
            rect(w, BAND_SILL, BAND_HEAD, x, a, GRANITE)
            x = a + width
        rect(w, BAND, BAND_SILL, 0, w.length, GRANITE)
        # Plain round bosses in the frieze, one between each pair of windows.
        step = centers[1] - centers[0]
        for i in range(len(centers) + 1):
            s = centers[0] + step * (i - .5)
            p = [(s + dx * .27, 50.72 + dz * .27) for dx, dz in
                 ((1, 0), (.5, .87), (-.5, .87), (-1, 0), (-.5, -.87), (.5, -.87))]
            for i0 in (0, 3):
                m.quad(*(w.pt(*p[(i0 + j) % 6], .05) for j in range(4)), TRIM)
    else:
        rect(w, BAND, BAND_HEAD, 0, w.length, GRANITE)
    rect(w, BAND_HEAD, LEDGE - .6, 0, w.length, GRANITE)


def attic(m, w, centers):
    """Set-back top storey with a blank-stone parapet."""
    rect(w, LEDGE - .02, PARAPET, 0, w.length, GRANITE)
    for b, s in enumerate(centers):
        rect(w, 52.45, 54.3, s - .95, s + .95, room(w.name, "a", b), .05)
        if m.detail:
            rect(w, 52.45, 54.3, s - .04, s + .04, SASH, .09)
            for d in (-1.2, 1.2):
                rect(w, 52.3, 54.4, s + d - .13, s + d + .13, TRIM, .06)
    if m.detail:
        ledge(w, 54.62, .2, .14, TRIM, grow=.14)
        n = round(w.length / .95)
        for i in range(n):
            s = w.length * (i + .5) / n
            m.quad(w.pt(s - .22, PARAPET, .03), w.pt(s + .22, PARAPET, .03),
                   w.pt(s + .1, PARAPET + .26, .03), w.pt(s - .1, PARAPET + .26, .03), TRIM)


def entrance(m, w):
    """Deep granite portal, bronze doors, a blank name panel and a blank relief field."""
    c, q = w.length / 2, w.pt
    half, top, door, back = 2.4, 7., 1.62, -1.1
    # Plinth wall around the portal.
    rect(w, -1, BELT, 0, c - half, GRANITE)
    rect(w, -1, BELT, c + half, w.length, GRANITE)
    rect(w, top, BELT, c - half, c + half, GRANITE)
    m.quad(q(c - half, -1), q(c - door, -1, back), q(c - door, top, back), q(c - half, top), SMOOTH)
    m.quad(q(c + door, -1, back), q(c + half, -1), q(c + half, top), q(c + door, top, back), SMOOTH)
    m.quad(q(c - door, top, back), q(c + door, top, back), q(c + half, top), q(c - half, top), SHADE)
    m.quad(q(c - half, .04), q(c + half, .04), q(c + door, .04, back), q(c - door, .04, back), "b4b2ae")
    rect(w, 6.4, top, c - door, c + door, SMOOTH, back)
    rect(w, 0, 5.3, c - door, c + door, warm("a8743f"), back)
    rect(w, 5.3, 6.4, c - door, c + door, DARK, back)
    if m.detail:
        for i in range(5):
            s = c + door * (i / 2 - 1) * .97
            rect(w, .04, 6.4, s - .06, s + .06, BRONZE, back + .08)
        for z in (.04, 1., 2.05, 3.1, 4.2, 5.25, 6.28):
            rect(w, z, z + (.16 if z == 2.05 else .07), c - door, c + door, BRONZE, back + .06)
        for s in (c - .8, c + .8):
            x, y, z = q(s, 5.55, back + .22)
            m.column(x, y, z, .1, .6, GOLD, 6)
        # Blank bronze plaques beside the portal.
        for s in (c - 3.35, c + 3.35):
            rect(w, 1.45, 2.05, s - .31, s + .31, BRONZE, .05)
    # The carved lettering and the figural relief are deliberately left out.
    for lo, hi, a in ((7.25, 7.95, 2.35), (8.3, 11.35, 2.45)):
        rect(w, lo, hi, c - a, c + a, SHADE, .05)
        rect(w, lo + .09, hi - .09, c - a + .09, c + a - .09, SMOOTH, .09)
    m.light(*q(c, 3.6, .9), 6, "ffbf84")


def flags(m, w):
    """Three slanted poles above the portal. Cloth has colour only, without emblems."""
    c = w.length / 2
    for dx, tint in ((-1.15, "6f2f49"), (0, "b3443f"), (1.15, "ece8df")):
        foot, tip = w.pt(c + dx * .35, 11.7, .3), w.pt(c + dx, 15.2, 1.75)
        m.beam(foot, tip, .045, metal("d3cfc2"), 5 if m.detail else 3)
        if m.detail:
            m.ellipsoid(*tip, .11, .11, .11, GOLD, 6, 4)

        def cloth(t0, t1, d0, d1, paint):
            def at(t, d):
                return w.pt(c + dx * (.35 + .65 * t), 11.7 + 3.5 * t - d, .3 + 1.45 * t)
            p = at(t0, d0), at(t1, d0), at(t1, d1), at(t0, d1)
            m.quad(*p, paint)
            m.quad(*p[::-1], paint)
        if dx == 0:
            cloth(.72, .96, 0, 1.2, "33466f")
            cloth(.72, .96, 1.2, 2.3, tint)
            for i in range(4 if m.detail else 1):
                k = .32 / (4 if m.detail else 1)
                cloth(.4 + k * i, .4 + k * (i + 1), 0, 2.1, "eee9df" if i % 2 else tint)
        else:
            cloth(.45, .96, 0, 2., tint)
            if dx > 0:
                cloth(.45, .96, 2., 2.35, "b3443f")


def fire_escape(m, w):
    """Rear landings one metre deep, at the levels found in the laser returns."""
    a, b = 1.7, 9.1
    levels = [20.2, 24.2, 28.3, 32.3, 36.4, 40.8, 45.9]
    for i, z in enumerate(levels):
        w.box((a + b) / 2, z, b - a, 1, .12, IRON, .5)
        if m.detail:
            for h in (.5, 1.):
                m.wire(w.pt(a, z + h, 1), w.pt(b, z + h, 1), .03, "4b4f50")
            for s in (a, (a + b) / 2, b):
                m.wire(w.pt(s, z, 1), w.pt(s, z + 1, 1), .03, "4b4f50")
        if i:
            lo, hi = (a + 1.2, b - 1.2)[::1 if i % 2 else -1]
            z0 = levels[i - 1] + .12
            p = [w.pt(lo, z0, .35), w.pt(lo, z0, .8), w.pt(hi, z, .8), w.pt(hi, z, .35)]
            m.quad(*p, IRON)
            m.quad(*p[::-1], IRON)


def roof(m):
    ring = [(AW, S), (AE, S), (AE, AN), (AW, AN)]
    m.cap(ring, ATTIC_ROOF, ROOF)
    # Inner faces and coping of the parapet.
    t = .35
    inner = [(AW + t, S + t), (AE - t, S + t), (AE - t, AN - t), (AW + t, AN - t)]
    for i in range(4):
        j = (i + 1) % 4
        a, b, c, d = ring[i], ring[j], inner[j], inner[i]
        m.quad((*a, PARAPET), (*b, PARAPET), (*c, PARAPET), (*d, PARAPET), TRIM)
        m.quad((*c, ATTIC_ROOF), (*d, ATTIC_ROOF), (*d, PARAPET), (*c, PARAPET), SHADE)
    # Elevator and plant penthouse, flush with the south wall.
    pent = [(4.9, S), (17.6, S), (17.6, .6), (7.7, .6), (7.7, -3.4), (4.9, -3.4)]
    m.prism(pent, ATTIC_ROOF, PENT, PENT_WALL, DECK)
    for w in m.walls(pent):
        w.box(w.length / 2, PENT, w.length, .25, PENT_TOP - PENT, PENT_WALL, -.125, top=TRIM)
    # Low units and the raised service run seen in the laser returns.
    m.box(-9, -4.2, ATTIC_ROOF, 27, .9, .75, UNIT, bottom=False)
    for x, y, a, b, top in ((-18.2, -4.75, 3.6, 2.2, 56.35), (-6.9, -4.75, 3.5, 2.2, 56.4),
                            (6.9, 2.1, 1.8, 2, 56.3), (11.4, 2.1, 2.6, 1.8, 57.3),
                            (14.4, 1.35, 2.2, 1.1, 58.4), (18.6, -5.1, 1.6, 1.1, 56.3),
                            (20.9, -5.1, 1, .9, 57)):
        m.box(x, y, ATTIC_ROOF, a, b, top - ATTIC_ROOF, UNIT, bottom=False)
    if m.detail:
        door = m.wall((17.6, S), (17.6, .6))
        rect(door, ATTIC_ROOF, 56.9, 4.4, 5.4, "6d6a64", .05)
        for x, y in ((19.9, 2.6), (21.4, .3), (2.2, 3.1), (-13.2, 2.4)):
            m.column(x, y, ATTIC_ROOF, .22, .7, UNIT, 8)


def build(m):
    south, east, north, west = m.walls(PLAN)
    lower = [(k, BELT + .1 + STOREY * k, BELT + .1 + STOREY * k + HEAD) for k in range(ROWS)]
    north_bays = [north.length / 2 + 3.08 * (i - 6) for i in range(13)]
    end_bays = [east.length / 2 + 3.02 * (i - 1) for i in range(3)]
    for w, name, bays, rows in ((east, "east", end_bays, lower), (north, "north", north_bays, lower[1:]),
                                (west, "west", end_bays, lower)):
        w.name = name
        pierced(m, w, BELT, BAND, rows, bays, 1.5, GRANITE)
        club_band(m, w, bays, 1.6)
        # Belt course, club sill and the main cornice.
        ledge(w, 11.6, 1., .12, SMOOTH, grow=.12)
        ledge(w, BAND - .25, .5, .16, TRIM, grow=.16)
        ledge(w, LEDGE - .6, .3, .22, TRIM, grow=.22)
        ledge(w, LEDGE - .3, .3, .45, TRIM, grow=.45)
    entrance(m, east)
    for w in (north, west):
        rect(w, -1, BELT, 0, w.length, GRANITE)
    rect(south, -1, PARAPET, 0, south.length, SMOOTH)
    # One narrow court is open on the south. Its windows are an estimate.
    south.name = "south"
    for k, sill, head in lower + [(7, 42.2, 44.6), (8, 46.6, 49)]:
        rect(south, sill, head, 25.2, 26.5, room("south", k, 0), .05)
    # Shoulder left behind the cornice, then the attic.
    m.cap(PLAN, LEDGE, TRIM)
    top = m.walls([(AW, S), (AE, S), (AE, AN), (AW, AN)])
    for w, name, bays in ((top[1], "attic-east", end_bays),
                          (top[2], "attic-north", [s - SET for s in north_bays]),
                          (top[3], "attic-west", [s - SET for s in end_bays])):
        w.name = name
        attic(m, w, bays)
    roof(m)
    flags(m, east)
    fire_escape(m, west)
