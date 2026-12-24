"""400 Howard Street, Foundry Square I. Local measurements in metres.

+X runs up Howard Street from First to Fremont, +Y runs from Howard to
Natoma. See source.json for the survey inputs and the estimated parts.
"""
from zlib import crc32

from art import ashlar, clear_glass, curtain, edges, glass, leaf, metal, pavers, warm, window

# Survey outline of the seven-storey block, above its columns. The first
# corner is the glass box over the First Street sidewalk.
BLOCK = [(-46.1, -12.2), (-22.6, -12.2), (-22.6, -25.9), (37.2, -25.9), (37.2, 21.2), (28.2, 21.2),
         (28.2, 24.4), (-19, 24.4), (-19, 21.2), (-41.9, 21.2), (-41.9, 1.3), (-46.1, 1.3)]
PLACE = dict(name='400 Howard Street', at=[-122.3958628, 37.7891591], angle=44.8, group='building',
             view=[-6, -2, 21, 18.05, 57, 22], detail=54, replace=[BLOCK])

LIFT, FLOOR, FLOORS = 7.0, 4.25, 6      # columns, storey, storeys below the terrace
DECK, RIM = 32.5, 33.5
TOWER = (-19, -22.9, 28.1, 18.1)        # the two set-back upper floors and attic

# Folded roof. Heights at six lines across Y, for five strips along X.
FOLDS = [-25.4, -16.5, -7, 1.5, 11.5, 20.8]
STRIPS = [(-21.7, -12.7, (46.7, 47.6, 45.6, 45.6, 48.5, 49)),
          (-12.7, 1.5, (46.7, 47.6, 50.3, 50.3, 48.5, 49)),
          (1.5, 10.5, (45.3, 47.6, 50.3, 50.3, 48.5, 49)),
          (10.5, 22.6, (45.3, 47.6, 50.3, 50.3, 48.5, 46.4)),
          (22.6, 30.5, (45.3, 47.6, 45.6, 45.6, 48.5, 46.4))]
WELL = [(12.2, -6), (21.4, -6), (21.4, .8), (12.2, .8)]
THICK = .65

STONE = ashlar('d3b183')
PALE = 'd2cec2'
STEEL = metal('cfd7d5')
FRAME = metal('56676a')
PANE = glass('48706f')
GREEN = glass('4f908a')
BAND = metal('a9c8bf')
ROOF = 'c3c5c0'


def occupied(face, floor, bay):
    return crc32(bytes((face, floor, bay))) % 100 < 24


def inset(ring, d):
    """Move each side of a right-angled outline inwards."""
    out = []
    for i, (x, y) in enumerate(ring):
        (px, py), (nx, ny) = ring[i - 1], ring[(i + 1) % len(ring)]
        dx = dy = 0
        for ax, ay, bx, by in ((px, py, x, y), (x, y, nx, ny)):
            if abs(bx - ax) > abs(by - ay):
                dy = d if bx > ax else -d
            else:
                dx = -d if by > ay else d
        out.append((x + dx, y + dy))
    return out


def roof_at(x, y):
    zs = next(h for a, b, h in STRIPS if a <= x <= b)
    for i in range(5):
        if y <= FOLDS[i + 1]:
            t = (y - FOLDS[i]) / (FOLDS[i + 1] - FOLDS[i])
            return zs[i] + t * (zs[i + 1] - zs[i])


def stone_face(m, wall, face, bays, slot=None):
    """Punched windows in buff stone, with an optional full-height glass bay."""
    step = wall.length / bays
    for bay in range(bays):
        s = (bay + .5) * step
        if bay == slot:
            wall.panel(s, LIFT, step * .84, RIM - LIFT - .1, GREEN, .06)
        for f in range(FLOORS):
            z = LIFT + f * FLOOR
            on = occupied(face, f, bay)
            if bay == slot:
                wall.panel(s, z, step * .84, .75, BAND, .12)
                if on:
                    wall.panel(s - step * .2, z + 1.1, step * .34, 2.4, window('b79f70'), .12)
                continue
            w = min(3.7, step * .64)
            if m.detail:
                wall.panel(s, z + .87, w + .3, 2.86, FRAME, .04)
            wall.panel(s, z + 1, w, 2.6, window('b79f70') if on else PANE, .08)
            if m.detail:
                wall.panel(s - w * .17, z + 1, .11, 2.6, FRAME, .13)
                wall.panel(s, z + 2.85, w, .1, FRAME, .13)
    if m.detail:
        for f in range(1, FLOORS):
            wall.panel(wall.length / 2, LIFT + f * FLOOR + .32, wall.length, .07, 'b08d5f', .025)


def glass_face(m, wall, face, bay=3.0):
    """Green glass with pale floor edges and slim sunshades."""
    n = max(1, round(wall.length / bay))
    step = wall.length / n
    for f in range(FLOORS):
        z = LIFT + f * FLOOR
        wall.panel(wall.length / 2, z, wall.length, .8, BAND, .07)
        for i in range(n):
            if occupied(face, f, i):
                wall.panel((i + .5) * step, z + 1, step * .86, 2.3, window('b79f70'), .05)
        if m.detail:
            for h in (1.75, 2.55, 3.35):
                wall.panel(wall.length / 2, z + h, wall.length, .13, STEEL, .1)
    wall.panel(wall.length / 2, DECK, wall.length, RIM - DECK, BAND, .07)
    if m.detail:
        for i in range(n + 1):
            wall.panel(min(max(i * step, .1), wall.length - .1), LIFT, .16, RIM - LIFT, STEEL, .13)


def screen(m, a, b):
    """The outer glass layer, held clear of the wall by steel rods."""
    wall = m.wall(a, b)
    n = round(wall.length / 3.35)
    wall.panel(wall.length / 2, 6.3, wall.length, 28.2, clear_glass('8fd0c4'), 0)
    if m.detail:
        for i in range(n + 1):
            s = wall.length * i / n
            m.beam(wall.pt(s, 6.3, -.16), wall.pt(s, 34.9, -.16), .085, STEEL, 4)
            for f in range(FLOORS + 1):
                z = LIFT + f * FLOOR - .15
                m.beam(wall.pt(s, z, -.1), wall.pt(s, z, -1.15), .06, STEEL, 3)
    m.beam(wall.pt(0, 34.5), wall.pt(wall.length, 34.5), .1, STEEL, 4)
    m.beam(wall.pt(0, 6.3), wall.pt(wall.length, 6.3), .1, STEEL, 4)


def street_level(m):
    foot = [(-41.9, -8.2), (-18.6, -8.2), (-18.6, -21.8), (36.6, -21.8), (36.6, 20.8), (-41.9, 20.8)]
    m.sides(foot, -3, foot, LIFT, glass('3a4c50'))
    for i, (a, b) in enumerate(edges(foot)):
        wall = m.wall(a, b)
        n = max(2, round(wall.length / 6))
        step = wall.length / n
        solid = i in (2, 3, 4, 5)       # streets, rather than the plaza
        for j in range(n + 1):
            s = min(max(j * step, .6), wall.length - .6)
            if solid:
                wall.box(s, -3, 1.2, .8, LIFT + 3, PALE, .2)
            elif m.detail:
                wall.panel(s, -.5, .18, LIFT + .5, STEEL, .05)
        wall.panel(wall.length / 2, 4.15, wall.length, .45, PALE if solid else STEEL, .08)
        for j in range(n):
            if occupied(i + 3, 1, j):
                wall.panel((j + .5) * step, .8, step * .55, 2.9, warm('efc58c'), .07)
    # The entrance plaza is a low granite platform with steps on Howard Street.
    plaza = [(-46.6, -25.2), (-35, -25.2), (-35, -22.8), (-18.6, -22.8), (-18.6, -8.2), (-46.6, -8.2)]
    m.prism(plaza, -1, 1.4, '6f706c', cap=pavers('9a9890'))
    for i in (1, 2):
        m.box(-26.8, -22.8 - i * .5, -1, 16.4, .5, 2.4 - i * .28, '858580', bottom=False)
    for x, y, h in [(-43, -22, 9.5), (-39, -18.4, 10.5), (-42.6, -17.6, 9), (-38.6, -22.2, 10), (-30, -17.6, 6)]:
        m.tree(x, y, 1.4, h)
    # Round columns carry the corner over the plaza.
    for x, y in [(-45.2, -11.4), (-38.3, -11.4), (-31.4, -11.4), (-24.5, -11.4), (-45.2, -5), (-45.2, .4),
                 (-21.8, -18.6), (-21.8, -25)]:
        m.column(x, y, -2, .48, LIFT + 2, PALE, 10 if m.detail else 6, cap=False)


def upper_floors(m):
    x0, y0, x1, y1 = TOWER
    faces = [((x0, y0), (x1, y0)), ((x1, y0), (x1, y1)), ((x1, y1), (x0, y1)), ((x0, y1), (x0, y0))]
    for k, (a, b) in enumerate(faces):
        wall = m.wall(a, b)
        along_x = k in (0, 2)
        cuts = [x for x in ((1.5,) if k == 0 else (10.5,))] if along_x else FOLDS[1:-1]
        marks = sorted([0, wall.length] + [abs(c - (a[0] if along_x else a[1])) for c in cuts])

        def top(s, side):
            x, y = wall.xy(min(max(s + side * .001, 0), wall.length))
            return roof_at(x, y) - THICK + .02
        for s, e in zip(marks, marks[1:]):
            m.quad(wall.pt(s, DECK), wall.pt(e, DECK), wall.pt(e, top(e, -1)), wall.pt(s, top(s, 1)), glass('4b7a7c'))
        n = round(wall.length / 3)
        step = wall.length / n
        for f in range(3):
            z = DECK + f * FLOOR
            wall.panel(wall.length / 2, z + (.02 if f == 0 else -.3), wall.length, .55, STEEL, .06)
            if f == 2:
                continue
            for i in range(n):
                if occupied(k + 11, f, i):
                    wall.panel((i + .5) * step, z + .7, step * .84, 2.7, window('b79f70'), .05)
            if m.detail:
                for h in (1.55, 2.7):
                    wall.panel(wall.length / 2, z + h, wall.length, .09, STEEL, .08)
        if m.detail:
            for i in range(n + 1):
                s = min(max(i * step, .1), wall.length - .1)
                wall.panel(s, DECK, .15, top(s, 0) - DECK, STEEL, .1)


def folded_roof(m):
    soffit, rim, gable = 'b4b8b3', 'd3d5d0', '8d9896'
    for k, (a, b, h) in enumerate(STRIPS):
        for i in range(5):
            y, w, p, q = FOLDS[i], FOLDS[i + 1], h[i], h[i + 1]
            if k == 3 and i == 2:
                m.cap([(a, y), (b, y), (b, w), (a, w)], p, ROOF, [WELL])
            else:
                m.quad((a, y, p), (b, y, p), (b, w, q), (a, w, q), ROOF)
            # Only the overhang is visible from below.
            if k in (0, 4) or i in (0, 4):
                m.quad((a, w, q - THICK), (b, w, q - THICK), (b, y, p - THICK), (a, y, p - THICK), soffit)
            if k == 0:
                m.quad((a, w, q - THICK), (a, y, p - THICK), (a, y, p), (a, w, q), rim)
            if k == 4:
                m.quad((b, y, p - THICK), (b, w, q - THICK), (b, w, q), (b, y, p), rim)
            else:
                n = STRIPS[k + 1][2]
                r, t = n[i], n[i + 1]
                if p + q > r + t:
                    m.quad((b, y, r), (b, w, t), (b, w, q), (b, y, p), gable)
                elif p + q < r + t:
                    m.quad((b, w, q), (b, y, p), (b, y, r), (b, w, t), gable)
        y, w = FOLDS[0], FOLDS[-1]
        m.quad((a, y, h[0] - THICK), (b, y, h[0] - THICK), (b, y, h[0]), (a, y, h[0]), rim)
        m.quad((b, w, h[-1] - THICK), (a, w, h[-1] - THICK), (a, w, h[-1]), (b, w, h[-1]), rim)
        if m.detail:                    # panel joints
            for x in [a + (b - a) * j / max(1, round((b - a) / 3.6)) for j in range(1, round((b - a) / 3.6))]:
                for i in range(5):
                    if k == 3 and i == 2:
                        continue
                    y, w, p, q = FOLDS[i], FOLDS[i + 1], h[i] + .05, h[i + 1] + .05
                    m.quad((x - .07, y, p), (x + .07, y, p), (x + .07, w, q), (x - .07, w, q), 'adb1ac')
    # Open equipment well in the crown.
    back = WELL[::-1]
    m.sides(back, 47.2, back, 50.3, metal('7c8685'))
    m.cap(WELL, 47.2, metal('59615f'))
    for x in (14.6, 19):
        m.box(x, -2.6, 47.2, 3.5, 5.2, 2.5, metal('b9bfbc'), bottom=False)
        if m.detail:
            for y in (-3.9, -1.3):
                m.column(x, y, 49.7, .95, .22, metal('4c5557'), 10)


def terrace(m):
    inner = inset(BLOCK, .4)
    x0, y0, x1, y1 = TOWER
    m.cap(BLOCK, RIM, PALE, [inner])
    m.sides(inner[::-1], DECK, inner[::-1], RIM, PALE)
    m.cap(inner, DECK, pavers('b5aea1'), [[(x0, y0), (x1, y0), (x1, y1), (x0, y1)]])
    for row, y in enumerate((6.4, 11, 16.2)):
        m.box(-30.2, y, DECK, 14.5, 3, .55, '8b8578', top=leaf('66794a'), bottom=False)
        for i in range(5):
            m.tree(-36 + i * 2.9, y + (.35 if (i + row) % 2 else -.35), DECK + .5, 2.5 + .2 * ((i + row) % 3))
    m.box(-25, -1, DECK + 2.1, 4.4, 4.4, .25, 'c3c5c0')
    if m.detail:
        for x in (-27, -23):
            for y in (-3, 1):
                m.box(x, y, DECK, .16, .16, 2.1, STEEL, top=False, bottom=False)


def build(m):
    street_level(m)
    m.cap(BLOCK[::-1], LIFT, metal('b9beb8'))
    glazed = {0: 1, 1: 2, 10: 3, 11: 4}
    bays = {2: (10, 4), 3: (8, None), 4: (2, None), 6: (8, None), 8: (4, None), 9: (4, None)}
    for i, (a, b) in enumerate(edges(BLOCK)):
        wall = m.wall(a, b)
        wall.panel(wall.length / 2, LIFT, wall.length, RIM - LIFT, GREEN if i in glazed else STONE, 0)
        if i in glazed:
            glass_face(m, wall, glazed[i])
        elif i in bays:
            stone_face(m, wall, i + 5, *bays[i])
    screen(m, (-46.3, -13.5), (-23.9, -13.5))
    screen(m, (-23.9, -13.5), (-23.9, -26.1))
    terrace(m)
    upper_floors(m)
    folded_roof(m)
