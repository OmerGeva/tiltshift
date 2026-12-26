"""Bank of America Plaza, 333 South Hope Street, Los Angeles."""
from math import cos, sin, tau
from art import ashlar, circle, glass, metal, rectangle, warm


PLACE = dict(name="Bank of America Plaza", at=[-118.253255383, 34.053615036],
             group="attraction", angle=6.4, view=[0, 0, 100, 17.3, 57, 147],
             detail=64,
             replace=[[(-25, -27.1), (25, -27.1), (27.1, -25), (27.1, 25),
                       (25, 27.1), (-25, 27.1), (-27.1, 25), (-27.1, -25)]],
             lot=dict(ground=[-28.4, -28.4, 28.4, 28.4], surface="plaza"))

HALF = 27.1          # pier faces
CUT = 2.1            # corner bevel
GLASS_LINE = 24.85   # panes sit deep behind the piers
BAY = 5.6
PIER = 1.72
HEAD = 194.3         # underside of the blank frieze
ROOF = 206.5
TOP = 207.8
LOBBY = 9.55
FLOORS = 49
STOREY = (HEAD - LOBBY) / FLOORS
LOUVRES = (17, 18, 40)

GRANITE = ashlar("d9cfbb")
SOFFIT = ashlar("b9ae9b")
COPING = "e4dccb"
PANE = glass("2f2923")
SPANDREL = glass("4a4138")
LOUVRE = metal("57524a")
MULLION = metal("8a8375")
DECK = "b6a78f"
PALE = "d8d6d0"
UNIT = metal("b9bab6")
DARK = metal("3a3b3d")


def bevelled(half, cut):
    k = half - cut
    return [(-k, -half), (k, -half), (half, -k), (half, k),
            (k, half), (-k, half), (-half, k), (-half, -k)]


def scatter(a, b, c):
    """A repeatable 0-99 value without rows or diagonals."""
    h = (a*73856093 ^ b*19349663 ^ c*83492791) & 0xffffffff
    h = ((h ^ h >> 15)*0x2c1b3c6d) & 0xffffffff
    h = ((h ^ h >> 12)*0x297a2d39) & 0xffffffff
    return (h ^ h >> 15) % 100


def occupied(face, bay, floor):
    """The same few tenant suites at both scales, in short irregular runs."""
    if floor in LOUVRES:
        return ()
    suite = scatter(face, bay//2, floor//2)
    if suite < 11:
        return tuple(p for p in range(3) if scatter(face+4, bay*3+p, floor) < 62)
    if scatter(face+8, bay, floor) < 4:
        return (scatter(face+12, bay, floor) % 3,)
    return ()


def tower(m):
    m.prism(rectangle(0, 0, 2*GLASS_LINE, 2*GLASS_LINE), 0, HEAD, PANE, cap=False)
    outline = bevelled(HALF, CUT)
    # Solid corner piers, turned with the bevel.
    inner = 4.5*BAY - PIER/2
    corner = [(inner, -HALF), (HALF-CUT, -HALF), (HALF, -HALF+CUT), (HALF, -inner),
              (GLASS_LINE, -inner), (GLASS_LINE, -GLASS_LINE), (inner, -GLASS_LINE)]
    for k in range(4):
        c, s = round(cos(k*tau/4)), round(sin(k*tau/4))
        m.prism([(x*c-y*s, x*s+y*c) for x, y in corner], 0, HEAD, GRANITE, cap=False)
    m.prism(outline, HEAD, TOP, GRANITE, cap=False)

    depth = HALF - GLASS_LINE
    for j, face in enumerate(m.walls(rectangle(0, 0, 2*GLASS_LINE, 2*GLASS_LINE))):
        mid = face.length/2
        a, b = mid-inner, mid+inner
        m.quad(face.pt(a, HEAD, 0), face.pt(b, HEAD, 0),
               face.pt(b, HEAD, depth), face.pt(a, HEAD, depth), SOFFIT)
        for i in range(8):
            s = mid + (i-3.5)*BAY
            for p, q, u, v in ((s-PIER/2, s-PIER/2, 0, depth),
                               (s-PIER/2, s+PIER/2, depth, depth),
                               (s+PIER/2, s+PIER/2, depth, 0)):
                m.quad(face.pt(p, 0, u), face.pt(q, 0, v),
                       face.pt(q, HEAD, v), face.pt(p, HEAD, u), GRANITE)
        clear = BAY - PIER
        pane = clear/3
        for i in range(9):
            s = mid + (i-4)*BAY
            for f in LOUVRES:
                face.panel(s, LOBBY+f*STOREY, clear, STOREY, LOUVRE, .1)
            for f in range(FLOORS):
                z = LOBBY + f*STOREY
                if m.detail and f not in LOUVRES:
                    face.panel(s, z, clear, .92, SPANDREL, .1)
                for p in occupied(j, i, f):
                    face.panel(s+(p-1)*pane, z+1.02, pane-.2, STOREY-1.2,
                               warm("79684e" if (i+f) % 3 else "6a6256"), .12)
            if (i*3+j) % 4 < 2:
                face.panel(s, .5, clear-.5, 4.1, warm("776449"), .12)
            if m.detail:
                for t in (-pane/2, pane/2):
                    face.panel(s+t, .1, .13, HEAD-.1, MULLION, .2)
                face.panel(s, 4.9, clear, .32, MULLION, .22)
                face.panel(s, LOBBY-.7, clear, .7, DARK, .22)
        for t in (-14, 0, 14):
            m.light(*face.xy(mid+t, depth+.7), 3.2, 7, "ffd49a")


def crown(m):
    outer, inner = bevelled(HALF, CUT), bevelled(HALF-.7, CUT-.29)
    m.cap(outer, TOP, COPING, [inner[::-1]])
    m.sides(inner[::-1], ROOF, inner[::-1], TOP, SOFFIT)
    # Sunken service slot west of the landing deck.
    well = [(-12.7, -8), (-8.1, -8), (-8.1, 9.5), (-12.7, 9.5)]
    m.cap(inner, ROOF, DECK, [well[::-1]])
    m.sides(well[::-1], 201.5, well[::-1], ROOF, DARK)
    m.cap(well, 201.5, DARK)

    def unit(x, y, w, d, top, tint=UNIT, cap=None):
        m.box(x, y, ROOF, w, d, top-ROOF, tint, top=cap or tint, bottom=False)

    unit(8.65, 5.1, 19.3, 19.2, 207.02, PALE)
    # A plain painted landing ring, without letters.
    a, b = circle(8.65, 5.1, 5.2, 24), circle(8.65, 5.1, 4.2, 24)
    m.cap(a, 207.1, "b8655a", [b[::-1]])
    unit(-9.1, -14.6, 5.4, 8.2, 211.55, UNIT, PALE)
    unit(-12.3, -14.7, 1, 10.2, 209.4)
    unit(-19.1, -19.8, 6, 4.2, 207.8)
    unit(-18.3, -25.1, 7, 1.4, 208.2)
    unit(9.4, -15.6, 1.8, 5.4, 209.7)
    unit(-22, 9.8, 2.8, 2.1, 207.76)
    unit(-15.8, 3.9, 2.2, 2.4, 208)
    unit(-20.8, -4.1, 2.1, 2.8, 207.8)
    # Low rim platforms show in the survey on the north and west sides.
    unit(-11, 24.9, 22, 2, 207.3, DECK)
    unit(-24.8, 11.4, 2.1, 19.4, 207.3, DECK)
    if m.detail:
        for t in (-1.35, 1.35):
            m.box(-9.1+t, -14.6, 211.55, 1.7, 5.6, .18, DARK, bottom=False)
        for y in (-4.5, -1, 2.5, 6):
            m.box(-10.4, y, 206.2, 4.6, .25, .25, UNIT)


def build(m):
    tower(m)
    crown(m)
