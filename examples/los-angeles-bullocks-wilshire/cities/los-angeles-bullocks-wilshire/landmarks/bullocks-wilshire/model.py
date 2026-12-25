"""Bullocks Wilshire, the stepped 1929 department store at 3050 Wilshire Boulevard.

Wall lines and roof levels follow the federal laser survey. Each street bay
holds two window strips between stepped terra cotta piers, under a copper crest.
"""
from art import ashlar, brick, glass, metal, pavers, rectangle, standing_seam, warm, washed

PLACE = dict(name="Bullocks Wilshire", at=[-118.28845, 34.0616], angle=.55,
             group="attraction", view=[2, -14, 25, 18.3, 60, 243], detail=70,
             replace=[[-47.2, -41.3, 41.9, 5.4], [6, -51.7, 28.6, -41.3]],
             lot=dict(ground=[[-47.9, -41.9], [5, -41.9], [5, -52.3], [29.6, -52.3],
                              [29.6, -41.9], [42.9, -41.9], [42.9, 6.4], [-47.9, 6.4]], surface="plaza"))

STONE = ashlar("d2b48e")
PIER = ashlar("dcc09b")
SHADE = ashlar("b3926d")
ADDITION = brick("c8ab86")
ROOF = "b9b2a4"
DECK = pavers("b5735c")
COPPER = standing_seam("5fa893")
PALE = metal("84c4ae")
PATINA = metal("5a9a88")
DEEP = metal("3d7265")
CANOPY = metal("3b4344")
MARBLE = metal("25262a")
PANE = glass("35434d")
FRAME = metal("2b3336")
ROOM = warm("b99a6c")
SHOP = warm("d0aa76")
CREAM = metal("d9d0b4")

PROUD = .42          # terra cotta piers in front of the window plane
FLOOR = {2: (7.6, 4.4), 3: (13.6, 3.6), 4: (18.45, 3.6), 5: (23.3, 3.6), 6: (28.15, 3.6)}


def occupied(*key):
    """A fixed scatter of evening rooms, shared by both detail levels."""
    n = 17
    for k in key:
        n = (n * 131 + int(k * 10) + 7919) % 100003
    return n % 100 < 13


def block(m, face, s, z, w, depth, h, tint, out=0, top=None):
    """A wall mounted box without its hidden underside."""
    m.box(*face.xy(s, out), z, w, depth, h, tint, face.angle, top, bottom=False)


def pier(m, face, s, z, top, width=1.9):
    block(m, face, s, z, width * .62, PROUD * 2, top - z, PIER, 0)
    if m.detail:
        block(m, face, s, z, width, PROUD, top - z - .55, STONE, 0)
        if width > 1.5:
            for u in (-.3, .3):
                for k in range(3):
                    face.panel(s + u, top - 1.3 - k * .85, .2, .55, SHADE, PROUD + .02)


def strip(m, face, s, w, floors, crest, seed):
    """One vertical window strip, spandrels included. Dark panes stay unlit."""
    bottom = FLOOR[floors[0]][0]
    last = FLOOR[floors[-1]]
    head = last[0] + last[1]
    face.panel(s, bottom, w, head - bottom, PANE, .03)
    for f in floors:
        z, h = FLOOR[f]
        if occupied(face.a[0], face.a[1], s, f, seed):
            face.panel(s, z + .1, w - .16, h - .2, ROOM, .07)
        if f != floors[-1]:
            above = FLOOR[f + 1][0]
            face.panel(s, z + h, w, above - z - h, COPPER, .12)
            if m.detail:
                mid = (z + h + above) / 2
                d = min(.45, (above - z - h) / 2 - .12)
                m.quad(face.pt(s, mid - d, .16), face.pt(s + d * 1.3, mid, .16),
                       face.pt(s, mid + d, .16), face.pt(s - d * 1.3, mid, .16), PALE)
        if m.detail:
            for u in (-w / 6, w / 6):
                face.panel(s + u, z, .07, h, FRAME, .1)
            face.panel(s, z + h / 2, w, .07, FRAME, .1)
    face.panel(s, head, w, crest - head, COPPER, .12)
    if m.detail:
        face.panel(s, head, w, .28, PALE, .16)
        n = 3
        for i in range(n):
            u = s - w / 2 + w * i / n
            m.tri(face.pt(u, crest, .12), face.pt(u + w / n, crest, .12),
                  face.pt(u + w / n / 2, crest + .42, .12), PALE)


def ground_bay(m, face, s, width, seed):
    opening = width - 2.9
    face.panel(s, .85, opening, 3.05, SHOP if seed % 3 == 1 else PANE, .05)
    block(m, face, s, 3.95, opening + .5, 1.25, .16, CANOPY, .62)
    if m.detail:
        face.panel(s, 4.11, opening + .2, .62, CANOPY, .14)
        for u in (-opening / 6, opening / 6):
            face.panel(s + u, .85, .08, 3.05, FRAME, .09)


def frontage(m, a, b, roof, top, floors, bays, base=None, strips=None, street=False, ends=(1, 1)):
    """A run of bays from A to B. Outside is on the right hand side."""
    face = m.wall(a, b)
    n = len(bays) if isinstance(bays, list) else bays
    widths = bays if isinstance(bays, list) else [face.length / n] * n
    low = 0 if street else base
    block(m, face, face.length / 2, roof, face.length, .36, top - roof - .42, STONE, -.18)
    s = 0
    for i, w in enumerate(widths):
        mid, k = s + w / 2, (strips or [2] * n)[i]
        inner = w - 2.1
        each = (inner - .5 * (k - 1)) / k
        for j in range(k):
            strip(m, face, mid - inner / 2 + each / 2 + j * (each + .5), each, floors, top - .42, i)
        for j in range(1, k):
            u = mid - inner / 2 + j * (each + .5) - .25
            z = FLOOR[floors[0]][0]
            block(m, face, u, z, .4, .5, top - .05 - z, PIER, 0, top=PIER)
        if street:
            ground_bay(m, face, mid, w, i + n)
        if i or ends[0]:
            pier(m, face, s if i else .62, low, top, 1.9 if i else 1.25)
        s += w
    if ends[1]:
        pier(m, face, face.length - .62, low, top, 1.25)
    if street:
        face.panel(face.length / 2, 0, face.length, .8, MARBLE, PROUD + .04)
    return face


def masses(m):
    """Nested terraces, west to east. Values are roof levels in metres."""
    solid = [
        ([(-46.8, -18), (-40.8, -18), (-40.8, -1.8), (-21.9, -1.8), (-21.9, 4.95), (-46.8, 4.95)], 13.4, ROOF),
        ([(-46.8, -40.4), (-40.8, -40.4), (-40.8, -18), (-46.8, -18)], 4.95, ROOF),
        ([(-40.8, -40.4), (-12.4, -40.4), (-12.4, -28.1), (-29.9, -28.1), (-29.9, -20.5), (-40.8, -20.5)], 13.5, ROOF),
        ([(-40.8, -20.5), (-29.9, -20.5), (-29.9, -28.1), (-12.4, -28.1), (-12.4, -1.8), (-40.8, -1.8)], 16.7, ROOF),
        ([(-12.4, -20.8), (-1.3, -20.8), (-1.3, -2.6), (5, -2.6), (5, 4.95), (-21.9, 4.95), (-21.9, -1.8), (-12.4, -1.8)], 18.6, ROOF),
        ([(-12.4, -40.85), (28.6, -40.85), (28.6, -27.6), (35.8, -27.6), (35.8, -8), (28.6, -8),
          (28.6, 4.95), (5, 4.95), (5, -2.6), (-1.3, -2.6), (-1.3, -20.8), (-12.4, -20.8)], 28, ROOF),
        ([(35.8, -27.6), (41.4, -27.6), (41.4, -8), (35.8, -8)], 23.2, DECK),
        ([(28.6, -8), (41.4, -8), (41.4, -1.5), (35.2, -1.5), (35.2, 4.95), (28.6, 4.95)], 18.4, DECK),
        ([(35.2, -1.5), (41.4, -1.5), (41.4, 4.95), (35.2, 4.95)], 13.4, ROOF),
        ([(28.6, -40.85), (35.4, -40.85), (35.4, -34), (41.4, -34), (41.4, -27.6), (28.6, -27.6)], 18.4, DECK),
        ([(35.4, -40.85), (41.4, -40.85), (41.4, -34), (35.4, -34)], 13.4, ROOF),
    ]
    for ring, top, cap in solid:
        old = top in (13.5, 4.95)
        m.prism(ring, 0, top, ADDITION if old else STONE, cap)
    # Mechanical storey, elevator house and the west stair head.
    m.prism([(5.6, -40.85), (28.6, -40.85), (28.6, -26.5), (5.6, -26.5)], 28, 33.2, STONE, ROOF)
    m.box(9.8, -30.7, 33.2, 8.8, 8.2, 5.9, STONE, top=ROOF, bottom=False)
    m.box(-8.9, -33.7, 28, 7, 14.3, 5.3, STONE, top=ROOF, bottom=False)


def facades(m):
    # Wilshire Boulevard, east corner first.
    y = 4.95
    frontage(m, (41.4, y), (35.2, y), 13.4, 15, [2], 1, street=True)
    frontage(m, (35.2, y), (28.6, y), 18.4, 20, [2, 3], 1, street=True)
    frontage(m, (28.6, y), (22.3, y), 28, 29.6, [2, 3, 4, 5], 1, street=True, ends=(1, 0))
    frontage(m, (11.8, y), (5, y), 28, 29.6, [2, 3, 4, 5], 1, street=True, ends=(0, 1))
    frontage(m, (5, y), (-21.9, y), 18.6, 20, [2, 3], 4, street=True)
    frontage(m, (-21.9, y), (-46.8, y), 13.4, 15, [2], 4, street=True)
    # Westmoreland Avenue, south corner first.
    x = 41.4
    frontage(m, (x, -40.85), (x, -34), 13.4, 15, [2], 1, street=True)
    frontage(m, (x, -34), (x, -27.6), 18.4, 20, [2, 3], 1, street=True)
    frontage(m, (x, -27.6), (x, -8), 23.2, 24.8, [2, 3, 4], 3, street=True)
    frontage(m, (x, -8), (x, -1.5), 18.4, 20, [2, 3], 1, street=True)
    frontage(m, (x, -1.5), (x, y), 13.4, 15, [2], 1, street=True)
    # Wilshire Place.
    frontage(m, (-46.8, y), (-46.8, -18), 13.4, 15, [2], 4, street=True)
    # Motor court.
    y = -40.85
    frontage(m, (-5.4, y), (5.6, y), 28, 29.6, [2, 3, 4, 5], 2, base=0)
    frontage(m, (5.6, y), (28.6, y), 33.2, 34.7, [2, 3, 4, 5, 6], [7, 9, 7], base=0, strips=[2, 3, 2])
    frontage(m, (28.6, y), (35.4, y), 18.4, 20, [2, 3], 1, base=0)
    frontage(m, (35.4, y), (41.4, y), 13.4, 15, [2], 1, base=0)
    # Terrace walls behind the corner steps.
    frontage(m, (35.2, -1.5), (35.2, 4.95), 18.4, 20, [3], 1, base=13.4)
    frontage(m, (41.4, -1.5), (35.2, -1.5), 18.4, 20, [3], 1, base=13.4)
    frontage(m, (35.4, -40.85), (35.4, -34), 18.4, 20, [3], 1, base=13.4)
    frontage(m, (35.4, -34), (41.4, -34), 18.4, 20, [3], 1, base=13.4)
    frontage(m, (41.4, -8), (35.8, -8), 23.2, 24.8, [4], 1, base=18.4)
    frontage(m, (35.8, -27.6), (41.4, -27.6), 23.2, 24.8, [4], 1, base=18.4)
    frontage(m, (28.6, -8), (28.6, 4.95), 28, 29.6, [4, 5], 2, base=18.4)
    frontage(m, (35.8, -27.6), (35.8, -8), 28, 29.6, [5], 3, base=23.2)
    frontage(m, (35.8, -8), (28.6, -8), 28, 29.6, [4, 5], 1, base=18.4)
    frontage(m, (28.6, -27.6), (35.8, -27.6), 28, 29.6, [4, 5], 1, base=18.4)
    frontage(m, (28.6, -40.85), (28.6, -26.5), 33.2, 34.7, [4, 5, 6], 2, base=18.4)
    frontage(m, (5, 4.95), (5, -2.6), 28, 29.6, [4, 5], 1, base=18.6)
    frontage(m, (5, -2.6), (-1.3, -2.6), 28, 29.6, [4, 5], 1, base=18.6)
    frontage(m, (-1.3, -2.6), (-1.3, -20.8), 28, 29.6, [4, 5], 3, base=18.6)
    frontage(m, (-1.3, -20.8), (-12.4, -20.8), 28, 29.6, [4, 5], 2, base=18.6)
    frontage(m, (-21.9, 4.95), (-21.9, -1.8), 18.6, 20, [3], 1, base=13.4)


def plain_walls(m):
    """Stair wing, 1953 infill and the parapets that have no copper."""
    for a, b, z, h in [((28.6, -26.5), (5.6, -26.5), 33.2, 1.1), ((5.6, -26.5), (5.6, -40.85), 33.2, 1.1),
                       ((-12.4, -20.8), (-12.4, -40.85), 28, 1.2),
                       ((-40.8, -1.8), (-40.8, -20.5), 16.7, .35), ((-40.8, -40.4), (-12.4, -40.4), 13.5, .9),
                       ((-40.8, -20.5), (-40.8, -40.4), 13.5, .9), ((-46.8, -40.4), (-40.8, -40.4), 4.95, .5),
                       ((-46.8, -18), (-46.8, -40.4), 4.95, .5)]:
        face = m.wall(a, b)
        block(m, face, face.length / 2, z, face.length, .36, h, STONE, -.18)
    stair = m.wall((-12.4, -40.85), (-5.4, -40.85))
    for z in (8.5, 13.4, 18.3, 23.2, 27.5):
        for i, s in enumerate((2, 3.5, 5)):
            lit = occupied(z, i, 4)
            if m.detail or lit:
                stair.panel(s, z, .62, 1.75, ROOM if lit else PANE, .05)
    west = m.wall((-12.4, -20.8), (-12.4, -40.85))
    for z in (18.9, 23.6):
        for i in range(4):
            lit = occupied(z, i, 9)
            west.panel(3 + i * 4.5, z, 1.5, 2.6, ROOM if lit else PANE, .05)
    infill = m.wall((-40.8, -40.4), (-12.4, -40.4))
    for i in range(6):
        for u in (-1.05, 1.05):
            lit = occupied(i, u + 3, 8)
            infill.panel(2.7 + i * 4.6 + u, 7.8, 1.6, 3.2, ROOM if lit else PANE, .05)
            if m.detail:
                infill.panel(2.7 + i * 4.6 + u, 9.35, 1.6, .08, FRAME, .08)
    # Service portal.
    stair.panel(3.5, 0, 4.2, 3.9, FRAME, .06)
    for s in (.9, 6.1):
        block(m, stair, s, 0, 1.1, 1.3, 5, PIER, .3)


def tower(m):
    cx, cy = 17.05, .85
    base, neck = 28, 57

    def ring(h):
        return rectangle(cx, cy, 2 * h, 2 * h)
    m.prism(ring(4.35), 0, neck, STONE, PATINA)
    # Four nested corner piers. Each layer ends lower than the one inside.
    for sx in (-1, 1):
        for sy in (-1, 1):
            z = 0 if sy > 0 else base
            for inner, outer, top in ((2.05, 4.85, neck + .3), (2.4, 5.12, 49.2), (2.8, 5.35, 41.2)):
                c, w = (inner + outer) / 2, outer - inner
                m.box(cx + sx * c, cy + sy * c, z, w, w, top - z, PIER if outer < 5 else STONE, bottom=False)
            # Weathered copper turret above the pier, in three steps.
            for c, w, lo, hi, tint in ((3.65, 2.3, neck + .3, 59.2, PATINA), (3.7, 1.75, 59.2, 61.6, COPPER),
                                       (3.65, 1.15, 61.6, 63.8, PATINA), (3.6, .6, 63.8, 65, PALE)):
                m.box(cx + sx * c, cy + sy * c, lo, w, w, hi - lo, tint, bottom=False)
    for j, face in enumerate(m.walls(ring(4.35))):
        s = face.length / 2
        north = j == 2
        floors = [(z, h) for f, (z, h) in FLOOR.items() if north or f == 6]
        floors += [(33, 3.6), (37.85, 3.6), (42.7, 3)]
        start = floors[0][0]
        for u in (-1.1, 1.1):
            face.panel(s + u, start, 1.72, 45.7 - start, PANE, .05)
            for i, (z, h) in enumerate(floors):
                if occupied(j, u + 2, z, 3):
                    face.panel(s + u, z + .1, 1.56, h - .2, ROOM, .1)
                if i + 1 < len(floors):
                    gap = floors[i + 1][0] - z - h
                    face.panel(s + u, z + h, 1.72, gap, COPPER, .14)
                    if m.detail:
                        mid, d = z + h + gap / 2, .4
                        m.quad(face.pt(s + u, mid - d, .18), face.pt(s + u + d, mid, .18),
                               face.pt(s + u, mid + d, .18), face.pt(s + u - d, mid, .18), PALE)
                if m.detail:
                    for v in (-.29, .29):
                        face.panel(s + u + v, z, .06, h, FRAME, .12)
                    face.panel(s + u, z + h / 2, 1.72, .07, FRAME, .12)
            face.panel(s + u, 45.7, 1.72, 2.6, COPPER, .14)
            face.panel(s + u, 48.3, 1.72, 5.6, DEEP, .06)
            face.panel(s + u, 53.9, 1.72, 3.3, COPPER, .14)
            if m.detail:
                # An original crossed screen in place of the ornamental grille.
                for k in range(3):
                    z = 48.3 + k * 1.867
                    for p, q in ((-.8, .8), (.8, -.8)):
                        m.wire(face.pt(s + u + p, z, .16), face.pt(s + u + q, z + 1.867, .16), .06, PALE)
                    face.panel(s + u, z, 1.72, .12, PALE, .15)
                for i in range(3):
                    v = s + u - .86 + i * .573
                    m.tri(face.pt(v, 57.2, .14), face.pt(v + .573, 57.2, .14), face.pt(v + .287, 57.6, .14), PALE)
        block(m, face, s, start, .42, .7, neck + .5 - start, PIER, .1)
        for u in (-3.25, 3.25):
            # Copper pendants drawn down over the terra cotta.
            m.quad(face.pt(s + u - .22, 53, .56), face.pt(s + u + .22, 53, .56),
                   face.pt(s + u + .42, neck + .6, .56), face.pt(s + u - .42, neck + .6, .56), PATINA)
        m.light(*face.xy(s, 3), 50, 11, "ffd6a0")
    # Copper lantern with a tall slot on each side.
    m.prism(ring(3.35), neck, 60.4, PATINA)
    m.prism(ring(2.95), 60.4, 71.8, PATINA, DEEP)
    m.prism(ring(2.62), 71.8, 73.3, PATINA, DEEP)
    for j, face in enumerate(m.walls(ring(2.95))):
        s = face.length / 2
        face.panel(s, 60.6, 1.5, 10, glass("1d2b2c"), .04)
        face.panel(s, 60.9, .34, 9.2, washed("9fd8bd"), .08)
        for u in (-1.85, 1.85):
            block(m, face, s + u, 60.4, 1.5, .5, 11, COPPER, .02)
            if m.detail:
                face.panel(s + u, 61.4, .8, 9, DEEP, .3)
                for k in range(5):
                    z = 61.7 + k * 1.75
                    m.quad(face.pt(s + u, z, .34), face.pt(s + u + .3, z + .75, .34),
                           face.pt(s + u, z + 1.5, .34), face.pt(s + u - .3, z + .75, .34), PALE)
        if m.detail:
            for k in range(4):
                face.panel(s, 70.6 - k * .28, 1.5, .13, PALE, .1)
        m.light(*face.xy(s, 1), 65, 5.5, "b7f0d2")
    m.beam((cx, cy, 73.3), (cx, cy, 74.4), .07, FRAME, 4)
    # Boulevard entrance and the slanted flagstaff.
    front = m.wall((cx + 4.35, cy + 4.35), (cx - 4.35, cy + 4.35))
    front.panel(4.35, 0, 4.1, 5.1, FRAME, .1)
    front.panel(4.35, .3, 2.6, 4.2, SHOP, .16)
    front.panel(4.35, 5.1, 4.1, 2, SHADE, .1)
    m.beam((cx, cy + 4.3, 8.5), (cx, cy + 9.2, 15.5), .08, CREAM, 4)


def motor_court(m):
    """Open porte cochere. The painted ceiling is left as a plain lit panel."""
    x0, x1, y0, y1 = 6, 28.6, -51.7, -41.25
    mid, w = (x0 + x1) / 2, x1 - x0
    m.box(mid, (y0 + y1) / 2, 6.6, w, y1 - y0, 2.35, STONE, top=ROOF, bottom=False)
    m.quad((x0, y1, 6.6), (x1, y1, 6.6), (x1, y0, 6.6), (x0, y0, 6.6), PIER)
    for a, b in (((x0, y0), (x1, y0)), ((x1, y0), (x1, y1)), ((x0, y1), (x0, y0))):
        face = m.wall(a, b)
        block(m, face, face.length / 2, 8.95, face.length, .4, .7, PIER, -.2)
        if m.detail:
            face.panel(face.length / 2, 8.1, face.length - 1.6, .4, SHADE, .03)
    for x, width in ((x0 + 1.1, 2.2), (13.4, 1.7), (21.2, 1.7), (x1 - 1.1, 2.2)):
        m.box(x, y0 + .9, 0, width, 1.8, 6.6, PIER, top=False, bottom=False)
        if m.detail:
            m.box(x, y0 + .9, 0, width + .1, 1.9, .7, MARBLE, bottom=False)
    for x in (x0 + .8, x1 - .8):
        m.box(x, y1 + .7, 0, 1.6, 1.6, 6.6, STONE, top=False, bottom=False)
    doors = m.wall((x0, -41.25), (x1, -41.25))
    doors.panel(w / 2, 0, 19, 6.5, PANE, .08)
    for u in (-6.7, 0, 6.7):
        doors.panel(w / 2 + u, .25, 2.7, 3, SHOP, .14)
    if m.detail:
        for i in range(13):
            doors.panel(1.8 + i * 1.58, 0, .1, 6.5, CREAM, .2)
        doors.panel(w / 2, 3.6, 19, .16, CREAM, .22)
    m.light(mid, (y0 + y1) / 2, 1.6, 6.8, "ffd08c")
    lattice = m.wall((-5.4, -40.85), (5.6, -40.85))
    lattice.panel(8.25, .9, 3.2, 4.9, FRAME, .05)
    if m.detail:
        for k in range(3):
            for p, q in ((-1.5, 1.5), (1.5, -1.5)):
                m.wire(lattice.pt(8.25 + p, .9 + k * 1.63, .1), lattice.pt(8.25 + q, 2.53 + k * 1.63, .1), .09, PIER)


def roofscape(m):
    gear = metal("c8c8c0")
    # Boxes measured from isolated roof returns.
    m.box(25.6, -18.2, 28, 9.6, 3.4, 4.2, gear, bottom=False)
    m.box(.6, -31.8, 28, 7.2, 3.6, 3.8, STONE, top=ROOF, bottom=False)
    m.column(22.6, -34.6, 33.2, .62, 5.1, CREAM, 8)
    m.box(26.5, -30.2, 33.2, 2.6, 3.6, 1.7, gear, bottom=False)
    m.box(-35.3, -31.6, 13.5, 5.6, 3.4, 2.7, gear, bottom=False)
    m.box(-34.8, -36.8, 13.5, 6.6, 2.4, 1.9, gear, bottom=False)
    m.box(-20.5, -36.5, 13.5, 3.8, 1.9, 1.7, gear, bottom=False)
    if m.detail:
        for i in range(4):
            m.box(22.3 + i * 2.2, -18.2, 32.2, 1.5, 2.5, .12, FRAME, bottom=False)
        m.box(-30.3, -17.7, 16.7, 1.3, .8, .9, gear, bottom=False)


def escapes(m):
    """Two cream fire stairs read as zigzags on the avenue and motor court."""
    for face, s, levels, run in ((m.wall((41.4, -27.6), (41.4, -8)), 3.3, (8, 13, 17.9, 22.8), 1.6),
                                 (m.wall((-40.8, -40.4), (-12.4, -40.4)), 26.2, (5, 9.2, 13.5), 1.4)):
        for i, z in enumerate(levels):
            block(m, face, s, z, 2 * run + 1.4, 1.1, .1, CREAM, .95)
            if m.detail:
                for h in (.5, 1):
                    m.wire(face.pt(s - run - .7, z + h, 1.5), face.pt(s + run + .7, z + h, 1.5), .035, CREAM)
            if i:
                k = 1 if i % 2 else -1
                for out in (.75, 1.35):
                    m.wire(face.pt(s - k * run, levels[i - 1], out), face.pt(s + k * run, z, out), .07, CREAM)


def build(m):
    masses(m)
    facades(m)
    plain_walls(m)
    tower(m)
    motor_court(m)
    roofscape(m)
    escapes(m)
