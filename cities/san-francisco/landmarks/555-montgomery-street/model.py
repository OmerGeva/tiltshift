"""555 Montgomery Street and the brick Subtreasury front built into its south side.

Local metres. +X runs along Clay Street towards Montgomery, +Y towards Clay.
Zero is the mean street level, about 6.3 m NAVD88. See source.json.
"""
from art import ashlar, brick, edges, glass, metal, rectangle, window

PLACE = {
    'name': '555 Montgomery Street',
    'at': [-122.4034342, 37.7944122],
    'angle': 9.5,
    'group': 'building',
    'order': 90,
    'view': [0, 0, 40, 18.0, 50, 250],
    'detail': 60,
    'replace': [[[-19.4, -14.5], [19.4, -14.5], [19.4, 17.0], [-19.4, 17.0]]],
    'clear': [[0, 0, 39.9, 32.8], [1.4, -18.5, 36.8, 4.4]],   # lamps caught inside the walls
}

W, D = 39.9, 32.6           # footprint
BAY = 3.85                  # window spacing on all four sides
FLOOR, SILL, ROWS = 4.0, 14.4, 14
BASE = 12.7                 # head of the tall banking hall openings
# Depth, terrace level and parapet of each step, from the laser survey.
TIERS = [(D, 76.5, 77.6), (24.7, 81.2, 82.3), (16.7, 85.9, 87.0)]

STONE = ashlar('d0b6a6')
TRIM = 'b59f94'
DECK = 'a9a49c'
FRAME = '743f39'
BRONZE = '40352f'
PANE = ('54788c', '5d8296', '4c6e82')


def noise(*k):
    n = 17
    for v in k:
        n = (n*31 + v*101 + 7) % 10007
    return (n*n*13 + n*7) % 1009 / 1009


def parapet(m, w, d, z, top):
    """An upstand with an inner face, so the terraces read as sunken trays."""
    outer, inner = rectangle(0, 0, w, d), rectangle(0, 0, w-1.3, d-1.3)
    m.cap(outer, top, 'c9b9ae', [inner[::-1]])
    m.sides(inner[::-1], z, inner[::-1], top, TRIM)
    m.cap(inner, z, DECK)


def offices(m, wall, face, count):
    for row in range(ROWS):
        z = SILL + row*FLOOR
        for i in range(count):
            s = wall.length/2 + (i-(count-1)/2)*BAY
            r = noise(face, row, i)
            # Tenants tend to light neighbouring rooms together.
            on = r < (.42 if noise(face, row, i//3, 5) < .3 else .1)
            c = PANE[int(r*97) % 3]
            if m.detail:
                wall.panel(s, z-.13, 2.5, 2.8, FRAME, .04)
                wall.panel(s, z+2.88, 2.75, .8, TRIM, .04)
            if on and r*53 % 1 < .45:       # blind half drawn
                wall.panel(s, z, 2.26, 1.3, window('75746a'), .09)
                wall.panel(s, z+1.3, 2.26, 1.25, glass(c), .09)
            else:
                wall.panel(s, z, 2.26, 2.55, window(c) if on else glass(c), .09)


def lattice(m, wall, s, z, w, h, out):
    """Paired diagonal bars in front of the hall glazing."""
    step = 1.72 if m.detail else 3.44
    pairs = (-.17, .17) if m.detail else (0,)
    t = .075 if m.detail else .13
    k = -h
    while k < w:
        for shift in pairs:
            a = k + shift
            lo, hi = max(0, -a), min(h, w-a)
            if hi-lo > .4:
                for flip in (0, 1):
                    def p(y, e):
                        x = min(w, max(0, a+y+e))
                        return wall.pt(s + (w/2-x if flip else x-w/2), z+y, out+.03*flip)
                    q = [p(lo, -t), p(lo, t), p(hi, t), p(hi, -t)]
                    m.quad(*(q[::-1] if flip else q), BRONZE)
        k += step


def hall(m, wall, face, i, s, w):
    """Grille bay. The hall behind glows in a few separate panels."""
    z, h = 3.7, BASE-3.7
    cols, rows = 3, 4
    for a in range(cols):
        for b in range(rows):
            on = noise(face, i, a, b, 3) < .4
            c = '705f49' if on else '3f4648'
            wall.panel(s+(a-1)*w/cols, z+b*h/rows, w/cols-.12, h/rows-.12,
                       window(c) if on else glass(c), -.6)
    lattice(m, wall, s, z, w, h, -.54)


def base(m, wall, face, bays):
    pitch, w = 2*BAY, 5.2
    mid = wall.length/2
    centres = [mid+(i-(bays-1)/2)*pitch for i in range(bays)]
    bounds = [0] + [c+e for c in centres for e in (-w/2, w/2)] + [wall.length]
    for a, b in zip(bounds[::2], bounds[1::2]):
        wall.box((a+b)/2, -3, b-a, .7, BASE+3, STONE, out=-.35, top=False)
    for i, s in enumerate(centres):
        ledge = lambda: wall.box(s, 3.05, w, .7, .65, STONE, out=-.35)
        if face == 1:                       # Montgomery Street
            hall(m, wall, face, i, s, w)
            ledge()
            for a in (-1, 0, 1):
                shop = window('6c7a78') if (i+a) % 3 == 0 else glass('4b5a60')
                wall.panel(s+a*1.7, -.8, 1.58, 3.75, shop, -.6)
        elif face == 2 and i < 2:           # Clay Street, banking hall
            hall(m, wall, face, i, s, w)
            wall.box(s, -3, w, .7, 6.7, STONE, out=-.35)
        elif face == 2:                     # Clay Street, service bays
            for a in (-1, 1):
                wall.panel(s+a*1.3, 9.4, 2.2, 3.1, '4a4542', -.6)
            wall.box(s, 4.2, w, .7, 5, STONE, out=-.35)
            wall.panel(s, -.5, w-.2, 4.6, '4b4643', -.6)
        elif face == 0 and i >= 3:          # Commercial Street, east end
            for a in (-1, 0, 1):
                wall.panel(s+a*1.7, .3, 1.58, BASE-.5, glass('34444d'), -.6)
        elif face == 0:                     # hall windows above the old front
            wall.panel(s, 7.4, w-.2, BASE-7.6, glass('3a4b54'), -.6)
        else:                               # party wall
            wall.box(s, -3, w, .7, BASE+3, STONE, out=-.35, top=False)


def subtreasury(m):
    """The surviving single-storey brick front, one bay deep."""
    x0, x1, front, top = -17.0, 3.2, -20.6, 7.1
    red, sand, dark = brick('8f4b3b'), 'b9ad99', '46302a'
    x, w, back = (x0+x1)/2, x1-x0, -D/2+.05
    m.box(x, (front+back)/2, -1.5, w, back-front, 7.2, red, top=False, bottom=False)
    m.box(x, (front+back)/2-.08, 5.7, w+.2, back-front+.15, .75, sand)
    m.box(x, (front+back)/2-.2, 6.45, w+.6, back-front+.4, .35, 'cbbfaa')
    m.box(x, (front+back)/2, 6.8, w-.1, back-front-.1, .3, red, top=DECK)
    wall = m.wall((x0, front), (x1, front))
    wall.box(w/2, -1.5, w+.1, .3, 2.3, sand, out=.05)
    # Doors in the end bays, sash windows and brown pilasters between.
    for i, s in enumerate((2.5, 5.9, 8.4, 10.9, 13.4, 15.9)):
        door = i in (0, 2, 5)
        wide = 2.3 if i in (0, 5) else 1.8
        z = .7 if door else 1.7
        wall.panel(s, z, wide, 5.4-z, dark, .22)
        wall.panel(s, z+1.1 if door else z+.2, wide-.5, 3.4 if door else 3.2,
                   window('8c8672') if i in (0, 3) else glass('6f7774'), .27)
        if m.detail:
            wall.panel(s, 3.9, wide, .16, dark, .31)
            wall.panel(s, z+.2, .12, 5-z, dark, .31)
            if not door:
                wall.box(s, .75, wide, .5, .5, '6e6a4f', out=.35, top='66803f')
            else:
                wall.box(s, -.6, wide+.4, .9, 1.2, sand, out=.45)
    for s in (4.4, 7.15, 9.65, 12.15, 14.65, 17.4):
        end = s in (4.4, 17.4)
        wall.box(s, .8, .75 if end else .4, .3, 4.9, red if end else '5d3d33', out=.15)
        if m.detail:
            wall.box(s, 5.15, .95 if end else .6, .4, .55, 'c8bca7', out=.2)


def forecourt(m):
    """The raised court beside the old front."""
    m.box(11.55, -18.4, -2.5, 16.5, 4.4, 4.2, STONE, top='a39b92', bottom=False)
    wall = m.wall((3.3, -20.6), (19.8, -20.6))
    wall.box(8.25, 1.7, 16.5, .35, .7, STONE, out=-.2)
    if m.detail:
        for i in range(5):
            wall.box(1.9+i*3.18, 1.7, 2.3, .8, .85, '77706a', out=-1.1, top='5f7c42')


def rooftop(m):
    z = TIERS[-1][1]
    # Two ventilation wells near the ends and two slots between them.
    for x, y, w, d in ((14.4, .1, 4.8, 8.2), (-14.5, .1, 4.8, 8.2),
                       (1.8, -.4, 3.2, 1.5), (-5.6, -.7, 3.9, 1.4)):
        m.box(x, y, z, w, d, .42, 'd9d5cc', top=False, bottom=False)
        m.cap(rectangle(x, y, w, d), z+.42, 'd9d5cc', [rectangle(x, y, w-.7, d-.7)[::-1]])
        m.cap(rectangle(x, y, w-.7, d-.7), z+.1, '3d444a')
    for x in (14.4, -14.5):
        m.box(x, 1.6 if x > 0 else .1, z+.12, 4.1, .4, .28, 'aaa9a4', bottom=False)
    # Mechanical units and the slim antenna beside the east well.
    for x, y, w, d, h in ((8.6, -1.7, 1.2, 2.6, 1.5), (5.8, 5.0, 1.8, 1.3, .9),
                          (8.8, 4.7, 1.3, 1.1, 1.1), (-9.7, 5.2, 2.4, .8, .8)):
        m.box(x, y, z, w, d, h, metal('d0d1cc'), bottom=False)
    m.column(7.6, -1.4, z, .13, 4.7, metal('c9ccca'), 5)
    if m.detail:
        for x, y, w, d in ((-6.4, 3.0, 8.0, .12), (4.0, 3.0, 8.6, .12),
                           (-1.6, .2, .12, 10.5)):
            m.box(x, y, z, w, d, .08, '8f8c86', bottom=False)
        for k in (0, 1, 2):
            m.box(7.6, -1.4, z+2.7+k*.7, 1.1, .07, .07, metal('b6bab9'))
        for y in (3.9, 5.6):
            m.column(8.0, y-9, z, .5, .7, metal('b9bcb9'), 8)


def build(m):
    body = rectangle(0, 0, W, D)
    m.sides(rectangle(0, 0, W-1.36, D-1.36), -3, rectangle(0, 0, W-1.36, D-1.36), BASE, '3b3735')
    m.quad(*[(*p, BASE) for p in body[::-1]], TRIM)
    z = BASE
    for depth, terrace, top in TIERS:
        ring = rectangle(0, 0, W, depth)
        m.sides(ring, z, ring, top, STONE)
        parapet(m, W, depth, terrace, top)
        z = terrace
    for face, (a, b) in enumerate(edges(body)):
        wall = m.wall(a, b)
        offices(m, wall, face, 8 if face % 2 else 10)
        base(m, wall, face, 4 if face % 2 else 5)
        # Belt courses above the hall and below the blank attic.
        wall.box(wall.length/2, BASE+1.1, wall.length+.24, .24, .22, TRIM, out=.02)
        if m.detail:
            wall.panel(wall.length/2, 70.6, wall.length, .1, '7d675e', .04)
            wall.panel(wall.length/2, 74.0, wall.length, .1, '7d675e', .04)
    subtreasury(m)
    forecourt(m)
    rooftop(m)
