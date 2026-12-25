"""The Bernic Hotel. A white balcony grid below a slab that leans off the street."""
from art import clear_glass, glass, metal, warm, window

PLACE = dict(name="The Bernic Hotel", at=[-73.972686, 40.7543949], angle=-29,
             group="building", view=[0, -3, 42, 18.95, 46, 38], detail=80,
             replace=[[0, 0, 7, 12]])

# Local south is East 47th Street. The party walls run north.
W, E = -4.86, 5.0
FRONT, BACK = -10.2, 10.8
GROUND, STOREY = 4.8, 3.05
BASE = GROUND + 8*STOREY           # nine storeys at the street wall
ROOF = BASE + 13*STOREY            # 22 storeys
TOP, REAR_TOP = 73.2, 70.6
SET, LEAN, CREST = -6.9, -3.3, 66.0
BEND = BASE + 5*STOREY
SPLIT = 4.5                        # wall between roof deck and plant bay

WHITE = metal("dfe3e1")
SOFFIT = "c9cecb"
STUCCO = "7d766f"
SEAM = "5a5551"
DARK = glass("4d6367")
RAIL = clear_glass("a9cfca")
BALUSTER = glass("a3bcb9")          # reads pale against the dark tower glass


def front(z):
    """Tower glass line. Upright, then leaning back, then upright."""
    t = min(1, max(0, (z-BEND) / (CREST-BEND)))
    return SET + (LEAN-SET)*t


def pane(m, a, b, z, top, tint, out=.05):
    m.quad((a, front(z)-out, z), (b, front(z)-out, z),
           (b, front(top)-out, top), (a, front(top)-out, top), tint)


def edge(m, side, y, z, v, top, width=.55, tint=WHITE):
    """Pale trim following the profile on a party wall."""
    if side < 0:
        x = W-.05
        m.quad((x, y+width, z), (x, y, z), (x, v, top), (x, v+width, top), tint)
    else:
        x = E+.05
        m.quad((x, y, z), (x, y+width, z), (x, v+width, top), (x, v, top), tint)


def occupied(floor, bay):
    code = (floor*37 + bay*53 + floor*bay*17 + floor*floor*5) % 29
    return warm("a08d70") if code < 4 else window("8c918a") if code < 6 else None


def shell(m):
    def ring(y, back=BACK):
        return [(W, y), (E, y), (E, back), (W, back)]
    m.prism(ring(-9.2), -1, BASE, STUCCO, cap="a5a7a3")
    m.prism(ring(SET), BASE, BEND, STUCCO, cap=False)
    m.prism(ring(SET), BEND, CREST, STUCCO, cap=False, roof=ring(LEAN))
    m.sides(ring(LEAN), CREST, ring(LEAN), ROOF, STUCCO)
    # Tall screen walls hide the roof deck and the plant bay behind it.
    for y, back, floor, top in ((LEAN, SPLIT, ROOF, TOP), (SPLIT, BACK, ROOF-1, REAR_TOP)):
        outer = ring(y, back)
        inner = [(W+.28, y+.28), (E-.28, y+.28), (E-.28, back-.28), (W+.28, back-.28)]
        m.sides(outer, ROOF, outer, top, STUCCO)
        m.cap(outer, top, WHITE, holes=[inner])
        m.sides(inner[::-1], floor, inner[::-1], top, "a19d97")
        m.cap(inner, floor, "8f979b" if top == TOP else "6f7375")
    # One storey rear wing reaches the back of the lot.
    m.box(.07, 15.05, -1, E-W, 8.5, GROUND+1, "77716a", top="8b8e8b")
    for x in (W+.3, E-.3):
        # Cheeks that hold the recessed balconies.
        m.box(x, (FRONT-9.2)/2, -1, .6, -9.2-FRONT, BASE+1, WHITE, bottom=False)
    for side in (-1, 1):
        edge(m, side, SET, BASE, SET, BEND)
        edge(m, side, SET, BEND, LEAN, CREST)
        edge(m, side, LEAN, CREST, LEAN, TOP)
        wall = m.wall((W, BACK), (W, FRONT)) if side < 0 else m.wall((E, FRONT), (E, BACK))
        def at(y):
            return BACK-y if side < 0 else y-FRONT
        wall.panel(at(3.4), 0, .3, REAR_TOP, SEAM, .045)
        wall.panel(at(BACK-.2), 0, .4, REAR_TOP, SOFFIT, .05)
        if side < 0:
            for y in (-.9, 1.8):
                wall.panel(at(y), 69.6, 1.7, 1.7, "343739", .06)
            wall.panel(at(9.2), 60.8, 1.5, 5.4, DARK, .06)
        if m.detail:
            for z in range(14, 66, 6):
                a = front(z)+.55 if z > BASE else -9.2
                wall.panel(at((a+BACK-.4)/2), z, BACK-.4-a, .05, "5c5752", .04)


def street_wall(m):
    x0, x1 = W+.6, E-.6
    step = (x1-x0)/3
    m.wall((x0, -9.2), (x1, -9.2)).panel((x1-x0)/2, GROUND, x1-x0, BASE-GROUND, DARK, .05)
    wall = m.wall((x0, -9.2), (x1, -9.2))
    for floor in range(8):
        z = GROUND + floor*STOREY
        if floor:
            m.box((x0+x1)/2, -9.85, z-.3, x1-x0, 1.3, .32, WHITE, top=SOFFIT)
        for bay in range(3):
            s = (bay+.5)*step
            paint = occupied(floor+2, bay)
            if paint:
                wall.panel(s+.35, z+.75, 1.35, 1.85, paint, .1)
            if not m.detail:
                continue
            # A balcony door, a picture window and the unit cover below it.
            wall.panel(s+.35, z+.06, 1.5, .6, "8b9599", .09)
            for u, w in ((-1.28, .11), (-.46, .11), (1.1, .11)):
                wall.panel(s+u, z, w, 2.72, WHITE, .12)
            wall.panel(s, z+2.62, step, .12, WHITE, .11)
            wall.panel(s+.33, z+.66, 1.45, .09, WHITE, .125)
            if floor:
                wall.panel(s, z+.1, step-.16, .95, RAIL, 1.24)
                wall.panel(s, z+1.05, step-.1, .055, WHITE, 1.25)
    # The outer cage of square tubes.
    for i in range(4):
        m.box(x0+i*step, -10.56, GROUND+.4, .15, .15, BASE+1-GROUND-.4, WHITE)
    m.box((x0+x1)/2, -10.56, BASE+.88, x1-x0+.15, .15, .13, WHITE)
    m.box((x0+x1)/2, -9.88, BASE-.3, x1-x0, 1.36, .34, WHITE, top="a5a7a3")
    if m.detail:
        wall.panel((x1-x0)/2, BASE+.08, x1-x0, .8, RAIL, 1.24)


def tower(m):
    pane(m, W+.4, E-.4, BASE+.1, BEND, DARK)
    pane(m, W+.4, E-.4, BEND, CREST, DARK)
    pane(m, W+.4, E-.4, CREST, ROOF-.2, DARK)
    m.wall((W, LEAN), (E, LEAN)).panel((E-W)/2, ROOF+.45, 6.2, 2.5, "50565a", .05)
    for x in (W+.2, E-.2):
        for z, top in ((BASE, BEND), (BEND, CREST), (CREST, TOP)):
            pane(m, x-.2, x+.2, z, top, WHITE, .07)
    for floor in range(13):
        z = BASE + floor*STOREY
        y = front(z)
        for k, (a, b) in enumerate(((-3.85, -.3), (1.35, 4.8))):
            c, w = (a+b)/2, b-a
            paint = occupied(floor+10, k+1)
            if paint:
                pane(m, c-.35, c+1.25, z+.55, z+2.45, paint, .1)
            if floor:
                deep = 1.65
                m.box(c, y-deep/2+.12, z-.2, w, deep+.24, .32, WHITE, top=SOFFIT)
                rail = m.wall((a+.05, y-deep+.05), (b-.05, y-deep+.05))
                rail.panel(rail.length/2, z+.12, rail.length, .88, BALUSTER, .01)
                if m.detail:
                    ring = [(a+.05, y), (a+.05, y-deep+.05), (b-.05, y-deep+.05), (b-.05, y)]
                    for k, (p, q) in enumerate(zip(ring, ring[1:])):
                        side = m.wall(p, q)
                        if k != 1:
                            side.panel(side.length/2, z+.12, side.length, .88, BALUSTER, .01)
                        side.panel(side.length/2, z+1.0, side.length, .08, WHITE, .02)
            if m.detail:
                for x in (a+.15, c-.45, c+1.35):
                    pane(m, x-.05, x+.05, z+.1, z+2.7, WHITE, .13)
        if m.detail:
            pane(m, W+.4, E-.4, z+2.72, z+2.86, WHITE, .11)
            pane(m, .48, .56, z+.1, z+2.7, WHITE, .12)


def entrance(m):
    wall = m.wall((W+.6, -9.2), (E-.6, -9.2))
    n = wall.length
    wall.panel(n/2, 0, n, GROUND+.06, metal("aeb4b3"), .4)
    # Shop window, two pairs of doors, a solid pier, side window, service door.
    for s, w, paint in ((1.0, 1.65, window("8c7b61")), (2.8, 1.65, warm("a98a5f")),
                        (4.6, 1.65, warm("a98a5f")), (6.75, 1.45, DARK), (8.0, .72, DARK)):
        wall.panel(s, .15 if w == 1.65 and s > 2 else .7 if w > 1 else .15,
                   w, 2.55 if w > 1 and (s < 2 or s > 5) else 3.1, paint, .45)
        if m.detail:
            wall.panel(s, 2.62, w, .09, WHITE, .5)
            if 2 < s < 5:
                wall.panel(s, .15, .08, 2.5, WHITE, .5)
    # Blank glass canopy on slim beams and tension rods.
    m.box(.2, -13.05, 4.0, 11.0, .14, .5, SOFFIT)
    for x in (-5.23, 5.63):
        m.box(x, -11.7, 4.0, .14, 2.6, .5, SOFFIT)
    m.box(.2, -11.7, 4.4, 10.8, 2.6, .08, glass("90a5a3"))
    if m.detail:
        for x in (-3.1, -1, 1.1, 3.2):
            m.box(x, -11.7, 4.05, .13, 2.6, .34, WHITE, top=False)
        for x in (-4.2, 4.3):
            m.wire((x, -12.9, 4.5), (x, -10.6, 6.7), .035, "d5d9d6")
        for x in (2.05, ):
            m.box(x, -10.6, 0, .55, .55, .65, "393b3c")
        m.light(-.4, -11, 3.8, 5, "ffcf91", True)


def rear(m):
    # No clear view exists. Plain rooms, two to a floor, are an estimate.
    wall = m.wall((E, BACK), (W, BACK))
    for floor in range(1, 21):
        z = GROUND + (floor-1)*STOREY
        for bay in range(2):
            s = 2.7 + bay*4.5
            paint = occupied(floor+1, bay+4)
            if paint or m.detail:
                wall.panel(s, z+.7, 2.2, 1.8, paint or DARK, .06)
            if m.detail:
                wall.panel(s, z+.56, 2.35, .12, SOFFIT, .08)
        if not m.detail and floor % 2:
            for bay in range(2):
                wall.panel(2.7+bay*4.5, z+.7, 2.2, 1.8, DARK, .05)


def plant(m):
    # Rear bay: a cross wall, one green chiller and pale air units.
    deck = ROOF-1
    m.box(1.35, 8.2, deck, .22, 4.6, REAR_TOP-deck, SOFFIT)
    m.box(-2.2, 8.2, deck, 3.0, 1.35, 1.9, metal("4f9384"))
    # Front deck: air units toward the north, a pad and a low hatch.
    m.box(-2.3, 1.7, ROOF, 2.4, 1.2, 1.5, metal("d8d4c6"))
    m.box(1.7, 3.0, ROOF, 2.9, 1.4, .8, "cbbda5")
    if m.detail:
        m.box(-2.2, 6.0, deck, 2.6, .9, 1.1, metal("aeb3b2"))
        m.box(3.1, 8.6, deck, 1.6, 2.4, 1.2, metal("b8b4a9"))
        m.box(-2.6, 3.2, ROOF, 1.3, 1.1, 1.7, metal("c2c4bf"))
        m.column(-2.6, 3.2, ROOF+1.7, .42, .12, "4b5254", 12)
        m.box(.1, .3, ROOF, .9, 2.1, .45, metal("7c888e"))
        m.box(-3.7, -.9, ROOF, .7, .7, .5, "4b5254")


def build(m):
    shell(m)
    street_wall(m)
    tower(m)
    entrance(m)
    rear(m)
    plant(m)
