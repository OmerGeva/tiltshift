"""150 East 58th Street. Local north faces the entrance plaza."""
from math import cos, sin, tau
from art import brass, brick, edges, glass, lit, metal, window

PLACE = dict(name="Architects & Designers Building", group="building",
             at=[-73.9679237, 40.7610352], angle=-28.86,
             view=[-9, 2, 74, 17.55, 58, -127], detail=110,
             replace=[[-9, 2, 45, 19]])

wall = brick("9d8a7f")
stone = "d0c0ae"
limestone = "d9d1c5"
deck = "d6d0c5"
gravel = "bbb09f"
blue = glass("2d4056")
shade = glass("292d32")
trim = metal("4a4745")
steel = metal("6d6a67")
gold = brass("dfbd80")
room = window("506078")

STOREY = 3.69
PIER = 1.06


def sill(floor):
    return 8+(floor-2)*STOREY+.92


def mass(m, ring, top, roof, paint=wall, curb=.7, base=0):
    """Walls carried past the roof as a parapet around a recessed deck."""
    t = .38
    inner = []
    for i, (x, y) in enumerate(ring):
        (px, py), (nx, ny) = ring[i-1], ring[(i+1) % len(ring)]
        a, b = ((x-px)**2+(y-py)**2)**.5, ((nx-x)**2+(ny-y)**2)**.5
        inner.append((x-t*((y-py)/a+(ny-y)/b), y+t*((x-px)/a+(nx-x)/b)))
    m.sides(ring, base, ring, top+curb, paint)
    m.cap(inner, top, roof)
    for (a, b), (c, d) in zip(edges(ring), edges(inner)):
        m.quad((*a, top+curb), (*b, top+curb), (*d, top+curb), (*c, top+curb), stone)
        m.quad((*d, top), (*c, top), (*c, top+curb), (*d, top+curb), paint)


def rect(left, right, back, front):
    return [(left, back), (right, back), (right, front), (left, front)]


def facade(m, a, b, bays, floors, seed, start=0, first=2, ends=(True, True),
           high=None, clad=(), garage=()):
    """Glass strips crossed by brick spandrels, between full-height piers."""
    face = m.wall(a, b)
    run = face.length-PIER
    high = high or 8+(floors-2)*STOREY
    for i in range(bays+1):
        if (i == 0 and not ends[0]) or (i == bays and not ends[1]):
            continue
        s = PIER/2+run*i/bays
        z = 8.6 if i in clad else start
        face.box(s, z, PIER, .86, high+1.1-z, wall, .31, stone)
        face.panel(s, z, PIER, high+1.1-z, stone, .77)
    w = run/bays-PIER
    for i in range(bays):
        s = PIER/2+run*(i+.5)/bays
        faced = i in clad and i+1 in clad
        low = sill(first)
        face.panel(s, low, w, high-low-.1, blue, .06)
        for floor in range(first, floors):
            z = sill(floor)
            top = z+STOREY if floor+1 < floors else high+.2
            face.panel(s, z+1.98, w, top-z-1.98, wall, .28)
            value = (floor*37+i*79+seed*53+floor*i*13) % 101
            if value < 29:
                # Two or three whole panes make one occupied room.
                n = 2+value % 2
                j = value % (6-n)
                face.panel(s+w*((j+n/2)/5-.5), z, w*n/5, 1.98, room, .13)
        if m.detail:
            for j in range(1, 5):
                face.panel(s+w*(j/5-.5), low, .1, high-low-.1, trim, .2)
        if start == 0 and not faced:
            face.panel(s, .25, w, 4.35, shade if i in garage else blue, .06)
            face.panel(s, 5.35, w, 2, blue, .06)
            face.panel(s, 4.6, w, .2, trim, .3)
            if m.detail:
                for j in range(1, 5):
                    face.panel(s+w*(j/5-.5), 5.35, .1, 2, trim, .2)
                    if i not in garage:
                        face.panel(s+w*(j/5-.5), .25, .1, 4.35, trim, .2)


def corner(m, x, y, sx, sy, z, high):
    """One square pier turns each corner. sx and sy point outward."""
    size = 1.5
    m.box(x+sx*(.77-size/2), y+sy*(.77-size/2), z, size, size,
          high+1.1-z, stone)


def entrance(m):
    """Limestone across three bays, holding the brass portal and tall shops."""
    y, d = 12.75, .95

    def slab(left, right, z, top, paint=limestone):
        m.box((left+right)/2, y, z, right-left, d, top-z, paint, bottom=False)

    for left, right in [(-7.1, -5.1), (-16.4, -13.3), (-25.4, -21.9), (-33.2, -30.9)]:
        slab(left, right, 0, 7.6)
    m.box(-19.15, y, 7.6, 28.1, d, 1, limestone)
    front = m.wall((0, 12.35), (-40, 12.35))
    for x, paint in ((-19.15, blue), (-28.15, blue)):
        slab(x-2.75, x+2.75, 0, .7, metal("56534f"))
        front.panel(-x, .7, 5.5, 6.9, paint, .1)
        front.panel(-x-1.38, .7, 2.6, 3.2, room, .16)
        if m.detail:
            for j in (-1, 0, 1):
                front.panel(-x+j*1.375, .7, .1, 6.9, trim, .24)
            front.panel(-x, 3.9, 5.5, .14, trim, .26)

    # A second brass frame sits within the limestone, below a dark grille.
    front.panel(10.2, 0, 6.2, 7.6, trim, .08)
    front.panel(10.2, .1, 4.2, 5.3, room, .16)
    for sign in (-1, 1):
        m.box(-10.2+sign*2.45, 12.85, 0, .72, .95, 6.1, gold)
    m.box(-10.2, 12.85, 5.4, 4.18, .95, .7, gold)
    if m.detail:
        for k in range(-2, 3):
            m.box(-10.2+k*.84, 12.62, 0, .1, .16, 5.4, gold)
        for z in (2.35, 3.9):
            m.box(-10.2, 12.62, z, 4.2, .2, .16, gold)
        for z in (6.35, 6.8, 7.25):
            front.panel(10.2, z, 6.2, .1, gold, .2)
        for k in range(-3, 4):
            front.panel(10.2+k*.88, 6.2, .1, 1.35, gold, .23)
        for sign in (-1, 1):
            x = -10.2+sign*4.15
            m.box(x, 13.6, 3.7, .36, .36, 1.2, lit("ffe0ac"))
            for z in (3.6, 4.25, 4.9):
                m.box(x, 13.52, z, .54, .64, .12, trim)
        m.light(-10.2, 14, 3.6, 7, "ffd594", True)


def cooling(m, x, y, z, outer):
    """A two-fan unit in an open steel frame, louvred at its outer end."""
    m.box(x, y, z+.7, 8.2, 4.1, 2.1, metal("b4bfbd"))
    for dx in (-2.05, 2.05):
        m.column(x+dx, y, z+2.8, 1.8, .4, metal("ccd2ce"), 16, cap=trim)
        if m.detail:
            for k in range(6):
                a = tau*k/6
                m.tri((x+dx, y, z+3.26),
                      (x+dx+1.6*cos(a), y+1.6*sin(a), z+3.26),
                      (x+dx+1.6*cos(a+.42), y+1.6*sin(a+.42), z+3.26), "b8aca0")
            m.column(x+dx, y, z+3.2, .3, .15, steel, 8)
    side = x+outer*6.1
    if not m.detail:
        m.box(side, y+1.3, z+.6, .2, 8.6, 3, steel)
        return
    for px in (x-6.1, x, x+6.1):
        m.box(px, y+5.5, z, .22, .22, 3.7, steel, bottom=False)
    for py in (y-2.9, y+1.3):
        m.box(side, py, z, .22, .22, 3.7, steel, bottom=False)
    for h in (1.9, 3.5):
        m.box(x, y+5.5, z+h, 12.2, .18, .2, steel)
    for k in range(5):
        m.box(side, y+1.3, z+.6+k*.66, .14, 8.4, .36, steel)


def roof(m):
    z = 144.7

    def block(left, right, back, front, low, top, paint, cap=deck):
        m.box((left+right)/2, (back+front)/2, low, right-left, front-back,
              top-low, paint, top=cap, bottom=False)

    block(-16.6, -4.5, -7.1, -3.05, z, 154.5, wall)
    for x in (-20.9, .35):
        block(x-2.95, x+2.95, -7.1, -4.2, z, 147.5, wall)
    # The round tank stands in an open-topped square shell.
    mass(m, rect(-13.8, -6.8, -3.05, 3.95), 156.1, gravel, wall, 3.3, z)
    m.column(-10.3, .45, 156.1, 2.75, 2.55, "a98f76", 20, cap=False)
    m.column(-10.3, .45, 158.65, 2.9, .6, "bda68c", 20, upper=.12)
    cooling(m, -20.9, .7, z, -1)
    cooling(m, .35, .7, z, 1)
    if m.detail:
        for x, y, w, h in ((-14.2, -5, 1.2, .5), (-10.7, -4.6, .8, .9), (-7.2, -5.2, .9, 1.1)):
            m.box(x, y, 154.5, w, w, h, steel)
        # Small vents on the east shoulder, grey panels on the west.
        for x, y in ((18.6, -2.4), (19.8, -2.6), (18.8, -3.6), (20, -3.8)):
            m.column(x, y, 44.2, .38, .8, steel, 8)
        m.column(18.2, 5.5, 44.2, .16, 2, steel, 6)
        m.box(-37.2, -3.8, 44.1, 2.6, 2.2, 1.5, metal("aeb0ac"))
    for y, w in ((8.9, 3.4), (2.9, 4.2)):
        m.box(-43.2, y, 44.1, 4.6, w, .9, metal("9aa3a4"))


def annex(m):
    """The narrow office annex steps down to Third Avenue."""
    mass(m, rect(25.7, 33.2, -13.36, -6.05), 49.4, deck)
    mass(m, rect(33.2, 49.45, -13.36, -6.05), 42.9, deck)
    mass(m, rect(49.45, 55, -13.36, -6.05), 25.7, "a98474")
    for x, first, floors, high in ((55, 2, 7, 25.5), (49.45, 7, 11, 42.7)):
        face = m.wall((x, -13.36), (x, -6.05))
        for floor in range(first, floors):
            z = sill(floor)
            face.panel(face.length/2, z, 5.4, 1.98, blue, .08)
            if floor % 3 == 0:
                face.panel(face.length/2+1.08, z, 2.16, 1.98, room, .15)
            if m.detail:
                for j in range(1, 5):
                    face.panel(face.length/2+5.4*(j/5-.5), z, .1, 1.98, trim, .22)
    face = m.wall((55, -13.36), (55, -6.05))
    face.panel(face.length/2, .2, 5.4, 4.6, blue, .08)
    face.panel(face.length/2, 4.8, 5.8, .3, trim, .2)


def build(m):
    mass(m, rect(-33.2, 12.8, -7.1, 12.35), 144.7, deck)
    mass(m, [(-46.4, -.6), (-40.55, -.6), (-40.55, -7.1), (-33.2, -7.1),
             (-33.2, 12.35), (-46.4, 12.35)], 44.1, gravel)
    mass(m, [(12.8, -7.1), (25.7, -7.1), (25.7, -6.05), (26.6, -6.05),
             (26.6, 12.35), (12.8, 12.35)], 44.2, gravel)
    for ring, top in ((rect(-40.55, 25.7, -13.36, -7.1), 7.9),
                      (rect(26.6, 46.3, -6.05, 1.86), 7.9),
                      (rect(46.3, 55, -6.05, 1.86), 10.8)):
        m.prism(ring, 0, top, wall, deck)
    annex(m)

    facade(m, (12.8, 12.35), (-33.2, 12.35), 5, 39, 1, high=144.7, clad=(2, 3, 4, 5))
    facade(m, (-33.2, -7.1), (12.8, -7.1), 5, 39, 2, 7.9, high=144.7, ends=(False, False))
    facade(m, (12.8, -7.1), (12.8, 12.35), 3, 39, 3, 44.9, 12, (False, False), 144.7)
    facade(m, (-33.2, 12.35), (-33.2, -7.1), 3, 39, 4, 44.8, 12, (False, False), 144.7)
    facade(m, (26.6, 12.35), (12.8, 12.35), 2, 12, 5, high=44.2, ends=(False, False))
    facade(m, (-33.2, 12.35), (-46.4, 12.35), 2, 12, 6, high=44.1,
           ends=(False, False), garage=(0,))
    facade(m, (26.6, -6.05), (26.6, 12.35), 3, 12, 7, 7.9, 3, (False, False), 44.2)
    facade(m, (-46.4, 12.35), (-46.4, -.6), 2, 12, 8, 14, 4, (False, False), 44.1)
    for x, sx in ((-33.2, -1), (12.8, 1)):
        corner(m, x, 12.35, sx, 1, 44.2, 144.7)
        corner(m, x, -7.1, sx, -1, 7.9, 144.7)
    corner(m, 26.6, 12.35, 1, 1, 0, 44.2)
    corner(m, 26.6, -6.05, 1, -1, 7.9, 44.2)
    corner(m, -46.4, 12.35, -1, 1, 0, 44.1)
    corner(m, -46.4, -.6, -1, -1, 0, 44.1)
    entrance(m)
    roof(m)
