"""New York Merchandise Mart at Madison Square."""
from art import glass, metal, rectangle, window

PLACE = dict(name="Merchandise Mart Building", at=[-73.98629, 40.74235],
             angle=-28.93, group="tower", view=[0, 0, 86, 17.16, 54, 143],
             replace=[[0, 0, 46, 15]], detail=55)

BRONZE = metal("785749")
EDGE = metal("a57c62")
RIB = metal("523e38")
DARK = glass("302e34")
PANES = [glass(c) for c in ("40404a", "4a4649", "353840", "505058")]
LIGHT = [window(c) for c in ("ffd398", "ffe2b3", "f8e9cd")]


def facade(m, wall, side, groups, start, rows, crown=False):
    pitch = wall.length / groups
    end = start + rows * 3.64
    for floor in range(rows):
        z = start + floor * 3.64
        wall.panel(wall.length/2, z, wall.length, 1.13, RIB, .06)
        if m.detail:
            wall.panel(wall.length/2, z+1, wall.length, .12, EDGE, .09)
        for bay in range(groups):
            # Reuse the same occupied rooms in the distant mesh.
            seed = (floor*32 + bay)*16 + side
            key = ((seed*2654435761) ^ (seed*seed*397)) % 211
            s = (bay+.5)*pitch
            if key < 32:
                wall.panel(s, z+1.19, pitch-.46, 2.29, LIGHT[key % 3], .08)
            elif m.detail:
                wall.panel(s, z+1.19, pitch-.46, 2.29, PANES[key % 4], .08)
    top = 172.5 if crown else end
    if crown:
        wall.panel(wall.length/2, end, wall.length, top-end, metal("382e30"), .13)
        if m.detail:
            for k in range(35):
                wall.panel(wall.length/2, end+.3+k*.43, wall.length, .11, RIB, .18)
        for z in (end, top-.55):
            wall.panel(wall.length/2, z, wall.length, .55, BRONZE, .2)
    for i in range(groups+1):
        s = min(wall.length-.15, max(.15, i*pitch))
        if m.detail:
            wall.box(s, start, .33, .32, top-start, BRONZE, .17)
            wall.panel(s, start, .08, top-start, EDGE, .35)
            if i < groups:
                for j in (1, 2):
                    wall.panel((i+j/3)*pitch, start, .11, top-start, RIB, .16)
        else:
            wall.panel(s, start, .32, top-start, BRONZE, .18)


def build(m):
    slab = rectangle(.3, -.68, 56.3, 18.8)
    m.prism(slab, 6, 167, DARK, cap="837974")
    for side, wall in enumerate(m.walls(slab)):
        groups = 12 if side % 2 == 0 else 4
        if side == 2:
            # The lower north wing hides the centre of this face.
            facade(m, wall, side, groups, 42.4, 31, True)
            for i, (a, b) in enumerate(((0, 13.05), (48.75, 56.3))):
                facade(m, m.wall(wall.xy(a), wall.xy(b)), 8+i, 3-i, 6, 10)
        else:
            facade(m, wall, side, groups, 6, 41, True)

    m.box(-2.45, 11.78, 6, 35.7, 6.2, 36.4, DARK, top="93877d")
    wing = rectangle(-2.45, 11.78, 35.7, 6.2)
    for side, wall in enumerate(m.walls(wing)):
        if side:
            facade(m, wall, side+4, 8 if side == 2 else 2, 6, 10)

    # Recessed glazed lobby and structural piers under the overhang.
    m.box(.3, -.68, 0, 53, 16, 6, glass("52606a"), top=False)
    m.box(-2.45, 10.6, 0, 33, 6.56, 6, glass("52606a"), top=False)
    for y in (-9.5, 8.1):
        for i in range(7):
            m.box(-27.2+i*9.16, y, 0, .84, .84, 6, BRONZE)
    for i in range(5):
        m.box(-19.65+i*8.6, 14.2, 0, .85, .85, 6, BRONZE)
    m.box(-2.45, 15, 4.5, 11, 3, .42, EDGE)
    for i in range(5):
        m.box(-6.45+2*i, 13.95, .1, 1.86, .15, 4.4,
              LIGHT[1] if i in (1, 3) else DARK)

    # Survey roof planes, adjusted for the offset between surveys.
    m.prism([(-27.85,-10.08), (-1.8,-10.08), (-1.8,-3.3),
             (-19,-3.3), (-19,8.72), (-27.85,8.72)], 167, 171.9, RIB, cap="938983")
    m.box(14.35, -6.8, 167, 15.5, 6.5, 8.2, RIB, top="90847c")
    m.box(2.5, 4.15, 167, 28.2, 9, 2.2, BRONZE, top="aa9c90")
    # Thin screen enclosing the plant, with a raised bronze coping.
    for wall in m.walls(slab):
        wall.box(wall.length/2, 166.95, wall.length, .2, 5.55, RIB)
        wall.box(wall.length/2, 172.5, wall.length, .52, .32, EDGE)
    if m.detail:
        for x in (9, 12.5, 16, 19.5):
            m.column(x, -6.8, 175.2, 1.36, .38, metal("544c48"), 12)
        for y in (-10.08, 8.72):
            for i in range(13):
                x = -27.5+i*4.63
                m.box(x, y, 172.82, .13, .13, 1.65, RIB)
