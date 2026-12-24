"""Trump Palace on Third Avenue. Local axes follow the Manhattan block."""
from art import ashlar, brick, glass, metal, rectangle, window

PLACE = dict(name="Trump Palace", at=[-73.9617619, 40.7672886], angle=-29,
             group="building", view=[-10.6, 13.5, 93, 17.42, 60, 81],
             detail=95, replace=[[-6.2, 13, 9, 9]])

clay = brick("c79778")
trim = ashlar("efd3af")
deck = metal("93877c")
blue = glass("526776")
bronze = metal("655049")
light = window("818586")
cx, cy = -10.6, 13.5


def stepped(x, y, shoulder, cheek, nose):
    # Mirror a quadrant of the indented plan, starting at the east bay.
    q = [(x, 2), (shoulder, 2), (shoulder, 5), (cheek, 5),
         (cheek, y-1.7), (nose, y-1.7), (nose, y)]
    half = q + [(-u, v) for u, v in reversed(q)]
    return [(cx+u, cy+v) for u, v in half + [(u, -v) for u, v in reversed(half)]]


def rooms(m, wall, face, base, top, floors, balcony=False):
    length = wall.length
    if length < 2.2:
        return
    n = max(1, round(length/3.35))
    bay, pitch = length/n, (top-base)/floors
    for j in range(n):
        s = (j+.5)*bay
        if not m.detail:
            wall.panel(s, base+.5, bay*.72, top-base-1, blue, .08)
        for k in range(floors):
            z = base + k*pitch
            occupied = (17*k + 7*j + 11*face + k*k*3 + j*k + int(base)) % 29 < 5
            if m.detail or occupied:
                wall.panel(s, z+.63, bay-.46, pitch-.99,
                           light if occupied else blue, .11)
            if m.detail:
                wall.panel(s-.18*bay, z+.63, .09, pitch-.99, bronze, .18)
        if m.detail and j:
            wall.panel(s-bay/2, base, .15, top-base, trim, .1)
    if balcony and m.detail:
        for k in range(floors):
            z = base + k*pitch
            wall.box(length/2, z+.05, min(4.2, length-.15), 1.46, .28, trim, .68)
            wall.panel(length/2, z+.28, min(4.1, length-.25), .78, metal("ad9983"), 1.36)
            wall.panel(length/2, z+1.06, min(4.2, length-.15), .14, trim, 1.4)


def build(m):
    # The long retail arm runs south to 68th, leaving the court open.
    base = [(-31.3,-29), (-21.5,-29), (-21.5,-.6), (6,-.6),
            (6,10), (31.8,10), (31.8,31.6), (-31.3,31.6)]
    m.prism(base, 0, 9, ashlar("b38970"), deck)
    for i, w in enumerate(m.walls(base)):
        count = max(1, round(w.length/4))
        w.row(count, .5, 5.6, w.length/count-.55, blue, out=.11)
        if m.detail:
            w.panel(w.length/2, 6.2, w.length, .4, bronze, .12)
            w.row(count, 7, 1.2, w.length/count-.6, bronze, out=.11)
    m.box(-10, 4.7, 4.6, 10, 5, .54, bronze)
    for x in (-14, -6):
        m.box(x, 6.2, 0, .46, .46, 4.6, trim)
    m.box(-26.4, -20, 9, 7, 10, 2.9, deck)

    wing = [(6,10), (31.7,10), (31.7,31.5), (6,31.5)]
    m.prism(wing, 9, 18.4, clay, deck)
    for i, w in enumerate(m.walls(wing)[:3]):
        rooms(m, w, i, 9, 18.4, 3)
    m.box(19, 19, 18.4, 24, 12, 3.1, clay, top=deck, bottom=False)
    m.box(13, 21, 21.5, 14, 7, 3.7, clay, top=deck, bottom=False)

    tiers = [
        (25, 5, stepped(18.8, 14.3, 16.6, 15.3, 8.2)),
        (56, 10, stepped(16.4, 12, 14.7, 12, 8.2)),
        (107.4, 16, stepped(14.6, 12, 13, 12, 8.2)),
        (114, 2, stepped(14.6, 12, 13, 10.4, 7.6)),
        (142, 9, stepped(12.8, 10.5, 11.4, 10.4, 7.6)),
        (149, 2, stepped(12.8, 10.5, 11.4, 8.7, 5)),
        (169, 6, stepped(12.7, 10.3, 11.4, 8.6, 5)),
        (175.3, 2, stepped(12.7, 10.3, 11.4, 6, 4.5)),
        (179.5, 1, stepped(9.6, 7.6, 8.7, 6, 4.5)),
    ]
    # The east side meets the lower residential wing.
    podium = tiers[0][2]
    podium[:] = [(min(x, 5.9 if abs(y-cy) == 2 and x > 7 else 5.4), y)
                 for x, y in podium]
    z = 9
    for top, floors, ring in tiers:
        m.prism(ring, z, top-.33, clay, False)
        m.prism(ring, top-.33, top, trim, deck)
        for i, w in enumerate(m.walls(ring)):
            rooms(m, w, i, z, top-.33, floors, i in (6, 13, 20, 27) and top < 175)
        z = top

    # Recessed mechanical screen and castellated masonry parapet.
    m.box(cx, cy, z, 16.4, 9, 7.8, clay, top=deck)
    m.box(cx, cy, 187.3, 13.6, 6, 3.4, bronze, top=deck, bottom=False)
    for w in m.walls(rectangle(cx, cy, 16.4, 9)):
        n = round(w.length/2.4)
        for j in range(n):
            s = (j+.5)*w.length/n
            h = 11.2 if j in (0, n-1) else 8.6
            w.box(s, z, 1.04, .64, h, trim, .22)
            w.panel(s, z+1, .48, h-1.6, clay, .6)
            if j:
                w.panel(s-w.length/(2*n), z+.6, .79, 6.9, bronze, .1)
