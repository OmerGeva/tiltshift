"""100 United Nations Plaza. The ridge runs across the short axis."""
from art import glass, metal, warm, rectangle

PLACE = dict(name="100 United Nations Plaza", at=[-73.96777938, 40.75320072],
             angle=-29, group="tower", detail=86, replace=[[0, 0, 7, 7]],
             anchor=[0, -4.8, 169.9], view=[0, -4, 86, 17.25, 59, 60])

PANE = glass("435569")
BAND = metal("897468")
EDGE = metal("dfcdb0")
RAIL = glass("657787")
FRAME = metal("b3ac9f")
BRASS = metal("c19752")


def balcony(m, points, z, corner=None):
    # Open edge of the slab and smoked parapet, running counterclockwise.
    if m.detail:
        deck = points + ([corner] if corner else [])
        m.cap(deck, z+.16, BAND)
        m.cap(deck[::-1], z, EDGE)
    elif corner:
        points = points[1:-1]
    for a, b in zip(points, points[1:]):
        wall = m.wall(a, b)
        mid = wall.length/2
        if m.detail:
            wall.panel(mid, z, wall.length, .19, EDGE, 0)
            wall.panel(mid, z+.19, wall.length, .81, RAIL, 0)
            wall.panel(mid, z+1, wall.length, .065, FRAME, 0)
        else:
            wall.panel(mid, z, wall.length, .9, metal("aca69d"), 0)


def crown(m):
    z, top = 149.6, 169.9
    m.prism(rectangle(0, -4.8, 19.4, 16.6), z, top, glass("394859"), FRAME,
            rectangle(0, -4.8, .32, 16.6))
    for sign in (-1, 1):
        # Thin ribs fan out to meet the two verges of the gable.
        y = -4.8-sign*8.37
        for i in range(-8, 9, 1 if m.detail else 2):
            x = sign*i*1.06
            h = 20-abs(x)*2.1
            m.quad((x-.06*sign,y,z), (x+.06*sign,y,z),
                   (x+.06*sign,y,z+h), (x-.06*sign,y,z+h), FRAME)
        def slope(t, a, b, lo, hi, paint):
            def p(u, v):
                return (sign*(9.7-.47*v+t), -4.8+sign*u, z+v)
            m.quad(p(a,lo), p(b,lo), p(b,hi), p(a,hi), paint)
        slope(.05, -5.4, 5.4, 3, 15, metal("302f36"))
        for i in range(-8, 9):
            slope(.09, i-.06, i+.06, 0, 20.3, FRAME)
        if m.detail:
            for i in range(11):
                slope(.14, -5.4, 5.4, 3.4+i, 3.54+i, BAND)
            for i in range(1, 7):
                m.box(0, y, z+i*2.85, 19.4-i*2.68, .105, .09, BAND)


def build(m):
    m.box(0, -.7, -.6, 45.4, 26.6, 3.2, "a48b7d", top="786960")
    m.box(0, -4.7, 2.6, 44.8, 18.6, 3.6, PANE, top=False)
    m.box(2.8, 5.9, 2.6, 6.4, 3.2, 121.6, PANE)
    m.box(14.6, 4.9, 2.6, 17.2, 1.6, 121.6, PANE)
    # Brass porte cochere over the East 48th Street entry.
    m.box(0, -14, 0, 7, .3, 4.7, warm("705c47"))
    for s in (-1, 1):
        m.box(3*s, -17.8, 0, .24, .24, 3.1, BRASS)
        m.beam((3*s,-18,3), (0,-18,5.4), .28, BRASS)
        m.quad((0,-18,5.4), (3*s,-18,3), (3*s,-13.9,3), (0,-13.9,5.4), BRASS)

    levels = [6.2+2.95*i for i in range(41)] + [
        128.8, 131.8, 134.6, 137.6, 140.6, 143.8, 146.5, 149.6]
    widths = [22.4]*40 + [21, 19.45, 18, 16.55, 15, 13.5, 12, 10.6]
    for f, (z, top, w) in enumerate(zip(levels, levels[1:], widths)):
        ring = rectangle(0, -4.75, 2*w, 18.5)
        m.sides(ring, z, ring, z+.83, BAND)
        m.sides(ring, z+.83, ring, top, PANE)
        if f >= 39:
            m.cap(ring, top, BAND)
        for face, wall in enumerate(m.walls(ring)):
            count = round(wall.length/2.8)
            step = wall.length/count
            for i in range(count):
                out = 0
                if face == 2 and f < 40:
                    x = w-(i+.5)*step
                    out = 3 if -.4 < x < 6 else 1.2 if x > 6 else 0
                key = ((f*47 + face*131 + i*11)**3 % 10007) % 101
                if key < 16:
                    wall.panel((i+.5)*step, z+1, step*.78, 1.65, warm("85766b"), out+.08)
                if m.detail and i and not out:
                    wall.panel(i*step, z+.83, .115, top-z-.83, metal("282d36"), .06)
        for s in (-1, 1):
            for y, t in [(-14,-1), (4.5,1)]:
                path = [(s*(w-5),y), (s*(w-4),y+1.7*t),
                        (s*(w+1.7),y+1.7*t), (s*(w+1.7),y-4.5*t),
                        (s*w,y-5*t), (s*w,y)]
                if s*t > 0:
                    path.reverse()
                # Close around the wall corner only for the deck.
                corner = path.pop(0 if s*t > 0 else -1)
                balcony(m, path, z, corner)
        if f < 40:
            for a, b, y in [(-.4, 6, 7.5), (6, 23.2, 5.7)]:
                rear = m.wall((b, y), (a, y))
                rear.panel((b-a)/2, z, b-a, .83, BAND)
                if m.detail:
                    rear.row(round((b-a)/2.9), z+.83, 2.12, .13, FRAME, out=.12)
            for x, end in [(-10,35), (0,40), (10,35)]:
                if f < end:
                    balcony(m, [(x-2,-14), (x+1.8,-16), (x+2,-14)], z)
            balcony(m, [(7,5.7), (6,7.8), (1,7.8), (1,7.5)], z)
    crown(m)
