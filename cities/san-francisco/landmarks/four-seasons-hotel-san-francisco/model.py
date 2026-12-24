"""Four Seasons Hotel San Francisco. Local measurements in metres. See source.json.

+X faces Market Street, +Y faces Yerba Buena Lane. The tower is an L. A tapered
blade along Market rises above both lower roofs, over an unbroken podium.
"""
from zlib import crc32
from art import ashlar, edges, glass, metal, warm, window

PLACE = {'name': 'Four Seasons Hotel San Francisco',
 'at': [-122.40427536, 37.78624142],
 'angle': 136.715,
 'group': 'building',
 'order': 92,
 'view': [4, 0, 60, 17.8, 57, 192],
 'detail': 54,
 # Spans the roofed notch in the footprint. The survey block's centre lies there.
 'replace': [[[27.11, -25.41], [26.97, -29.18], [41.02, -29.72], [41.2, -30.39], [43.21, 17.0],
              [38.31, 17.16], [36.08, 32.37], [27.41, 33.73], [27.15, 30.85], [13.72, 33.21],
              [-28.68, 32.51], [-28.65, 33.31], [-40.86, 33.73], [-43.21, -33.04], [-21.62, -33.73], [-21.37, -25.82], [12.36, -26.39],
              [12.42, -24.86]]]}

# Tower corners, counterclockwise, from laser returns on the walls.
A, B, C, D = (-4.4, -25.6), (19.4, -26.4), (19.6, -29.4), (32.2, -30.0)
E, F, G, H = (34.8, 15.9), (32.7, 29.5), (24.3, 30.5), (24.3, 32.2)
I, J, K, L = (13.1, 33.5), (7.4, -3.4), (-11.7, -4.7), (-11.9, -17.0)
M = (-4.1, -17.0)
TOWER = [A, B, C, D, E, F, G, H, I, J, K, L, M]
ROOF, CROWN = 122.5, 127.4
BASE, STOREY = 24.0, (ROOF - 24.0) / 30

PANE = glass('6b91a8')
SHADE = glass('8fb0b6')
SILVER = metal('bcc7cd')
WHITE = metal('d9dfe1')
BAND = glass('b9c5cb')        # spandrels stay quiet at night, unlike metal
PALE = glass('d3dadd')
TRIM = metal('8c9ba5')
DARK = metal('5b6a74')
STONE = ashlar('ddd5c6')
SLATE = metal('4b5660')
DECK = metal('b3aea4')
SHOP = glass('3f5665')


def pick(*key):
    return crc32(repr(key).encode()) % 1000


class Face:
    """One wall, measured in metres from its left end as seen from outside."""

    def __init__(self, m, a, b):
        self.m, self.wall, self.key = m, m.wall(a, b), (a, b)
        self.length = self.wall.length

    def panel(self, s0, s1, z0, z1, paint, out=.12):
        self.wall.panel((s0 + s1) / 2, z0, s1 - s0, z1 - z0, paint, out)

    def rib(self, s, width, depth, z0, z1, paint, top=True):
        """A projecting strip without its hidden back."""
        w = self.wall
        p, q = s - width / 2, s + width / 2
        for (a, i), (b, j) in (((p, 0), (p, depth)), ((p, depth), (q, depth)), ((q, depth), (q, 0))):
            self.m.quad(w.pt(a, z0, i), w.pt(b, z0, j), w.pt(b, z1, j), w.pt(a, z1, i), paint)
        if top:
            self.m.quad(w.pt(p, z1, 0), w.pt(p, z1, depth), w.pt(q, z1, depth), w.pt(q, z1, 0), paint)

    def storeys(self, s0, s1, first, last, spandrel, height=.95, bays=2.9, fins=None, depth=.45):
        """Window rows between spandrels. Occupied rooms match at both scales."""
        n = max(1, round((s1 - s0) / bays))
        step = (s1 - s0) / n
        for i in range(first, last):
            z = BASE + i * STOREY
            self.panel(s0, s1, z, z + height, spandrel)
            for j in range(n):
                p = s0 + j * step
                r = pick(self.key, i, j)
                if r < 105:
                    self.panel(p + .2, p + step - .2, z + height + .15, z + STOREY - .2,
                               (window if r < 70 else warm)('86a9bb'), .05)
                elif self.m.detail and r > 800:
                    self.panel(p + .1, p + step - .1, z + height, z + STOREY, SHADE, .04)
        z0, z1 = BASE + first * STOREY, BASE + last * STOREY
        if fins:
            count = n * 2 if self.m.detail else n
            for j in range(count + 1):
                self.rib(s0 + (s1 - s0) * j / count, .22, depth, z0, z1, fins, False)
        elif self.m.detail:
            for j in range(1, n):
                s = s0 + j * step
                self.panel(s - .07, s + .07, z0, z1, TRIM, .16)

    def pier(self, s0, s1, z0, z1, notches=0):
        """A pale full-height pier, with the small stacked windows seen beside it."""
        self.rib((s0 + s1) / 2, s1 - s0, .4, z0, z1, WHITE)
        if notches and self.m.detail:
            mid = (s0 + s1) / 2
            for i in range(notches, 30):
                z = BASE + i * STOREY + 1.0
                self.panel(mid - .45, mid + .45, z, z + 1.9, PANE, .46)


def ledge(m, ring, z, h, paint):
    m.prism(ring, z, z + h, paint, bottom=True)


def podium(m):
    # Back terrace at 17.9 m, glazed setback, then the low vaulted roof.
    low = [(-43, -33), (-21.6, -33.7), (-21.4, -25.8), (10, -25.5), (13.4, 33.3), (-41.4, 34.4)]
    m.prism(low, -3, 17.9, STONE, DECK)
    foot = [(-37.8, -24), (-21.4, -25.7), (8.5, -25.5), (13.2, 32.1), (-36.8, 32.9)]
    head = [(-35.9, -24), (-21.4, -25.7), (8.5, -25.5), (13.2, 32.1), (-35.2, 32.9)]
    m.prism(foot, 17.9, 22.7, PANE, TRIM, roof=head)
    m.prism([(-31, -25.4), (8.5, -25.4), (8.5, 3.7), (-31, 3.7)], 22.7, 23.8, SILVER, DECK)
    vault = [(-31.4, 23.8), (-26, 25.0), (-20, 25.9), (-12, 26.4), (-4, 26.25), (4, 25.6), (13, 24.6)]
    south, north = 32.0, 3.7
    for (x, z), (u, v) in zip(vault, vault[1:]):
        m.quad((x, north, z), (u, north, v), (u, south, v), (x, south, z), metal('a9b4ba'))
        m.quad((x, north, 22.7), (u, north, 22.7), (u, north, v), (x, north, z), SILVER)
        m.quad((u, south, 22.7), (x, south, 22.7), (x, south, z), (u, south, v), SILVER)
    x, z = vault[0]
    m.quad((x, south, 22.7), (x, north, 22.7), (x, north, z), (x, south, z), SILVER)
    # Taller service block at the east corner.
    m.prism([(-37.5, -33.1), (-21.7, -33.5), (-21.5, -23.6), (-37.3, -23.4)], 17.9, 27, STONE, DECK)
    m.prism([(-37.3, -23.4), (-21.5, -23.6), (-21.4, -16), (-37.1, -16)], 17.9, 28.6, SILVER, DECK)

    # Lane side and rear: glazed base with sparse upper openings.
    lane = Face(m, (13.4, 33.3), (-41.4, 34.4))
    rear = Face(m, (-41.4, 34.4), (-43, -33))
    for side, bays in ((lane, 9), (rear, 11)):
        step = side.length / bays
        for j in range(bays):
            side.panel(j * step + .5, (j + 1) * step - .5, .6, 5.2, SHOP)
            if pick(side.key, j) < 300:
                side.panel(j * step + .9, (j + 1) * step - .9, 1, 4.2, warm('8c948f'), .16)
            side.panel(j * step + .9, (j + 1) * step - .9, 12.2, 15.4, SHOP)
        side.panel(0, side.length, 5.9, 6.5, TRIM)
        side.panel(0, side.length, 17.1, 17.9, WHITE)
    if m.detail:
        for j in range(1, 24):
            t = j / 24
            m.beam((-37.8 + t, -16 + 48.9 * t, 17.9), (-35.9 + .7 * t, -16 + 48.9 * t, 22.7), .1, TRIM, 4)
        for j in range(8):                             # terrace planters
            m.box(-40.6 + j * .08, -12 + j * 5.8, 17.9, 1.2, 2.6, .8, '6f8a5f')
        for i in range(3):                             # rooflights beside the tower
            for j in range(3):
                m.box(-27 + i * 5, -13 + j * 5.2, 23.8, 1.8, 1.8, .45, SHOP)
        for j in range(1, 11):                         # standing seams across the vault
            y = north + (south - north) * j / 11
            for (x, z), (u, v) in zip(vault, vault[1:]):
                m.quad((x, y - .1, z + .05), (u, y - .1, v + .05), (u, y + .1, v + .05), (x, y + .1, z + .05), TRIM)


def market(m):
    """The pale six-storey street wing in front of the tower."""
    a, b = (41.1, -30.3), (42.1, 17.7)
    m.prism([(31.5, -30.2), a, b, (33.8, 17.7)], -3, 25.1, STONE, DECK)
    ledge(m, [(39.6, -30.3), (42.0, -30.4), (43.0, 18.5), (35.0, 18.5), (35.0, 16.9), (40.6, 16.9)],
          25.1, .5, SILVER)
    end = Face(m, b, (33.8, 17.7))
    end.panel(.3, 6.6, 19.6, 24.1, PANE)
    for s in (.3, 3.4, 6.6):
        end.rib(s, .55, .4, 19.6, 24.1, WHITE, False)
    f = Face(m, a, b)
    # Upper gallery of large windows between pale piers.
    n, s0, s1 = 11, 1.0, f.length - .4
    step = (s1 - s0) / n
    f.panel(s0, s1, 19.6, 24.1, PANE)
    for j in range(n + 1):
        f.rib(s0 + j * step, .55, .4, 19.6, 24.1, WHITE, False)
    for j in (1, 4, 5, 9):
        f.panel(s0 + j * step + .5, s0 + (j + 1) * step - .5, 20, 23.7, warm('7f98a2'), .16)
    # Projecting glass box over the shops, turning the lane corner.
    box = [(41.0, -8.6), (42.6, -8.6), (43.1, 18.4), (34.5, 18.4), (34.5, 17.0), (41.0, 17.0)]
    m.prism(box, 6.6, 18.5, PANE, SILVER, bottom=True)
    glazed = [Face(m, box[1], box[2]), Face(m, box[2], box[3])]
    for side in glazed:
        for i in range(7):
            z = 6.6 + i * 1.9
            side.panel(0, side.length, z, z + (.28 if i % 2 else .5), SILVER, .1)
        bays = round(side.length / 2.7)
        step = side.length / bays
        for j in range(bays):
            if m.detail and j:
                side.panel(j * step - .06, j * step + .06, 6.6, 18.5, WHITE, .14)
            for i in (0, 1, 2):
                if pick(side.key, i, j) < 170:
                    side.panel(j * step + .3, (j + 1) * step - .3, 7.3 + 3.8 * i, 8.4 + 3.8 * i,
                               warm('7f98a2'), .06)
    # Shopfronts, a louvre line and slots in the stone.
    for lo, hi in ((1, 8.2), (22.2, 28), (28.6, 34.4), (35, 40.8), (41.4, 47.2)):
        f.panel(lo, hi, .5, 5.4, SHOP)
        for t in (.18, .62):
            f.panel(lo + (hi - lo) * t, lo + (hi - lo) * (t + .2), .8, 3.6, warm('a59c86'), .17)
        if m.detail:
            for t in (1 / 3, 2 / 3):
                f.panel(lo + (hi - lo) * t - .07, lo + (hi - lo) * t + .07, .5, 5.4, SILVER, .2)
    f.panel(.6, 21.4, 6.5, 7.3, TRIM)
    if m.detail:
        for z in (11.2, 13.6):
            f.panel(9.5, 20, z, z + .5, SHOP)
        for z in (9.4, 16.2, 18.6):
            f.panel(.3, 21.2, z, z + .07, 'bdb4a5')
    # Dark stone portal and the glass canopy over the hotel door.
    f.rib(9.9, 2.5, .45, 0, 13.0, SLATE)
    f.panel(11.2, 20.6, 0, 6.2, SLATE, .14)
    f.panel(12, 18.6, .2, 3.9, warm('b79d72'), .2)
    w = f.wall
    m.prism([w.xy(11.2, .1), w.xy(11.2, 2.7), w.xy(20.4, 2.7), w.xy(20.4, .1)], 4.3, 4.55,
            metal('a9c3cd'), bottom=True)
    # Low glazed pavilion on the lane corner.
    low = [(33, 17.5), (38.2, 17.5), (36, 32.8), (25, 33.9), (25, 29)]
    m.prism(low, -3, 8.8, SHOP, DECK)
    for p, q in ((low[1], low[2]), (low[2], low[3])):
        g = Face(m, p, q)
        g.panel(0, g.length, 8.0, 8.8, WHITE)
        g.panel(0, g.length, 4.5, 4.8, SILVER)
        bays = round(g.length / 2.7)
        for j in range(bays):
            s = g.length * j / bays
            if j % 3 == 1:
                g.panel(s + .4, s + 2.2, .7, 4.1, warm('a59c86'), .06)
            if m.detail:
                g.panel(s, s + .14, -.2, 8, SILVER, .16)


def tower(m):
    m.prism(TOWER, -3, ROOF, PANE, DECK)
    f = {k: Face(m, a, b) for k, a, b in zip('ABCDEFGHIJKLM', TOWER, TOWER[1:] + TOWER[:1])}
    # Market front: even ribbons under a tall top gallery, bending at the west corner.
    f['D'].pier(0, 2.2, 25.6, ROOF, 1)
    f['D'].storeys(2.2, f['D'].length, 0, 28, BAND, .85)
    f['E'].storeys(0, f['E'].length, -4, 28, BAND, .85)
    for k, spots in (('D', (2.6, 11.4, 20.2, 29, 37.6, 45.4)), ('E', (6.6, 13.2))):
        for s in spots:
            f[k].rib(s, .8, .75, BASE + 28 * STOREY, ROOF, WHITE, False)
        f[k].panel(0, f[k].length, BASE + 28 * STOREY, BASE + 28 * STOREY + .55, WHITE)
    # Lane end: glass, pale pier with stacked windows, then the blade.
    f['F'].storeys(0, 6.2, -4, 28, BAND, .85)
    f['F'].pier(6.3, f['F'].length, 8.8, ROOF, -4)
    f['H'].storeys(.5, f['H'].length, -5, 30, BAND, .85)
    # Broad garden face.
    f['I'].storeys(0, f['I'].length - 2.6, 1, 30, BAND, .8)
    f['I'].pier(f['I'].length - 2.6, f['I'].length - .1, BASE, ROOF, 1)
    # Short wing: closely finned return, white framed end and a recessed bay.
    f['J'].storeys(.3, f['J'].length - .5, 0, 30, DARK, .8, 2.4, SILVER, .4)
    f['K'].pier(0, 1.2, 23.8, 123.6)
    f['K'].pier(f['K'].length - 1.5, f['K'].length, 23.8, 123.6)
    f['K'].storeys(1.2, f['K'].length - 1.5, 0, 30, PALE, 1.0, 2.4)
    f['L'].storeys(0, f['L'].length, 0, 30, BAND, .85)
    f['M'].storeys(.3, f['M'].length, 0, 30, BAND, .85)
    f['A'].storeys(0, f['A'].length, 1, 30, BAND, .85)
    # Sharp north end: white fins crossing white floor bands.
    f['C'].storeys(.6, f['C'].length - .4, 1, 30, PALE, .95, 2.4, WHITE, .5)

    # Lower roofs, with a thin brim cantilevered over the Market front.
    ledge(m, [(30.4, -24.6), (33.3, -24.6), (35.8, 16.2), (33.7, 30.6), (24.4, 31.6), (24.4, 29.8),
              (31.7, 28.6), (33.6, 15.8)], ROOF, .45, WHITE)
    for a, b in ((A, B), (J, K), (K, L), (L, M), (M, A)):
        w = m.wall(a, b)
        w.box(w.length / 2, ROOF, w.length, .7, 1.1, WHITE, -.35)
    # The blade's crown is a hollow screen around the mechanical well.
    outer = [(19.6, -29.4), (32.2, -30), (24.3, 32.2), (13.1, 33.5), (7.3, -5.6)]
    inner = [(21.6, -26), (30.6, -26.4), (23.4, 29.6), (15.8, 30.2), (10.8, -5.2)]
    m.sides(outer, ROOF, outer, CROWN, WHITE)
    m.sides(inner[::-1], ROOF, inner[::-1], CROWN, SILVER)
    m.cap(outer, CROWN, SILVER, [inner[::-1]])
    slot = Face(m, outer[3], outer[4])
    slot.panel(4, 26, 123.7, 126, SLATE)
    for j in range(1, 6):
        slot.panel(4 + j * 22 / 6 - .3, 4 + j * 22 / 6 + .3, 123.7, 126, WHITE, .2)
    # Cooling plant and lift rooms measured inside the well.
    m.box(18.1, 6.8, ROOF, 8.0, 9.4, 6.5, SILVER)
    m.box(16.7, -6.8, ROOF, 8.8, 11.4, 6.5, WHITE)
    m.box(22.6, -16.6, ROOF, 6.2, 6.8, 5.0, SILVER)
    if m.detail:
        for y in (4.4, 9.2):
            m.column(18.1, y, 129, 2.1, .5, TRIM, 16, cap=SLATE)
            m.box(18.1, y, 129.52, 3.7, .25, .08, SILVER)
            m.box(18.1, y, 129.52, .25, 3.7, .08, SILVER)
        for y, x0, x1 in ((25, 15.1, 24.0), (20, 14.4, 24.6), (15, 13.7, 25.2)):
            m.beam((x0, y, 126.9), (x1, y, 126.9), .2, TRIM, 4)
        for x, y, w, d, h in ((-7, -10, 4, 3, 1.6), (0, -9, 3, 5, 1.2), (2, -20, 5, 3, 1.5),
                              (9, -19, 3, 4, 1.3), (31.3, 4, 1.6, 6, 1.1), (31, -9, 1.6, 5, 1.1)):
            m.box(x, y, ROOF, w, d, h, SILVER)
        for y in range(-20, 28, 6):                    # ribs joining crown and brim
            t = (y + 30) / 62.2
            m.beam((32.2 - 7.9 * t, y, 124), (33 + y * .03, y, 122.9), .13, TRIM, 4)


def build(m):
    podium(m)
    market(m)
    tower(m)
