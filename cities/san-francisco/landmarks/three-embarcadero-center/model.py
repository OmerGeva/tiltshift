"""Three Embarcadero Center: three stepped slabs above a terraced podium.

Local measurements in metres. See source.json for evidence and estimates.
"""
from hashlib import blake2s
from art import glass, warm, window

PLACE = {'name': 'Three Embarcadero Center',
 'at': [-122.39726091, 37.79494503],
 'angle': 9.034,
 'group': 'building',
 'order': 86,
 'view': [0, 12, 50, 17.3, 56, 212],
 'detail': 54,
 'replace': [[[26.75, 35.85], [27.69, 35.73], [27.58, 39.97], [-44.44, 39.97], [-44.47, 35.61],
              [-43.0, 35.76], [-43.19, 34.05], [-44.31, 34.06], [-44.46, 29.66], [-40.99, 29.93],
              [-40.66, 24.14], [-39.5, 23.95], [-39.52, 22.41], [-40.55, 22.36], [-40.65, 18.08],
              [-39.53, 18.09], [-39.61, 16.37], [-44.37, 16.27], [-44.29, 12.23], [-43.12, 12.16],
              [-43.18, 10.58], [-44.37, 10.63], [-44.29, 6.55], [-39.86, 6.55], [-40.03, 4.31],
              [-42.32, 4.27], [-42.64, -0.29], [-39.66, -0.28], [-39.4, -14.16], [-67.68, -14.11],
              [-67.68, -17.27], [-44.31, -17.17], [-44.2, -37.56], [-11.38, -37.64], [-10.53, -39.97],
              [3.74, -39.87], [4.34, -37.96], [37.1, -37.84], [37.18, -2.13], [34.58, -2.18],
              [34.51, -0.89], [65.82, -0.93], [65.82, 0.48], [67.68, 0.49], [67.65, 7.43], [34.1, 7.48],
              [34.0, 9.47], [35.63, 9.7], [35.7, 11.64], [34.13, 11.83], [34.38, 21.24], [27.75, 21.52],
              [27.79, 22.47], [26.82, 22.52], [26.9, 24.38], [32.77, 24.4], [32.63, 28.34],
              [31.17, 28.34], [31.21, 29.93], [33.72, 29.95], [33.52, 34.02], [26.91, 34.05]]]}

STONE = 'dad5c8'      # precast ribs and crowns
SPANDREL = 'bdb8ab'
PODIUM = 'b5b0a3'     # poured concrete
PAVING = 'cbb9a5'
ROOF = 'd3d3ce'
IVY = '5f7f4b'
PANE = glass('34424d')
SHOP = glass('46626a')
# Dark by day, lit at night.
ROOM, LAMP = window('485259'), warm('525a5c')

DECK = 7.3                          # podium terrace
SHOULDER, SHOULDER_TOP = 113.4, 114.6
ROOF_Z, TOP = 125.1, 126.2
FIRST, FLOOR = 11.5, 3.7            # first window storey, storey height
OUTER, CORE = (0, 27), (0, 29)      # window storeys
BAY = 1.45

# Counterclockwise roof outlines. The west ends have a narrow central groove.
SOUTH = [(-45, 5.8), (21.9, 5.8), (21.9, 11.3), (26.7, 11.3), (26.7, 17), (-45, 17)]
MIDDLE = [(-41.3, 17), (27.9, 17), (27.9, 22.7), (32.7, 22.7), (32.7, 28.4), (-41.3, 28.4)]
NORTH = [(-45, 28.4), (33.9, 28.4), (33.9, 34.4), (27.8, 34.4), (27.8, 39.97), (-45, 39.97)]
PAVILIONS = [(-44.6, -37.9, -11.2, -14), (3.9, -37.9, 37.2, -2.1)]
COURT = [(-7.8, -20), (.7, -20), (.7, -8), (-7.8, -8)]
TERRACE = [(-44.4, -37.6), (-11.3, -37.6), (-11.3, -29.5), (4.1, -29.5), (4.1, -37.7),
           (37, -37.7), (37, -2.1), (35.9, -2.1), (35.9, 45), (17, 45), (17, 39.9),
           (-24, 39.9), (-24, 45), (-43.5, 45), (-43.5, 5.9), (-29.5, 5.9), (-29.5, -10),
           (-39.4, -10), (-39.4, -14.1), (-44.4, -14.1)]


def chance(*key):
    return int.from_bytes(blake2s(repr(key).encode(), digest_size=2).digest()) / 65535


def facade(m, a, b, low, high, storeys):
    """Stacked glass and spandrels behind continuous vertical precast ribs."""
    w = m.wall(a, b)
    def strip(z, top, color):
        out = 0 if m.detail or color == PANE else .2
        m.quad(w.pt(0, z, out), w.pt(w.length, z, out),
               w.pt(w.length, top, out), w.pt(0, top, out), color)
    if w.length < 2:
        return strip(low, high, SPANDREL)
    if not m.detail:
        strip(low, high, PANE)     # one sheet behind the spandrels from afar
    z = low
    n = max(2, round(w.length / BAY))
    step = w.length / n
    for k in range(*storeys):
        sill = FIRST + k * FLOOR + .85
        strip(z, sill, SPANDREL)
        z = sill + 2.4
        if m.detail:
            strip(sill, z, PANE)
        # Tenants occupy short runs of rooms, identical at both detail levels.
        # From afar one panel spans a run, still divided by the ribs in front.
        for j in range(0, n, 3):
            if chance(a, k, j) >= .27:
                continue
            tint = ROOM if chance(k, a, j) < .7 else LAMP
            on = [i for i in range(j, min(j + 3, n)) if chance(b, k, i) < .7]
            if m.detail or len(on) < 2 or on[-1] - on[0] >= len(on):
                for i in on:
                    w.panel((i + .5) * step, sill, step * .66, 2.4, tint, .1 if m.detail else .2)
            else:
                w.panel((on[0] + on[-1] + 1) / 2 * step, sill, (len(on) - .34) * step, 2.4, tint, .2)
    strip(z, high, STONE)
    for i in range(n + 1):
        s = min(max(i * step, .25), w.length - .25)
        r = .25
        if not m.detail:
            w.panel(s, low, 2 * r, high - low, STONE, .4)
            continue
        l, c, d, e = (w.xy(s - r), w.xy(s - r, .36), w.xy(s + r, .36), w.xy(s + r))
        for p, q in ((l, c), (c, d), (d, e)):
            m.quad((*p, low), (*q, low), (*q, high), (*p, high), STONE)
        m.quad(*[(*p, high) for p in (l, c, d, e)], STONE)
        # The blank crown and base carry a second rib in every bay.
        if i < n:
            for u, v in ((low, FIRST + storeys[0] * FLOOR + .7), (z + .15, high)):
                if v - u > 1:
                    w.panel((i + .5) * step, u, .36, v - u, STONE, .22)


def inset(ring, d):
    """Offset an axis-aligned counterclockwise ring inward."""
    out = []
    for i, (x, y) in enumerate(ring):
        (px, py), (nx, ny) = ring[i - 1], ring[(i + 1) % len(ring)]
        dx = dy = 0
        for ax, ay, bx, by in ((px, py, x, y), (x, y, nx, ny)):
            if abs(ay - by) < 1e-6:
                dy = d if bx > ax else -d
            else:
                dx = -d if by > ay else d
        out.append((x + dx, y + dy))
    return out


def roof(m, ring, z, top):
    well = inset(ring, .7)
    m.cap(ring, top, STONE, [well])
    m.sides(well[::-1], z, well[::-1], top, STONE)
    m.cap(well, z, ROOF)


def tower(m):
    for ring, base in ((SOUTH, 17), (NORTH, 28.4)):
        for a, b in zip(ring, ring[1:] + ring[:1]):
            if a[1] == b[1] == base:        # party wall with the middle slab
                if base == 17:
                    facade(m, (-41.3, 17), (-45, 17), DECK, SHOULDER_TOP, OUTER)
                else:
                    facade(m, (-45, 28.4), (-41.3, 28.4), DECK, SHOULDER_TOP, OUTER)
                    facade(m, (32.7, 28.4), (33.9, 28.4), DECK, SHOULDER_TOP, OUTER)
            elif a[0] == b[0] == -45:
                west(m, a, b, SHOULDER_TOP, OUTER)
            else:
                facade(m, a, b, DECK, SHOULDER_TOP, OUTER)
        roof(m, ring, SHOULDER, SHOULDER_TOP)
    facade(m, (-41.3, 17), (26.7, 17), SHOULDER, TOP, (28, 29))
    facade(m, (26.7, 17), (27.9, 17), DECK, TOP, CORE)
    for a, b in zip(MIDDLE[1:4], MIDDLE[2:5]):
        facade(m, a, b, DECK, TOP, CORE)
    facade(m, MIDDLE[4], MIDDLE[5], SHOULDER, TOP, (28, 29))
    west(m, MIDDLE[5], MIDDLE[0], TOP, CORE)
    roof(m, MIDDLE, ROOF_Z, TOP)
    # Cooling well with five fans, and the two low equipment curbs.
    x0, y0, x1, y1 = -6.8, 19.5, 12.2, 26.5
    well = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    m.sides(well, ROOF_Z, well, 127.7, SPANDREL)
    inner = inset(well, .9)
    m.cap(well, 127.7, STONE, [inner])
    m.sides(inner[::-1], 126.7, inner[::-1], 127.7, SPANDREL)
    m.cap(inner, 126.7, '8d9190')
    for i in range(5):
        m.column(-3.9 + i * 3.3, 23, 126.7, 1.35, .7, 'b9bcb8', 14 if m.detail else 8,
                 cap='525c60')
    m.box(-28.2, 23, ROOF_Z, 4.4, 4, 1, 'b9bab4', bottom=False)
    m.box(-21.7, 24.4, ROOF_Z, 7.2, 2, 1.7, 'b9bab4', bottom=False)


def west(m, a, b, top, storeys):
    """A slab end: two window groups either side of a shadowed groove."""
    x, mid = a[0], (a[1] + b[1]) / 2
    p, q = (x, mid + .5), (x, mid - .5)
    facade(m, a, p, DECK, top, storeys)
    facade(m, q, b, DECK, top, storeys)
    # Set a narrow dark reveal between the projecting ribs.
    m.quad((*p, DECK), (*q, DECK), (*q, top), (*p, top), '68675f')


def shops(m, a, b):
    """Recess-dark shopfronts below a deep concrete planter wall."""
    w = m.wall(a, b)
    n = max(1, round(w.length / 4.6))
    step = w.length / n
    for i in range(n):
        s = (i + .5) * step
        w.panel(s, .35, step - .7, 3, SHOP, .08)
        if chance(a, i) < .5:
            w.panel(s, .7, step * .42, 1.9, ROOM, .16)
    if m.detail:
        w.box(w.length / 2, 3.45, w.length, .3, .3, SPANDREL, .15)


def pavilion(m, x0, y0, x1, y1):
    """Glazed upper shops under a roof with an open concrete pergola edge."""
    outer = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    beam, core, room = inset(outer, .55), inset(outer, 3.3), inset(outer, 3.8)
    low, top = 9.9, 11.2
    m.sides(room, DECK, room, low, SHOP)
    m.sides(core, low, core, top, PODIUM)
    m.cap(core[::-1], low, PODIUM)
    m.cap(core, top, ROOF)
    m.sides(outer, low, outer, top, PODIUM)
    m.sides(beam[::-1], low, beam[::-1], top, PODIUM)
    m.cap(outer, top, STONE, [beam])
    m.cap(outer[::-1], low, PODIUM, [beam[::-1]])
    for x, y in core:
        m.box(x, y, DECK, .9, .9, low - DECK, PODIUM, top=False, bottom=False)
    for a, b in zip(core, core[1:] + core[:1]):
        w = m.wall(a, b)
        n = round(w.length / 1.7)
        for i in range(n + 1):
            s = w.length * i / n
            if m.detail:
                w.box(s, 10.2, .3, 2.75, .9, STONE, 1.375)
            elif i % 2 == 0:
                m.quad(w.pt(s - .3, 11.1), w.pt(s - .3, 11.1, 2.75),
                       w.pt(s + .3, 11.1, 2.75), w.pt(s + .3, 11.1), STONE)
        # A few occupied rooms, in the same places from afar.
        for i in range(round(w.length / 3)):
            if chance(a, 'room', i) < .32:
                w.panel(2 + i * 3, 7.7, 1.5, 1.6, ROOM, -.38)


def podium(m):
    m.sides(TERRACE, -3, TERRACE, DECK, PODIUM)
    m.cap(TERRACE, DECK, PAVING, [COURT[::-1]])
    m.sides(COURT[::-1], .3, COURT[::-1], DECK, PODIUM)
    m.cap(COURT, .3, PAVING)
    base = [(-45, 5.8), (-29.5, 5.8), (-29.5, 39.97), (-45, 39.97)]
    m.sides(base, -3, base, DECK, PODIUM)
    m.cap([(-45, 5.8), (-43.5, 5.8), (-43.5, 39.97), (-45, 39.97)], DECK, PODIUM)
    # Stair landing and planted rotunda facing the footbridge to Two.
    m.box(-34.45, -2.1, -3, 9.9, 15.8, 5.5, PAVING, bottom=False)
    m.column(-34.4, -4.2, 2.5, 4.1, .8, PODIUM, 24 if m.detail else 12)
    m.column(-34.4, -4.2, 3.3, 1.7, .5, IVY, 12)
    for a, b in ((0, 1), (4, 5), (5, 6), (7, 8), (8, 9), (12, 13), (19, 0)):
        shops(m, TERRACE[a], TERRACE[b])
    shops(m, (-45, 39.97), (-45, 5.8))
    shops(m, (17, 39.9), (-24, 39.9))
    for plan in PAVILIONS:
        pavilion(m, *plan)
    m.column(20.7, -21, 11.2, 8, 2.2, STONE, 40 if m.detail else 20, cap=ROOF)
    # Glass entrance canopy between the pavilions.
    m.box(-3.6, -34.8, 6.05, 15.2, 10.4, .16, glass('9db4ae'))
    for i in range(6):
        m.box(-11 + i * 2.96, -34.8, 6.22, .22, 10.4, .22, STONE, bottom=False)
    for x in (-10.6, -3.6, 3.4):
        m.box(x, -39.4, -1, .5, .5, 7.05, PODIUM, top=False, bottom=False)
    # Planters on the terrace edge. Ivy spills over the street walls.
    for x, y, w, d in ((-27.9, -36.9, 31, .9), (20.5, -36.9, 31, .9), (36.3, -20, .9, 33),
                       (-43.7, -26, .9, 21), (-33.7, 44.2, 18, 1), (26, 44.2, 17, 1),
                       (35.1, 28, .9, 21), (-3.5, -21.2, 9, .9)):
        m.box(x, y, DECK, w, d, .75, IVY, bottom=False)
    if m.detail:
        for a, b, spans in ((TERRACE[0], TERRACE[1], (4, 14, 26)),
                            (TERRACE[4], TERRACE[5], (5, 17, 28)),
                            (TERRACE[5], TERRACE[6], (6, 19, 30))):
            w = m.wall(a, b)
            for s in spans:
                w.panel(s, 5.2, 5, 2.85, IVY, .12)
                w.panel(s + 1, 4.3, 2.2, .9, IVY, .12)


def footbridge(m, x0, x1, y0, y1, low, deck, rail, edge, planted=False):
    """An open deck. The street remains clear below."""
    x, y, w, d = (x0 + x1) / 2, (y0 + y1) / 2, x1 - x0, y1 - y0
    m.box(x, y, low, w, d - 2 * edge, deck - low, PODIUM, top=PAVING)
    for yy in (y0 + edge / 2, y1 - edge / 2):
        m.box(x, yy, low, w, edge, rail - low, PODIUM, top=IVY if planted else STONE)


def build(m):
    podium(m)
    tower(m)
    footbridge(m, -67.6, -44.4, -17.3, -14.1, 6, 7.3, 8.2, .3)
    footbridge(m, -67, -45, 23.8, 28.3, 6, 7.3, 8.2, .3)
    footbridge(m, 37, 67.4, -.9, 7.4, 4.3, 5.3, 6.4, 1.5, True)
    for a, b in ((37, 40.5), (67.4, 64)):       # steps up to each terrace
        lo, hi = min(a, b), max(a, b)
        za, zb = (7.3, 5.32) if a < b else (5.32, 7.3)
        m.quad((lo, .6, za), (hi, .6, zb), (hi, 5.9, zb), (lo, 5.9, za), PAVING)
    # Terrace trees. Positions rounded from separate canopy returns.
    for i in range(3):
        for j in range(3):
            m.tree(-22.5 + 4 * i, -12.4 + 4 * j, DECK, 6.6)
    for x, y, h in ((-27, 1.8, 3), (-19, 1.8, 4), (8, 1.8, 4), (-7.5, -28, 3.6), (-3.5, -28, 3.6),
                    (1, -28, 3.6), (32, 8, 4), (32, 13, 4), (34, 10.5, 4),
                    (-3.6, -14, 9)):
        m.tree(x, y, .3 if h == 9 else DECK, h)
    for x in (44, 49, 54, 59):
        m.tree(x, 6.6, 6.4, 3)
        m.tree(x, -.1, 6.4, 2.6)
