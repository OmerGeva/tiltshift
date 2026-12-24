"""425 Fifth Avenue. Fifth is local west and East 38th is south."""
from art import ashlar, glass, metal, window, rectangle

PLACE = dict(name="425 Fifth Avenue", at=[-73.98227382, 40.75099349],
             angle=-28.94, group="building", view=[0, 2, 99, 17.48, 54, 5],
             detail=105, replace=[[0, 0, 12, 10]])

SAND = ashlar("d9b482")
IVORY = "fff3da"
SLATE = metal("485669")
BLUE = glass("305578")


def occupied(face, bay, floor):
    key = 79*face + 31*bay + 113*floor
    return (key*key + 17*face + floor*bay) % 101 < 20


def podium(m):
    ring = rectangle(0, 0, 33.2, 23)
    m.prism(ring, 0, 27.2, ashlar("c5ad90"), cap="928679")
    for side, wall in enumerate(m.walls(ring)):
        count = 6 if side % 2 == 0 else 4
        step = wall.length/count
        for j in range(count):
            s = (j+.5)*step
            wall.panel(s, .2, step-1.1, 8.7, BLUE, .09)
            wall.panel(s, 5.3, step-1, .44, SLATE, .17)
            for floor in range(4):
                z = 10+4*floor
                tint = window("718294") if occupied(side, j, floor) else glass("556c82")
                wall.panel(s, z, step-.86, 3.55, tint, .1)
                if m.detail:
                    wall.panel(s, z, step-.84, 1.2, SLATE, .18)
            if m.detail:
                wall.box(s, 9.8, .17, .34, 16, IVORY, .19)
                wall.panel(s, .2, .13, 8.5, SLATE, .25)
        wall.box(wall.length/2, 26.5, wall.length, .42, .55, IVORY)
    m.box(8.3, -12.4, 4.6, 6, 2.4, .42, SLATE)
    for x in (6, 10.6):
        m.box(x, -13.2, 0, .25, .25, 4.6, metal("ab9169"))


def facade(m, wall, side, bottom, top, start, floors, crown=False):
    mid = wall.length/2
    pitch = (top-bottom)/floors
    bevel = wall.length < 4
    if bevel:
        bays = [(mid, wall.length-.08)]
    else:
        # Three blue vertical ribbons flanked by four projecting porcelain piers.
        bays = [(mid+i*3, 1.67) for i in (-1, 0, 1)]
        for i in (-1.5, -.5, .5, 1.5):
            s = mid+i*3
            if m.detail:
                wall.box(s, bottom, 1.31, .54, top-bottom, IVORY, .19)
            else:
                wall.panel(s, bottom, 1.31, top-bottom, IVORY, .38)
            if m.detail:
                wall.panel(s, bottom, .1, top-bottom, "d3c5ac", .53)
        for sign in (-1, 1):
            span = mid-5.4
            if span > .7:
                n = 2 if span > 5 else 1
                for j in range(n):
                    bays.append((mid+sign*(5.4+span*(j+.5)/n), span/n-.45))
    for j, (s, width) in enumerate(bays):
        ribbon = not bevel and j < 3
        if ribbon or not m.detail:
            wall.panel(s, bottom+.03, width, top-bottom-.06, SLATE if ribbon else BLUE, .08)
        for k in range(floors):
            z = bottom+k*pitch
            on = not crown and occupied(side, j, start+k)
            if on or m.detail:
                tint = window("688ba0") if on else BLUE
                wall.panel(s, z+.49, width, pitch-.91, tint, .16)
            if m.detail:
                wall.panel(s, z+.49, .095, pitch-.91, SLATE, .23)
                wall.panel(s, z+pitch-.87, width, .12, SLATE, .24)
            elif not ribbon and k % 2 == 0:
                wall.panel(s, z, width, .66, SAND, .17)
    if not bevel:
        wall.box(mid, top-.32, wall.length, .58, .32, "ecd6b3", .03)


def build(m):
    podium(m)
    # A low central terrace splits the two southern wings.
    m.box(.3, -6.7, 27.2, 10.65, 4.1, 8.4, BLUE, bottom=False)
    for z in (31, 35.25):
        m.box(.3, -8.77, z, 10.8, .28, .29, IVORY)
    for bottom, top, half, south, start, floors in (
            (27.2, 69.75, 13.05, -8.75, 6, 14),
            (69.75, 120.35, 11.7, -7.1, 20, 16)):
        left, right = .3-half, .3+half
        ring = [(left, south), (-5.05, south), (-5.05, -4.65),
                (5.65, -4.65), (5.65, south), (right, south),
                (right, 10.75), (left, 10.75)]
        m.prism(ring, bottom, top, SAND, cap="a69680")
        for face, wall in enumerate(m.walls(ring)):
            if face in (1, 3):
                continue
            if face == 2 and start == 6:
                facade(m, wall, face, 35.6, top, 9, 11)
            elif face in (0, 4):
                for k in range(floors):
                    z = bottom+(top-bottom)*k/floors
                    wall.panel(wall.length/2, z+.45, wall.length-.85, 2.12,
                               BLUE, .1)
                wall.box(wall.length/2, bottom, .61, .4, top-bottom, SAND, .09)
            else:
                facade(m, wall, face, bottom, top, start, floors)

    shaft = [(-7.75, -4.65), (8.35, -4.65), (9.9, -3.45), (9.9, 9.1),
             (7.2, 10.75), (-6.6, 10.75), (-9.3, 9.1), (-9.3, -3.45)]
    m.prism(shaft, 120.35, 178.4, SAND, cap="b6a68e")
    for side, wall in enumerate(m.walls(shaft)):
        facade(m, wall, side, 120.35, 178.4, 36, 18)

    # Recessed mechanical head with exposed corner terraces.
    cross = [(-6.25, -4.65), (6.75, -4.65), (6.75, -2), (9.9, -2),
             (9.9, 7.6), (6.75, 7.6), (6.75, 10.75), (-6.25, 10.75),
             (-6.25, 7.6), (-9.3, 7.6), (-9.3, -2), (-6.25, -2)]
    m.prism(cross, 178.4, 184.1, "cfb793", cap=False)
    well = rectangle(0, -.25, 9.4, 6.6)
    m.cap(cross, 184.1, "e4ddd0", holes=[well])
    m.prism(well, 178.4, 178.7, SLATE)
    for wall in m.walls(well[::-1]):
        wall.panel(wall.length/2, 178.7, wall.length, 5.4, "998c7d", 0)
    for side, wall in enumerate(m.walls(cross)):
        if side % 3 == 0:
            facade(m, wall, side, 178.4, 184.1, 54, 2, True)
    for x in (-2.4, 0, 2.4):
        m.box(x, .3, 178.7, 2, 4.2, 3.9, metal("9dabb1"), bottom=False)
