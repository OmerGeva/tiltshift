"""SLS Lux Brickell, 801 South Miami Avenue, Miami."""
from math import atan2, cos, hypot, pi, sin, tau
from art import circle, glass, metal, pavers, turf, warm, water

# Podium outline, counterclockwise. The stepped east side follows the seam
# with the separate office tower at 830 Brickell Plaza.
FOOT = [(-8.3, 21.9), (-5.5, -43.4), (-4.2, -47.4), (-.6, -49.6), (34.6, -48.6), (34.6, -5.6),
        (48.6, -5.6), (48.6, 9.8), (54.2, 9.8), (54.2, 35.3), (-1.8, 33.6), (-5.4, 32.1),
        (-6.8, 28.6), (-6.65, 21.9)]
LOT = [(-9.3, 22.8), (-6.5, -43.7), (-5, -48.1), (-.9, -50.6), (34.9, -49.6), (34.9, -5.9),
       (48.9, -5.9), (48.9, 9.5), (54.5, 9.5), (54.5, 36.3), (-2, 34.6), (-6.2, 32.8), (-7.8, 28.8),
       (-7.7, 22.9)]

PLACE = dict(name="SLS Lux Brickell", at=[-80.1931, 25.766], group="building", angle=0,
             view=[17, 4, 88, 17.05, 60, 38], detail=62, anchor=[17, 15, 199],
             replace=[FOOT], lot=dict(ground=LOT, surface="plaza"))

DECK, SOFFIT, SKY = 36.6, 46.4, 189.1
HOTEL = [8.9, 12.6, 16.4, 20.4, 24.1, 27.9, 31.6]
FLOORS = [SOFFIT+i*2.943 for i in range(36)]+[149.4+i*3.25 for i in range(1, 9)]+[179.4, 183.1]

# Corners where the straight balcony edges would meet, from southwest.
TOWER = [(-5.45, -11.72), (36.8, 3.95), (42.4, 35.1), (-7.07, 33.5)]
BENDS = [7, 5, 4.7, 5.6]

WHITE = "eeece5"
SHADE = "d5d5d0"
STONE = pavers("ddd6c8")
GLASS = glass("344651")
DARK = glass("27343d")
RAIL = glass("66818e")
GLINT = glass("9fc3d3")
FRAME = metal("6d767b")
PLANT = metal("aeb4b5")
LOUVRE = metal("4c555a")
WOOD = "9a5a35"
HEDGE = "557b47"
ROOMS = [warm("7d7565"), warm("6f7070"), warm("8a7a62")]


def rounded(corners, radii, n, inset=0):
    """Offset a convex outline, then turn each corner through n steps."""
    lines = []
    for (ax, ay), (bx, by) in zip(corners, corners[1:]+corners[:1]):
        d = hypot(bx-ax, by-ay)
        ux, uy = (bx-ax)/d, (by-ay)/d
        lines.append((ax-uy*inset, ay+ux*inset, ux, uy))
    out = []
    for i, r in enumerate(radii):
        (px, py, ux, uy), (qx, qy, vx, vy) = lines[i-1], lines[i]
        turn = ux*vy-uy*vx
        t = ((qx-px)*vy-(qy-py)*vx)/turn
        x, y, r = px+ux*t, py+uy*t, max(.4, r-inset)
        sweep = atan2(turn, ux*vx+uy*vy)
        back = r*abs(sin(sweep)/(1+cos(sweep)))
        cx, cy, a = x-ux*back-uy*r, y-uy*back+ux*r, atan2(-ux, uy)
        out += [(cx+r*cos(a+sweep*k/n), cy+r*sin(a+sweep*k/n)) for k in range(n+1)]
    return out


def rooms(m, ring, levels, height, seed, odds, spacing=4.6):
    """A fixed scatter of occupied rooms. The same bays light at both scales."""
    for j, w in enumerate(m.walls(ring)):
        if w.length < 7:
            continue
        n = round(w.length/spacing)
        step = w.length/n
        for f, z in enumerate(levels):
            for k in range(n):
                h = (f*73856093 ^ (k+j*17+seed)*19349663) % 1009
                if h % 100 < odds:
                    wide = step*(.42 if h % 3 else .72)
                    w.panel((k+.5)*step, z+.3, wide, height, ROOMS[h % 3], .05)


def slab(m, ring, z, low, high, tint=WHITE):
    m.prism(ring, z-low, z+high, tint, cap=SHADE if m.detail else False, bottom=m.detail)


def tower(m):
    n = 5 if m.detail else 3
    edge = rounded(TOWER, BENDS, n)
    depth = 1.25 if m.detail else .5
    inner = rounded(TOWER, BENDS, n, depth)
    m.prism(inner, SOFFIT, SKY, GLASS, cap=False)
    m.prism(edge, SOFFIT-1.05, SOFFIT+.3, WHITE, cap=SHADE, bottom=True)
    for z in FLOORS[1:]:
        # The distant slabs stand in for the lit soffits and floors as well.
        slab(m, edge, z, .62 if m.detail else .72, .3 if m.detail else .5)
    rooms(m, inner, FLOORS[:-1], 1.95, 3, 17)
    # Party screens run through the stack. Where the balcony line steps, a
    # small glass return climbs each face in repeated shallow arcs.
    for j, w in enumerate(m.walls(edge)):
        if w.length < 9:
            continue
        for k in range(1, 5 if w.length > 32 else 4):
            s = w.length*k/(5 if w.length > 32 else 4)
            if m.detail:
                x, y = w.xy(s, -.75)
                m.box(x, y, SOFFIT, .16, 1.15, SKY-SOFFIT-6, FRAME, w.angle, top=False, bottom=False)
        for f, z in enumerate(FLOORS[1:-1]):
            t = ((f+j*3) % 9+.5)/9
            s = w.length*(.1+.84*(1-t)**.62)
            w.panel(s, z+.3, 1.5, 1.05, GLINT, .02)
    # Residences step down to the garden behind the open colonnade.
    low = [(6.7, -5.95), (37.0, 5.3), (41.0, 33.6), (6.7, 32.6)]
    m.prism(low, DECK, SOFFIT-1, GLASS, cap=False)
    m.quad((6.6, 31.8, DECK), (6.6, -5.1, DECK), (6.6, -5.1, SOFFIT-1), (6.6, 31.8, SOFFIT-1), "cfc8b9")
    if m.detail:
        for i in range(12):
            m.box(6.52, 12+i*.95, DECK, .1, .36, 8.6, "a39c90", bottom=False)
        for y, d in ((-1.5, 5.6), (27.6, 5.6)):
            m.box(6.42, y, DECK, .3, d, 8.6, HEDGE, bottom=False)
    for z in (39.9, 43.4):
        ring = [(6.9, -6.95), (36.2, 3.85), (38.0, 6.9), (42.0, 30.6), (40.4, 34.4), (6.9, 33.9)]
        slab(m, ring, z, .45, .3)
    rooms(m, low[:3]+[(6.7, 32.6)], (DECK+.2, 39.9, 43), 1.9, 40, 18)
    posts = [(-4.5, 28.6), (-4.25, 21.5), (-4.0, 14.4), (-3.75, 7.3), (-3.5, .2), (.6, -6.1), (3.4, 31.3), (3.2, 2.6)]
    for x, y in posts:
        m.column(x, y, DECK, .82, SOFFIT-1-DECK, WHITE, 12 if m.detail else 5, cap=False)
    for y in (4, 14, 24):
        m.light(1.5, y, 41.5, 7, "ffd9a0")


def penthouse(m):
    n = 6 if m.detail else 3
    edge = rounded(TOWER, [11, 8, 9.6, 9], n)
    m.prism(edge, SKY-.95, SKY+.12, WHITE, cap=STONE, bottom=m.detail)
    m.sides(edge, SKY+.12, edge, SKY+1.2, RAIL)
    ledge = rounded([(-1.2, 1.9), (18, 3.4), (35.4, 10.6), (34.8, 32.4), (-1.1, 31.9)], [8, 6, 6, 9, 8], n)
    m.prism(ledge, SKY+.1, 192.0, GLASS, cap=False)
    m.prism(ledge, 192.0, 192.55, WHITE, cap=SHADE)
    # Plant is held inside an open oval screen, visible from above.
    screen = rounded([(3.1, 6.3), (19, 7.3), (33.7, 11.5), (32.9, 32.4), (3.1, 31.7)], [5, 5, 5, 8, 4.6], n)
    m.sides(screen, 192.5, screen, 196.5, WHITE)
    inside = rounded([(3.1, 6.3), (19, 7.3), (33.7, 11.5), (32.9, 32.4), (3.1, 31.7)], [5, 5, 5, 8, 4.6], n, .35)
    m.sides(inside[::-1], 192.5, inside[::-1], 196.5, SHADE)
    for (a, b), (c, d) in zip(zip(screen, screen[1:]+screen[:1]), zip(inside, inside[1:]+inside[:1])):
        m.quad((*a, 196.5), (*b, 196.5), (*d, 196.5), (*c, 196.5), WHITE)
    for x, y, w, d, top, tint in ((6.6, 25.4, 5.8, 9.8, 195.6, SHADE), (6.8, 15.6, 6.4, 4.1, 197.0, WHITE),
                                  (16.3, 15.6, 12.6, 4.1, 198.5, WHITE), (27.8, 15.9, 9.6, 3.6, 195.7, WHITE),
                                  (14.6, 19.2, 3.1, 3.0, 198.2, SHADE), (14, 9.7, 8.6, 3.1, 195.6, SHADE),
                                  (14.1, 27.9, 7.2, 5.6, 196.1, LOUVRE), (19.7, 27.9, 3.2, 5.6, 196.6, LOUVRE)):
        m.box(x, y, 192.5, w, d, top-192.5, tint, bottom=False)
    fans = [(12.35, 27.9, 1.5, 196.1), (15.85, 27.9, 1.5, 196.1)]
    if m.detail:
        fans += [(19.7+a, 27.9+b, .68, 196.6) for a in (-.78, .78) for b in (-1.35, 1.35)]
    for x, y, r, z in fans:
        m.column(x, y, z, r, .55, PLANT, 14 if m.detail else 5, cap=DARK)
        if m.detail:
            for k in range(3):
                a = tau*k/3+.3
                m.box(x+r*.42*cos(a), y+r*.42*sin(a), z+.57, r*.8, .24, .05, PLANT, a, bottom=False)
    if m.detail:
        for i in range(4):
            m.box(24.6+i*2.1, 13, 192.5, 1.4, 1.2, 1.7, PLANT, bottom=False)
            m.box(9+i*3.1, 12.2, 192.5, 2, 1.1, 2.4, PLANT, bottom=False)
    # South, west and northeast rooftop pools.
    south = [(1.2, 1.0), (1.4, -2.4), (4.2, -4.0), (17.8, .9), (17.8, 2.9), (8, 1.0)]
    west = [(-3.2, 28), (-3.2, 21), (-1.7, 21), (-1.7, 28)]
    north = [(36.2, 28.8), (35.7, 23.2), (37.6, 23), (38.9, 26), (38.6, 28.8)]
    for ring in (south, west, north):
        m.prism(ring, SKY+.1, SKY+.34, WHITE, cap=water("55bcc8"))
    for x, y, h in ((27.5, 5.6, 7.4), (31, 6.6, 8.2), (34, 9.2, 7.6), (-1.9, 12.8, 5.6), (.8, 7.6, 6.2)):
        m.tree(x, y, SKY+.1, h, "palm")
    m.light(9, -1, SKY+1, 7, "8fe0e6")


def podium(m):
    n = 5 if m.detail else 2
    bend = rounded([(-8.3, 21.9), (-5.35, -49.85), (34.6, -48.6), (34.6, 21.9)], [.4, 6.2, .4, .4], n)
    bend = [p for p in bend if p[1] < 21 and not (p[0] > 30 and p[1] > -40)]
    west = [(-8.3, 21.9)]+bend[:]
    garage = west+[(34.6, -5.6), (48.6, -5.6), (48.6, 9.8), (54.2, 9.8), (54.2, 35.3), (41, 34.95), (41, 21.9)]
    m.prism(garage, 0, DECK, "b9bdbc", cap=STONE)
    # Plain aluminium courses replace the painted mural, which is left out.
    tones = ["d9d8d1", "aab2b5", "c8cac6", "8f9ba1"]
    faces = [w for w in m.walls(garage)[:len(west)]]
    faces = [w for w in faces if w.xy(w.length/2)[1] < 21]+[m.wall((54.2, 35.3), (41, 34.95))]
    for w in faces:
        if w.length < .7:
            continue
        for i in range(17):
            z = 8.2+i*1.66
            w.panel(w.length/2, z, w.length+.1, 1.36, tones[(i*3+i//4) % 4], .06)
        w.panel(w.length/2, DECK-.05, w.length, 1.15, RAIL, .06)
    street, south = faces[0], next(w for w in faces if w.length > 30 and abs(w.sn) < .2)
    for w in (street, south):
        # Street level is glass between piers. The two service bays stay dark.
        count = round(w.length/6.2)
        step = w.length/count
        for k in range(count):
            s = (k+.5)*step
            w.panel(s, .3, step-1.1, 6.7, DARK, .1)
            if (k*5+2) % 7 < 3:
                w.panel(s, .5, step-2.4, 3.1, ROOMS[k % 3], .16)
            if m.detail:
                w.panel(s, 5.6, step-1.1, .16, FRAME, .17)
                w.panel(s, 3.7, step-1.1, .12, FRAME, .17)
                w.panel(s, .3, .12, 6.7, FRAME, .17)
        w.box(w.length/2, 7.15, w.length-.6, .9, .62, WHITE, .3)
    if m.detail:
        for k in range(8):
            street.panel(25+(k % 2)*1.1+k*.35, 10.1+k*3.1, 1.7, 1.45, LOUVRE, .14)
            south.panel(23-(k % 2)*.9, 10.1+k*3.1, 1.5, 1.45, LOUVRE, .14)
    street.box(33, 5.5, 12, 1.6, .5, WHITE, .75)
    for s in (12, 33, 50):
        m.light(*street.xy(s, 1), 3.2, 7, "ffd49a")
    m.light(*south.xy(18, 1), 3.2, 7, "ffd49a")


def hotel(m):
    """Curved corner suites and the balcony stack above Southeast 8th Street."""
    n = 5 if m.detail else 3
    outer = rounded([(-6.6, 21.9), (41, 21.9), (41, 34.95), (-7.0, 33.45)], [.4, .4, .4, 5.6], n)
    glassy = rounded([(-6.6, 21.9), (41, 21.9), (41, 34.95), (-7.0, 33.45)], [.4, .4, .4, 5.6], n, 1.2 if m.detail else .5)
    m.prism(glassy, 0, DECK, GLASS, cap=False)
    for z in HOTEL:
        slab(m, outer, z, .5, .32)
    m.prism(outer, DECK-.75, DECK+.02, WHITE, cap=STONE, bottom=m.detail)
    m.sides(outer, DECK+.02, outer, DECK+1.1, RAIL)
    walls = m.walls(glassy)
    long = max((w for w in walls if w.xy(1)[1] > 30), key=lambda w: w.length)
    for f, z in enumerate(HOTEL):
        for k in range(9):
            h = (f*73856093 ^ (k+7)*19349663) % 997
            if h % 100 < 22:
                long.panel((k+.5)*long.length/9, z+.4, 2.3 if h % 3 else 3.4, 2.4, ROOMS[h % 3], .05)
    if m.detail:
        for k in range(1, 9):
            x, y = long.xy(k*long.length/9, .58)
            m.box(x, y, HOTEL[0], .18, 1.0, DECK-HOTEL[0]-.8, FRAME, long.angle, top=False, bottom=False)
    for k in range(8):
        x, y = long.xy(1.2+k*(long.length-2.4)/7, .6)
        m.box(x, y, 0, .95, .95, 8.5, SHADE, long.angle, top=False, bottom=False)
        if k % 3 == 1:
            long.panel(1.2+(k+.5)*(long.length-2.4)/7, .4, 3.4, 3.3, ROOMS[k % 3], .05)
    for s in (6, 24, 40):
        m.light(*long.xy(s, 1.5), 3.4, 7, "ffd49a")


def garden(m):
    z = DECK
    for x, y, w, d in ((3, -36.85, 5.2, 19.5), (2.4, -16.6, 5, 14)):
        m.box(x, y, z, w+1, d+1, .16, WHITE, bottom=False)
        m.box(x, y, z+.16, w, d, .06, water("45b7c4"), bottom=False)
    # One regulation court within the enclosed sports deck.
    m.box(24.7, -24.6, z, 18.2, 35.6, .1, "4a7c68", bottom=False)
    m.box(24.7, -24.6, z+.1, 10.97, 23.77, .06, "6474ae", bottom=False)
    if m.detail:
        for x, y, w, d in ((19.3, -24.6, .16, 23.8), (30.1, -24.6, .16, 23.8), (24.7, -36.4, 11, .16),
                           (24.7, -12.8, 11, .16), (24.7, -31, 8.2, .16), (24.7, -18.2, 8.2, .16), (24.7, -24.6, .16, 12.8)):
            m.box(x, y, z+.16, w, d, .04, "e8ebe8", bottom=False)
        m.box(24.7, -24.6, z+.16, 12, .1, 1.0, FRAME, bottom=False)
    m.box(13.4, -25, z, 2, 36, 2.6, HEDGE, bottom=False)
    for i in range(6):
        for x in (-4.1, 10.7):
            y = -44+i*5.7+(1.6 if i > 2 else 0)
            m.box(x, y, z, 2.1, 2.7, 2.7, WOOD, top="e9e2d5", bottom=False)
            if m.detail:
                side = 1 if x < 0 else -1
                m.box(x+side*1.02, y, z+.2, .12, 1.9, 2, "f0ebdf", bottom=False)
                for t in (-.7, .7):
                    m.box(x+side*2.5, y+t, z+.1, 1.7, .7, .34, "f4f1e9", bottom=False)
    for x, y in [(-2.3, y) for y in (-46, -41, -29.5, -23, -17, -12)]+[(7.7, y) for y in (-40.5, -35, -29, -22.5, -17, -12)]:
        if m.detail:
            m.box(x, y, z, 1.7, 1.7, .75, STONE, bottom=False)
        m.tree(x, y, z+.1, 7.9, "palm")
    # Landscaped terraces and stair heads along the eastern seam.
    m.box(51.2, 14.6, z, 5.9, 9.2, 5.4, SHADE, top=WHITE, bottom=False)
    for x, y, w, d in ((44.4, 0, 7.8, 10), (46.6, 24, 3.6, 17), (51.7, 27.5, 3.8, 13)):
        m.box(x, y, z, w, d, .8, STONE, top=turf("6f9552"), bottom=False)
    for i, (x, y) in enumerate(((42.5, 3), (45.7, -2.4), (46.8, 3.2), (46.6, 18), (46.8, 25), (46.6, 31), (51.8, 24), (51.6, 31))):
        m.tree(x, y, z+.7, 2.7+i % 3*.6, "")
    m.light(3, -37, z+1, 9, "7edbe2")
    m.light(3, -16, z+1, 7, "7edbe2")


def build(m):
    podium(m)
    hotel(m)
    garden(m)
    tower(m)
    penthouse(m)
