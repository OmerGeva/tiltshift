"""Museum Tower above the galleries on West 53rd Street."""
from art import glass, metal, window

PLACE = dict(name="Museum Tower", at=[-73.97733294, 40.76133135], angle=-28.65,
             group="tower", detail=74, replace=[[0, 0, 6, 6]],
             view=[0, 0, 102, 17.45, 50, 58], anchor=[0, 0, 180])

X, Y = 11.285, 17.135
SILVER = metal("bfcbce")
FRAME = metal("526778")
SHADE = glass("263946")
ROOF = metal("849199")
PANES = [glass(c) for c in ("537288", "537682", "607e91", "4b657b")]
LIGHTS = [window(c) for c in ("a08872", "829195", "998c81")]


def skin(m, ring, base, top, floors, first):
    pitch = (top-base)/floors
    for side, wall in enumerate(m.walls(ring)):
        length = wall.length
        mid = length/2
        bays = max(1, round(length/3.22))
        width = length/bays
        inset = wall.a[1] == wall.b[1] == -Y+1.65
        wall.panel(mid, base, length, top-base, SHADE if inset else PANES[side % 4], 0)
        if pitch < 2:
            wall.panel(mid, base, length, pitch, FRAME, .06)
            continue
        if m.detail:
            for k in range(1, bays*2):
                wall.panel(k*width/2, base, .085 if k%2 else .14, top-base,
                           FRAME if k%2 else SILVER, .086)
        for row in range(floors):
            z = base+row*pitch
            if inset:
                wall.box(mid, z, length-.04, 1.68, .24, SILVER, .85)
                wall.panel(mid, z+.24, length, .78, glass("3d5362"), 1.59)
                wall.panel(mid, z+1.02, length, .08, SILVER, 1.63)
                continue
            wall.panel(mid, z, length, .58, metal("8399a6"), .045)
            if m.detail:
                wall.panel(mid, z+.48, length, .12, SILVER, .12)
            for bay in range(bays):
                seed = (first+row)*937 + side*307 + bay*53
                mix = (seed*seed+31*seed) % 997
                lit = mix < 163
                if lit or (m.detail and mix % 4 == 1):
                    paint = LIGHTS[mix % 3] if lit else PANES[(mix//4) % 4]
                    wall.panel((bay+.5)*width, z+.68, width-.19, pitch-.85, paint, .04)
        wall.panel(mid, top-.31, length, .31, SILVER, .13)
    m.cap(ring, top, ROOF)


def build(m):
    footprint = [(-X,-Y), (X,-Y), (X,Y), (-X,Y)]
    m.prism(footprint, 0, 27, glass("354655"), FRAME)
    for w in m.walls(footprint):
        for i in range(1, 6):
            w.panel(w.length/2, 4.5*i, w.length, .24, FRAME, .08)
        if m.detail:
            n = round(w.length/1.65)
            for j in range(1, n):
                w.panel(j*w.length/n, 0, .11, 27, metal("82929a"), .07)
    front = m.walls(footprint)[0]
    front.box(X, 4, 10, 3.4, .42, SILVER, 1.55)
    for k in range(4):
        front.panel(X+(k-1.5)*1.85, .1, 1.7, 3.75, LIGHTS[0], .15)
    for x in (-4.6, 4.6):
        m.column(x, -Y-2.6, 0, .16, 4, FRAME, 8)

    # The inset loggias stop below the east terraces.
    shaft = [(-X,-Y), (-3.2,-Y), (-3.2,-Y+1.65), (3.2,-Y+1.65),
             (3.2,-Y), (X,-Y), (X,Y), (-X,Y)]
    skin(m, shaft, 27, 159.8, 41, 6)
    for east, base, top, count, first in [(X,159.8,160.9,1,47),
                                         (7.88,160.9,167.7,2,47),
                                         (4.52,167.7,177.1,3,49)]:
        tier = [(-X,-Y), (east,-Y), (east,Y), (-4.9,Y), (-4.9,10.15), (-X,10.15)]
        skin(m, tier, base, top, count, first)
    m.box(-3.88, -.6, 177.1, 9.7, 8.9, 2.8, FRAME, top=SILVER, bottom=False)
    if m.detail:
        for k in range(6):
            m.box(-3.88, -.6, 177.32+k*.42, 9.82, 9.02, .11, ROOF, bottom=False)
        for x in (-6.3, -1.5):
            m.column(x, -.6, 179.9, 1.78, .12, SHADE, 16)
            m.column(x, -.6, 180.02, .5, .15, FRAME, 10)
