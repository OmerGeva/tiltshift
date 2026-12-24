"""Mueller’s Historic Browning Hangar · Austin, Texas."""
from math import asin, cos, pi, sin
from art import along, lit, metal, rectangle
from details import visitor
from bridges import girder

PLACE = {'name': 'Mueller’s Historic Browning Hangar',
 'at': [-97.70724211, 30.29658748],
 'angle': 6.4,
 'group': 'attraction',
 'order': 52,
 'view': [0, 0, 4.6, 20.0, 67, -64],
 'detail': 67,
 'replace': [[-.2, 1.3, 3, 3]],
 'anchor': [0, 0, 13.38],
 'clear': [[0, 0, 25, 41]]}

HALF = 11.1        # outer arches, east and west of the centre
BAY = HALF/2       # five arches make four bays
SPAN = 20.4        # half the arch span
FLOOR = .32


def shell(t, inset=0):
    """Point on the roof curve fitted to the 2017 laser returns.

    t runs from -1 at the south foot to 1 at the north foot.
    """
    a = t*pi/2
    return (SPAN-inset)*sin(a), .3+(11.28-inset)*max(0, cos(a))**.92


def picnic(m, x, y, a):
    """A folding table with a bench on each side."""
    def at(v):
        return x-v*sin(a), y+v*cos(a)
    m.box(*at(0), FLOOR+.7, 2.3, .78, .07, "ddd8cb", a)
    for v in (-.78, .78):
        m.box(*at(v), FLOOR+.42, 2.3, .28, .06, "ddd8cb", a)
    for u in (-.85, .85):
        m.box(x+u*cos(a), y+u*sin(a), FLOOR, .08, 1.7, .42, "4b5150", a)
        m.box(x+u*cos(a), y+u*sin(a), FLOOR+.42, .08, .5, .28, "4b5150", a)


def build(m):
    white = "f3f0e7"       # membrane and edge band
    cream = "e4dcca"       # painted laminated arches
    oxide = "8c3f33"       # painted lower legs and steel
    deck = "8a6547"
    concrete = "c9c3b6"
    steel = metal(oxide)

    # Crushed granite level with the surrounding apron.
    m.box(0, 0, -.5, 23.0, 40.4, .5+FLOOR, concrete, top="cfab7d")

    # Equal steps in t bunch near the feet, where the curve is tightest.
    n = 48 if m.detail else 16
    edge = .925                       # the skin stops above the footings
    ts = [edge*(2*i/n-1) for i in range(n+1)]

    def p(x, t, inset=0):
        return (x, *shell(t, inset))

    out = HALF+.32
    inner = out-.1                    # keeps the deck behind the edge band
    for a, b in zip(ts, ts[1:]):
        m.quad(p(-out, a), p(out, a), p(out, b), p(-out, b), white)
        m.quad(p(-inner, b, .3), p(inner, b, .3), p(inner, a, .3), p(-inner, a, .3), deck)
        # The deep white band around both open ends.
        for s in (-1, 1):
            q = [p(s*out, a, .95), p(s*out, b, .95), p(s*out, b), p(s*out, a)]
            m.quad(*(q if s < 0 else q[::-1]), white)
            q = [p(s*(out-.12), a, .95), p(s*(out-.12), b, .95),
                 p(s*out, b, .95), p(s*out, a, .95)]
            m.quad(*(q if s > 0 else q[::-1]), white)
    for t in (-edge, edge):
        q = [p(-out, t), p(out, t), p(out, t, .3), p(-out, t, .3)]
        m.quad(*(q if t > 0 else q[::-1]), white)

    # Five arches run past the skin into low concrete footings.
    k = 24 if m.detail else 12
    for j in range(5):
        x = (j-2)*BAY
        for i in range(k):
            a, b = 2*i/k-1, 2*(i+1)/k-1
            low = max(abs(a), abs(b)) > .84
            girder(m, p(x, a, .62), p(x, b, .62), .36, .66,
                   white if j in (0, 4) and i in (0, k-1) else oxide if low else cream)
        for s in (-1, 1):
            m.prism(rectangle(x, s*20.1, .95, 2.3), 0, 1.3, concrete,
                    roof=rectangle(x, s*20.0, .7, 1.1))

    # Two slender posts brace each open end.
    for x in (-HALF, HALF):
        for y in (-4.6, 4.6):
            top = shell(asin(y/(SPAN-.95))*2/pi, .95)[1]
            m.column(x, y, FLOOR, .13, top-FLOOR, steel, 8 if m.detail else 4, cap=False)

    if m.detail:
        # Closely spaced purlins between the arches.
        for i in range(1, 56):
            t = edge*(2*i/56-1)
            m.quad(p(-HALF, t-.003, .56), p(HALF, t-.003, .56),
                   p(HALF, t+.003, .56), p(-HALF, t+.003, .56), cream)
        # Tie rods cross each arch, hung from its shoulders.
        for j in range(5):
            x = (j-2)*BAY
            a, b = p(x, -.6, .95), p(x, .6, .95)
            m.wire(a, b, .035, oxide)
            for s in (-1, 1):
                m.wire(p(x, s*.3, .95), along(a, b, .5+s*.18), .025, oxide)
        # Folding tables and a game of pétanque.
        for x, y, a in ((-5.2, 12.2, .1), (.4, 13.1, -.15), (5.6, 11.9, .2)):
            picnic(m, x, y, a)
        for i, (x, y) in enumerate(((-6.8, -8.6), (-5.6, -9.4), (2.7, -7.7), (3.5, -6.2),
                                   (-1.7, 10.7), (7.3, 9.6), (7.4, -1.5))):
            visitor(m, x, y, FLOOR, i, i*1.31)
        for x, y in ((-1.1, -7.2), (-.5, -7.9), (.2, -6.8), (-.2, -7.4), (.8, -7.7)):
            m.column(x, y, FLOOR, .09, .15, metal("8f979a"), 6)

    # Pendant lamps in the bays light the gravel.
    for j in range(4):
        x = (j-1.5)*BAY
        for t in (-.56, -.2, .2, .56):
            y, z = shell(t, 1.35)
            m.box(x, y, z, .34, .34, .4, lit("ffe7bd"))
    for x in (-5.6, 5.6):
        for y in (-8.6, 0, 8.6):
            m.light(x, y, FLOOR+2.1, 8.4, "ffd9a0")
