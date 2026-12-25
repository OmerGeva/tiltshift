"""30 Fremont Street, the north retail pavilion of 50 Fremont Center.

Local metres. +X faces Fremont Street, -X the First Street plaza, -Y the
passage beside Salesforce West. Roof forms and bay spacing come from USGS
returns. Openings, frames and finishes are drawn by eye. See source.json.
"""
from art import edges, glass, metal, rectangle, window

HX, HY = 23.7, 12.15                  # outside of the parapet
PLACE = dict(name="30 Fremont Street", at=[-122.3976974, 37.7907505], angle=45.4,
             group="building", view=[-2, -2, 4, 19.0, 50, 14], detail=52,
             anchor=[0, 0, 9.5],
             replace=[[(-HX, -HY), (HX, -HY), (HX, HY), (-HX, HY)]])

BAY = 4.57
HEAD, LEDGE, DECK, TOP = 4.5, 6.05, 6.6, 7.6
FACE = .55                            # wall plane behind the parapet
STONE, PIER, CONCRETE, COPING = "d3c6b2", "dfd4c2", "c3b7a5", "d6cbba"
GRAVEL, SEAM, CANVAS = "a89482", "b3a797", "474a50"
AWNINGS = (5, 6, 7, 8, 9)             # passage bays toward Fremont Street

# Side, bay. The same shops stay lit at both detail levels.
OPEN = {(0, 1), (0, 5), (0, 6), (0, 8), (0, 9), (1, 0), (1, 2), (2, 3), (3, 1), (3, 3)}
DOORS = {(0, 2), (0, 6), (1, 2), (3, 2)}


def build(m):
    dark, shop = glass("465860"), window("81796a")
    steel, duct = metal("747a7b"), metal("b9bfc0")
    outer = rectangle(0, 0, 2*HX, 2*HY)
    body = rectangle(0, 0, 2*(HX-FACE), 2*(HY-FACE))
    inner = rectangle(0, 0, 2*(HX-1.2), 2*(HY-1.2))

    # Arcaded walls under a continuous, slightly projecting parapet.
    m.sides(body, -.3, body, LEDGE, STONE)
    m.cap(outer[::-1], LEDGE, CONCRETE)
    m.sides(outer, LEDGE, outer, TOP, CONCRETE)
    m.cap(outer, TOP, COPING, [inner])
    m.sides(inner[::-1], DECK, inner[::-1], TOP, CONCRETE)
    m.cap(inner, DECK, GRAVEL)

    for side, (a, b) in enumerate(edges(body)):
        wall = m.wall(a, b)
        bays = 10 if side % 2 == 0 else 5
        middle = wall.length/2
        for i in range(bays):
            s = middle + (i-(bays-1)/2)*BAY
            wall.panel(s, .3, 3.05, HEAD-.3, shop if (side, i) in OPEN else dark, .05)
            if m.detail:
                wall.panel(s, 0, 3.05, .3, steel, .07)
                wall.panel(s, HEAD, 3.05, .42, PIER, .16)
                wall.panel(s, 2.55, 3.05, .34, steel, .1)       # blank sign rail
                for x in ((-1.1, 0, 1.1) if (side, i) in DOORS else (-1.1, 1.1)):
                    wall.panel(s+x, .3, .08, 2.25 if x == 0 else HEAD-.3, steel, .12)
        for i in range(bays+1):
            s = middle + (i-bays/2)*BAY
            wall.box(s, -.3, 1.5, .5, LEDGE+.3, PIER, .08, top=False)
            if m.detail:
                wall.box(s, .9, .78, .12, LEDGE-.9, STONE, .38, top=False)
                wall.panel(s, 3.6, .2, .75, steel, .47)          # narrow wall lamp
                if 0 < i < bays:
                    wall.panel(s, LEDGE+.2, .1, TOP-LEDGE-.2, "9f9484", FACE+.03)
        if m.detail:
            wall.box(middle, LEDGE, wall.length+2*FACE+.24, .24, .17, COPING, FACE)

        if side == 0:
            for i in AWNINGS:
                s = middle + (i-4.5)*BAY
                left, right = s-1.65, s+1.65
                hi, lo, low = 5.0, 3.35, 3.0
                near, far = .2, 1.65
                m.quad(wall.pt(left, lo, far), wall.pt(right, lo, far),
                       wall.pt(right, hi, near), wall.pt(left, hi, near), CANVAS)
                m.quad(wall.pt(left, low, far), wall.pt(right, low, far),
                       wall.pt(right, lo, far), wall.pt(left, lo, far), CANVAS)
                # Closed ends, with a soffit so the shade has no open back.
                for x, flip in ((left, False), (right, True)):
                    p = [wall.pt(x, low, near), wall.pt(x, low, far),
                         wall.pt(x, lo, far), wall.pt(x, hi, near)]
                    m.quad(*(p[::-1] if flip else p), CANVAS)
                m.quad(wall.pt(left, low, near), wall.pt(right, low, near),
                       wall.pt(right, low, far), wall.pt(left, low, far), "3a3d42")

    # Two long, low roof strips with a dark centre.
    for y, w in ((4.68, 2.2), (-1.42, 2.05)):
        m.box(2.35, y, DECK, 31.1, w, .66, SEAM, bottom=False)
        m.box(2.35, y, DECK+.66, 30.5, 1.15, .05, glass("59636a"), bottom=False)

    # Bent ductwork at the Fremont Street end.
    def run(x0, x1, y0, y1, z, top):
        m.box((x0+x1)/2, (y0+y1)/2, z, x1-x0, y1-y0, top-z, duct)
    run(9.55, 13.9, 5.7, 6.7, 7.4, 8.35)
    run(13.9, 15.0, -2.05, 6.7, 7.4, 8.35)
    run(11.8, 13.9, -2.05, -.8, 7.4, 8.2)
    run(11.8, 12.9, -4.05, -2.05, 7.1, 8.0)
    run(11.7, 13.3, -7.8, -4.05, DECK, 8.5)
    run(15.0, 16.0, -5.6, -1.7, 7.0, 7.75)
    run(16.0, 18.0, -5.6, -5.0, 7.0, 7.75)
    m.column(17.45, -5.35, DECK, .45, 3.0, duct, 8)
    run(18.9, 20.4, -2.05, -1.05, DECK, 8.3)
    for x in (4.4, 6.8, 9.2):
        m.column(x, -4.3, DECK, .58, .85, duct, 8)

    if m.detail:
        for x, y in ((9.9, 6.2), (14.45, 3), (14.45, 6.2), (12.35, -3)):
            m.box(x, y, DECK, .5, .5, .82, steel, bottom=False)
        for i in range(6):                                       # air handler grille
            m.box(12.5, -7.3+i*.56, 8.5, 1.3, .12, .06, steel, bottom=False)
        # White planters along the cafe terrace.
        for x in (0, 4.1, 8.2, 12.3, 16.4, 20.5):
            m.box(x, -15.75, 0, 3.1, .65, .72, "e9e8e2", bottom=False)
            m.box(x, -15.75, .72, 2.85, .45, .32, "6d8a63", bottom=False)
