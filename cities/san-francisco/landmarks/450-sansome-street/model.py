"""450 Sansome Street. Local metres, +X along Clay Street. See source.json."""
from art import clear_glass, glass, metal, warm, window

W, S, E, N = -14.6, -14.2, 14.6, 14.2
PLACE = dict(name='450 Sansome Street', at=[-122.4011183, 37.794664], angle=9.2,
             group='building', view=[-3, -1, 32, 18.15, 57, 42], detail=54,
             replace=[[(W, S), (E, S), (E, N), (W, N)]])

ROOF, PARAPET, PENTHOUSE = 68.6, 69.6, 76.3
BASE, FLOOR, LEVELS = 6.4, 4.04, 15   # tall lobby, then 15 office floors
HEAD = BASE + FLOOR * LEVELS          # underside of the white fascia
BAYS, CORNER, PIER, REVEAL = 9, .95, .9, .38

WHITE = 'e9e6de'
STONE = WHITE
DARK = glass('2b3b50')
SPANDREL = glass('6b665f')
MULLION = metal('b9bcba')
GRAVEL = 'd3d1ca'
PLANT = metal('c5c6c2')
UNIT = metal('a3a8a8')


def lit_room(face, bay, floor):
    """Occupied rooms: same answer at both detail levels."""
    n = (face * 7919 + bay * 104729 + floor * 1299709 + bay * floor * 31337) % 1009
    n = (n * n + 17 * n + 41) % 1009
    if n % 100 >= 22:
        return None
    return n % 3, 1 + (n // 100) % 3, n % 2   # first pane, pane count, tint


def facade(m, face, a, b):
    w = m.wall(a, b)
    pitch = (w.length - 2 * CORNER + PIER) / BAYS
    wide = pitch - PIER
    # Glass sits in a reveal behind the white piers.
    lo, hi = CORNER / 2, w.length - CORNER / 2   # stop inside the corner piers
    m.quad(w.pt(lo, 0, -REVEAL), w.pt(hi, 0, -REVEAL),
           w.pt(hi, HEAD, -REVEAL), w.pt(lo, HEAD, -REVEAL), DARK)
    spans = [(0, CORNER)]
    spans += [(CORNER + i * pitch - PIER, CORNER + i * pitch) for i in range(1, BAYS)]
    spans += [(w.length - CORNER, w.length)]
    for i, (p, q) in enumerate(spans):
        m.quad(w.pt(p, 0), w.pt(q, 0), w.pt(q, HEAD), w.pt(p, HEAD), STONE)
        if i:
            m.quad(w.pt(p, 0, -REVEAL), w.pt(p, 0), w.pt(p, HEAD), w.pt(p, HEAD, -REVEAL), STONE)
        if i < BAYS:
            m.quad(w.pt(q, 0), w.pt(q, 0, -REVEAL), w.pt(q, HEAD, -REVEAL), w.pt(q, HEAD), STONE)
    m.quad(w.pt(0, HEAD), w.pt(w.length, HEAD), w.pt(w.length, PARAPET), w.pt(0, PARAPET), STONE)
    m.quad(w.pt(lo, HEAD, -REVEAL), w.pt(hi, HEAD, -REVEAL),
           w.pt(hi, HEAD), w.pt(lo, HEAD), STONE)
    for bay in range(BAYS):
        s = CORNER + bay * pitch + wide / 2
        for floor in range(LEVELS):
            z = BASE + floor * FLOOR
            w.panel(s, z, wide, 1.55, SPANDREL, -REVEAL + .05)
            room = lit_room(face, bay, floor)
            if room:
                start, count, tint = room
                count = min(count, 3 - start)
                pane = wide / 3
                w.panel(s - wide / 2 + pane * (start + count / 2), z + 1.62, pane * count - .06,
                        FLOOR - 1.72, (window('46505a'), warm('4c4d50'))[tint], -REVEAL + .05)
        if m.detail:
            for k in (1, 2):
                w.panel(s - wide / 2 + wide * k / 3, .3, .07, HEAD - .3, MULLION, -REVEAL + .1)
            for z in (3.1, BASE - .16):
                w.panel(s, z, wide, .14, MULLION, -REVEAL + .13)


def rim(m, x0, y0, x1, y1, floor, top, t, paint, cap):
    """An open-topped roof enclosure: outer sides, coping, inner sides, floor."""
    outer = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    inner = [(x0 + t, y0 + t), (x1 - t, y0 + t), (x1 - t, y1 - t), (x0 + t, y1 - t)]
    m.cap(outer, top, paint, [inner[::-1]])
    m.sides(inner[::-1], floor, inner[::-1], top, paint)
    m.cap(inner, floor, cap)
    return outer


def roof(m):
    rim(m, W, S, E, N, ROOF, PARAPET, .45, STONE, GRAVEL)
    # Lift and plant enclosure against the neighbouring tower.
    x0, y0, x1, y1 = 7.7, -10.3, E - .5, 9.7
    shell = rim(m, x0, y0, x1, y1, PENTHOUSE - 1, PENTHOUSE, .5, PLANT, GRAVEL)
    m.sides(shell, ROOF, shell, PENTHOUSE, PLANT)
    m.box(11.6, -7, PENTHOUSE - 1, 1.8, 3, 1.1 - .15, UNIT, bottom=False)
    m.box(11.6, -3.6, PENTHOUSE - 1, 1.8, 2, 1.1 - .15, UNIT, bottom=False)
    # Lower lean-to and the two rows of cooling units in front of it.
    m.box(6.75, -1.6, ROOF, 1.9, 7.6, 4.3, PLANT, bottom=False)
    m.box(2.2, -3.6, ROOF, 3.3, 3.4, 3.5, UNIT, bottom=False)
    m.box(2.2, 2.4, ROOF, 3.3, 3.8, 3.5, UNIT, bottom=False)
    m.box(2.6, 6.8, ROOF, 2.1, 2.6, 3.4, UNIT, bottom=False)
    m.box(4.9, -.7, ROOF, 1.8, 1.7, 2.7, UNIT, bottom=False)
    m.box(10.7, 11.3, ROOF, 2.2, 2.6, 2.9, UNIT, bottom=False)
    m.box(-4.3, -13, ROOF, 4.6, 1, 3.4, UNIT, bottom=False)   # window-washing rig
    if m.detail:
        for y in (-3.6, 1.5, 3.4):
            m.column(2.2, y, ROOF + 3.5, .72, .16, metal('5f686b'), 10)
        for y in (-7.5, 7):
            m.box(8, y, ROOF, .5, 1, 2.1, metal('767c7d'), bottom=False)


def entrance(m):
    """Glass street pavilion and its strutted canopy on Sansome Street."""
    teal = clear_glass('8fc9c6')
    x0, x1, y0, y1, h = -18.6, W - .02, -13.2, 13.2, 5.3
    m.quad((x0, y1, 0), (x0, y0, 0), (x0, y0, h), (x0, y1, h), teal)
    m.quad((x0, y0, 0), (x1, y0, 0), (x1, y0, h), (x0, y0, h), teal)
    m.quad((x1, y1, 0), (x0, y1, 0), (x0, y1, h), (x1, y1, h), teal)
    m.box((x0 + x1) / 2, 0, h, x1 - x0 + .2, y1 - y0 + .2, .18, metal('9fb9b8'))
    m.box((-20.3 + W) / 2, -.2, 7.2, W + 20.3 - .04, 31.8, .3, 'c3c7c5')
    if not m.detail:
        return
    for i in range(10):
        y = y0 + (y1 - y0) * i / 9
        m.box(x0, y, 0, .12, .12, h, metal('b9cfcf'), bottom=False, top=False)
        m.beam((x0, y, h + .15), (-20, y, 7.2), .09, metal('c9ccca'), 4)
        m.beam((x0, y, h + .15), (-16.4, y, 7.2), .09, metal('c9ccca'), 4)
    for y in (-8.8, 0, 8.8):
        m.light(-19.2, y, 5, 5, 'ffd9a6')


def build(m):
    facade(m, 0, (W, N), (W, S))   # Sansome Street
    facade(m, 1, (W, S), (E, S))   # court beside the old Federal Reserve Bank
    facade(m, 2, (E, N), (W, N))   # Clay Street
    m.quad((E, S, 0), (E, N, 0), (E, N, PARAPET), (E, S, PARAPET), STONE)   # party wall
    roof(m)
    entrance(m)
