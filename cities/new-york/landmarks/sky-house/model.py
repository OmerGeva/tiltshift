"""Sky House, looking across the church garden toward the fluted south tower."""
from art import brick, glass, metal, window

PLACE = dict(name="Sky House", at=[-73.9855139, 40.7451275], angle=-28.95,
             group="tower", anchor=[0, -8, 176.2], view=[0, -4, 91, 17.52, 58, 6],
             detail=82, replace=[[0.5, 3.4, 5, 6]])

CLAY = brick("a75640")
RUSSET = brick("914431")
IRON = metal("473b38")
ZINC = metal("b9c2bc")
ROOF = metal("696769")
BLUE = glass("496378")
LIGHT = window("627887")
BASE = 12.4
STEP = 3.02


def elevation(m, a, b, count, rows, seed, style, start=0):
    wall = m.wall(a, b)
    pitch = wall.length / count
    fluted = style == "pier"
    width = pitch - (0.59 if fluted else 0.32 if style == "band" else 1.04)
    height = 2.39 if fluted else 1.87
    if fluted:
        for j in range(count + 1):
            wall.box(j*pitch, BASE, .48, .44, 163.8, CLAY, .12)
            if m.detail:
                wall.panel(j*pitch, BASE, .13, 163.8, RUSSET, .36)
        for j in range(count):
            wall.panel((j+.5)*pitch, BASE, pitch-.46, 163.1, IRON, .05)
    for i in range(start, rows):
        z = BASE + STEP*i
        if fluted:
            wall.panel(wall.length/2, z+.05, wall.length, .44, metal("807774"), .09)
        for j in range(count):
            s = (j+.5)*pitch
            # Mix floor, aspect and bay without changing tenants at the LOD switch.
            key = (i*137 + j*53 + seed*97) % 503
            occupied = (key*key + 19*key) % 101 < 19
            sill = z + (.56 if fluted else .79)
            if m.detail or occupied or not fluted:
                wall.panel(s, sill, width, height, LIGHT if occupied else BLUE, .12)
            if m.detail:
                wall.panel(s, sill, .08, height, IRON, .155)
                wall.panel(s, sill-.09, width+.08, .09, ZINC, .15)
                if fluted:
                    wall.panel(s, sill+1.79, width, .09, IRON, .16)


def parish(m):
    m.box(-1.54, -18.41, 0, 15.58, 9.82, BASE, RUSSET, top=ROOF)
    street = m.wall((-9.33, -23.32), (6.25, -23.32))
    street.row(7, .27, 3.61, 2.04, BLUE)
    street.box(12.23, 3.67, 6.67, 2.1, .27, ZINC, .9)
    for x in (10.2, 12.2, 14.2):
        street.panel(x, .15, 1.87, 3.28, LIGHT, .12)
    # Folded glazing with narrow returns above the lobby.
    for i in range(4):
        x = -9.33 + 3.895*i
        edge = (x+3.15, -24.33)
        for a, b in [((x, -23.38), edge), (edge, (x+3.895, -23.38))]:
            face = m.wall(a, b)
            face.panel(face.length/2, 4, face.length, 8.4, glass("436372"))
            for z in (4, 8.1, 12.25):
                face.panel(face.length/2, z, face.length, .18, ZINC, .08)
            face.box(0, 4, .14, .15, 8.43, ZINC, .05)
            if m.detail:
                face.panel(face.length/2, 4, .09, 8.4, ZINC, .075)
    m.box(.44, 22.77, 0, 11.66, 18.54, 19.4, RUSSET, top=ROOF)
    rear = m.wall((6.27, 32.04), (-5.39, 32.04))
    for i in range(5):
        rear.row(5, .8+3.77*i, 2.54, 1.82, BLUE)
    m.box(.4, 21, 19.4, 5, 6, 1.4, ROOF)


def build(m):
    parish(m)
    m.box(1.58, 0, 0, 9.34, 27, BASE, RUSSET, top=False)
    # The church-side bays extend west above the low parish house.
    for x, y, w, d, top, tint in [
            (-1.54, -11, 15.18, 14, 176.2, RUSSET),
            (.13, .5, 12.2, 9, 169.7, CLAY),
            (1.58, 9.25, 9.34, 8.5, 153.2, RUSSET)]:
        m.box(x, y, BASE, w, d, top-BASE, tint, top=ROOF)
        if m.detail:
            for sign in (-1, 1):
                m.box(x, y+sign*(d/2-.11), top, w, .22, .32, tint)
                m.box(x+sign*(w/2-.11), y, top, .22, d-.44, .32, tint)

    elevation(m, (-9.13, -18), (6.05, -18), 6, 52, 1, "pier")
    elevation(m, (-9.13, -4), (-9.13, -18), 5, 52, 2, "pier")
    elevation(m, (6.05, -18), (6.05, -4), 5, 52, 3, "pier")
    elevation(m, (-5.97, 5), (-5.97, -4), 4, 49, 4, "punched")
    elevation(m, (6.23, -4), (6.23, 5), 4, 49, 5, "punched")
    elevation(m, (6.25, 13.5), (-3.09, 13.5), 4, 46, 6, "band", 3)
    for x in (-3.09, 6.25):
        ends = [(x, 13.5), (x, 11.6)]
        elevation(m, *ends[::1 if x < 0 else -1], 1, 46, 7 if x < 0 else 8, "band")
    # Recessed mechanical grilles beneath the brick parapet.
    for x, y, w, z in [(-9.13, -18, 15.18, 170), (-5.97, 5, 12.2, 163)]:
        face = m.wall((x, y), (x+w, y)) if y < 0 else m.wall((x+w, y), (x, y))
        face.row(6, z, 4.8, w/6-.65, IRON, out=.14)
        if m.detail:
            for i in range(10):
                face.row(6, z+.45*i, .09, w/6-.65, ROOF, out=.18)
