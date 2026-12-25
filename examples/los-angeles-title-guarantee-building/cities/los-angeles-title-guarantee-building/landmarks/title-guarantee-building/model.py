"""Title Guarantee Building, Fifth and Hill, beside Pershing Square."""
from art import ashlar, glass, metal, warm


OUTER = [(-18.25, -13.4), (14.3, -13.4), (16.25, -12.75), (17.6, -11.4),
         (18.25, -9.45), (18.25, 13.1), (-18.25, 13.1)]

PLACE = dict(name="Title Guarantee Building", at=[-118.2518987, 34.049127],
             group="attraction", angle=-37.86, view=[1, -2, 38, 18.8, 60, 8],
             detail=62, replace=[OUTER],
             lot=dict(ground=[-18.7, -14.5, 19.35, 13.35], surface="plaza"))

STONE = ashlar("ead9c2")
EDGE = ashlar("f1e4d0")
WALL = ashlar("d8c5ac")
FACET = ashlar("e2cfb7")
SHADE = ashlar("b9a793")
GLASS = glass("3f4b54")
SHOP = glass("2c353b")
VOID = metal("3a3936")
BRONZE = metal("4d4c47")
ROOF = "b7b2a8"
UNIT = metal("a4a8a8")

FLOOR, SILL, TALL = 3.53, 8.2, 2.05
SHELF, DECK = 44.5, 48.1
CX, CY = 8.98, -3.8                       # tower
SOUTH = [(-15.02, 1.18, 1.6), (-9.37, 1.18, 1.55), (-3.82, 1.18, 1.55), (1.9, 1.24, 1.65)]
EAST = [(3.7, 1.3, 1.7), (9.87, 1.18, 1.6)]


def block(m, x0, x1, y0, y1, z, top, tint, cap=None):
    m.box((x0+x1)/2, (y0+y1)/2, z, x1-x0, y1-y0, top-z, tint, top=cap, bottom=False)


def clipped(x, y, w, d, c):
    a, b = w/2, d/2
    return [(x+u, y+v) for u, v in ((c-a, -b), (a-c, -b), (a, c-b), (a, b-c),
                                    (a-c, b), (c-a, b), (-a, b-c), (-a, c-b))]


def pinnacle(m, x, y, w, d, z, top, c=.42):
    """A terra-cotta pier with eased corners and a small sloping crown."""
    if m.detail:
        m.prism(clipped(x, y, w, d, c), z, top-.55, STONE, cap=False)
        m.prism(clipped(x, y, w, d, c), top-.55, top, EDGE, roof=clipped(x, y, w-.6, d-.6, c*.6))
    else:
        block(m, x-w/2, x+w/2, y-d/2, y+d/2, z, top, STONE)


def boss(face, s, z, w, h, out=.03, lift=.13, tint=FACET):
    """One faceted terra-cotta tile. Four triangles."""
    p = [face.pt(s+u*w/2, z+(v+1)*h/2, out) for u, v in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
    tip = face.pt(s, z+h/2, out+lift)
    for a, b in zip(p, p[1:]+p[:1]):
        face.model.tri(a, b, tip, tint)


def occupied(side, col, row):
    return (side*31 + col*17 + row*23 + col*row*7 + side*row*5) % 29 < 5


def stack(m, face, s, w, side, col, rows, stair=False):
    """One column of sash windows, faceted spandrels and its crowning panel."""
    for r in range(rows):
        z = SILL + r*FLOOR
        lit = not stair and occupied(side, col, r)
        face.panel(s, z, w, TALL, warm("a88e68") if lit else VOID if stair else GLASS, .04)
        if m.detail:
            face.panel(s, z-.17, w+.06, .17, EDGE, .13)
            for t in (-w/4, w/4):
                boss(face, s+t, z+TALL+.12, w/2, FLOOR-TALL-.36)
            if stair:
                m.wire(face.pt(s-w*.42, z-.1, .2), face.pt(s+w*.42, z+TALL, .2), .05, BRONZE)
                m.wire(face.pt(s-w/2, z+.92, .24), face.pt(s+w/2, z+.92, .24), .035, BRONZE)
            else:
                face.panel(s, z+TALL*.49, w, .075, BRONZE, .075)
    if m.detail:
        # Zigzag course at the second-floor sill, abstract and unlettered.
        for k in range(4):
            u = s-w/2+w*(k+.5)/4
            m.tri(face.pt(u-w/8, SILL-.62, .47), face.pt(u+w/8, SILL-.62, .47),
                  face.pt(u, SILL-.25, .47), SHADE)
        z = SILL+rows*FLOOR-FLOOR+TALL+.3
        for q in range(3):
            for t in (-w/4, w/4):
                boss(face, s+t, z+q*.58, w/2, .56, .03, .2, EDGE)


def pier(m, face, s, w, top, depth=.44, base=True):
    face.model.box(*face.xy(s, depth/2), 0, w, depth, top, STONE, face.angle, bottom=False)
    if m.detail and base:
        face.model.box(*face.xy(s, .25), 0, w+.34, .5, 13.6, STONE, face.angle, top=EDGE, bottom=False)
        face.model.box(*face.xy(s, depth+.12), top-1.7, .3, .42, .46, EDGE, face.angle)


def shopfront(m, face, s, w, lit):
    face.panel(s, .55, w, 3.65, warm("a98a5d") if lit else SHOP, .05)
    face.panel(s, 4.3, w, 1.25, BRONZE, .16)           # blank fascia
    if m.detail:
        face.panel(s, 0, w, .55, SHADE, .12)
        for t in (-w/4, 0, w/4):
            face.panel(s+t, .55, .09, 3.65, BRONZE, .1)
        face.panel(s, 3.2, w, .08, BRONZE, .11)
        face.panel(s, 5.42, w, .13, UNIT, .2)


def balcony(m, face, s, w):
    face.box(s, 6.35, w, .95, 1.25, STONE, .93, top=SHADE)
    if m.detail:
        face.box(s, 7.6, w+.16, 1.04, .15, EDGE, .93)
        for i in range(6):
            boss(face, s+w*(i-2.5)/6.4, 6.56, w/7.4, .84, 1.42, .1, EDGE)
        for t in (-w*.38, 0, w*.38):
            face.box(s+t, 5.75, .42, .7, .6, STONE, .8)


def main_block(m):
    core = [(-18.25, -12.9), (14.15, -12.9), (15.95, -12.3), (17.15, -11.1), (17.75, -9.3),
            (17.75, 13.1), (5.1, 13.1), (5.1, 2.1), (-5.1, 2.1), (-5.1, 13.1), (-18.25, 13.1)]
    m.prism(core, 0, SHELF-.3, WALL, cap=EDGE)
    upper = [(-18.25, -10.7), (15.2, -10.7), (16.7, -9.2), (16.7, 13.1)] + core[6:]
    m.prism(upper, SHELF-.3, DECK, WALL, cap=ROOF)
    block(m, -5.1, 5.1, 7.5, 13.1, 0, 7.7, WALL, ROOF)
    block(m, -5.1, 5.1, 2.1, 7.5, 0, 22.6, WALL, ROOF)

    south, c1, c2, c3, east = m.walls(core)[:5]
    X = 18.25                               # local x to distance on Fifth
    Y = 9.3                                 # local y to distance on Hill

    # Tall second-storey stone course above the shops.
    south.box(X-2.05, 5.7, 32.3, .42, 2.05, STONE, .21, EDGE)
    east.box(Y+1.9, 5.7, 22.3, .42, 2.05, STONE, .21, EDGE)

    for i, (x, w) in enumerate(((-17.7, 1.1), (-12.15, 1.5), (-6.6, 1.5), (-1.05, 1.5))):
        pier(m, south, X+x, w, 45.35)
    for y, w in ((7., 1.5), (12.55, 1.1)):
        pier(m, east, Y+y, w, 45.35)
    col = 0
    for bays, face, shift, side in ((SOUTH, south, X, 1), (EAST, east, Y, 2)):
        for c, half, w in bays:
            for t in (-half, half):
                stack(m, face, shift+c+t, w, side, col, 10)
                col += 1
            pier(m, face, shift+c, .74, 44.75, .3, False)
    for face, centre, gap, w, side in ((south, X+8.95, 1.98, 1.32, 1), (east, Y-3.78, 2.05, 1.4, 2)):
        for j in (-1, 0, 1):
            stack(m, face, centre+j*gap, w, side, 11+j, 11, side == 1 and not j)
        for t in (-gap/2, gap/2):
            pier(m, face, centre+t, .62, 48.9, .32, False)
        balcony(m, face, centre, 6.)
    for i, (face, w) in enumerate(((c1, 1.16), (c2, 1.32), (c3, 1.16))):
        s = face.length/2
        stack(m, face, s, w, 3, i, 10)
        face.panel(s, 5.7, face.length, 2.05, STONE, .1)
        shopfront(m, face, s, face.length-.35, i == 1)
        for t in (0, face.length):
            face.box(t, 0, .4, .46, 44.9, STONE, .12)

    # Raised eleventh-floor bays between the four street buttresses.
    block(m, 6.2, 11.7, -12.9, -10.7, SHELF-.3, 48.35, WALL, EDGE)
    block(m, 16.7, 17.75, -6.8, -.8, SHELF-.3, 48.35, WALL, EDGE)

    # Shops. The west Fifth Street bay is the lobby entrance.
    for i, x in enumerate((-9.37, -3.82, 1.55)):
        shopfront(m, south, X+x, 3.9, i == 1)
    shopfront(m, south, X+8.95, 5.1, True)
    shopfront(m, east, Y-3.78, 5.5, False)
    shopfront(m, east, Y+3.7, 4.6, True)
    shopfront(m, east, Y+9.87, 4.2, False)
    s = X-15.02
    south.box(s, 0, 4.1, .46, 8.05, EDGE, .24, STONE)
    south.panel(s, 0, 2.5, 4.4, VOID, .5)
    south.panel(s, .1, 1.05, 2.5, warm("b7945f"), .54)
    south.panel(s, 5.35, 3.1, 2.1, FACET, .5)           # blank relief panel
    for face, d, z in ((south, X+8.95, 3.4), (south, X-3.8, 3.4), (c2, 1, 3.4), (east, Y+3.7, 3.4)):
        m.light(*face.xy(d, 1.2), z, 5.2, "ffcd8d")


def setback(m):
    """Twelfth floor, parapets, plain party walls and rear light court."""
    front = m.wall((-18.25, -10.7), (4.1, -10.7))
    side = m.wall((16.7, 1.2), (16.7, 13.1))
    for face, stations in ((front, (.55, 6.1, 11.65, 17.2, 3.23, 8.88, 14.43, 20.15)), (side, (5.8, 11.35, 2.5, 8.67))):
        face.box(face.length/2, DECK, face.length, .36, .55, EDGE, -.18)
        wide = 4 if face is front else 2
        for i, s in enumerate(stations):
            face.box(s, SHELF-.3, 1.4 if i < wide else .65, .3, 5.0 if i < wide else 4.6, STONE, .15)
        for s in stations[wide:]:
            for t in (-1.18, 1.18):
                face.panel(s+t, SHELF+.3, 1.5, 1.35, GLASS, .04)
                if m.detail:
                    boss(face, s+t, SHELF+2., 1.5, 1.2, .03, .12)
    block(m, -18.25, -5.1, 12.75, 13.1, DECK, 48.55, STONE)
    block(m, 5.1, 16.7, 12.75, 13.1, DECK, 48.55, STONE)

    north = m.wall((17.75, 13.1), (5.1, 13.1))
    west = m.wall((-18.25, 13.1), (-18.25, -12.9))
    for r in range(6, 10):
        north.panel(3.7, SILL+r*FLOOR, 1.15, 1.9, warm("a88e68") if r == 7 else GLASS, .04)
    for r in range(10):
        west.panel(23.6, SILL+r*FLOOR, 1.05, 1.9, GLASS, .04)
    court = [m.wall((5.1, 13.1), (5.1, 2.1)), m.wall((5.1, 2.1), (-5.1, 2.1)), m.wall((-5.1, 2.1), (-5.1, 13.1))]
    for f, face in enumerate(court):
        for i, s in enumerate(((1.6, 4.1), (2.6, 5.1, 7.6), (6.9, 9.4))[f]):
            for r in range(5 if f == 1 else 1, 11):
                lit = occupied(5+f, i, r)
                if m.detail or lit:
                    face.panel(s, SILL+r*FLOOR, 1.3, 1.85, warm("a88e68") if lit else GLASS, .04)


def rooftop(m):
    # West penthouse with its stepped parapet, then the lower service decks.
    block(m, -18.2, -10.2, -8.6, 7.6, DECK, 53.4, STONE, ROOF)
    for a in ((-18.2, -10.2, -8.6, -8.2), (-18.2, -10.2, 7.2, 7.6), (-18.2, -17.8, -8.2, 7.2), (-10.6, -10.2, -8.2, 7.2)):
        block(m, *a, 53.4, 54.05, EDGE)
    face = m.wall((-18.2, -8.6), (-10.2, -8.6))
    for s in (.5, 2.8, 5.2, 7.5):
        face.box(s, DECK, .55, .3, 6.3, EDGE, .15)
    block(m, -10.2, -1.5, -8.4, -2.6, DECK, 49.8, STONE, ROOF)
    block(m, -9.2, -1.7, -2.6, -1.3, DECK, 51.95, STONE, ROOF)
    block(m, -1.7, 3.6, -6.2, -1.3, DECK, 52.55, STONE, ROOF)
    block(m, 6.3, 7.5, 7.2, 10.1, DECK, 52.3, UNIT)
    block(m, 9., 14.7, 6.6, 9.9, DECK, 51.35, UNIT)
    block(m, 7.7, 8.8, 7.1, 12.3, DECK, 50.5, UNIT)
    block(m, -12.4, -11.3, 8.1, 12.2, DECK, 51.05, UNIT)
    if m.detail:
        for x in (9.9, 11.85, 13.8):
            m.column(x, 8.25, 51.35, .72, .34, BRONZE, 10)
    for x in (-8.7, -6.2, -3.7):
        block(m, x-.7, x+.7, -6.6, -5.1, 49.8, 50.75, UNIT)
    for y in (-4.5, .2, 4.4):
        block(m, -15.5, -13.7, y-.8, y+.8, 53.4, 54.25, UNIT)


def tower(m):
    # Broad lower stage and four tall corner turrets.
    block(m, CX-5.3, CX+5.3, CY-5.4, CY+5.3, DECK, 58.5, STONE, EDGE)
    for i in (-1, 1):
        for j in (-1, 1):
            x, y = CX+i*4.3, CY+j*4.35
            pinnacle(m, x, y, 3., 2.8, DECK, 66., .5)
            for a, b in (((x+1.5*j, y+1.4*j), (x-1.5*j, y+1.4*j)), ((x+1.5*i, y-1.4*i), (x+1.5*i, y+1.4*i))):
                f = m.wall(a, b)
                f.panel(f.length/2, 62.3, .36, 2.7, VOID, .04)
                if m.detail:
                    f.box(f.length/2, 60.2, .3, .34, .4, EDGE, .16)

    # Flying buttresses: outer pier, upper gallery with two openings, lower tie.
    for axis in (0, 1):
        for end in (-1, 1):
            for off in (-3.8, 3.72):
                def at(u, v):
                    return (CX+v, CY+u) if axis else (CX+u, CY+v)
                x, y = at(end*(8.4 if axis else 8.07), off+(0 if axis else .1))
                street = end == (-1 if axis else 1)
                w, d = (2.1, 2.4) if axis else (2.4, 2.1)
                pinnacle(m, x, y, w, d, 0 if street else DECK, 56.8, .28)
                if street:
                    # Fill between buttress and the recessed upper wall.
                    if axis: block(m, x-1.05, x+1.05, -11.05, -10.65, SHELF-.3, DECK+.3, STONE)
                    else: block(m, 16.65, 17.1, y-1.05, y+1.05, SHELF-.3, DECK+.3, STONE)
                mx, my = at(end*6.25, off+(0 if axis else .1))
                w, d = (1.35, 1.95) if axis else (1.95, 1.35)
                m.box(mx, my, 55.15, w, d, 1.1, STONE, top=EDGE)
                m.box(mx, my, 51.5, w, d, .85, STONE, top=EDGE)
                if m.detail:
                    a = (.7, .34) if not axis else (.34, .7)
                    m.box(mx, my, 52.35, a[1]*.9 if axis else .34, .34, 2.8, EDGE, top=False, bottom=False)

    lower = [(CX-5.3, CY-5.4), (CX+5.3, CY-5.4), (CX+5.3, CY+5.3), (CX-5.3, CY+5.3)]
    for face in m.walls(lower):
        s = face.length/2
        face.panel(s, 51.1, 1.4, 3.1, VOID, .05)
        if m.detail:
            for z in range(4):
                for t in (-.35, .35):
                    boss(face, s+t, 51.18+z*.76, .5, .6, .08, .04, STONE)
            for t in (-2, -1, 0, 1, 2):
                face.panel(s+t*.72, 56.1, .38, 1.55, SHADE, .05)
            face.box(s, 57.95, 4.8, .3, .55, EDGE, .1)

    # Upper shaft. Corner masses stand forward of paired pierced screens.
    for i in (-1, 1):
        for j in (-1, 1):
            pinnacle(m, CX+i*2.88, CY+j*2.83, 2.7, 2.7, 58.5, 71.6, .5)
    m.cap([(CX-3.4, CY-3.4), (CX+3.4, CY-3.4), (CX+3.4, CY+3.4), (CX-3.4, CY+3.4)], 68.7, ROOF)
    q = 3.8
    for face in m.walls([(CX-q, CY-q), (CX+q, CY-q), (CX+q, CY+q), (CX-q, CY+q)]):
        s = q
        face.box(s, 58.5, 3.12, .5, 12.35, STONE, -.25, EDGE)
        face.box(s, 58.5, .56, .72, 12.8, EDGE, .05)
        for t in (-.92, .92):
            face.panel(s+t, 59.7, 1.12, 6.7, VOID, .04)
            if m.detail:
                for r in range(9):
                    z = 59.8+r*.73
                    for d in (-.28, .28):
                        c = face.pt
                        m.quad(c(s+t+d, z, .09), c(s+t+d+.25, z+.33, .09), c(s+t+d, z+.66, .09), c(s+t+d-.25, z+.33, .09), STONE)
                face.panel(s+t, 66.55, 1.2, .16, EDGE, .1)
                for r in range(3):
                    boss(face, s+t, 67.05+r*1.18, 1.05, 1.1, .03, .2, FACET)
    m.column(CX, CY, 68.7, .13, 14.7, metal("8d9091"), 5, .09)
    if m.detail:
        m.column(CX, CY, 68.7, .4, .5, UNIT, 8)
    m.column(CX, CY, 83.4, .19, .32, metal("8d9091"), 5)


def build(m):
    main_block(m)
    setback(m)
    rooftop(m)
    tower(m)
