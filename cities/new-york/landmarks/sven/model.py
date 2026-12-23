"""Sven at Queens Plaza. The inner sweep faces the old bank."""
from math import dist
from art import along, edges, glass, curtain, curved_glass, metal, silvered, window

PLACE = dict(name="Sven", at=[-73.93626, 40.75026], angle=0, group="tower",
             view=[0, 0, 116, 17.04, 62, -42], detail=62, replace=[[0, 0, 22, 12]])

# NYC footprint in pack metres, starting at the western tip of the inner arc.
PLAN = [(-26.15, -6.95), (-21.38, -6.61), (-18.22, -6.68), (-13.32, -7.02),
        (-8.01, -7.96), (-3.94, -8.95), (-.52, -10.29), (3.76, -12.48),
        (6.24, -14.2), (9.36, -16.42), (15.27, -21.61), (34.29, 2.64),
        (22.14, 5.74), (12.65, 8.6), (4.42, 11.26), (-13.64, 19.37),
        (-23.4, 24.64)]
ALLOY = metal("bbcdd1")
STEEL = metal("496276")


def build(m):
    m.prism(PLAN, -2, .65, "53606a", cap=False)
    m.prism(PLAN, .65, 8, silvered("315165"), cap=False)
    m.prism(PLAN, 8, 8.65, ALLOY, cap=False)
    # Keep sharp corners at the two end walls, smooth only the bowed faces.
    for i, (a, b) in enumerate(edges(PLAN)):
        end = i in (10, 16)
        skin = curtain("345a70") if end else curved_glass("466f80")
        m.quad((*a, 8.65), (*b, 8.65), (*b, 214), (*a, 214), skin)
        length = dist(a, b)
        nx, ny = (b[1]-a[1])/length, (a[0]-b[0])/length

        def strip(left, right, z, h, depth, paint):
            def point(f):
                x, y = along(a, b, f)
                return x+depth*nx, y+depth*ny
            p, q = point(left), point(right)
            m.quad((*p, z), (*q, z), (*q, z+h), (*p, z+h), paint)

        # Double-storey silver courses and slender vertical glazing bars.
        for row in range(27):
            strip(0, 1, 9.1+row*7.58, .43, .12, ALLOY)
        bays = round(length/1.55)
        for j in range(bays):
            u = j/bays
            strip(u, u+.12/length, 221.9, 8, .14, STEEL)
            if m.detail:
                strip(u, u+.085/length, 8.65, 213.25, .22, metal("839fae"))
                strip(u, u+.16/length, .65, 7.35, .16, ALLOY)
            if j % 3 == 1:
                strip(u, (j+.88)/bays, 1, 4.5, .09, window("62828c"))
        if end:
            strip(.18, .82, 216, 2.4, .12, metal("748692"))
            if m.detail:
                for j in range(6):
                    strip(.19, .81, 216.15+j*.37, .2, .24, STEEL)

    m.prism(PLAN, 214, 221.5, glass("29485e"), cap=False)
    m.prism(PLAN, 221.5, 221.9, ALLOY, cap=False)
    m.prism(PLAN, 221.9, 225.8, silvered("95bdc3"), cap=False)
    m.prism(PLAN, 225.8, 226, STEEL, cap=False)
    m.prism(PLAN, 226, 229.9, silvered("adced0"), cap=False)
    m.prism(PLAN, 229.9, 230.1, STEEL, cap="687983")
    # Inset service deck, vent banks and lift overruns.
    m.box(0, 1, 230.1, 24, 9, .28, metal("84969b"), -.36, bottom=False)
    if m.detail:
        for j in range(-2, 3):
            x, y = j*4.1, 1-j*1.55
            m.box(x, y, 230.38, 3.6, 5, .55, ALLOY, -.36, bottom=False)
            for dy in (-1, 1):
                m.column(x+.38*dy, y+dy, 230.93, .87, .12, STEEL, 10)
