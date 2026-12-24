"""150 East 58th Street. Local north faces the entrance plaza."""
from art import ashlar, brass, brick, glass, metal, window

PLACE = dict(name="Architects & Designers Building", group="building",
             at=[-73.9679237, 40.7610352], angle=-28.86,
             view=[-9, 2, 74, 17.55, 58, -127], detail=110,
             replace=[[-9, 2, 45, 19]])

stone = ashlar("d3c6b4")
wall = brick("a18e82")
deck = metal("818487")
blue = glass("324861")
trim = metal("514d4d")


def facade(m, a, b, bays, floors, seed, start=0):
    face = m.wall(a, b)
    step = face.length / bays
    high = 8 + (floors-2)*3.69
    for i in range(bays+1):
        s = .53 + (face.length-1.06)*i/bays
        face.box(s, start, 1.06, .86, high-start+.85, stone, .31)
        if m.detail:
            face.panel(s, start, .68, high-start+.68, "e4d7c6", .79)
    for i in range(bays):
        s = .53 + (face.length-1.06)*(i+.5)/bays
        w = step-1.06-1.06/bays
        if not start:
            face.panel(s, .2, w, 7.45, blue, .12)
            face.panel(s, 4.8, w, .32, trim, .22)
        for floor in range(max(2, round((start-8)/3.69)+2), floors):
            z = 8+(floor-2)*3.69+.84
            face.panel(s, z, w, 2.14, blue, .1)
            value = (floor*37+i*79+seed*53+floor*i*13) % 101
            if value < 29:
                face.panel(s+w*(.2 if value%2 else -.2), z+.04,
                           w*.58, 2.05, window("506078"), .17)
            if m.detail:
                face.panel(s, z-.14, w, .14, trim, .15)
        if m.detail:
            for j in range(1, 5):
                face.panel(s+w*(j/5-.5), start+.2, .092,
                           high-start-.35, trim, .24)


def build(m):
    def block(left, right, back, front, top, paint=wall, base=0):
        m.box((left+right)/2, (front+back)/2, base, right-left,
              front-back, top-base, paint, top=deck, bottom=False)

    block(-33.2, 12.8, -7.1, 12.35, 144.7)
    block(-46.4, -33.2, -.6, 12.35, 44.1)
    block(-40.55, -33.2, -7.1, -.6, 44.1)
    block(12.8, 26.6, -6.05, 12.35, 44.2)
    block(12.8, 25.7, -7.1, -6.05, 44.2)
    block(-40.55, 25.7, -13.36, -7.1, 7.9)
    # Stepped service volumes behind the east shoulder.
    for x, end, h in [(25.7, 33.2, 49.4), (33.2, 49.45, 42.9), (49.45, 55, 25.7)]:
        block(x, end, -13.36, -6.05, h, brick("99877a"))
    block(26.6, 46.3, -6.05, 1.86, 7.9)
    block(46.3, 55, -6.05, 1.86, 10.8)
    facade(m, (12.8, 12.35), (-33.2, 12.35), 5, 39, 1)
    facade(m, (-33.2, -7.1), (12.8, -7.1), 5, 39, 2, 8)
    facade(m, (12.8, -7.1), (12.8, 12.35), 3, 39, 3, 45)
    facade(m, (-33.2, 12.35), (-33.2, -7.1), 3, 39, 4, 45)
    facade(m, (26.6, 12.35), (12.8, 12.35), 2, 12, 5)
    facade(m, (-33.2, 12.35), (-46.4, 12.35), 2, 12, 6)
    facade(m, (26.6, -6.05), (26.6, 12.35), 3, 12, 7)
    facade(m, (-46.4, 12.35), (-46.4, -.6), 2, 12, 8)
    # Stone surround with a second, inset brass frame.
    gold = brass("d3a259")
    for sign in (-1, 1):
        m.box(-10.2+sign*4, 13, 0, .74, 1.1, 8, stone)
        m.box(-10.2+sign*2.45, 12.98, 0, .32, .72, 6.1, gold)
    m.box(-10.2, 13, 8, 8.74, 1.1, .64, stone)
    m.box(-10.2, 12.98, 6.1, 5.22, .72, .54, gold)
    if m.detail:
        for k in range(-2, 3):
            m.box(-10.2+k*.91, 12.87, 0, .09, .18, 6, gold)
        m.box(-10.2, 13, 3, 4.7, .28, .18, gold)
        m.light(-10.2, 14, 3.6, 7, "ffd594", True)

    block(-16.6, -4.5, -7.1, -3.05, 154.5, stone, 144.7)
    block(-13.8, -6.8, -3.05, 3.95, 156.1, trim, 144.7)
    for x in (-20.9, .35):
        block(x-2.95, x+2.95, -7.1, -4.2, 147.5, stone, 144.7)
    for sign in (-1, 1):
        m.box(-10.3+sign*3.35, .45, 156.1, .3, 7, 3.3, metal("939897"))
        m.box(-10.3, .45+sign*3.35, 156.1, 6.4, .3, 3.3, metal("939897"))
    if m.detail:
        for x in (-11.8, -8.8):
            m.column(x, .45, 156.1, 1.37, .35, trim, 16)
