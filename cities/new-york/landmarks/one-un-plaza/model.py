"""One UN Plaza, looking along East 44th toward the river."""
from math import dist

from art import along, curtain, edges, glass, metal, warm

PLACE = dict(name="One United Nations Plaza", at=[-73.96918830, 40.75051820],
             angle=-29.1, group="tower", detail=76, replace=[[0, 0, 8, 8]],
             view=[0, 0, 77, 17.48, 57, -34], anchor=[4, -8, 154.4])

FRAME = metal("a9c1c5")
SLATE = metal("485e69")


def outline(cut, rear):
    # The diagonal inner return meets the receding north face.
    return [(-25.1, -17.2), (27.9-cut, -17.2), (27.9, -17.2+cut),
            (27.9, rear), (4.4-rear, rear), (-6.9, 11.6), (-25.1, 11.6)]


def skin(m, lower, upper):
    z, cut, rear = lower
    top, end, back = upper
    bottom = outline(cut, rear)
    roof = outline(end, back)
    for i, ((a, b), (c, d)) in enumerate(zip(edges(bottom), edges(roof))):
        if a == b:
            continue
        tint = curtain(("366579", "528797", "386e83", "396579",
                        "285164", "47788a", "32566b")[i])
        if c == d:
            m.tri((*a, z), (*b, z), (*c, top), tint)
        else:
            m.quad((*a, z), (*b, z), (*d, top), (*c, top), tint)
        if m.detail:
            # Fine horizontal glazing joints continue around the folds.
            length = dist(a, b)
            dx, dy = (b[1]-a[1])*.105/length, (a[0]-b[0])*.105/length

            def joint(p, h):
                return (p[0]+dx, p[1]+dy, h)

            if a == c and b == d:
                bays = round(length/1.55)
                for k in range(1, bays):
                    p = along(a, b, k/bays)
                    m.wire(joint(p, z), joint(p, top), .059, "b1c7ca")
            n = round((top-z)/.98)
            for j in range(n):
                t = j/n
                h = z + t*(top-z)
                m.wire(joint(along(a, c, t), h), joint(along(b, d, t), h), .048, "a2bac1")
            m.wire((*a, z), (*c, top), .085, "bfd1d4")


def build(m):
    annex = [(-10.7, 16.9), (-25.1, 16.9), (-25.1, 11.6), (-6.9, 11.6),
             (-4.2, 8.6), (27.9, 8.6), (27.9, 13.4), (-2.4, 13.4),
             (-2.4, 20.7), (-10.7, 20.7)]
    m.prism(annex, 0, 8.1, glass("345666"), cap=SLATE)
    m.prism(outline(7, 8.6), 0, 5, glass("254856"), cap=False)
    levels = [(5, 7, 8.6), (32, 7, 8.6), (40, 0, 8.6),
              (49.8, 0, 8.6), (57, 0, 4.2), (108.9, 0, 4.2),
              (115, 0, 1), (154.4, 0, 1)]
    for low, high in zip(levels, levels[1:]):
        skin(m, low, high)

    rim = outline(0, 1)
    rim.pop(1)
    well = [(-18.6, -13.8), (-12.6, -13.8), (-12.6, -8.4), (-17, -8.4),
            (-17, 2.7), (-6.1, 2.8), (-4.4, 4.8), (-8.2, 8.6), (-18.6, 8.6)]
    m.cap(rim, 154.4, metal("809498"), holes=[well])
    m.sides(well[::-1], 149.6, well[::-1], 154.4, SLATE)
    m.cap(well, 149.6, "344552")
    for x in (-15, -11, -8):
        m.box(x, 5.4, 149.6, 2.7, 3.3, 2.6, FRAME, bottom=False)
        m.column(x, 5.4, 152.2, 1.05, .35, SLATE, 12)

    for x in (-17, 6):
        m.box(x, -18.35, 4.2, 10, 2.6, .45, SLATE)
        for j in range(-2, 3):
            m.box(x+j*1.65, -17.32, .12, 1.48, .18, 3.7,
                  warm("567576") if j in (-1, 1) else glass("416370"))
        if m.detail:
            for dx in (-4.4, 4.4):
                m.column(x+dx, -19.2, 0, .14, 4.2, FRAME, 8)
            m.box(x, -19.7, 4.3, 10, .14, .24, FRAME)
    if m.detail:
        for a, b in edges(rim):
            m.beam((*a, 154.45), (*b, 154.45), .21, FRAME)
        for x in range(-24, 21, 2):
            m.box(x, -17.28, 0, .13, .16, 5, FRAME)
