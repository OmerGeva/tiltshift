"""The Alexander, a stepped buff-brick apartment tower at 16th and Vine, Philadelphia."""
from math import cos, pi, sin
from art import ashlar, brick, clear_glass, glass, metal, rectangle, standing_seam, warm

# Half outline of the podium, mirrored below. The entrance court on the west stays open.
NORTH = [(32.1, 11.7), (32.1, 31.9), (21.6, 31.9), (21.6, 30.7), (-23.6, 30.7),
         (-23.6, 31.8), (-34.15, 31.8), (-34.15, 15.7), (-11.3, 15.7)]
OUTLINE = NORTH + [(x, -y) for x, y in NORTH[::-1]]

PLACE = dict(name="The Alexander", at=[-75.165995644, 39.958954243], angle=-9.29,
             group="building", view=[0, 0, 52, 17.8, 60, 38], detail=90,
             replace=[OUTLINE],
             # The notch keeps the live drop-off loop in the entrance court.
             lot=dict(ground=[(-35.2, -33), (33.4, -33), (33.4, 33), (-35.2, 33), (-35.2, 14.7),
                              (-19.4, 14.7), (-19.4, -14.7), (-35.2, -14.7)], surface="plaza"))

BRICK = brick("d2c2a1")
STONE = ashlar("e4dac2")
TRIM = ashlar("d9cbad")
FRAME = "e6dfcb"
GLASS = glass("50616d")
FAR_GLASS = glass("74828a")
DARK = metal("3b3a38")
SHADE = "6a5f50"
ROOF = "d9d9d3"
DECK = "b9ad98"
SEDUM = "786a4c"
CANOPY = "3f6184"
LIT = warm("a08e72")


def inset(ring, t):
    """Move every edge of a square-cornered, counterclockwise ring inward."""
    out, n = [], len(ring)
    for i, (x, y) in enumerate(ring):
        (px, py), (qx, qy) = ring[i-1], ring[(i+1) % n]
        for ax, ay, bx, by in ((px, py, x, y), (x, y, qx, qy)):
            if abs(bx-ax) > abs(by-ay):
                ny = y + (t if bx > ax else -t)
            else:
                nx = x - (t if by > ay else -t)
        out.append((nx, ny))
    return out


def mass(m, ring, z, roof, top, tint=ROOF, t=.75):
    """Walls, a stone coping and a sunken roof."""
    inner = inset(ring, t)
    m.sides(ring, z, ring, top, BRICK)
    m.cap(ring, top, STONE, [inner])
    m.sides(inner[::-1], roof, inner[::-1], top, BRICK)
    m.cap(inner, roof, tint)


def occupied(seed, i, j):
    return (seed*37 + i*53 + j*29 + i*j*17 + (i*i+j)*7) % 100 < 13


def window(face, s, z, w, h, on):
    if face.model.detail:
        face.panel(s, z-.12, w+.24, h+.24, FRAME, .05)
        pane = LIT if on else GLASS
        parts = [(-.375, .2), (0, .48), (.375, .2)] if w > 2 else [(-.25, .42), (.25, .42)]
        face.panel(s, z+h*.76, .94*w, h*.2, pane, .1)
        for c, k in parts:
            face.panel(s+c*w, z+.05, k*w, h*.68, pane, .1)
    elif on:
        face.panel(s, z, w, h, LIT, .3)


def grid(m, a, b, cols, rows, seed):
    """Window bays. The overview trades panes for dark strips crossed by brick bands."""
    face = m.wall(a, b)
    mid = face.length/2
    if not m.detail:
        low, high = rows[0][0], rows[-1][0]+rows[-1][1]
        for c, w in cols:
            face.panel(mid+c, low, w, high-low, FAR_GLASS, .1)
        left, right = min(c-w/2 for c, w in cols), max(c+w/2 for c, w in cols)
        for (z, h), (up, _) in zip(rows, rows[1:]):
            face.panel(mid+(left+right)/2, z+h, right-left+.1, up-z-h, BRICK, .2)
    for j, (z, h) in enumerate(rows):
        for i, (c, w) in enumerate(cols):
            window(face, mid+c, z, w, h, occupied(seed, i, j))


def balcony(face, s, z, w):
    face.box(s, z, w, .95, .2 if face.model.detail else 1.05, DARK, .45)
    if face.model.detail:
        for h in (.5, .78, 1.06):
            face.box(s, z+h, w, .07, .07, DARK, .88)
        for k in range(5):
            face.box(s+(k/4-.5)*(w-.08), z+.2, .07, .07, .9, DARK, .88)


def mirror(*halves):
    return sorted({(k*c, w) for c, w in halves for k in (-1, 1)})


SHAFT = [(24.35+3.19*k, 1.9) for k in range(18)]
UPPER = [(81.7+3.125*k, 1.9) for k in range(4)]
HIGH = [(94.3+3.35*k, 1.9) for k in range(2)]
BASE = [(1.3, 2.7), (5.6, 2.3), (9.2, 2.0), (12.6, 1.9), (15.9, 1.9), (19.2, 1.9)]
BROAD = mirror((0, 1.35), (1.95, 1.35), (5.35, 3.3), (8.5, 1.35), (10.75, 1.35), (14.05, 3.0))
NARROW = mirror((0, 1.25), (2.05, 1.25), (5.2, 3.0))


def podium(m):
    for k in (-1, 1):
        east = [(9, 11.7), (32.1, 11.7), (32.1, 31.9), (21.6, 31.9), (21.6, 30.65), (9, 30.65)]
        west = [(-34.15, 15.7), (-9, 15.7), (-9, 30.65), (-23.6, 30.65), (-23.6, 31.8), (-34.15, 31.8)]
        for ring in (east, west):
            mass(m, ring if k > 0 else [(x, -y) for x, y in ring[::-1]], -.7, 13.1, 13.8)
        # Raised screen around the corner roof plant, then planted roofs.
        screen = rectangle(26.85, k*21.85, 7.9, 16.3)
        m.sides(screen, 13.1, screen, 15.45, TRIM)
        m.cap(screen, 15.45, STONE, [inset(screen, .55)])
        m.sides(inset(screen, .55)[::-1], 13.1, inset(screen, .55)[::-1], 15.45, TRIM)
        m.box(27.8, k*20.3, 2.2, 4.6, 13.1, 2.1, metal("c6c8c5"), 0, None, False)
        for y in (15.1, 21.3, 27.2):
            m.box(16.8, k*y, 13.12, 8, 5.2 if m.detail else 5.9, .14, SEDUM, bottom=False)
        for y in (19.6, 26.9):
            m.box(-18.1, k*y, 13.12, 10, 6.6, .14, SEDUM, bottom=False)
        for i in range(5):
            if m.detail:
                m.column(-24.6, k*(18.6+2.15*i), 13.1, .62, 1.65, metal("cfd1ce"), 8)
        if not m.detail:
            m.box(-24.6, k*22.9, 13.1, 1.2, 9.8, 1.6, metal("cfd1ce"), bottom=False)
        for x in (-5.8, 0, 5.8):
            m.box(x, k*27.85, 22.52, 5, 3.9, .16, SEDUM, bottom=False)

    # Six-storey cross-shaped base under the tower.
    cross = [(-11.3, -25.2), (-9.3, -25.2), (-9.3, -30.75), (9.3, -30.75), (9.3, -25.2), (11.3, -25.2)]
    cross += [(-x, -y) for x, y in cross]
    mass(m, cross, -.7, 22.5, 23.35, DECK)

    for k in (-1, 1):
        def side(x0, x1, y):
            """A wall facing the street (outer) or the court, in ring order."""
            return ((x0, y), (x1, y)) if y < 0 else ((x1, y), (x0, y))
        low = [(1.5, 2.4), (5.5, 2.3), (9.4, 2.0)]
        grid(m, *side(-34.15, -23.6, k*31.8), mirror((0, 1.5), (3.3, 1.5)), low, 3+k)
        grid(m, *side(-23.6, -9.3, k*30.65), mirror((0, 1.4), (2.8, 1.4), (5.6, 1.4)), low, 11+k)
        grid(m, *side(9.3, 21.6, k*30.65), mirror((1.5, 1.4), (4.5, 1.4)), low[1:], 19+k)
        grid(m, *side(21.6, 32.1, k*31.9), mirror((1.45, 1.4), (4, 1.4)), low[1:], 23+k)
        grid(m, *side(-9.3, 9.3, k*30.75), NARROW, BASE, 31+k)
        # Shoulders of the base above the wings.
        grid(m, *side(-11.3, -9.3, k*25.2), [(0, 1.1)], BASE[4:], 37+k)
        grid(m, *side(9.3, 11.3, k*25.2), [(0, 1.1)], BASE[4:], 41+k)
        for x, y0, y1, bays in ((11.3, 16.4, 25.2, mirror((1.6, 1.4))), (9.3, 25.2, 30.75, [(0, 1.4)])):
            y0, y1 = sorted((k*y0, k*y1))
            grid(m, (x, y0), (x, y1), bays, BASE[4:], 149+k)
            grid(m, (-x, y1), (-x, y0), bays, BASE[4:], 157+k)
        # West gable ends and the two wings that frame the entrance court.
        ends = sorted((k*15.7, k*31.8))
        grid(m, (-34.15, ends[1]), (-34.15, ends[0]), mirror((1.9, 1.5), (5.4, 1.5)), low, 43+k)
        court = ((-11.3, k*15.7), (-34.15, k*15.7)) if k < 0 else ((-34.15, k*15.7), (-11.3, k*15.7))
        grid(m, *court, mirror((1.7, 1.4), (5.1, 1.4), (8.5, 1.4)), low, 47+k)
        # 16th Street shops below two floors of paired windows.
        ends = sorted((k*11.7, k*31.9))
        shop = m.wall((32.1, ends[0]), (32.1, ends[1]))
        grid(m, (32.1, ends[0]), (32.1, ends[1]), mirror((1.2, 1.35), (3.6, 1.35), (6, 1.35), (8.4, 1.35)), low[1:], 53+k)
        deck = ((11.3, 11.7), (31.5, 11.7)) if k > 0 else ((31.5, -11.7), (11.3, -11.7))
        grid(m, *deck, mirror((1.5, 1.4), (4.6, 1.4), (7.7, 1.4)), [(6.6, 2.2), (9.6, 1.9)], 59+k)
        street = m.wall(*side(21.6, 32.1, k*31.9))
        for wall, spots, w in ((shop, (-7.2, -2.4, 2.4, 7.2), 3.7), (street, (-2.6, 2.6), 3.9)):
            for s in spots:
                q = wall.length/2+s
                if m.detail:
                    wall.panel(q, 0, w+.6, 4.35, STONE, .06)
                wall.panel(q, .45, w, 3.4, LIT if occupied(61+k, int(s), 2) else GLASS, .12)
                wall.box(q, 3.2, w, 1.05, .28, CANOPY, .55)
        # Townhouse doors, hoods and granite stoops on Vine and Wood.
        house = m.wall(*side(-23.6, -9.3, k*30.65))
        if m.detail:
            for s in (-4.2, 0, 4.2):
                q = house.length/2+s
                house.panel(q, .85, 1.9, 3.5, STONE, .16)
                house.panel(q, .9, 1.1, 2.6, "263039", .22)
                house.box(q, 4.25, 2.3, .5, .28, STONE, .3)
                for i in range(4):
                    house.box(q, -.65, 1.9, .42*(4-i), .38*(i+1), "a9a59b", .21*(4-i))
        # Limestone courses tie the wings together.
        for a, b, y in ((-34.15, -23.6, 31.8), (-23.6, -9.3, 30.65), (9.3, 21.6, 30.65), (21.6, 32.1, 31.9)):
            w = m.wall(*side(a, b, k*y))
            w.panel(w.length/2, 4.75, w.length, .4, STONE, .24)
            w.panel(w.length/2, 12.3, w.length, .35, STONE, .24)
        shop.panel(shop.length/2, 4.75, shop.length, .4, STONE, .24)
        shop.panel(shop.length/2, 12.3, shop.length, .35, STONE, .24)


def terrace(m):
    """Amenity deck over the shops, its bowed sunroom and the open colonnade on 16th."""
    m.box(20.5, 0, -.7, 22.6, 23.4, 6.15, BRICK, top=DECK, bottom=False)
    front = m.wall((31.8, -11.7), (31.8, 11.7))
    for s in (-8.7, -4.35, 0, 4.35, 8.7):
        q = front.length/2+s
        front.panel(q, .4, 3.5, 3.5, LIT if s in (-4.35, 8.7) else GLASS, .08)
        front.box(q, 3.2, 3.5, 1.05, .28, CANOPY, .55)
    front.panel(front.length/2, 4.7, front.length, .45, STONE, .1)
    m.box(31.45, 0, 5.45, .5, 23.3, .9, STONE, bottom=False)
    n = 11 if m.detail else 5
    for i in range(n):
        m.box(31.4, (i/(n-1)-.5)*22.6, 6.35, .42, .5, 1.85, STONE, top=False, bottom=False)
    m.box(31.4, 0, 8.2, .6, 23.3, .35, STONE)
    for k in (-1, 1):
        m.box(23, k*6.4, 5.45, 11.5, 2.6, .9, "8b7f6a", top="59613a", bottom=False)
    m.box(26.6, 0, 5.45, 2, 10, .9, "8b7f6a", top="59613a", bottom=False)
    m.box(19.5, 0, 5.47, 11, 9.6, .1, "7b5b41", bottom=False)
    if m.detail:
        for x, y in ((15.6, -2.9), (15.6, 2.9), (19, -3), (19, 3), (22.6, -2.9), (22.6, 2.9)):
            m.box(x, y, 5.55, 2, .85, .7, "45423d", bottom=False)
        m.box(19.4, 0, 5.55, 2.8, .9, .5, "d4cfc3", bottom=False)

    n = 10 if m.detail else 6
    arc = [(11.2+2.75*cos(pi*(i/n-.5)), 7.8*sin(pi*(i/n-.5))) for i in range(n+1)]
    m.prism(arc, 5.45, 13.1, STONE, ROOF)
    for i in range(n):
        w = m.wall(arc[i], arc[i+1])
        if i in (0, n-1) and m.detail:
            continue
        w.panel(w.length/2, 5.9, w.length*.82, 5.9, LIT if i in (3, 4) and m.detail or i == 2 and not m.detail else GLASS, .06)
        if m.detail:
            w.panel(w.length/2, 9.3, w.length*.82, .16, FRAME, .11)
            w.panel(w.length/2, 5.9, .13, 5.9, FRAME, .11)


def shaft(m):
    broad = [(11.3, -16.4), (11.3, 16.4), (-11.3, 16.4), (-11.3, -16.4)]
    mass(m, broad, 22.5, 99.7, 100.2, DECK, .5)

    # Recessed loggias step back beside the broad faces.
    notch = [(9.25, -21.9), (9.25, -20.9), (7.6, -20.9), (7.6, -17.4), (9.25, -17.4)]
    half = notch + [(x, -y) for x, y in notch[::-1]]
    ring = half + [(-x, -y) for x, y in half]
    m.sides(ring, 22.5, ring, 79.4, BRICK)
    slab = rectangle(0, 0, 18.5, 43.8)
    m.cap(slab[::-1], 79.4, SHADE)
    mass(m, slab, 79.4, 80.4, 80.85, DECK, .5)
    for kx in (-1, 1):
        for ky in (-1, 1):
            y = ky*19.15
            a, b = ((7.6, y-1.75), (7.6, y+1.75)) if kx > 0 else ((-7.6, y+1.75), (-7.6, y-1.75))
            back = m.wall(a, b)
            back.panel(1.75, 23.4, 3.1, 55.8, GLASS if m.detail else glass("5b676e"), .06)
            for j in range(18):
                z = 23.3+3.13*j
                if occupied(71+kx*2+ky, j, 5):
                    back.panel(1.75, z+.4, 2.7, 2.1, LIT, .16)
                if m.detail:
                    m.box(kx*8.45, y, z-.28, 1.6, 3.5, .28, TRIM)
                    back.panel(1.75, z+.95, 3.5, .12, DARK, 1.6)
                    back.panel(1.75, z+.12, 3.5, .8, clear_glass("8ba0a5"), 1.58)
                else:
                    back.panel(1.75, z-.28, 3.5, 1.05, TRIM, 1.62)
    mass(m, rectangle(0, 0, 14.9, 45), 22.5, 92.7, 93.3, DECK, .55)
    mass(m, rectangle(0, 0, 10.3, 44.9), 92.7, 99.6, 100.2, DECK, .55)
    m.box(0, 0, 99.6, 7.3, 37.8, 4.2, BRICK, top=STONE, bottom=False)

    for k in (-1, 1):
        a, b = ((11.3, -16.4), (11.3, 16.4)) if k > 0 else ((-11.3, 16.4), (-11.3, -16.4))
        face, mid = m.wall(a, b), 16.4
        grid(m, a, b, BROAD, SHAFT+UPPER+HIGH, 83+k)
        for s in (-5.35, 5.35):
            for j in (3, 7, 11, 15):
                balcony(face, mid+s, SHAFT[j][0]-.6, 4.1)
            # Tall metal bay near the top.
            face.panel(mid+s, 87.7, 3.3, 11.4, FRAME, .34)
            for j in range(4):
                face.panel(mid+s, 87.9+2.82*j, 2.9, 2.55, LIT if j == 1+(s > 0) else GLASS, .4)
            balcony(face, mid+s, 87.2, 4.4)
        for s in (-10.0, 10.0):
            balcony(face, mid+s, 90.4, 5)
        balcony(face, mid, 87.2, 2.4)
        # The three-storey metal bays over the base.
        for s in (-5.35, 0, 5.35):
            balcony(face, mid+s, 23.3, 4.2)
            if m.detail:
                for t in (-1.85, 1.85):
                    face.box(mid+s+t, 23.9, .22, .22, 9.6, FRAME, .12)
        if m.detail:
            face.panel(mid, 33.4, 32.8, .28, STONE, .13)

        a, b = ((-7.45, -22.5), (7.45, -22.5)) if k < 0 else ((7.45, 22.5), (-7.45, 22.5))
        grid(m, a, b, NARROW, SHAFT+UPPER, 91+k)
        end = m.wall(a, b)
        a, b = ((-5.15, -22.45), (5.15, -22.45)) if k < 0 else ((5.15, 22.45), (-5.15, 22.45))
        grid(m, a, b, mirror((0, 1.25), (2.9, 1.9)), HIGH, 97+k)
        balcony(end, 7.45, 33, 4.6)
        for z in (80.9, 87.2):
            balcony(end, 7.45, z, 5)
        for kx in (-1, 1):
            # Upper windows above the loggias, on the second and third tiers.
            y0, y1 = sorted((k*16.4, k*22.5))
            ab = ((kx*7.45, y0), (kx*7.45, y1))
            grid(m, *(ab if kx > 0 else ab[::-1]), mirror((0, 1.1), (1.8, 1.1)), UPPER, 101+k+3*kx)
            ab = ((kx*5.15, y0), (kx*5.15, y1))
            grid(m, *(ab if kx > 0 else ab[::-1]), mirror((0, 1.1), (1.8, 1.1)), HIGH, 107+k+3*kx)


def crown(m):
    core = rectangle(0, 0, 17.5, 32.8)
    mass(m, core, 99.7, 108.8, 113.5, "696a66", 1.1)
    for kx in (-1, 1):
        for ky in (-1, 1):
            ring = rectangle(kx*10.025, ky*11.4, 2.55, 10)
            m.prism(ring, 99.7, 105.5, BRICK, STONE)
            a, b = ((11.3, ky*11.4-5), (11.3, ky*11.4+5)) if kx > 0 else ((-11.3, ky*11.4+5), (-11.3, ky*11.4-5))
            grid(m, a, b, mirror((0, 2.1), (3.1, 2.1)), [(101.0, 2.1)], 113+kx+2*ky)
        a, b = ((8.75, -16.4), (8.75, 16.4)) if kx > 0 else ((-8.75, 16.4), (-8.75, -16.4))
        face = m.wall(a, b)
        # Brick piers and deep vertical slots give the parapet its comb.
        for i in range(6):
            louver(face, 16.4+(i-2.5)*2.1, 105.7, 1.15, 6.4, i in ((1, 4) if kx > 0 else (2, 3)))
        for i in range(7):
            face.box(16.4+(i-3)*2.1, 104.5, .62, .4, 8.6, BRICK, .2)
        for s in (-11.4, 11.4):
            louver(face, 16.4+s, 107.6, 1.3, 4.4, s*kx > 0)
        for s in (-4.2, 0, 4.2):
            window(face, 16.4+s, 100.7, 2.2, 2.1, s == 0)
            if not m.detail and s:
                face.panel(16.4+s, 100.7, 2.2, 2.1, FAR_GLASS, .1)
        a, b = ((-8.75, -16.4), (8.75, -16.4)) if kx < 0 else ((8.75, 16.4), (-8.75, 16.4))
        face = m.wall(a, b)
        for i in range(4):
            louver(face, 8.75+(i-1.5)*2.1, 105.7, 1.15, 6.4, i == 1)
        for i in range(5):
            face.box(8.75+(i-2)*2.1, 104.3, .62, .4, 8.8, BRICK, .2)
        for s in (-6.6, 6.6):
            louver(face, 8.75+s, 107.6, 1.2, 4.4, False)

    # Penthouse, chiller and cooling towers sit below or just above the brick crown.
    white = "e4e4df"
    m.box(3.6, .05, 108.8, 7, 18.9, 6.6, TRIM, top=white, bottom=False)
    m.box(.1, -6.9, 108.8, 9, 5.3, 7.8, TRIM, top=white, bottom=False)
    m.box(-5.75, -6.9, 108.8, 2.8, 5.2, 6.6, TRIM, top=white, bottom=False)
    m.box(0, -12.4, 108.8, 15.2, 5.6, 3.7, TRIM, top=DECK, bottom=False)
    steel = metal("b9bebd")
    m.box(-3.15, 1.25, 108.8, 4, 10.5, 3.1, steel, bottom=False)
    m.box(2.2, 12.7, 109.8, 8.7, 3, 4.4, steel)
    for x in (0, 4.4):
        m.column(x, 12.7, 114.2, 1.25, .35, DARK, 12 if m.detail else 6)
    m.box(-5.4, 10.6, 108.8, 1.7, 6.5, 2.6, steel, bottom=False)
    if m.detail:
        for i in range(4):
            for x in (-4.1, -2.2):
                m.column(x, -2.9+1.5*i, 111.9, .55, .2, DARK, 8)


def louver(face, s, z, w, h, on):
    face.panel(s, z, w, h, LIT if on else GLASS if face.model.detail else FAR_GLASS, .06)
    if face.model.detail:
        face.panel(s, z, .13, h, FRAME, .11)
        for i in range(1, 5):
            face.panel(s, z+h*i/5, w, .13, FRAME, .11)


def court(m):
    """The main door on the west, below a projecting limestone bay and glass canopy."""
    m.box(-11.6, 0, -.3, 1.8, 7.2, 9.2, STONE, bottom=False)
    face = m.wall((-12.5, 3.6), (-12.5, -3.6))
    face.panel(3.6, .4, 3.4, 3.7, LIT, .07)
    face.panel(3.6, 5.6, 3.4, 2.3, GLASS, .07)
    face.box(3.6, 4.55, 6, 3.2, .16, standing_seam("7fa9a3"), 1.6)
    m.light(-14.2, 0, 3.6, 7, "ffd39a")
    wall = m.wall((-11.3, 15.7), (-11.3, -15.7))
    for k in (-1, 1):
        for s, w in ((5.6, 1.5), (8.1, 1.5), (12, 3)):
            for j, (z, h) in enumerate(BASE):
                window(wall, 15.7+k*s, z, w, h, occupied(127+k, int(s), j))
            if not m.detail:
                wall.panel(15.7+k*s, 1.3, w, 19.8, FAR_GLASS, .1)
    if not m.detail:
        for (z, h), (up, _) in zip(BASE, BASE[1:]):
            for k in (-1, 1):
                wall.panel(15.7+k*9.2, z+h, 8.8, up-z-h, BRICK, .2)
    for j, (z, h) in enumerate(BASE[3:]):
        for s in (-2, 0, 2):
            window(wall, 15.7+s, z, 1.4, h, occupied(131, int(s), j))
            if not m.detail:
                wall.panel(15.7+s, z, 1.4, h, FAR_GLASS, .1)
    if m.detail:
        for k in (-1, 1):
            m.light(-13, k*5, 3, 4, "ffcf94")
            wall.box(15.7+k*4.35, 2.6, .35, .4, 1.5, DARK, .3)
    east = [(11.3, -7.8), (11.3, -11.7)], [(11.3, 7.8), (11.3, 11.7)]
    for i, (p, q) in enumerate(east):
        grid(m, *sorted((p, q), key=lambda v: v[1]), [(0, 2)], [(6.6, 3), (10.4, 2)], 137+i)
    grid(m, (11.3, -15.8), (11.3, 15.8), BROAD, BASE[4:], 139)
    for x, y, h in ((-25.9, 9.5, 5.6), (-20.9, 8.6, 7), (-30.4, -9.4, 6.6), (-25.4, -9.9, 5.4), (-20.6, -8.5, 6.2)):
        m.tree(x, y, .3, h, "Betula nigra")


def build(m):
    podium(m)
    terrace(m)
    shaft(m)
    crown(m)
    court(m)
