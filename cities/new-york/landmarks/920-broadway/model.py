"""920 Broadway: a stone colonnade, brick loft shaft and paired roof tanks."""
from math import radians
from art import brick, glass, metal, warm, washed, window, along

# Counterclockwise from the south party corner. East, then the two streets.
OUTLINE = [(.71, -17.71), (13.78, 5.95), (14.33, 6.92), (-5.21, 17.71), (-11.54, -11.0)]
PLACE = dict(name="920 Broadway", at=[-73.9894168, 40.7395726], angle=0,
             group="building", view=[-2, 3, 33, 18.35, 56, 168],
             detail=70, replace=[OUTLINE])

ROOF = 65.6
BASE = 15.5
FLOOR = (ROOF - BASE) / 13
GRID = radians(-28.9)

STONE = "d3c8b5"
TRIM = "e0d4bd"
BUFF = "d3c3a5"
TERRA = "d9c6a1"
GOLD = "cda866"
IRON = "4a453f"
CORNICE = metal("574c43")
PANE = glass("4c6069")
DARK = glass("38474e")
REVEAL = "706351"
LAMP = window("717f80")
SHOP = warm("8b8674")


def occupied(face, floor, bay, side):
    return (floor * 7 + bay * 5 + side * 3 + face * 4 + floor * bay) % 13 < 3


def shift(ring, amount):
    """Move the two street walls inward while party walls stay put."""
    south, east, ne, nw, sw = ring
    a = along(ne, east, amount / 1.115)
    b = along(sw, south, amount / 13.97)
    # Unit directions of the streets give the inset corner.
    u = ((ne[0]-nw[0]) / 22.32, (ne[1]-nw[1]) / 22.32)
    v = ((sw[0]-nw[0]) / 29.40, (sw[1]-nw[1]) / 29.40)
    sine = abs(u[0]*v[1] - u[1]*v[0])
    c = (nw[0] + amount*(u[0]+v[0])/sine, nw[1] + amount*(u[1]+v[1])/sine)
    return [south, east, a, c, b]


def base(m, wall, face, bays, step):
    """Three stories of show windows set behind full-height stone piers."""
    entry = bays - 1 if face else 0
    for i in range(bays + 1):
        s = min(max(i * step, .62), wall.length - .62)
        wide = 1.24
        wall.box(s, -.5, wide, .62, 14.4, STONE, -.27)
        wall.box(s, -.5, wide + .16, .78, 2.0, TRIM, -.25)
        if not face:  # Capitals survive on the side street only.
            wall.box(s, 12.72, wide + .2, .82, 1.0, TRIM, -.22)
        if m.detail:
            if not face:
                wall.box(s, 12.5, wide + .06, .7, .24, GOLD, -.24)
                for k in (-.42, .42):
                    wall.box(s + k, 13.32, .3, .95, .34, TRIM, -.2)
            for z in (3.4, 5.3, 7.2, 9.1, 11.0):
                wall.panel(s, z, wide, .05, "aea28f", .05)
    for bay in range(bays):
        s = (bay + .5) * step
        clear = step - 1.24
        for z in (5.75, 10.05):
            wall.box(s, z, clear, .34, .62, STONE, -.36)
        if bay == entry:
            entrance(m, wall, s, clear, face)
        else:
            wall.panel(s, -.2, clear, .72, IRON, -.44)
            for k in (-1, 1):
                pane = SHOP if (bay + face + (k > 0)) % 3 else DARK
                wall.panel(s + k*clear*.25, .55, clear*.46, 3.35, pane, -.42)
                wall.panel(s + k*clear*.25, 4.12, clear*.46, 1.5, DARK, -.42)
            if m.detail:
                wall.box(s, 3.88, clear, .2, .24, IRON, -.38)
                wall.box(s, .5, .12, .16, 5.2, IRON, -.38)
        for row, z, h in ((1, 6.55, 3.35), (2, 10.85, 2.95)):
            if bay == entry and not face:
                for k in (-1, 1):
                    wall.panel(s + k*clear*.24, z, clear*.36, h,
                               LAMP if row == 1 and k > 0 else PANE, -.42)
                wall.box(s, z - .1, .5, .24, h + .3, STONE, -.38)
                continue
            # A broad fixed light between two narrow sashes.
            for k, w in ((-1, .2), (0, .5), (1, .2)):
                lamp = (bay * 2 + row + face + k) % 7 == 1
                wall.panel(s + k*clear*.375, z, clear*w, h, LAMP if lamp else PANE, -.42)
            if m.detail:
                for k in (-1, 1):
                    wall.box(s + k*clear*.263, z, .16, .22, h, IRON, -.38)
                    wall.panel(s + k*clear*.375, z + h*.48, clear*.2, .09, IRON, -.39)
                if row == 1:
                    wall.box(s, z + h*.72, clear, .14, .13, IRON, -.38)


def entrance(m, wall, s, clear, face):
    wall.panel(s, -.2, clear, 6, STONE, -.4)
    if not face:
        wall.panel(s - .3, .05, 1.65, 3.1, DARK, -.33)
        wall.panel(s - .3, 3.8, 1.65, 1.35, DARK, -.33)
        return
    wall.panel(s, .05, 2.15, 2.85, warm("806c4c"), -.3)
    wall.panel(s, 3.05, 2.15, 1.05, DARK, -.3)
    for k in (-1, 1):
        wall.box(s + k*1.5, 0, .62, .5, 4.75, TRIM, -.2)
    wall.box(s, 4.15, 2.5, .5, .62, TRIM, -.2)
    wall.box(s, 4.77, 4.05, .9, .27, TRIM, .02)
    # The segmental hood is left free of its carved figures.
    n = 8 if m.detail else 4
    pts = [(-2.0 + 4*i/n, 1.02*(1 - (2*i/n - 1)**2)) for i in range(n + 1)]
    for (a, h), (b, k) in zip(pts, pts[1:]):
        m.quad(wall.pt(s+a, 5.04, .08), wall.pt(s+b, 5.04, .08),
               wall.pt(s+b, 5.04+k, .08), wall.pt(s+a, 5.04+h, .08), STONE)
        m.quad(wall.pt(s+a, 5.04+h, .47), wall.pt(s+b, 5.04+k, .47),
               wall.pt(s+b, 5.2+k, .47), wall.pt(s+a, 5.2+h, .47), TRIM)
        m.quad(wall.pt(s+a, 5.2+h, .47), wall.pt(s+b, 5.2+k, .47),
               wall.pt(s+b, 5.2+k, -.4), wall.pt(s+a, 5.2+h, -.4), TRIM)
    if m.detail:
        wall.box(s, .05, .09, .12, 2.85, metal("b28b48"), -.25)
        wall.box(s, 2.9, 2.2, .14, .17, metal("b28b48"), -.25)
        for k in (-1, 1):
            wall.box(s + k*1.52, 3.65, .36, .42, 1.1, STONE, .18)


def shaft(m, wall, face, bays, step):
    pair, width = 1.0, 1.34
    for floor in range(13):
        z = BASE + floor*FLOOR + .92
        height = 2.35
        for bay in range(bays):
            s = (bay + .5) * step
            for side, k in enumerate((-1, 1)):
                pane = LAMP if occupied(face, floor, bay, side) else PANE
                x = s + k*pair
                if m.detail:
                    wall.panel(x, z - .04, width + .2, height + .16, REVEAL, .025)
                    wall.panel(x, z, width, height, pane, .06)
                    wall.panel(x, z + height*.49, width, .1, IRON, .09)
                    wall.panel(x, z - .2, width + .3, .18, TRIM, .11)
                else:
                    wall.panel(x, z, width + .06, height, pane, .06)
            if m.detail and floor in (10, 11):
                # Terra-cotta spandrels tie together the pilastered stories.
                wall.panel(s, z + height + .3, 3.3, .82, TERRA, .06)
                for k in (-1, 1):
                    wall.panel(s + k*pair, z + height + .45, 1.05, .5, GOLD, .09)
    for i in range(bays + 1):
        s = min(max(i * step, .58), wall.length - .58)
        # Raised panels in the transitional and thirteenth stories.
        for floor in (0, 9):
            wall.panel(s, BASE + floor*FLOOR + .8, 1.0 if 0 < i < bays else .85,
                       2.55, TERRA, .07)
        z = BASE + 10*FLOOR + .3
        wall.box(s, z, .96, .34, 10.4, TERRA, .1)
        wall.box(s, z + 9.35, 1.22, .62, 1.0, TRIM, .16)
        if m.detail:
            wall.box(s, z, 1.2, .5, .65, TRIM, .14)
            wall.box(s, z + 9.05, 1.04, .46, .22, GOLD, .14)


def street_bands(m, wall):
    mid, n = wall.length / 2, wall.length
    # Every course returns beyond the northwest corner. Party ends stop flush.
    def band(z, h, out, paint, top=None):
        start = 0 if wall.a == OUTLINE[2] else -out
        end = n + out if wall.a == OUTLINE[2] else n
        wall.box((start + end)/2, z, end - start, out + .3, h, paint, (out - .3)/2, top)
    band(13.86, .92, .16, STONE)
    band(14.78, .42, .55, TRIM)
    band(BASE + FLOOR - .14, .42, .24, TERRA)
    band(BASE + 9*FLOOR - .06, .34, .24, TERRA)
    band(BASE + 10*FLOOR - .16, .46, .42, washed(TRIM))
    band(64.5, .55, .32, TERRA)
    band(65.05, .62, .62, CORNICE)
    band(65.67, 1.08, 1.12, CORNICE, "aeb0aa")
    if m.detail:
        count = round(n / .98)
        for i in range(count):
            wall.box((i + .5)*n/count, 65.12, .34, .95, .54, "42382f", .5)
        teeth = round(n / .62)
        for i in range(teeth):
            wall.panel((i + .5)*n/teeth, BASE + FLOOR - .02, .3, .2, TRIM, .27)


def tank(m, x, y, foot, rim, top):
    if m.detail:
        for u, v in ((-1.15, -1.15), (1.15, -1.15), (1.15, 1.15), (-1.15, 1.15)):
            m.box(x+u, y+v, foot, .22, .22, 1.35, "665d53", GRID, False, False)
        m.box(x, y, foot + 1.1, 3.6, 3.6, .22, "665d53", GRID)
    else:
        m.box(x, y, foot, 2.4, 2.4, 1.32, "665d53", GRID, False, False)
    n = 16 if m.detail else 10
    m.column(x, y, foot + 1.32, 1.92, rim - foot - 1.32, "8a6649", n, cap=False)
    m.column(x, y, rim, 2.05, top - rim, "c39a70", n, .05, cap=False)
    if m.detail:
        for t in (.12, .32, .55, .8):
            z = foot + 1.32 + (rim - foot - 1.32)*t
            m.column(x, y, z, 1.955, .07, "5f4a3a", n, cap=False)


def rooftop(m):
    # Low parapet along the party walls, joined to the deep cornice.
    deck = shift(OUTLINE, .3)
    m.cap(deck, ROOF, "898a87")
    m.sides(deck[::-1], ROOF, deck[::-1], 66.75, BUFF)
    # The timber terrace occupies the open northwest corner.
    terrace = [(-6.3, 3.3), (-3.1, 1.6), (2.0, 10.0), (1.6, 13.0), (-4.65, 16.35)]
    m.prism(terrace, ROOF, 65.95, "9c8775")
    # Elevator house, stair and service rooms, all on the side-street grid.
    for x, y, w, d, top, paint, cap in [
            (.4, -2.5, 6.6, 4.5, 69.25, "a99a82", "aaa9a2"),
            (6.7, -1.1, 3.1, 7.6, 69.7, "ab957a", "a6aaa9"),
            (3.9, 1.0, 3.2, 2.3, 67.95, "958f84", "b2b5b2"),
            (9.4, 3.2, 2.3, 3.5, 67.9, "a99a82", "adb0ae"),
            (-1.8, -13.6, 3.3, 2.9, 69.75, "a58e70", "a3a19a"),
            (3.4, -10.4, 2.5, 4.6, 68.2, "9d9585", "a9aaa5")]:
        m.box(x, y, ROOF, w, d, top - ROOF, paint, GRID, cap, False)
        if m.detail:
            m.box(x, y, top, w + .22, d + .22, .13, "c5bfb1", GRID, cap)
    tank(m, 0, -1.55, 69.35, 74.65, 75.75)
    tank(m, 3.7, -4.2, 69.35, 74.65, 75.75)
    # Compact cooling unit recorded near the Broadway parapet.
    m.box(-6.0, -6.2, ROOF, 2.0, 3.1, 1.5, "a8aca9", GRID, "81898a", False)
    if m.detail:
        for t in (-.75, .75):
            m.column(-6.0 + .48*t, -6.2 + .87*t, 67.1, .62, .22, "687174", 12, cap="394447")
        # Terrace guard, access ladder and small vents.
        for a, b in ((terrace[0], terrace[1]), (terrace[1], terrace[2]),
                     (terrace[2], terrace[3])):
            w = m.wall(a, b)
            count = max(2, round(w.length / 1.5))
            for i in range(count + 1):
                m.box(*w.xy(w.length*i/count), 65.95, .07, .07, 1.02, "555b5b")
            m.beam((*a, 66.95), (*b, 66.95), .045, "555b5b", 4)
        for x, y in ((-2.2, 13.0), (.3, 11.6)):
            m.box(x, y, 65.95, 1.9, .65, .65, "715d49", GRID, "68834e", False)
        for x, y in ((-8.1, -9.3), (-3.8, -9.0), (7.8, 6.8)):
            m.column(x, y, ROOF, .28, .85, "9da19d", 8, .24)


def build(m):
    core = shift(OUTLINE, .56)
    m.prism(core, -.5, BASE - .3, STONE, cap=False)
    m.prism(OUTLINE, BASE - .3, ROOF, brick(BUFF) if m.detail else BUFF, cap=False)
    # Meet the simplified neighboring mesh without leaving a slot at the street.
    # The setback keeps this plain return clear of both neighboring facades.
    for a, b in ((OUTLINE[4], OUTLINE[0]), (OUTLINE[0], OUTLINE[1])):
        party = m.wall(a, b)
        start = 2.2 if a == OUTLINE[4] else 0
        party.box((start + party.length)/2, -.5, party.length - start, 1.1, 67.25,
                  BUFF, .45)
    rooftop(m)
    side = m.wall(OUTLINE[2], OUTLINE[3])
    broadway = m.wall(OUTLINE[3], OUTLINE[4])
    for face, (wall, bays) in enumerate(((side, 4), (broadway, 5))):
        step = wall.length / bays
        base(m, wall, face, bays, step)
        shaft(m, wall, face, bays, step)
        street_bands(m, wall)
        for i in range(bays + 1):
            s = min(max(i*step, .7), wall.length - .7)
            m.light(*wall.pt(s, 63.4, .75), 3.2, "ffcf8b")
        if m.detail:
            for bay in range(bays):
                m.light(*wall.pt((bay + .5)*step, 2.4, 1.1), 5, "ffc27a")
