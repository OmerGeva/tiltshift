"""A three-storey glazed corner block with shops at Lexington and 45th."""
from math import hypot
from art import edges, glass, lit, metal, warm, window

# Local +X follows East 45th Street, away from Lexington Avenue.
PLACE = dict(name="459 Lexington Avenue", at=[-73.97432, 40.75339], angle=-28.87,
             group="building", view=[-2, 0, 7, 20.2, 36, 56],
             anchor=[-2, 0, 17], replace=[[-1.5, .5, 9, 6]])

PLAN = [(-9.88, -5.75), (7.82, -5.75), (7.82, 3), (9.8, 3), (9.8, 6.88),
        (-11.7, 6.88), (-11.7, -3.77)]
INNER = [(-9.75, -5.45), (7.52, -5.45), (7.52, 3.3), (9.5, 3.3), (9.5, 6.58),
         (-11.4, 6.58), (-11.4, -3.64)]
SHOP, SIGN, TOP, DECK = 3.3, 4.95, 13.36, 12.35
SECOND, THIRD = (5.05, 7.8), (9.25, 11.7)

FRAME = metal("7896a8")
SPANDREL = glass("1b3448")
PANES = [glass("40606c"), glass("385663"), glass("4a6972")]
ROOMS = [warm("b9a27d"), window("aeb1a2"), warm("b0956d")]
PIER = "dedbd2"
PLINTH = "777a78"
BRICK = "806153"
ROOF = "b0b4b1"
CABINET = "a9aeac"
STEEL = metal("8b9292")

# Each pair counts panes from the left, seen from the pavement.
LIT_LEX = {(0, 2), (0, 5), (0, 6), (1, 1), (1, 7)}
LIT_CORNER = {(0, 1), (1, 0)}
LIT_45 = {(0, 1), (0, 2), (0, 5), (0, 9), (0, 10), (0, 14),
          (1, 3), (1, 4), (1, 8), (1, 13)}


def band(m, path, z, top, out, paint):
    """A shop fascia with mitred turns, open where it meets the wall."""
    front = []
    for i, (x, y) in enumerate(path):
        normals = []
        for a, b in (path[max(i-1, 0):i+1], path[i:i+2]) if 0 < i < len(path)-1 \
                else (path[:2],) if i == 0 else (path[-2:],):
            d = hypot(b[0]-a[0], b[1]-a[1])
            normals.append(((b[1]-a[1])/d, (a[0]-b[0])/d))
        u, v = (sum(n) for n in zip(*normals))
        k = out*len(normals)/(u*u+v*v)
        front.append((x+u*k, y+v*k))
    for a, b, c, d in zip(path, path[1:], front, front[1:]):
        m.quad((*c, z), (*d, z), (*d, top), (*c, top), paint)
        m.quad((*c, top), (*d, top), (*b, top), (*a, top), paint)
        m.quad((*a, z), (*b, z), (*d, z), (*c, z), paint)
    a, c, b, d = path[0], front[0], path[-1], front[-1]
    m.quad((*a, z), (*c, z), (*c, top), (*a, top), paint)
    m.quad((*d, z), (*b, z), (*b, top), (*d, top), paint)


def curtain_wall(m, w, count, occupied):
    step = w.length/count
    for z, top in ((SIGN, SECOND[0]), (SECOND[1], THIRD[0]), (THIRD[1], TOP)):
        w.panel(w.length/2, z, w.length, top-z, SPANDREL, 0)
    for floor, (z, top) in enumerate((SECOND, THIRD)):
        for i in range(count):
            paint = (ROOMS if (floor, i) in occupied else PANES)[(i*5+floor)%3]
            w.panel((i+.5)*step, z, step, top-z, paint, 0)
    for i in range(count+1):
        s = min(max(i*step, .04), w.length-.04)
        if m.detail:
            w.box(s, SIGN, .075, .13, TOP-SIGN, FRAME, .065)
        else:
            w.panel(s, SIGN, .08, TOP-SIGN, FRAME, .06)
    for z in (*SECOND, *THIRD, TOP-.09):
        w.panel(w.length/2, z-.035, w.length, .07 if z < 13 else .12, FRAME, .05)


def shops(m, w, spans):
    """Each span is start, end and a tuple of pane paints."""
    w.panel(w.length/2, -1, w.length, SIGN+1, PIER, 0)
    for start, end, panes in spans:
        size = (end-start)/len(panes)
        w.panel((start+end)/2, -1, end-start, 1.42, PLINTH, .035)
        for i, paint in enumerate(panes):
            s = start+(i+.5)*size
            door = paint is DOOR
            w.panel(s, .1 if door else .45, size-.09, SHOP-(.15 if door else .5), paint, .06)
            if m.detail:
                w.panel(s, 2.55, size-.09, .07, STEEL, .085)
                if door:
                    w.box(s+size*.27, 1, .045, .07, .55, STEEL, .11)
                if paint is SHUTTER:
                    for j in range(6):
                        w.panel(s, .65+j*.32, size-.09, .045, "6d7577", .08)


DOOR = glass("263b43")
DARK = glass("2c444d")
LAMP = warm("c4aa80")
COOL = window("b3b9ae")
SHUTTER = metal("90989a")


def roof(m):
    m.cap(INNER, DECK, ROOF)
    for a, b in edges(INNER):
        m.quad((*b, DECK), (*a, DECK), (*a, TOP), (*b, TOP), "858c8d")
    m.cap(PLAN, TOP, metal("7b909c"), [INNER])

    # Tall equipment cabinets behind the north end of the avenue parapet.
    m.box(-9.5, 4.2, DECK, 1, 3.3, 3.65, CABINET)
    m.box(-7.35, 4.8, DECK, 1.4, 1.9, 3.3, CABINET)
    # Two surveyed air-conditioning units on low steel frames.
    for x, y, wide, deep, high in ((-3.1, 2.4, 2.45, 2.25, 1.8), (4.75, -4.03, 3.35, 1.7, 1.25)):
        m.box(x, y, DECK+.3, wide, deep, high, "a9afad")
        if m.detail:
            for s in (-1, 1):
                m.box(x+s*wide*.36, y, DECK, .14, deep+.25, .3, STEEL)
                m.column(x+s*wide*.24, y, DECK+.3+high, min(deep, wide/2)*.34, .13,
                         "47545a", 10)
            face = m.wall((x-wide/2, y-deep/2), (x+wide/2, y-deep/2))
            for j in range(4):
                face.panel(wide/2, DECK+.55+j*.25, wide-.3, .08, "737c7d", .03)
    # Stair bulkhead in the rear jog.
    m.box(8.65, 4.1, DECK, 1.55, 1.45, 3.4, BRICK, top="aaa9a2")
    # Raised curb dividing the membrane, parallel to the side street.
    m.box(-1.2, -1.45, DECK, 16.8, .22, .42, "a5aaa7")

    # Panel antennas either side of the clipped corner.
    for x, y in ((-10.9, -2.4), (-10.9, -1.75), (-10.9, -1.1),
                 (-8.2, -4.9), (-7.55, -4.9), (-6.9, -4.9)):
        m.box(x, y, DECK+1.35, .28, .2, 1.95, "c9ccc8")
        if m.detail:
            m.column(x+(.22 if y > -3 else 0), y+(.2 if y < -3 else 0), DECK, .045, 3.2, STEEL, 6)
    if not m.detail:
        return
    m.box(-10.68, -1.75, DECK+1.9, .07, 1.8, .07, STEEL)
    m.box(-7.55, -4.7, DECK+1.9, 1.8, .07, .07, STEEL)
    for x, y, h in ((-8.4, -2.9, .5), (-6, -3.4, .35), (-4.5, -2.6, .6), (-.8, -3.5, .45),
                    (1.2, .8, .55), (3.1, 3.7, .4), (5.4, 1.2, .6), (6.3, -1, .4),
                    (2.4, -2.5, .5), (4.2, -.6, .35), (4.4, 2.3, .5), (6.6, 2.6, .45), (5.7, 4.9, .35)):
        m.column(x, y, DECK, .13, h, "7e8684", 7)
    m.column(-9.2, .2, DECK, .5, .45, "8d9693", 12)
    for x in (.2, .55, .9):
        m.box(x, 1.8, DECK+.06, .09, 6.2, .09, "8f9693")
    # Guard rail set behind the street parapet.
    rail = [(-11.25, 6.4), (-11.25, -3.58), (-9.68, -5.3), (7.35, -5.3)]
    m.rail([(*p, TOP+.42) for p in rail], .025, STEEL, 4)
    for a, b in zip(rail, rail[1:]):
        n = max(1, round(hypot(b[0]-a[0], b[1]-a[1])/2.2))
        for i in range(n):
            x, y = (p+(q-p)*i/n for p, q in zip(a, b))
            m.beam((x, y, DECK), (x, y, TOP+.42), .022, STEEL, 4)


def build(m):
    south, _, _, _, _, avenue, corner = walls = m.walls(PLAN)
    for w in walls[1:5]:
        w.panel(w.length/2, -1, w.length, TOP+1, BRICK, 0)
    curtain_wall(m, avenue, 9, LIT_LEX)
    curtain_wall(m, corner, 3, LIT_CORNER)
    curtain_wall(m, south, 17, LIT_45)
    shops(m, avenue, [(.25, 1.35, (DOOR,)), (1.5, 2.55, (LAMP,)),
                      (2.85, 6.05, (COOL, DOOR, SHUTTER)), (6.6, 10.1, (DARK, LAMP, DARK))])
    shops(m, corner, [(.4, 2.27, (DOOR, DOOR))])
    shops(m, south, [(.55, 8.65, (DARK, LAMP, DARK, DARK, LAMP, DARK)),
                     (9.35, 13.45, (LAMP, DOOR, DARK)), (14.15, 17.35, (DOOR, COOL, SHUTTER))])
    # Blank fascias show the separate tenants without reproducing any signs.
    band(m, [avenue.xy(.03), avenue.xy(2.62)], SHOP, SIGN, .22, "d8d5cc")
    band(m, [avenue.xy(2.7), avenue.xy(6.25)], SHOP, SIGN+.12, .42, metal("aeb4b4"))
    band(m, [avenue.xy(6.35), PLAN[6], PLAN[0], south.xy(8.95)], SHOP, SIGN, .3, "ebe8df")
    band(m, [south.xy(9.05), south.xy(13.75)], SHOP, SIGN-.05, .25, "795640")
    band(m, [south.xy(13.85), south.xy(17.67)], SHOP-.1, SIGN-.35, .38, "3f6250")
    roof(m)
