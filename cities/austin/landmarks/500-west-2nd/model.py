"""500 West 2nd Street · Austin, Texas.

Axes follow 2nd Street. Heights are above the local survey ground.
"""
from art import glass, lit_stone, metal, mirror, pavers, rectangle, turf, window

PLACE = {'name': '500 West 2nd Street',
 'at': [-97.7492073, 30.2660342],
 'angle': -18,
 'group': 'building',
 'view': [0, 0, 62, 17.75, 48, -38],
 'detail': 67,
 'replace': [[0, 0, 3, 3]],
 'anchor': [0, 0, 122.2]}

LEVEL = 56.1      # first office floor, above twelve parking decks
STOREY = 4.28
BASE = 9.1
SLOT = (44.6, 53.1)
GARAGE = glass("5b86a6")


def block(x0, y0, x1, y1):
    return rectangle((x0+x1)/2, (y0+y1)/2, x1-x0, y1-y0)


def levels(z, top):
    """Slab lines shared by every facade, so the floors align around corners."""
    j = -11
    while LEVEL+j*STOREY < top-.8:
        h = LEVEL+j*STOREY
        if h > z+.8:
            yield j, h
        j += 1


def skin(m, plan, z, top, paint, frame, *, sides=(0, 1, 2, 3), bay=3.05,
         cap="c9cbc6", shade=(), fin=(), band="6d8ea6"):
    """One glazed volume. Shades run along the south, fins stand on the north.

    The office glass carries its own scattered room lights. Parking decks
    use plain dark-at-night glass, at both scales.
    """
    office = max(z, SLOT[1])
    if z < office:
        m.prism(plan, z, min(office, top), GARAGE, cap if top <= office else False)
    if top > office:
        m.prism(plan, office, top, paint, cap)
    for i, w in enumerate(m.walls(plan)):
        if i not in sides:
            continue
        c = w.length/2
        w.panel(c, top-.62, w.length, .62, metal("c0c9cc"), .1)
        for j, h in levels(z, top):
            if i in shade:
                if m.detail:
                    w.box(c, h-.1, w.length, .62, .17, frame, .33)
                    w.box(c, h-.95, w.length, .4, .13, frame, .22)
                elif j % 2 == 0:
                    w.panel(c, h-.7, w.length, .75, frame, .12)
            elif m.detail:
                w.panel(c, h-.75, w.length, .75, glass(band), .045)
        if i in fin:
            n = round(w.length/1.52)
            for k in range(n+1):
                if m.detail:
                    w.box(.1+(w.length-.2)*k/n, z, .12, .28, top-z, frame, .14)
                elif k % 4 == 0:
                    w.panel(.2+(w.length-.4)*k/n, z, .3, top-z, frame, .1)
        elif m.detail:
            n = max(1, round(w.length/bay))
            for k in range(n+1):
                w.panel(.06+(w.length-.12)*k/n, z, .1, top-z, frame, .075)


def guard(m, plan, z, sides):
    """Clear terrace rail reduced to its top and bottom lines."""
    for i, w in enumerate(m.walls(plan)):
        if i in sides:
            w.box(w.length/2, z, w.length, .16, .32, "d9dad4", -.1)
            if m.detail:
                w.box(w.length/2, z+1.15, w.length, .08, .08, metal("a7b2b7"), -.1)
                n = max(1, round(w.length/2.4))
                for k in range(n+1):
                    w.box(.1+(w.length-.2)*k/n, z+.3, .07, .07, .85, metal("a7b2b7"), -.1)


def build(m):
    steel = metal("5b666d")
    pale = metal("b9c5ca")
    dark = metal("36434c")
    blue = mirror("4a7fa8")
    deep = mirror("3b6b94")
    light = mirror("6d9bbb")
    shaft = glass("28435a")
    deck = pavers("c2a888")

    # Recessed street floors carry the glass on a pale colonnade.
    m.prism(block(-38.4, -17, 42.3, 17.2), -3, BASE, glass("2c3d48"), cap=False)
    under = [(-39.5, -18.9), (21.2, -18.9), (21.2, -18.4), (43.6, -18.4),
             (43.6, 18.9), (-21.4, 18.9), (-21.4, 18.3), (-39.5, 18.3)]
    m.prism(under, BASE-.85, BASE, "c4c4bd", cap=False, bottom=True)
    for k, w in enumerate(m.walls(block(-38.9, -17.9, 43, 17.9))):
        n = round(w.length/8.3)
        for i in range(n+1):
            s = .7+(w.length-1.4)*i/n
            w.box(s, -3, 1.15, 1.05, BASE+2.15, lit_stone("d6d1c5"), -.2)
        for i in range(n):
            s = .7+(w.length-1.4)*(i+.5)/n
            step = (w.length-1.4)/n
            w.panel(s, 4.5, step-1.2, .3, dark, -.72)
            if k < 2 and i % 3 != 1:
                w.panel(s, .5, step-2.4, 3.6, window("8c7a5e"), -.74)
            if m.detail:
                for t in (-.25, 0, .25):
                    w.panel(s+t*step, .2, .12, 7.8, dark, -.7)
    # The lobby corner has a lower awning. Parking doors face the side streets.
    m.box(35.8, -18.6, 5.75, 15.8, 2.6, .36, dark)
    m.box(43.8, -11.6, 5.75, 2.2, 13.2, .36, dark)
    m.wall((42.35, -2), (42.35, 5)).panel(3.5, 0, 6.2, 4.2, "4b5153", .12)
    m.wall((-38.45, 12), (-38.45, 5)).panel(3.5, -.6, 6.2, 4.4, "4b5153", .12)
    for x in (-29, -12, 5, 30, 38):
        m.light(x, -19.6, 4.9, 6.5, "ffca8f")

    # Long central plate and its taller plant enclosure.
    skin(m, block(-39.3, -14, 21, 8), BASE, 118.2, light, pale, sides=(0, 3), cap="d8d8d2")
    m.prism(block(20.9, -8, 27.9, 7.2), BASE, 118.4, metal("7f939f"), "d5d5cf")
    m.prism(block(-27.3, -7.2, 20.8, 7.3), 118.2, 121.5, metal("aab3b5"), "e0e0da")

    # South face: a low west shoulder with a terrace, then the shaded main bay.
    low = block(-39.3, -18.8, -22.4, -13.95)
    skin(m, low, BASE, 77.6, blue, steel, sides=(0,), shade=(0,), cap=deck)
    guard(m, low, 77.6, (0, 3))
    main = block(-21.4, -18.9, 21.2, -13.95)
    skin(m, main, BASE, 108.4, blue, steel, sides=(0, 1, 3), shade=(0,), cap=deck)
    guard(m, main, 108.4, (0, 1, 3))
    m.prism(block(-22.45, -18, -21.35, -13.9), BASE, 77.6, dark)

    # North slab, slightly proud and closely ribbed.
    skin(m, block(-21.4, 7.9, 20.9, 18.8), BASE, 115.3, blue, metal("8fa3b0"),
         sides=(1, 2, 3), fin=(2,), cap="d9d9d3")
    m.prism(block(-25, -4.2, -21.3, 15.5), BASE, 104.5, shaft, "bfc3c1")

    # Two corner towers each lose a double-height slice above the garage.
    nw = block(-39.5, -4, -24.9, 18.3)
    se = block(24.4, -18.4, 43.6, -4.4)
    for plan, top, side, roof in ((nw, 104.5, (2, 3), "a9aaa8"), (se, 109.5, (0, 1, 3), "d5d5cf")):
        skin(m, plan, BASE, SLOT[0], light, pale, sides=side, cap=deck)
        skin(m, plan, SLOT[1], top, blue, pale, sides=side, cap=roof)
        m.cap(plan[::-1], SLOT[1], "4a3c34")
        guard(m, plan, SLOT[0], side)
    # Keep the solid wall behind each opening, with columns at the exposed edge.
    m.prism(block(-31, -4, -24.9, 9), *SLOT, shaft, cap=False)
    m.prism(block(24.4, -9.6, 36.5, -4.4), *SLOT, shaft, cap=False)
    for x, y in ((-37.6, 16), (-29, 16), (-37.6, 7), (28, -16.4), (36, -16.4), (41.6, -7)):
        m.column(x, y, SLOT[0], .62, SLOT[1]-SLOT[0], lit_stone("d8d2c4"), 10 if m.detail else 6)
    m.light(-34, 13, 51.6, 8, "ffc48a")
    m.light(38, -13, 51.6, 8, "ffc48a")
    m.prism(block(20.95, -14, 24.5, -7.9), BASE, 109.4, shaft, "c4c7c4")

    # East side: a flush middle, the set-back upper corner and a ribbed low volume.
    skin(m, block(27.8, -4.45, 42.1, 3.6), BASE, 109.4, light, pale, sides=(1,))
    skin(m, block(20.85, 3.5, 41.9, 15.6), 70.1, 110, light, pale, sides=(1, 2))
    ne = block(20.85, 3.5, 43.6, 18.9)
    skin(m, ne, BASE, 70.1, deep, pale, sides=(0, 1, 2), fin=(1, 2), cap=deck)
    guard(m, ne, 70.1, (1, 2))

    # Main roof trellis and the deep louvred screen above 2nd Street.
    def trellis(x0, y0, x1, y1, z, nx, ny, tone=steel):
        """Open, level grid of beams."""
        for y in (y0, y1):
            m.beam((x0, y, z), (x1, y, z), .24, tone, 4)
        for x in (x0, x1):
            m.beam((x, y0, z), (x, y1, z), .24, tone, 4)
        for i in range(1, nx):
            if m.detail or i % 3 == 0:
                x = x0+(x1-x0)*i/nx
                m.beam((x, y0, z), (x, y1, z), .12, tone, 4)
        for i in range(1, ny):
            if m.detail or i % 3 == 0:
                y = y0+(y1-y0)*i/ny
                m.beam((x0, y, z), (x1, y, z), .1, tone, 4)

    front = m.wall((-40.6, -19.75), (21.8, -19.75))
    count = 12 if m.detail else 4
    for j in range(count):
        front.box(front.length/2, 115+6.9*j/count, front.length, .16,
                  .3 if m.detail else .85, steel)
    for x0, y0, x1, y1 in ((-40.6, -19.8, 21.8, -14.2), (-40.6, -14.2, -36, -3.8), (18, -14.2, 21.8, -3.8)):
        # Slender horizontal blades read as a pale-edged shade from above.
        n = round((y1-y0)/(.7 if m.detail else 1.8))
        for j in range(n+1):
            m.box((x0+x1)/2, y0+(y1-y0)*j/n, 121.75, x1-x0, .52 if m.detail else 1.35, .16, "d3d6d2")
        for x in (x0, x1):
            m.box(x, (y0+y1)/2, 121.6, .34, y1-y0, .5, steel)
    for i in range(9):
        x = -39.5+60.3*i/8
        m.beam((x, -14.1, 118.2), (x, -14.1, 121.7), .17, steel, 5)
        if m.detail:
            m.beam((x, -13.9, 115.2), (x, -19.6, 121.6), .12, steel, 4)
    for y in (-13.6, -9, -4.2):
        m.beam((-39.6, y, 118.2), (-39.6, y, 121.7), .17, steel, 5)

    # The west glass screen stands away from the wall, braced over the shoulder.
    screen = m.wall((-40.9, -3.8), (-40.9, -19.7))
    for i in range(9):
        s = screen.length*i/8
        if m.detail or i % 2 == 0:
            screen.box(s, BASE, .14, .5, 121.6-BASE, pale)
    for j, h in levels(BASE, 121.6):
        if m.detail:
            screen.box(screen.length/2, h, screen.length, .55, .15, pale, -.05)
        elif j % 3 == 0:
            screen.panel(screen.length/2, h, screen.length, .3, pale, .3)
        if h > 77.6 and h < 116 and m.detail:
            m.beam((-40.8, -19.5, h), (-36.2, -14, h+.1), .13, pale, 4)
            m.beam((-40.8, -19.5, h), (-38.8, -14, h+STOREY*.8), .1, pale, 4)

    # Smaller frames at the two northern corners.
    trellis(-39.6, 3.6, -31.8, 18.1, 109.7, 8, 9)
    for x, y in ((-39.4, 4), (-39.4, 17.8), (-32, 4), (-32, 17.8)):
        m.beam((x, y, 104.5), (x, y, 109.7), .17, steel, 5)
    trellis(24.4, 4.1, 43.7, 18.8, 114.6, 10, 8)
    for x in (24.8, 33, 41.5):
        for y in (4.4, 15.2):
            m.beam((x, y, 110), (x, y, 114.6), .17, steel, 5)
    m.prism(block(28, 5, 40.5, 14.4), 110, 111.8, metal("aab3b5"), "d9d9d3")

    # Plant and access hatches above the long roof.
    for x, w, d in ((-17, 8, 6.2), (-5, 5.6, 5), (8, 9, 6.2)):
        m.box(x, 0, 121.5, w, d, .75, metal("93a0a5"), top="d0d1cc")
        if m.detail:
            for i in (-1, 1):
                m.column(x+i*w*.22, 0, 122.25, 1.15, .3, "68757c", 10)
    m.box(4.5, 11, 115.3, 26, 4.4, 1.2, metal("a6afb1"), top="cfd0ca")
    if m.detail:
        for x in (-16, -12, 25, 31, 37):
            m.box(x, 13.5 if x < 20 else -11, 115.3 if x < 20 else 109.5, 2.4, 2, 1.1, metal("99a5a9"))
        for x in (-34, -28):
            m.box(x, -17.4, 77.65, 3.4, 1, .75, "a88f72", top=turf("6f8f55"))
        for x in range(-16, 20, 7):
            m.box(x, -17.6, 108.45, 3.6, .9, .7, "a88f72", top=turf("6f8f55"))
