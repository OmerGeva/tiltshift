"""The William Vale, Williamsburg. Local X follows Wythe toward N 13th."""
from art import glass, metal, window

PLACE = dict(name="The William Vale", at=[-73.95673438, 40.72229773],
             angle=50.8, group="building", view=[0, 0, 32, 18.2, 60, -82],
             detail=60, replace=[[0, 0, 53, 68]])

ivory = "f6f3e9"
blue = glass("416073")
silver = metal("c3d3d6")
wood = "b56c46"


def build(m):
    box = m.box
    # Shops and public lawn along Wythe. Separate pool deck on Berry.
    box(0, 24, 0, 59, 27, 5.8, blue, top="859f5b", bottom=False)
    box(0, 24, 5.35, 59.6, 27.6, .4, ivory)
    for x in (-15, 15):
        box(x, 24, 5.81, 37, 2.3, .1, "dec5a1", angle=.69 if x < 0 else -.69)
    box(0, 12, 5.81, 58, 2, .1, "dec5a1")
    box(9, -24, 0, 41, 27, 7.2, wood, top="e1ceb0", bottom=False)
    box(9, -25, 7.21, 20, 7, .12, ivory)
    box(9, -25, 7.34, 18.3, 5.8, .08, glass("40bec7"))
    if m.detail:
        for i in range(20):
            box(-28.5+i*3, 37.62, 0, .26, .3, 5.35, silver, top=False)
        for i in range(13):
            box(9, -37.6, .35+i*.51, 40.9, .25, .14, "85432f")
        for i in range(9):
            for y in (-30.4, -19.6):
                box(1+i*2, y, 7.23, 1, 2.3, .37, ivory)

    # Recessed lobby, open passage and transfer structure.
    box(-17, 0, 0, 18, 19, 9, glass("273843"), top=False, bottom=False)
    for x in (-25, -12, 18, 25):
        for y in (-9.6, 9.6):
            box(x, y, 0, 1.1, 1, 9, ivory, bottom=False, top=False)
    box(0, 0, 9, 52, 21, 1, ivory)
    box(0, 0, 10, 51, 20, 22, glass("283e51"), top=False, bottom=False)
    for i in range(1, 5):
        box(0, 0, 10+i*4.4, 51.3, 20.3, .29, silver)
    for s in (-1, 1):
        for i in range(4):
            x = -19.5+13*i
            for dx in (-6.5, 6.5):
                m.beam((x, 10.6*s, 9.6), (x+dx, 10.6*s, 32), .91, ivory, 4)
        for y in (-10, 10):
            m.beam((26*s, 0, 9.6), (26*s, y, 32), .91, ivory, 4)
    box(0, 0, 32, 54, 23, 1, ivory)

    # Guest floors. The same sparse room lights survive the detail switch.
    box(0, 0, 33, 50, 19, 33, blue, bottom=False, top=False)
    for floor in range(11):
        z = 33+3*floor
        box(0, 0, z, 54, 23, .29, ivory)
        for face in range(4):
            end = face % 2
            sign = 1 if face < 2 else -1
            n, width, depth = (6, 19, 25) if end else (15, 50, 9.5)

            def panel(u, v, h, w, height, paint):
                def point(a, b):
                    return (-sign*v, sign*a, b) if end else (sign*a, sign*v, b)
                m.quad(point(u+w/2, h), point(u-w/2, h),
                       point(u-w/2, h+height), point(u+w/2, h+height), paint)

            pitch = width/n
            for j in range(n):
                u = (j+.5)*pitch-width/2
                if (j*13 + floor*7 + face*5 + j*floor*3) % 23 < 6:
                    panel(u, depth+.04, z+.38, pitch*.79, 2.34, window("95afbf"))
                if m.detail:
                    panel(u-pitch/2, depth+.08, z+.29, .19, 2.71, ivory)
                    panel(u-pitch/2, depth+1.9, z+.29, .08, .96, silver)
            panel(0, depth+1.87, z+.29, width+3.74, .85, glass("91b1bf"))
            if m.detail:
                panel(0, depth+1.9, z+1.14, width+3.8, .07, silver)

    # Westlight, terrace, set-back canopy and service core.
    box(0, 0, 66, 54, 23, .56, ivory, top="c7b299")
    box(0, 0, 66.56, 40, 13, 4.6, glass("243749"), top=False, bottom=False)
    for s in (-1, 1):
        for i in range(12):
            box(-16.5+i*3, s*6.56, 67, 2.63, .1, 2.75,
                window("c3a57d") if i % 3 else blue)
        box(0, s*11.25, 66.56, 53.8, .13, 1, silver, bottom=False)
        box(s*26.85, 0, 66.56, .13, 22.4, 1, silver, bottom=False)
    box(0, 0, 71.16, 41, 14.4, .48, metal("465464"))
    box(18, -2, 66.56, 7, 10, 9.64, "d3cfbf", bottom=False)
