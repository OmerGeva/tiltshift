"""Two joined houses behind one grey brick loft front, Fifth Avenue at 27th Street."""
from art import brick, glass, metal, window

# Local -Y faces West 27th Street and +X faces Fifth Avenue.
PLACE = dict(name="234 Fifth Avenue", at=[-73.9880285, 40.7443550],
             angle=-29, group="building", view=[8, -2, 8, 19.75, 48, -40],
             detail=52, replace=[[1.2, -2.42, 36.8, 7.6], [-12.78, 5.6, 9, 13]])

WEST, EAST, SOUTH, NORTH = -17.9, 20.38, -6.74, 1.9
ROOF, PARAPET = 18.64, 19.5
RELIEF = .22                              # piers stand this far off the glass
SHOP, SILLS, SASH = 4.5, (5.3, 8.6, 11.9, 15.2), 2.15
HEAD = SILLS[-1] + SASH
BAY = (EAST - WEST) / 5
SOUTH_PIER, EAST_PIER = 1.08, 1.38

PAINT, SHADE, TRIM = brick("989796"), "858484", "a3a19f"
BASE, FRAME = "58595d", metal("48474d")
DARK, ROOM, STORE = glass("53656c"), window("8f8a78"), window("b39a74")


def occupied(face, floor, bay, sash):
    """The same scattered rooms are lit at both detail levels."""
    return (face * 5 + floor * 7 + bay * 11 + sash * 3 + floor * bay) % 9 in (0, 4)


def upper_bay(m, wall, s, width, face, bay):
    sash = width / 4
    for floor, sill in enumerate(SILLS):
        below = SHOP if not floor else SILLS[floor - 1] + SASH
        wall.box(s, below, width, .15, sill - below, PAINT, .075)
        wall.box(s, sill - .13, width + .3, .36, .13, TRIM, .18)
        wall.panel(s, sill, width, SASH, FRAME if m.detail else DARK, .02)
        for i in range(4):
            x = s + (i - 1.5) * sash
            paint = ROOM if occupied(face, floor, bay, i) else DARK
            if m.detail:
                wall.panel(x, sill + .10, sash - .17, .92, paint, .06)
                wall.panel(x, sill + 1.12, sash - .17, .93, paint, .06)
            elif paint is ROOM:
                wall.panel(x, sill + .10, sash - .17, 1.95, paint, .06)
        if m.detail and floor:
            for i in range(4):
                x = s + (i - 1.5) * sash
                wall.panel(x, below + .27, sash - .28, .56, SHADE, .175)
                if i in (0, 3):
                    diamond(wall, x, below + .55, .17, .20)


def diamond(wall, s, z, r, out):
    wall.model.quad(wall.pt(s, z - r, out), wall.pt(s + r, z, out),
                    wall.pt(s, z + r, out), wall.pt(s - r, z, out), TRIM)


def parapet_panels(wall, s, width):
    sash = width / 4
    for i in range(4):
        x = s + (i - 1.5) * sash
        wall.panel(x, HEAD + .25, sash - .24, .78, SHADE, RELIEF + .025)
        if i in (0, 3):
            diamond(wall, x, HEAD + .64, .18, RELIEF + .05)


def shop(m, wall, s, width, face, bay):
    wall.panel(s, .1, width, SHOP - .1, BASE, .02)
    wall.box(s, 3.55, width, .3, .75, "44464b", .15)             # blank fascia
    if face == 0 and bay == 0:                                # service doors
        for x in (-1.55, 1.55):
            wall.panel(s + x, .15, 1.7, 2.75, metal("3b3d42"), .06)
            wall.panel(s + x, 2.98, 1.7, .45, DARK, .06)
        return
    lights = 4
    pitch = width / lights
    for i in range(lights):
        x = s + (i - 1.5) * pitch
        door = i == (3 if face else 1)
        paint = STORE if (bay * 3 + i + face) % 4 in (1, 2) and bay != 2 else DARK
        low = .16 if door else .62
        wall.panel(x, low, pitch - .13, 2.6 - low, paint, .06)
        wall.panel(x, 2.72, pitch - .13, .7, DARK, .06)


def build(m):
    # Survey outline, with the two street walls set back behind their piers.
    x1, y0 = EAST - RELIEF, SOUTH + RELIEF
    ring = [(WEST, y0), (x1, y0), (x1, NORTH), (8.94, NORTH), (8.94, 4.82),
            (3.55, 4.82), (3.55, 1.76), (-7.66, 1.76), (-7.66, 12.86), (WEST, 12.86)]
    m.prism(ring, 0, ROOF, PAINT, cap="777a79")

    south, east = m.wall((WEST, y0), (x1, y0)), m.wall((x1, y0), (x1, NORTH))
    fifth = (NORTH - SOUTH) / 2 - RELIEF

    # Full-height piers give both elevations their broad, grouped rhythm.
    def pier(x, y, w, d):
        m.box(x, y, 0, w + .04, d + .04, SHOP - .18, BASE, top=False, bottom=False)
        m.box(x, y, SHOP - .18, w, d, HEAD - SHOP + .18, PAINT, top=False, bottom=False)

    pier(EAST - SOUTH_PIER / 2, SOUTH + EAST_PIER / 2, SOUTH_PIER, EAST_PIER)
    pier(EAST - .2, NORTH - EAST_PIER / 2 - .02, .4, EAST_PIER)
    pier(WEST + SOUTH_PIER / 2 + .02, SOUTH + .2, SOUTH_PIER, .4)
    for i in range(1, 5):
        pier(WEST + BAY * i, SOUTH + .2, SOUTH_PIER * 2, .4)

    for i in range(5):
        s = BAY * (i + .5)
        upper_bay(m, south, s, BAY - 2 * SOUTH_PIER, 0, i)
        shop(m, south, s, BAY - 2 * SOUTH_PIER, 0, i)
    upper_bay(m, east, fifth, NORTH - SOUTH - 2 * EAST_PIER, 1, 1)
    shop(m, east, fifth, NORTH - SOUTH - 2 * EAST_PIER, 1, 1)

    # Broad paneled parapet, a stringcourse and flat coping. The roof sits behind.
    length, depth, high = EAST - WEST, NORTH - SOUTH, PARAPET - .14 - HEAD
    m.box((WEST + EAST) / 2, SOUTH + .2, HEAD, length, .4, high, PAINT, top=False)
    m.box(EAST - .2, (SOUTH + NORTH) / 2 + .2, HEAD, .4, depth - .4, high, PAINT, top=False)
    m.box((WEST + EAST) / 2 + .04, SOUTH + .18, PARAPET - .14, length + .08, .52, .14, TRIM)
    m.box(EAST - .18, (SOUTH + NORTH) / 2 + .22, PARAPET - .14, .52, depth - .44, .14, TRIM)
    m.box((WEST + EAST) / 2 + .03, SOUTH - .02, SHOP - .18, length + .06, .16, .18, TRIM)
    m.box(EAST + .02, (SOUTH + NORTH) / 2 + .03, SHOP - .18, .16, depth - .06, .18, TRIM)
    if m.detail:
        for i in range(5):
            parapet_panels(south, BAY * (i + .5), BAY - 2 * SOUTH_PIER)
        parapet_panels(east, fifth, depth - 2 * EAST_PIER)
        m.box((WEST + EAST) / 2 + .02, SOUTH - .01, HEAD + 1.2, length + .04, .10, .09, TRIM)
        m.box(EAST + .01, (SOUTH + NORTH) / 2 + .02, HEAD + 1.2, .10, depth - .04, .09, TRIM)

    # Roof zones: pale Fifth Avenue end, brown terrace, darker 27th Street wing.
    m.box(14.4, -1.15, ROOF, 11, 5.6, .09, "d8d7cf", bottom=False)
    m.box(14.4, -5.15, ROOF, 11, 2.2, .07, "7d8478", bottom=False)
    m.box(-.35, -2.3, ROOF, 17.6, 7.2, .10, "8a6e60", bottom=False)
    m.box(-9.55, -2.4, ROOF, .28, 7.7, .45, TRIM, bottom=False)
    m.box(6.25, .15, ROOF, 3.6, 2.9, 2.35, "d9d4c8", bottom=False)  # access hood
    m.box(11.2, -.15, ROOF, 3.1, 2.7, .75, "c9cac5", bottom=False)  # ribbed skylight
    if m.detail:
        m.box(6.25, .3, ROOF + 2.35, 2, .8, .06, "79685c", bottom=False)
        for i in range(5):
            m.box(11.2, -1.2 + i * .53, ROOF + .75, 2.9, .13, .07, "eceae2", bottom=False)
        # Low curbs along the shared walls and small equipment on the wing.
        m.box(14.55, NORTH - .13, ROOF, 11.2, .24, .4, TRIM, bottom=False)
        m.box(-2.05, 1.63, ROOF, 11.1, .24, .4, TRIM, bottom=False)
        m.box(WEST + .13, 3.1, ROOF, .24, 19.4, .4, TRIM, bottom=False)
        m.box(-7.79, 7.3, ROOF, .24, 11, .4, TRIM, bottom=False)
        m.box(-12.78, 12.73, ROOF, 9.7, .24, .4, TRIM, bottom=False)
        m.box(-11.3, -3.8, ROOF, 1.3, .9, .8, metal("a7abaa"), bottom=False)
        m.box(-14.7, 3.4, ROOF, .7, 2.5, .45, metal("a2aaad"), bottom=False)
        m.box(-11.5, 5.3, ROOF, 1.5, 2.2, .9, metal("9ca4a7"), bottom=False)
        m.box(-5.2, -.2, ROOF + .1, 3.2, .9, .8, metal("8d9696"), bottom=False)
        m.box(-1.6, -.6, ROOF + .1, 1.2, 1.1, .9, metal("aeb3b1"), bottom=False)
