"""Hotel Meta at West 37th Street. The two street walls fold in opposite phases."""
from art import glass, metal, rectangle, window, warm

PLACE = dict(name="Hotel Meta", at=[-74.0004221, 40.7573598], angle=-29.2,
             group="tower", view=[0, 0, 102, 17.22, 55, 181],
             detail=82, anchor=[0, 0, 196], replace=[[0, 0, 8, 8]])

steel = metal("b9c8cd")
slate = metal("364855")
blue = glass("557997")
shadow = glass("263e54")


def folds(m, wall, side):
    # Each two-storey unit pivots about one jamb, exposing a triangular soffit.
    for row in range(20):
        z = 49 + 7 * row
        for bay in range(3):
            s = bay * 7.6
            left, right = (.22, 1.42) if (row+bay+side)%2 else (1.42, .22)
            a, b = wall.xy(s, left), wall.xy(s+7.6, right)
            face = m.wall(a, b)
            w = face.length
            tint = glass(("6796b4", "85adbf", "537ca0", "729aba")[(row*3+bay+side)%4])
            face.panel(w/2, z+.16, w, 6.84, tint, 0)
            face.panel(w/2, z, w, .16, slate, 0)
            ring = [wall.xy(s), a, b, wall.xy(s+7.6)]
            if row == 19:
                m.cap(ring, z+7, slate)
            else:
                # The faces cross at midspan. Only two wedges are exposed.
                mid = wall.pt(s+3.8, z+7, .82)
                for x, depth in ((s, left), (s+7.6, right)):
                    lo, hi = wall.pt(x, z+7, .22), wall.pt(x, z+7, 1.42)
                    if x != s:
                        lo, hi = hi, lo
                    if depth > 1:
                        m.tri(lo, hi, mid, slate)
                    elif m.detail:
                        m.tri(hi, lo, mid, slate)
            if m.detail:
                if row == 0:
                    m.quad(*[(*p, z) for p in reversed(ring)], slate)
                face.panel(w/2, z+3.5, w, .1, slate, .055)
                for j in range(5):
                    face.panel(.055+j*(w-.11)/4, z+.16, .085, 6.84, slate, .055)
            if bay == 0:
                m.wall(ring[0], a).panel(left/2, z, left, 7, slate, 0)
            if bay == 2:
                m.wall(b, ring[3]).panel(right/2, z, right, 7, slate, 0)
            for floor in range(2):
                key = (row*37 + bay*17 + side*29 + floor*11 + row*bay*7 + row*row*5) % 43
                if key < 14:
                    face.panel((key%4+.5)*w/4, z+.55+floor*3.5, 1.72, 2.62,
                               (warm if key%3 else window)("90aab7"), .065)


def build(m):
    # Glass public rooms, an open loggia on Eleventh, and a screened plant floor.
    m.box(0, 0, -1, 29, 28, 7, shadow, top=False)
    m.box(0, 0, 6, 30, 28, 16, blue, top=steel, bottom=False)
    m.box(2, 0, 22, 26, 28, 5, shadow, top=False, bottom=False)
    m.box(0, 0, 27, 30, 28, 16, blue, top=slate)
    for y in (-13, -7, -1, 5, 11, 13.6):
        m.column(-14.25, y, 22, .33, 5, steel, 8)
    m.box(-15.5, 2, 5.45, 4.6, 23, .52, slate)
    m.box(-14.5, 0, 22, .18, 28, 1.1, glass("8aaebc"))
    for i, wall in enumerate(m.walls(rectangle(0, 0, 30, 28))):
        if i < 2:
            wall.panel(wall.length/2, 6, wall.length, 16, slate)
            wall.panel(wall.length/2, 27, wall.length, 16, slate)
            continue
        mid = wall.length/2
        wall.panel(mid, 28, 25, 11, steel)
        wall.panel(mid, 28.6, 24, 9.8, slate, .12)
        for j in range(11):
            wall.panel(mid+(j-5)*2.45, .5, 2.22, 4.6,
                       warm("738c95") if j%3 == 1 else blue, .04)
        if m.detail:
            for j in range(48):
                wall.panel(mid+(j-23.5)*.5, 28.6, .11, 9.8, metal("778998"), .21)
            for j in range(19):
                wall.panel((j+.5)*wall.length/19, 6, .11, 16, slate, .09)
            for z in (10, 14, 18, 21.6, 27, 39):
                wall.panel(mid, z, wall.length, .32, steel, .06)

    m.box(1, -1, 43, 22.8, 22.8, 146, metal("939da5"), bottom=False)
    for side, wall in enumerate(m.walls(rectangle(1, -1, 22.8, 22.8))):
        if side >= 2:
            wall.panel(11.4, 43, 22.8, 6, shadow)
            folds(m, wall, side)
        else:
            # Blind party walls with a narrow glass return and pale panel joints.
            edge = 1.6 if side == 0 else 21.2
            wall.panel(edge, 43, 3.2, 146, blue)
            if m.detail:
                for j in range(20):
                    wall.panel(11.4, 48.6+j*7, 22.8, .16, steel, .095)
                for j in (5, 9, 13, 17):
                    wall.panel(j, 43, .12, 146, steel, .075)
    m.box(2, -2, 189, 19.8, 19.8, 6.7, slate, top=metal("80909a"), bottom=False)
    for wall in m.walls(rectangle(2, -2, 19.8, 19.8)):
        for j in range(9 if m.detail else 3):
            wall.panel(9.9, 189.4+j*(.72 if m.detail else 2.16), 19.8, .21, steel, .08)
