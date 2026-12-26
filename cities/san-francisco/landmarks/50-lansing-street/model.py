"""50 Lansing Street, "The Lansing", between Lansing Street and Guy Place.

Local metres. +X runs northeast along Lansing Street, +Y northwest to Guy Place.
Z is lidar NAVD88 height less 25.8 m, which sets the measured streets on the
map's coarser ground. Storeys are 3.1 m from floor 1 at z = 1.3. See source.json.
"""
from zlib import crc32

from art import edges, glass, leaf, lit, metal, window

LOW = -5
F1, STOREY = 1.3, 3.1
W, E, S, N = -17.6, 28.3, -21.0, 27.5   # outer faces
X1, X2 = -6.1, 17.0                    # taller middle of the Lansing front
BACK, MID = -14.2, -15.0               # set-back wall of floors 7 and 8
YARD = .7                              # court face of the main block
ROOF, TOP = 26.9, 28.3
CURVE = [(-30.2, 10.6), (-29.6, 13.8), (-28.3, 16.9), (-26.9, 19.3), (-25.2, 21.6),
         (-23.2, 23.6), (-20.7, 25.1), (W, 26.3)]
CURVE = CURVE[::-1]                    # counterclockwise from the north block

PLACE = dict(name="50 Lansing Street", at=[-122.3942964, 37.7861471], angle=44.9,
             group="building", order=96, view=[-1, 2, 13, 18.45, 45, 32], detail=60,
             replace=[[[-15.5, -19.5], [27, -19.5], [27, .3], [-1, .3], [-1, 25.5], [-15.5, 25.5]],
                      [-22.5, 16, 9, 9]],
             # The 2010 outline of 15 Guy Place covers this lot's open court.
             buildingCut=[[[-.6, .5], [5.3, .5], [5.3, 15.9], [-.6, 15.9]],
                          [[5.3, .5], [28.1, .5], [28.1, 5.4], [5.3, 5.4]]])

PALE, TAN, SAND = "dfdad0", "c2a880", "cdb793"
CORAL, CAP, RED = "d9a58c", "d28c70", "a92f36"
WHITE, STEEL, BRONZE = "e9e7e0", "4b5052", "43474a"
DECK, GRAVEL, GREY = "c9bda4", "918b82", "8b8f90"
PANES = [glass("40525c"), glass("4a5d66"), glass("394a54")]
ROOMS = [window("cdb58c"), window("c6b496"), window("d0bd98")]


def floor(n):
    return F1+STOREY*(n-1)


def inset(ring, t):
    """Mitred inner edge of a parapet."""
    out = []
    for a, b, c in zip(ring[-1:]+ring[:-1], ring, ring[1:]+ring[:1]):
        def normal(p, q):
            x, y = q[0]-p[0], q[1]-p[1]
            d = (x*x+y*y)**.5
            return -y/d, x/d
        (p, q), (r, s) = normal(a, b), normal(b, c)
        k = t/(1+p*r+q*s)
        out.append((b[0]+(p+r)*k, b[1]+(q+s)*k))
    return out


def block(m, ring, faces, roof, top, paving, cap):
    """One mass. Each face is None if a taller neighbour owns it, else (base, paint)."""
    m.cap(ring, roof, paving)
    inner = inset(ring, .28)
    for (a, b), (c, d), face in zip(edges(ring), edges(inner), faces):
        if face is None:
            continue
        base, paint = face
        m.quad((*a, base), (*b, base), (*b, top), (*a, top), paint)
        m.quad((*d, roof), (*c, roof), (*c, top), (*d, top), paint)
        m.quad((*a, top), (*b, top), (*d, top), (*c, top), cap)


def pane(m, w, side, n, bay, s, wide=1.7, high=2.0, z=None, cols=2, out=.05):
    """One room. The same rooms are lit at both levels of detail."""
    k = crc32(f"{side}/{n}/{bay}".encode()) % 97
    paint = ROOMS[k % 3] if k < 17 else PANES[k % 3]
    z = floor(n)+.55 if z is None else z
    if not m.detail:
        w.panel(s, z, wide, high, paint, out)
        return
    w.panel(s, z-.07, wide+.14, high+.14, BRONZE, out)
    w.panel(s, z, wide, high, paint, out+.03)
    for i in range(1, cols):
        w.panel(s-wide/2+wide*i/cols, z, .07, high, BRONZE, out+.055)
    w.panel(s, z+high*.27, wide, .06, BRONZE, out+.055)


def balcony(m, w, s, z, wide=2.5, depth=1.05):
    w.box(s, z-.22, wide, depth, .22, STEEL, depth/2)
    if not m.detail:
        w.panel(s, z, wide, 1.0, "686d6e", depth)
        return
    for h in (.12, .4, .68, .98):
        w.box(s, z+h, wide, .05, .05, STEEL, depth-.03)
        for e in (-1, 1):
            w.box(s+e*(wide/2-.03), z+h, .05, depth, .05, STEEL, depth/2)
    for i in range(5):
        w.box(s-wide/2+.04+(wide-.08)*i/4, z, .05, .05, 1.0, STEEL, depth-.03)


def masses(m):
    main = [(W, BACK), (X1, BACK), (X1, MID), (X2, MID), (X2, BACK), (E, BACK), (E, YARD),
            (-.5, YARD), (-.5, 9.7), (-11, 9.7), (-11, 12), (W, 12)]
    block(m, main, [(16.8, CORAL), None, (19.9, CORAL), None, (16.8, CORAL), (LOW, PALE),
                    (LOW, PALE), (LOW, PALE), (23.1, CORAL), (23.1, CORAL), None, (LOW, PALE)],
          ROOF, TOP, GRAVEL, CAP)
    for x, a, b in ((X1, BACK, MID), (X2, MID, BACK)):
        m.quad((x, a, 16.8), (x, b, 16.8), (x, b, TOP), (x, a, TOP), CORAL)
    # The coral body shows above the pale floors on every tall face.
    for a, b in (((E, BACK), (E, YARD)), ((E, YARD), (-.5, YARD)), ((-.5, YARD), (-.5, 9.7)), ((W, 12), (W, BACK))):
        w = m.wall(a, b)
        w.panel(w.length/2, floor(7), w.length, TOP-floor(7), CORAL, .02)

    stair = [(W, 12), (-11, 12), (-11, 17), (W, 17)]
    block(m, stair, [(ROOF, CORAL), (23.1, CORAL), (23.1, CORAL), (LOW, CORAL)], 29.9, 31.7, GREY, CAP)
    m.box(-13.6, 14.6, 29.9, 2.8, 2.4, 2.9, WHITE, bottom=False)

    north = [(-11, 9.7), (-.5, 9.7), (-.5, 15.8), (5, 15.8), (5, N), (-10.5, N), (-14.2, 27.2),
             (W, 26.3), (W, 17), (-11, 17)]
    block(m, north, [None, (LOW, PALE), (LOW, PALE), (LOW, PALE), (LOW, WHITE), (LOW, WHITE),
                     (LOW, WHITE), (13.8, WHITE), None, None], 23.1, 24.2, "a39c91", WHITE)

    low = CURVE+[(W, 10.6)]
    block(m, low, [(LOW, SAND)]*(len(CURVE)-1)+[(LOW, SAND), None], 13.8, 15.9, DECK, CORAL)

    west = [(W, S), (X1, S), (X1, BACK), (W, BACK)]
    block(m, west, [(LOW, PALE), None, None, (LOW, PALE)], 16.8, 18.4, DECK, CAP)
    middle = [(X1, S), (X2, S), (X2, MID), (X1, MID)]
    block(m, middle, [(LOW, PALE), (16.8, PALE), None, (16.8, PALE)], 19.9, 21.35, DECK, CAP)
    east = [(X2, S), (E, S), (E, BACK), (X2, BACK)]
    block(m, east, [(LOW, PALE), (LOW, PALE), None, None], 16.8, 18.2, DECK, CAP)


def lansing(m):
    """Street front. Bay spacing beside the entrance is an estimate."""
    w = m.wall((W, S), (E, S))
    at = lambda x: x-W
    for a, b in ((W, X1), (-1.5, E)):
        w.panel(at((a+b)/2), LOW, b-a, 7.35-LOW, TAN, .03)
        if m.detail:
            for z in (2.4, 3.5, 4.6, 5.7, 6.8):
                w.panel(at((a+b)/2), z, b-a, .06, "a78f6b", .045)
    left = [-16.0, -13.15, -10.3, -7.45]
    middle = [.35, 3.35, 6.35, 9.35, 12.35, 15.35]
    right = [18.6, 21.45, 24.3, 27.0]
    for side, bays, top in ((1, left, 5), (2, middle, 6), (3, right, 5)):
        for n in range(1, top+1):
            for i, x in enumerate(bays):
                wide = 1.45 if x > 26 else 1.85
                pane(m, w, side, n, i, at(x), wide, 1.7 if n == 1 else 2.1, floor(n)+(1.0 if n == 1 else .35))
                if n in (3, 6, 5) and (i+(n > 4)) % 2 == (side == 2 and n > 4) and x < 26:
                    balcony(m, w, at(x), floor(n)+.1)
    # Shallow piers with coral caps, and a pale band over the base.
    for x in (-14.55, -8.9, 20.0, 25.75):
        w.box(at(x), 7.35, .75, .3, 11.35, WHITE, .15, CAP)
    for x in (7.85, 16.6):
        w.box(at(x), 7.35, .75, .35, 14.4, WHITE, .17, CAP)
    # Entrance bay: tan lower piers, pale upper piers, five stacked windows.
    for x in (-5.65, -1.95):
        w.box(at(x), LOW, 1.3, .55, 10.6-LOW, TAN, .27, SAND)
        w.box(at(x), 10.6, 1.0, .42, 11.6, WHITE, .21, CAP)
        if m.detail:
            for z in (3.5, 4.6, 5.7, 6.8, 7.9, 9.0, 10.1):
                w.panel(at(x), z, 1.3, .06, "a78f6b", .56)
    for n in range(2, 7):
        pane(m, w, 4, n, 0, at(-3.8), 2.0, 2.1, floor(n)+.35)
        if m.detail:
            w.panel(at(-3.8), floor(n)-.5, 2.3, .16, RED if n > 4 else TAN, .09)
    w.panel(at(-3.8), 1.8, 2.1, 2.45, lit("c79c62"), .06)
    if m.detail:
        for d in (-.5, .5):
            w.panel(at(-3.8)+d, 1.9, .84, 2.2, glass("58646a"), .1)
    w.box(at(-3.8), 4.65, 4.9, 1.5, .24, STEEL, .95)
    if m.detail:
        for d in (-1.2, 1.2):
            m.beam(w.pt(at(-3.8)+d, 4.85, 1.55), w.pt(at(-3.8)+d, 7.0, .1), .035, STEEL, 4)
        w.panel(at(-.35), 2.5, 1.0, .8, "9d6148", .06)      # blank plaque
    # Red steel frames that stand in front of the taller section.
    for x in (1.85, 4.85, 10.85, 13.85):
        for d in ((-.3, .3) if m.detail else (0,)):
            w.box(at(x)+d, 4.6, .14 if m.detail else .3, .14, 13.6, RED, .32)
        if m.detail:
            for n in range(3, 7):
                w.box(at(x), floor(n)-.12, 2.3, .12, .13, RED, .42)
    # Raised patio walls up to the lot line, with a dark trellis.
    for a, b, h in ((W+.1, -6.7, 3.9), (-.9, 16.6, 3.3), (17.2, E-.1, 2.8)):
        w.box(at((a+b)/2), LOW, b-a, .3, h-LOW, SAND, .8, WHITE)
        w.panel(at((a+b)/2), h-.6, b-a, .3, leaf("5d7448"), .5)
        if m.detail:
            w.box(at((a+b)/2), 6.95, b-a, .1, .14, STEEL, .92)
            w.box(at((a+b)/2), 6.95, b-a, .1, .14, STEEL, .5)
            count = round((b-a)/1.4)
            for i in range(count+1):
                w.box(at(a)+.1+(b-a-.2)*i/count, 7.09, .09, 1.05, .1, STEEL, .5)

    # Floors 7 and 8 behind the roof terraces, and floor 6 at both ends.
    for x0, x1, y, bays, first in ((W, X1, BACK, 4, 6), (X1, X2, MID, 7, 7), (X2, E, BACK, 4, 6)):
        w = m.wall((x0, y), (x1, y))
        for n in range(first, 9):
            for i in range(bays):
                pane(m, w, 5+(x0 > 0), n, i+(x0 > -10)*4, w.length*(i+.5)/bays, 2.1, 2.15, floor(n)+.3)


def rears(m):
    # Court face of the main block, with four stacks of projecting bays.
    w = m.wall((E, YARD), (-.5, YARD))
    for x0, x1 in ((16.6, 20.1), (21.3, 24.2), (9, 13.7), (1.7, 5.5)):
        s, wide = E-(x0+x1)/2, x1-x0
        w.box(s, 7.4, wide, 1.05, 16.8, WHITE, .52, CAP)
        for n in range(3, 8):
            pane(m, w, 7, n, round(x0), s, wide-.7, 2.1, floor(n)+.4, 3, 1.09)
    for i, x in enumerate((26.6, 15.2, 7.4, .7)):
        for n in range(1, 9):
            pane(m, w, 8, n, i, E-x, 1.5 if x < 26 else 1.2)
    for i, x in enumerate((22.7, 18.4, 11.4, 3.6)):
        for n in (1, 2, 8):
            pane(m, w, 9, n, i, E-x, 2.1)
    # Court face of the wing and north block.
    w = m.wall((-.5, YARD), (-.5, 15.8))
    for i, (y, wide) in enumerate(((4.4, 3.6), (13.8, 2.3))):
        w.box(y-YARD, 7.4, wide, 1.0, 15.5, WHITE, .5, CAP)
        for n in range(3, 8):
            pane(m, w, 10, n, i, y-YARD, wide-.7, 2.1, floor(n)+.3, 3 if wide > 3 else 2, 1.04)
        for n in (1, 2):
            pane(m, w, 10, n, i, y-YARD, 1.8)
    for n in range(1, 8):
        pane(m, w, 11, n, 0, 8.0, 1.6)
        pane(m, w, 11, n, 1, 10.6, 1.2)
    pane(m, w, 10, 8, 0, 3.7, 1.8)
    pane(m, w, 11, 8, 0, 7.5, 1.6)
    w = m.wall((-.5, 15.8), (5, 15.8))
    for n in range(1, 8):
        for i in range(2):
            pane(m, w, 12, n, i, 1.5+2.6*i, 1.4)

    # Southwest side over the lower neighbour, then the open yard.
    w = m.wall((W, 12), (W, S))
    for y, first in ((8.6, 2), (4.0, 2), (-3.2, 6), (-7.6, 6), (-11.8, 6)):
        for n in range(first, 9):
            pane(m, w, 13, n, round(y+12), 12-y, 1.5)
    # Northeast end: floors above the neighbour, and a full stack beside the gap.
    w = m.wall((E, S), (E, YARD))
    for y, first, last in ((-17.6, 6, 6), (-11.4, 6, 8), (-6.4, 4, 8), (-2.2, 2, 8)):
        for n in range(first, last+1):
            if y < BACK:
                continue
            pane(m, w, 14, n, round(y+12), y-S, 1.5)
    # The north block over the low roof and over 15 Guy Place.
    w = m.wall((W, 26.3), (W, 17))
    for n in (5, 6, 7):
        for i in range(3):
            pane(m, w, 15, n, i, 1.8+2.9*i, 1.7, 2.1, floor(n)+.35)
    w = m.wall((5, 15.8), (5, N))
    for n in (6, 7):
        for i in range(3):
            pane(m, w, 16, n, i, 2.2+3.6*i, 1.5)
    w = m.wall((W, 17), (W, 12))
    for n in range(5, 9):
        pane(m, w, 17, n, 0, 2.5, 1.0, 2.0)


def guy_place(m):
    """North front. Its openings are estimates based on the lidar bay lips."""
    w = m.wall((5, N), (-10.5, N))
    w.panel(w.length/2, LOW, w.length, 4.2-LOW, TAN, .03)
    for x0, x1 in ((-1.1, 2.6), (-9, -5.1)):
        s, wide = 5-(x0+x1)/2, x1-x0
        w.box(s, 4.2, wide, .7, 20, WHITE, .35)
        for n in range(2, 8):
            pane(m, w, 18, n, round(x0+10), s, wide-.7, 2.1, floor(n)+.4, 3, .74)
    for i, x in enumerate((3.8, -2.3, -3.9)):
        for n in range(1, 8):
            pane(m, w, 19, n, i, 5-x, 1.2)
    w.panel(6.6, -2.8, 5.0, 3.1, "8c8f8c", .08)          # garage door
    w.panel(12.4, -2.8, 2.0, 2.6, lit("bf9866"), .08)
    if m.detail:
        for i in range(5):
            w.panel(6.6, -2.3+i*.55, 5.0, .06, "6d7170", .1)
        for d in (-.46, .46):
            w.panel(12.4+d, -2.75, .8, 2.3, glass("56636a"), .11)
    for i, (a, b) in enumerate((((-10.5, N), (-14.2, 27.2)), ((-14.2, 27.2), (W, 26.3)))):
        w = m.wall(a, b)
        w.panel(w.length/2, LOW, w.length, 4.2-LOW, TAN, .03)
        for n in range(1, 8):
            pane(m, w, 20, n, i, w.length/2, 1.9, 2.1, floor(n)+.35)
    for i, (a, b) in enumerate(zip(CURVE, CURVE[1:])):
        w = m.wall(a, b)
        w.panel(w.length/2, LOW, w.length, 1.5-LOW, TAN, .03)
        for n in range(1, 5):
            pane(m, w, 21, n, i, w.length/2, 1.75, 2.1, floor(n)+.35)
    w = m.wall((CURVE[-1]), (W, 10.6))
    for i in range(4):
        for n in range(1, 5):
            pane(m, w, 22, n, i, 1.9+2.95*i, 1.6)


def roofs(m):
    # Pale stair and lift house, taller plant house and the coral lift tower.
    m.box((W-11.3)/2, -4.45, TOP, -11.3-W-.02, 9.5, 32.5-TOP, "d8d2c6", top="8f8b84")
    if m.detail:
        m.box((W-11.3)/2, -4.45, 32.5, 6.1, .2, .08, WHITE, bottom=False)
    m.box(-6.8, -1.2, ROOF, 3.0, 7.4, 31.4-ROOF, CORAL, top="6f6a66", bottom=False)
    m.box(26.0, -10.2, ROOF, 4.5, 7.8, 32-ROOF, CORAL, top="77726d", bottom=False)
    m.box(26.0, -11.4, 32, 1.7, 2.3, 1.15, metal("a9aeae"), bottom=False)
    m.box(25.0, -2.95, ROOF, 2.9, 6.5, 29.5-ROOF, CORAL, top="6f6a66", bottom=False)
    # Wood-toned roof deck, the low wall behind it and the plant screen.
    m.box(8.8, -3.7, ROOF, 28.4, 8.1, .12, DECK, bottom=False)
    m.box(6.1, -8.45, ROOF, 34.6, .3, 1.2, CORAL, top=CAP, bottom=False)
    m.box(-9.4, 6.85, ROOF, 8.4, .25, 2.2, CORAL, top=CAP, bottom=False)
    m.box(-5.3, 4.8, ROOF, .25, 4.2, 2.2, CORAL, top=CAP, bottom=False)
    m.box(-13.6, 8.4, ROOF, .25, 6.6, 1.9, CORAL, top=CAP, bottom=False)
    for x, y, a, b, h in ((-11.6, 4.8, 2.3, 1.6, 1.7), (-8.4, 4.9, 1.9, 2.0, 1.5), (-15.6, 6.2, 1.8, 2.6, 1.4)):
        m.box(x, y, ROOF, a, b, h, metal("aab0b0"), bottom=False)
    # Planted middle terrace, split by a low wall.
    for x, wide in ((.2, 10.2), (11.2, 10.0)):
        m.box(x, -18.6, 19.9, wide, .95, .75, SAND, top=leaf("6f8552"), bottom=False)
        if m.detail:
            m.box(x, -19.75, 19.9, wide-.6, .25, .55, WHITE, bottom=False)
    m.box(5.6, -17.9, 19.9, .2, 5.5, 1.5, PALE, top=CAP, bottom=False)
    if not m.detail:
        return
    m.box(-6.8, .5, 31.4, 1.5, 2.2, .35, GREY, bottom=False)
    m.box(-3.4, 19.5, 23.1, 1.3, 1.3, .9, GREY, bottom=False)
    m.box(9.6, -11.4, ROOF, 1.5, 1.5, .55, CAP, bottom=False)
    m.box(15.2, -11.2, ROOF, 1.1, 1.1, .95, WHITE, bottom=False)
    # Loose furniture and planters on the shared deck.
    for i, x in enumerate((-1.6, 1.6, 4.9, 8.4, 11.8, 15.1, 18.5, 21.4)):
        y = -1.9-(i*5 % 3)*1.35
        m.box(x, y, 27.02, 1.5, .8, .72, "6d5b4a", bottom=False)
        for d in (-.95, .95):
            m.box(x, y+d, 27.02, 1.3, .5, .45, BRONZE, bottom=False)
        m.box(x+1.3, -7.75, 27.02, 1.5, .55, .7, SAND, top=leaf("61774a"), bottom=False)
    for x, y in ((1.5, -11.6), (-7.5, -11.8), (19.6, -10.9)):
        m.box(x, y, ROOF, .8, .8, .7, GREY, bottom=False)
    for x, y in ((-14.4, -17.6), (-9.4, -17.4), (20.4, -17.8), (25.2, -17.5)):
        m.box(x, y, 16.8, 1.3, 1.0, .7, "6d5b4a", bottom=False)
        m.box(x+1.6, y-1.4, 16.8, .7, .7, .9, SAND, top=leaf("61774a"), bottom=False)
    for x, y in ((-21, 20.6), (-24.4, 16.6), (-21.4, 13.4)):
        m.box(x, y, 13.8, 1.4, 1.1, .7, "6d5b4a", bottom=False)
    for i in range(3):
        m.box(-13+i*4.2, 21.6, 23.1, .5, .5, .6, GREY, bottom=False)


def court(m):
    """Raised courtyard inside the lot, 1.9 m above the local origin."""
    ring = [(-.5, YARD), (28.1, YARD), (28.1, 5.4), (5.2, 5.4), (5.2, 15.8), (-.5, 15.8)]
    m.cap(ring, 1.9, "aaa498")
    for a, b in list(edges(ring))[1:4]:
        m.quad((*a, LOW), (*b, LOW), (*b, 1.9), (*a, 1.9), SAND)
    for x, y, a, b in ((2.6, 9.4, 3.2, 1.6), (10, 4.2, 6, 1.1), (20.5, 4.2, 8, 1.1)):
        m.box(x, y, 1.9, a, b, .6, SAND, top=leaf("5f7849"), bottom=False)


def build(m):
    masses(m)
    lansing(m)
    rears(m)
    guy_place(m)
    roofs(m)
    court(m)
