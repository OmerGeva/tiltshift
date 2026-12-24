"""199 New Montgomery. Original stylized model in metres. See source.json.

Local +X runs along New Montgomery Street toward Howard, +Y into the block.
Piers stand on the measured face. Windows sit on a dark shell set 0.3 m back.
"""
from math import hypot
from zlib import crc32
from art import ashlar, brick, edges, glass, lit, metal, window

PLACE = dict(
    name='199 New Montgomery', at=[-122.3991092, 37.7866055], angle=-45.495,
    group='building', view=[3, -1, 27, 18.65, 48, 48], detail=54,
    replace=[[[-21.83, -11.77], [27.21, -11.84], [27.35, 6.42], [1.99, 7.09],
              [1.8, 9.15], [-4.94, 9.35], [-5.05, 17.25], [-21.99, 17.36]]])

W, E, S, N = -22.1, 26.85, -12.1, 6.55
STEP = 11                      # The taller Howard Street end starts here
RING = [(W, S), (E, S), (E, N), (2.6, N), (2.6, 9.5), (-4.05, 9.5), (-4.05, 16.85), (W, 16.85)]
ROOF = 45.7
FLOOR = 2.72
MID = 15.8                     # Brick starts at the sixth floor
TOP = MID + 9 * FLOOR          # Paired top floors start here
STONE = ashlar('cfb68f')
TRIM = 'd8c3a0'
BRICK = brick('b26a50')
SPANDREL = brick('a55f47')
SHELL = metal('303335')
PANES = [glass(c) for c in ('62808a', '799398', '4f6b77', '8da19f')]
ROOMS = [window(c) for c in ('b5b39f', 'c2b797', 'a9b0a5')]


def offset(path, d, closed):
    """Move a counterclockwise path outward, with mitred right-angle corners."""
    n = len(path)
    out = []
    for i, (x, y) in enumerate(path):
        pairs = []
        if closed or i:
            pairs.append((path[i - 1], path[i]))
        if closed or i < n - 1:
            pairs.append((path[i], path[(i + 1) % n]))
        normals = set()
        for (a, b), (c, e) in pairs:
            q = hypot(c - a, e - b)
            normals.add((round((e - b) / q, 6), round((a - c) / q, 6)))
        out.append((x + d * sum(q[0] for q in normals), y + d * sum(q[1] for q in normals)))
    return out


def ribbon(m, path, z, top, outer, inner, paint, closed=False, under=True):
    """A continuous parapet, belt or cornice on a shared path."""
    a, b = offset(path, outer, closed), offset(path, -inner, closed)
    for i in range(len(path) if closed else len(path) - 1):
        j = (i + 1) % len(path)
        p, q, r, s = a[i], a[j], b[j], b[i]
        m.quad((*p, z), (*q, z), (*q, top), (*p, top), paint)
        m.quad((*r, z), (*s, z), (*s, top), (*r, top), paint)
        m.quad((*p, top), (*q, top), (*r, top), (*s, top), paint)
        if under:
            m.quad((*s, z), (*r, z), (*q, z), (*p, z), paint)
    if not closed:
        for u, v in ((b[0], a[0]), (a[-1], b[-1])):
            m.quad((*u, z), (*v, z), (*v, top), (*u, top), paint)


def block(m, w, a, b, z, top, front, paint, back=-.3, ends=True, caps=False):
    """Raised part of a wall. Its hidden back is left out."""
    m.quad(w.pt(a, z, front), w.pt(b, z, front), w.pt(b, top, front), w.pt(a, top, front), paint)
    if ends:
        m.quad(w.pt(a, z, back), w.pt(a, z, front), w.pt(a, top, front), w.pt(a, top, back), paint)
        m.quad(w.pt(b, z, front), w.pt(b, z, back), w.pt(b, top, back), w.pt(b, top, front), paint)
    if caps:
        m.quad(w.pt(a, top, front), w.pt(b, top, front), w.pt(b, top, back), w.pt(a, top, back), paint)
        m.quad(w.pt(a, z, back), w.pt(b, z, back), w.pt(b, z, front), w.pt(a, z, front), paint)


def bays(start, *sizes):
    """Alternating pier and window widths. Returns both as spans."""
    piers, openings = [], []
    for i, size in enumerate(sizes):
        (openings if i % 2 else piers).append((start, start + size))
        start += size
    return piers, openings


def pane(m, w, a, b, z, h, key, flip=False):
    seed = crc32(key.encode())
    occupied = seed % 100 < 21
    paint = ROOMS[seed // 101 % 3] if occupied else PANES[seed // 101 % 4]
    if not m.detail:
        w.panel((a + b) / 2, z, b - a - .16, h, paint, -.26)
        return
    split = a + (b - a) * (.64 if flip else .36)
    for i, (c, d) in enumerate(((a + .08, split - .04), (split + .04, b - .08))):
        tint = paint
        if occupied and seed // 7 % 3 == i:
            tint = PANES[seed // 303 % 4]
        w.panel((c + d) / 2, z, d - c, h, tint, -.26)


def facade(m, name, w, piers, openings, tower, street, low=0, wide=()):
    """One elevation. `tower` has continuous dark window strips between piers."""
    if street:
        for a, b in piers:
            block(m, w, a, b, -3, MID, 0, STONE)
    for i, (a, b) in enumerate(piers):
        if tower:
            main = i in wide
            block(m, w, a, b, max(low, MID), ROOF if main else TOP, 0, BRICK)
            if not main:
                block(m, w, a, b, TOP, ROOF, -.05, STONE)
        else:
            block(m, w, a, b, max(low, MID), TOP, 0, BRICK)
            block(m, w, a, b, TOP, ROOF, 0, STONE)
    first, last = piers[0][0], piers[-1][1]
    if not tower:
        for f in range(1, 9):
            z = MID + f * FLOOR
            if z > low:
                block(m, w, first, last, z - .42, z + .55, -.07, SPANDREL, ends=False, caps=m.detail)
    # The pale line below the paired top floors is broken by the main tower piers.
    marks = [piers[i] for i in wide] if tower else []
    runs = [(p[1], q[0]) for p, q in zip(marks, marks[1:])] if tower else [(first, last)]
    for a, b in runs:
        block(m, w, a, b, TOP - .25, TOP + .4, .1, metal(TRIM), ends=m.detail, caps=True)
    if street:
        block(m, w, first, last, 7.05, 7.75, -.04, STONE, ends=False, caps=m.detail)
        block(m, w, first, last, 9.95, 10.65, -.04, STONE, ends=False, caps=m.detail)
    for j, (a, b) in enumerate(openings):
        flip = j % 2 == 0
        for floor in range(3, 17):
            z = MID + (floor - 6) * FLOOR
            if floor < 6 and not street or z < low - .1:
                continue
            bottom, h = z + .62, 1.64
            if floor == 3:
                bottom, h = 7.85, 2
            elif floor == 4:
                bottom, h = 10.75, 1.95
            elif floor == 5:
                bottom, h = 13.45, 1.95
            elif floor > 14:
                bottom, h = z + .5, 1.98
            pane(m, w, a, b, bottom, h, f'{name}/{j}/{floor}', flip)


def storefront(m, w, openings, name, garage=()):
    for j, (a, b) in enumerate(openings):
        mid = (a + b) / 2
        if j in garage:
            w.panel(mid, 0, b - a - .1, 3.55, metal('a99b82'), -.24)
            if m.detail:
                for i in range(1, 7):
                    w.panel(mid, i * .5, b - a - .1, .06, metal('81786a'), -.22)
        else:
            open_late = (j * 5 + len(name)) % 4 == 1
            w.panel(mid, .35, b - a - .2, 3.1, window('9e9a83') if open_late else glass('4c626b'), -.24)
            if m.detail:
                w.panel(mid, .35, .09, 3.1, SHELL, -.2)
                for i in range(4):
                    w.panel(mid, 3.62 + i * .16, b - a - .2, .07, metal('6d6b66'), -.22)
        w.panel(mid, 4.65, b - a - .2, 2.2, PANES[(j + len(name)) % 4], -.24)
        if m.detail:
            w.panel(mid, 4.65, .08, 2.2, SHELL, -.2)


def lamp(m, w, s):
    """Plain stand-ins for the wall lights, with no copied sculpture."""
    block(m, w, s - .26, s + .26, 3.5, 4.7, .36, metal('a5a49d'), back=0, caps=True)
    m.light(*w.pt(s, 4.9, .4), 2.8, 'ffc583')


def build(m):
    shell = offset(RING, -.3, True)
    m.sides(shell, -3, shell, ROOF, SHELL)
    m.cap(shell, ROOF, metal('a5a39b'))

    walls = m.walls(RING)
    street, howard, east, notch, court, arm, north, natoma = walls

    # New Montgomery: eight punched bays, then the four-bay corner tower.
    p, o = bays(0, 1.5, *(2.8, 1.1, 2.8, 1.6) * 3, 2.8, 1.1, 2.8, .3)
    facade(m, 'montgomery', street, p, o, False, True)
    q, r = bays(33.1, 1.3, 2.54, .75, 2.54, 1.3, 2.54, .75, 2.53, 1.6)
    facade(m, 'corner', street, q, r, True, True, wide=(0, 2, 4))
    storefront(m, street, o + r, 'montgomery')
    # Howard Street
    hp, ho = bays(0, 1.8, 3.01, .8, 3.01, 1.5, 3.01, .8, 3.02, 1.7)
    facade(m, 'howard', howard, hp, ho, True, True, wide=(0, 2, 4))
    storefront(m, howard, ho, 'howard')
    # Natoma Street
    np, no = bays(0, 1.15, 2.6, .9, 2.9, 1.2, 2.9, 1.2, 2.9, 1.2, 2.9, 1.7, 2.3, .8, 2.3, 2.0)
    facade(m, 'natoma', natoma, np, no, False, True)
    storefront(m, natoma, no, 'natoma', garage=(2, 3))

    # Block side. Windows clear the neighboring roofs and meet the plain core.
    ep, eo = bays(0, 1.6, 2.4, .9, 2.4, 1.2, 2, .85)
    facade(m, 'east', east, ep, eo, True, False, low=26.68, wide=(0, 2, 3))
    block(m, east, 0, 11.35, -3, 26.68, 0, metal('b8a78d'), ends=False)
    core = metal('c9b99e')
    m.box((3 + 15.5) / 2, 6.33, -3, 12.5, .72, 55.4, core, bottom=False)
    block(m, east, 23.85, 24.25, -3, ROOF, 0, core, ends=False)
    block(m, notch, 0, 2.95, -3, ROOF, 0, core, ends=False)
    for name, w, spans in (('court', court, (2, 2.6, 2.05)), ('arm', arm, (1.1, 2, 1.2, 2, 1.05)),
                           ('north', north, (1.69, 2.4, 1.69, 2.4, 1.69, 2.4, 1.69, 2.4, 1.69))):
        cp, co = bays(0, *spans)
        facade(m, name, w, cp, co, False, False)
        block(m, w, 0, w.length, -3, MID, 0, metal('b8a78d'), ends=False, caps=False)

    # Belts and the two parapet heights
    trim = metal(TRIM)
    base = [(-4.05, 16.85), (W, 16.85), (W, S), (E, S), (E, N)]
    ribbon(m, base, MID - .35, MID + .02, .34, .3, trim)
    if m.detail:
        ribbon(m, base, MID - .62, MID - .35, .17, .3, trim, under=True)
        ribbon(m, base[1:], 10.42, 10.65, .16, .3, trim)
        ribbon(m, base[1:], 7.5, 7.75, .16, .3, trim)
    wing = [*RING[3:], (W, S), (STEP, S)]
    tower = [(STEP, -6.5), (STEP, S), (E, S), (E, N), (15.5, N)]
    for path, top in ((wing, 47.1), (tower, 48.15)):
        ribbon(m, path, ROOF - .1, top - .3, .04, .5, trim)
        ribbon(m, path, top - .3, top, .62, .56, trim)
        if m.detail:
            ribbon(m, path, top - .62, top - .3, .33, 0, trim)
    m.box(STEP + .02, (S - 6.5) / 2, 46.5, .1, 5.5, 1.3, trim, bottom=False)
    if m.detail:
        for w, places in ((street, (33.75, 40.6, 48.1)), (howard, (.8, 9.9, 17.8))):
            for s in places:
                for d in (-.3, .3):
                    block(m, w, s + d - .1, s + d + .1, 46.25, 47.55, .38, trim, back=.04, caps=True)

    # Glass entrance canopy beneath the last wing pair
    canopy = metal('626966')
    m.box(6.9, S - 1.2, 4.32, 6.4, 2.4, .16, canopy)
    m.box(6.9, S - 1.1, 4.27, 4.6, .3, .04, lit('ffd59b'))
    if m.detail:
        for x in (4, 5.45, 6.9, 8.35, 9.8):
            m.beam((x, S, 5.65), (x, S - 2.25, 4.5), .06, canopy, 4)
    for s in (.75, 16.35, 33.75, 48.15):
        lamp(m, street, s)
    for s in (.9, 9.9, 17.8):
        lamp(m, howard, s)
    for s in (13.35, 27.95):
        lamp(m, natoma, s)

    # Open plant screen, kept as a hollow frame at both scales
    screen = [(14.05, -9.85), (24.45, -9.85), (24.45, 4.25), (14.05, 4.25)]
    ribbon(m, screen, ROOF, 52.15, 0, .16, metal('a9705a'), True, False)
    ribbon(m, screen, 52.15, 52.95, .4, .35, trim, True)
    for y in (-5.15, -.45):
        m.box(19.25, y, 52.5, 10.1, .2, .2, trim)
    m.box(19.25, -2.8, 52.35, .2, 13.4, .2, trim)
    plant = metal('9ea5a5')
    for y in (-6.6, .9):
        m.box(19.25, y, ROOF, 6.4, 4.4, 3.8, plant, bottom=False)
        if m.detail:
            for x in (17.6, 20.9):
                m.column(x, y, ROOF + 3.8, 1.25, .45, metal('7b8486'), 12, cap=metal('3e4649'))
    if m.detail:
        for a, b in (((14.2, -9.7), (19.25, -5.15)), ((24.3, -9.7), (19.25, -5.15)),
                     ((14.2, 4.1), (19.25, -.45)), ((24.3, 4.1), (19.25, -.45))):
            m.beam((*a, 52.55), (*b, 52.55), .09, trim, 4)
        for z in (47.3, 48.9, 50.5):
            ribbon(m, screen, z, z + .12, .05, 0, metal('8f5642'), True)

    # Elevator room, stair head and plant between the two roof levels
    m.box(8, 2.7, ROOF, 10, 6.54, 3.1, core, top=metal('8d8f8b'), bottom=False)
    m.box(4.65, 4.4, ROOF + 3.1, 3.3, 3.14, 2.85, core, bottom=False)
    m.box(-10.35, 1.25, ROOF, 4.4, 3.9, 4.2, core, bottom=False)
    m.box(-5, 1.25, ROOF, 5, 3.9, 3.15, core, bottom=False)
    m.box(2.2, -5.6, ROOF, 2.3, 1.6, 3.85, plant, bottom=False)
    if m.detail:
        ribbon(m, [(6.8, -.4), (12.8, -.4), (12.8, 5.7), (6.8, 5.7)], 48.8, 50.1, 0, .22, trim, True, False)
        for x in (8.5, 11.1):
            m.box(x, 2.6, 48.8, 1.7, 3.2, 1.05, plant, bottom=False)
        for x in (-6.2, -3.8):
            m.box(x, 1.25, 48.85, 1.4, 2.4, .8, plant, bottom=False)
        # Paved border, roof deck and low planting seen in the overhead photo
        deck = metal('d3c5a7')
        for x, y, w, d in ((-5.7, -10.7, 32, 1.6), (-20.7, 2.3, 1.6, 24.2)):
            m.box(x, y, ROOF, w, d, .08, deck, bottom=False)
        m.box(-12.8, 11.6, ROOF, 11, 6.4, .12, metal('858780'), bottom=False)
        for x, y, w, d in ((-17.6, 11.5, .8, 5), (-12.8, 14.1, 8, .8), (-8, 11.2, .8, 4),
                           (-16.8, 3.5, .8, 5.5), (-13.5, -7.7, 8, .8)):
            m.box(x, y, ROOF + .08, w, d, .55, metal('746a5c'), bottom=False)
            m.box(x, y, ROOF + .63, w * .86, d * .86, .55, '68794b', bottom=False)
        for x, y in ((-14.5, 11), (-11, 11.6)):
            m.box(x, y, ROOF + .12, 1.6, .8, .7, metal('ded6c5'), bottom=False)
