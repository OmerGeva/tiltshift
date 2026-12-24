"""100 Pine Center. Local measurements in metres. See source.json."""
from zlib import crc32
from art import curtain, glass, metal, warm, window

PLACE = {'name': '100 Pine Center',
 'at': [-122.39898655, 37.79261549],
 'angle': 9.093,
 'group': 'building',
 'order': 74,
 'view': [0, 0, 80.4, 17.5, 44, 60],
 'detail': 30,
 'replace': [[[-20.11, -14.73], [-15.81, -14.72], [-15.81, -16.56], [15.81, -16.56], [15.81, -14.79],
              [20.12, -14.8], [20.11, 14.68], [15.76, 14.68], [15.76, 16.56], [-15.84, 16.56],
              [-15.84, 14.69], [-20.12, 14.69]]]}

# Surveyed levels. A shadow gap separates six podium office floors from 25 above.
PODIUM = [6.4 + 3.93 * i for i in range(6)]
TOWER = [35 + 4.11 * i for i in range(25)]
GAP, SOFFIT = 29.3, 33.0
DECK, PARAPET = 137.75, 138.95
UPPER_DECK, SCREEN = 145.2, 146.3
SILL, RIBS = .65, 1.65

IVORY, SHADE, PANEL = 'eee8d9', 'b7b0a1', 'd6d1c5'
GRANITE = '9b8c7f'
DARK = '434a55'


def plan(out=0, east=None):
    """Footprint with its four square corner notches, offset outward."""
    a, b, c, d = 20.11 + out, 14.73 + out, 15.81 + out, 16.56 + out
    e = a if east is None else east
    f = min(c, e - 1.2)
    return [(-a, -b), (-c, -b), (-c, -d), (f, -d), (f, -b), (e, -b),
            (e, b), (f, b), (f, d), (-c, d), (-c, b), (-a, b)]


def rect(w, d):
    return [(-w, -d), (w, -d), (w, d), (-w, d)]


def rim(m, outer, inner, low, top, paint):
    """The level top and inner face of a parapet."""
    m.cap(outer, top, paint, [inner[::-1]])
    m.sides(inner[::-1], low, inner[::-1], top, paint)


def faces():
    """Start point, direction, outward normal, pane width and panes in each bay."""
    long, short = 31.62 / 22, 29.46 / 20
    south, west = [2, *[3] * 6, 2], [1, *[3] * 6, 1]
    yield (-15.81, -16.56), (1, 0), (0, -1), long, south
    yield (20.11, -14.73), (0, 1), (1, 0), short, west
    yield (15.81, 16.56), (-1, 0), (0, 1), long, south
    yield (-20.11, 14.73), (0, -1), (-1, 0), short, west
    for x, y, s in ((-20.11, -14.73, 1), (15.81, -14.73, 1), (20.11, 14.73, -1), (-15.81, 14.73, -1)):
        yield (x, y), (s, 0), (0, -s), 4.3 / 3, [3]


def build(m):
    pane = glass(DARK)
    lights = window(DARK), warm(DARK)

    def panel(at, along, out, s, t, low, top, paint, off):
        x, y = at[0] + out[0] * off, at[1] + out[1] * off
        p, q = [(x + along[0] * v, y + along[1] * v) for v in (s, t)]
        m.quad((*p, low), (*q, low), (*q, top), (*p, top), paint)

    # Street level sits behind granite piers, with a deeper arcade on Front Street.
    lobby = plan(-1.2, 15.7)
    m.sides(lobby, -3, lobby, 5, pane)
    for v in (-12.94, -4.31, 4.31, 12.94):
        for s in (-1, 1):
            m.box(v, s * 15.9, -3, 1.3, 1.1, 7.8, GRANITE, top=False, bottom=False)
            m.box(s * 19.45, v, -3, 1.1, 1.3, 7.8, GRANITE, top=False, bottom=False)
    for x, w in ((-8.6, 3.2), (.5, 6.4), (8.6, 2.4)):
        panel((x, -15.36), (1, 0), (0, -1), -w / 2, w / 2, .5, 3.5, lights[1], .06)
    m.box(.5, -18.5, 4.2, 8, 3.9, .4, metal('8d9292'))
    if m.detail:
        for i in range(5):
            m.box(-2.7 + i * 1.6, -18.5, 4.6, .16, 3.7, .12, metal('5b6266'), bottom=False)

    # Window strips run behind projecting ivory spandrels.
    wall, near, rib = plan(), plan(.08), plan(.38)
    for ledges, low, top in ((PODIUM, 4.75, 28.33), (TOWER, SOFFIT, 136.1)):
        if not m.detail:
            # Four-metre bands alias at city scale. This finish filters the same
            # floor rhythm and scattered rooms at the average facade color.
            m.sides(rib, low, rib, top, curtain('c4bfb2'))
            continue
        m.sides(wall, low, wall, top, pane)
        for i, z in enumerate(ledges):
            base = low if not i else z - RIBS
            m.sides(rib, base, rib, z - 1, IVORY)
            m.cap(rib, z - 1, IVORY, [near[::-1]])
            m.sides(near, z - 1, near, z - .6, SHADE)
            m.sides(rib, z - .6, rib, z, IVORY)
            m.cap(rib, z, IVORY, [near[::-1]])
            m.sides(near, z, near, z + SILL, PANEL)
        for side, (at, along, out, step, bays) in enumerate(faces()):
            count = 0
            for b, size in enumerate(bays):
                if b:
                    # A continuous fin marks every structural bay.
                    s = count * step
                    x, y = (at[k] + along[k] * s + out[k] * .29 for k in (0, 1))
                    w, d = (.3, .58) if along[0] else (.58, .3)
                    m.box(x, y, low, w, d, top - low, IVORY, bottom=False)
                for j in range(1, size):
                    s = (count + j) * step
                    panel(at, along, out, s - .06, s + .06, low, top, PANEL, .055)
                for z in ledges:
                    n = crc32(f'{side}/{b}/{z:.1f}'.encode())
                    busy = crc32(f'floor {z:.1f}'.encode()) % 24
                    if n % 100 >= 17 + busy:
                        continue
                    wide = min(size, 1 + (n >> 8) % 3)
                    j = count + (n >> 12) % (size - wide + 1)
                    panel(at, along, out, j * step + .1, (j + wide) * step - .1,
                          z + SILL + .06, z + SILL + 1.56, lights[(n >> 16) % 3 == 0], .04)
                count += size

    # Podium cornice and the recessed floor above it.
    m.sides(rib, 28.33, rib, GAP, IVORY)
    m.cap(rib, GAP, 'b9b5a9')
    back = plan(-2.6)
    m.sides(back, GAP, back, SOFFIT, glass('2c343b'))
    for v in (-12.94, -4.31, 4.31, 12.94):
        for s in (-1, 1):
            m.box(v, s * 15.4, GAP, 1, 1, SOFFIT - GAP, SHADE, top=False, bottom=False)
            m.box(s * 18.95, v, GAP, 1, 1, SOFFIT - GAP, SHADE, top=False, bottom=False)

    # Blank top band, roof terrace and the large screened penthouse.
    m.sides(rib, 136.1, rib, PARAPET, IVORY)
    inner = plan(-.45)
    rim(m, rib, inner, DECK, PARAPET, IVORY)
    m.cap(inner, DECK, 'b9b3a4')
    outer, inside = rect(13.45, 12.05), rect(13.05, 11.65)
    m.sides(outer, DECK, outer, SCREEN, 'dddcd5')
    rim(m, outer, inside, UPPER_DECK, SCREEN, 'dddcd5')
    m.cap(inside, UPPER_DECK, 'b4b9bb')
    m.box(-.5, 1.1, UPPER_DECK, 9, 2.1, SCREEN - UPPER_DECK, 'd2d4d1', bottom=False)
    m.box(1.1, -1.45, UPPER_DECK, 5.4, 2.9, SCREEN - UPPER_DECK, 'c3c7c6', bottom=False)
    m.quad((-.5, -2.3, SCREEN + .04), (2.6, -2.3, SCREEN + .04),
           (2.6, -.5, SCREEN + .04), (-.5, -.5, SCREEN + .04), '4d565b')
    if m.detail:
        m.box(-8.4, -6.8, UPPER_DECK, 7.4, 7.4, .08, 'a0aaa9', bottom=False)
        for x, y in ((3.9, 9.6), (1.6, 10.1), (4.8, 6.9)):
            m.box(x, y, UPPER_DECK, 1.3, 1.1, .5, 'd7d9d6', bottom=False)
