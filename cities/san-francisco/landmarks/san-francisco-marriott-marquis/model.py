"""San Francisco Marriott Marquis. Local measurements in metres. See source.json.

+X runs toward Market Street, -X toward Mission, +Y toward Fourth, -Y toward
Yerba Buena Lane. Two stepped room slabs are the same shape turned half a turn
around the crowned centre tower, so one recipe draws both.
"""
from math import cos, pi, sin

from art import Wall, curtain, edges, glass, metal, window

PLACE = {'name': 'San Francisco Marriott Marquis',
 'at': [-122.40454587, 37.78538943],
 'angle': 134.996,
 'group': 'building',
 'order': 79,
 'view': [-14, 0, 57, 17.1, 59, 35],
 'detail': 54,
 'replace': [[[75.64, -24.64], [75.86, -13.94], [57.9, -13.56], [57.81, -18.14], [30.21, -17.48],
              [30.39, 28.25], [29.63, 28.25], [29.65, 37.63], [-29.97, 37.21], [-29.98, 37.97],
              [-67.97, 37.96], [-67.97, 34.35], [-72.02, 34.29], [-71.96, 30.19], [-75.6, 30.15],
              [-75.86, -37.97], [-17.71, -37.97], [-17.6, -35.78], [-3.17, -36.39], [-3.11, -34.87],
              [8.08, -35.03], [8.05, -36.17], [52.7, -36.0], [52.69, -36.71], [59.13, -36.85],
              [59.26, -30.78], [67.19, -30.95], [67.33, -24.47]]]}
BASE = [[75.64, -24.64], [75.86, -13.94], [57.9, -13.56], [57.81, -18.14], [30.21, -17.48], [29.65, 37.63],
        [-67.97, 37.96], [-67.97, 34.35], [-72.02, 34.29], [-71.96, 30.19], [-75.6, 30.15], [-75.86, -37.97],
        [-17.71, -37.97], [-17.6, -35.78], [-3.17, -36.39], [-3.11, -34.87], [59.13, -36.85], [59.26, -30.78],
        [67.19, -30.95], [67.33, -24.47]]
ATRIUM = [(-63.5, -26), (-63.5, -16.5), (-40, -16.5), (-40, -26)]
COURT = [(-11.5, -14), (-11.5, 18.5), (29.2, 18.5), (29.2, -14)]
DECK = 24.5
FLOOR = 2.97
STONE = 'd3c7b5'
stone, trim, roof = STONE, 'e0d6c6', 'aaa598'
pane, dim = glass('3f4b55'), 'a39b90'
sky, dark = curtain('86a9c0'), curtain('55656f')
fanlight, wedge = glass('b4d6e4'), glass('7ea4b9')
rib, grid = metal('55666f'), metal('6b8494')

# West slab outlines, each as x0, x1, top, blue glass at the top, kind.
FLANK = [(-57, -52, 89, 6, 'room'), (-52, -47.5, 94.5, 11.5, 'room'), (-47.5, -42, 103, 0, 'fan'),
         (-42, -38.3, 98, 9, 'room'), (-38.3, -34.7, 98, 6, 'room'), (-34.7, -31, 98, 9, 'room'),
         (-31, -25.4, 103, 0, 'fan'), (-25.4, -21.2, 94.5, 11.5, 'room'), (-21.2, -16.2, 89, 6, 'room')]
MISSION = ([(-73, -69, 39.5), (-69, -65, 45.5), (-65, -61, 51.5), (-61, -57, 57.5)],
           [(-76, -72, 44), (-72, -68, 50), (-68, -64, 56), (-64, -59.5, 62)])
MARKET = ([(-68.3, -64.3, 39.5), (-64.3, -60.3, 45.5), (-60.3, -57, 51.5)],
          [(-71.3, -67, 43.7), (-67, -63, 50), (-63, -59.3, 56)])


def occupied(*key):
    """The same few rooms are awake at both levels of detail."""
    h = 2166136261
    for k in key:
        h = ((h ^ (round(k * 2) & 0xffff)) * 16777619) & 0xffffffff
    h ^= h >> 15
    return h % 100 < 15, 'ffd9a0' if h & 1024 else 'f3e3c4'


def rooms(m, w, s, z0, z1, width, high=1.55):
    """One vertical run of punched windows, one per floor."""
    n = int((z1 - z0) / FLOOR + .15)
    if n < 1:
        return
    x, y = w.xy(s)
    if not m.detail:
        w.panel(s, z0 + .8, width, n * FLOOR - 1.2, dim, .06)
    for f in range(n):
        z = z0 + .8 + f * FLOOR
        on, tint = occupied(x, y, z)
        if on:
            w.panel(s, z, width * .92, high, window(tint), .13)
        elif m.detail:
            w.panel(s, z, width, high, pane, .08)


def barrel(m, along, c, half, a, b, spring, rise, tint, ends=None):
    """A shallow vault between a and b on one axis, with closed gables."""
    n = 10 if m.detail else 6
    arc = [(c + half * cos(pi * i / n), spring + rise * sin(pi * i / n)) for i in range(n + 1)]
    put = (lambda q, t: (t, q[0], q[1])) if along == 'x' else (lambda q, t: (q[0], t, q[1]))
    lo, hi = (b, a) if along == 'x' else (a, b)
    for p, q in zip(arc, arc[1:]):
        m.quad(put(p, lo), put(p, hi), put(q, hi), put(q, lo), tint)
        m.tri(put((c, spring), lo), put(p, lo), put(q, lo), ends or tint)
        m.tri(put((c, spring), hi), put(q, hi), put(p, hi), ends or tint)


def arc(w, s, z, r, rise, out, n):
    return [w.pt(s + r * cos(pi * i / n), z + rise * sin(pi * i / n), out) for i in range(n + 1)]


def fan(m, w, s, z, r, rise, drop, foot):
    """The hotel's signature window: a fan over a tapering bay and a glass strip."""
    n = 8 if m.detail else 4
    rim = arc(w, s, z, r, rise, .15, n)
    hub = w.pt(s, z - .3 * r, 1.1)
    for p, q in zip(rim, rim[1:]):
        m.tri(hub, p, q, fanlight)
    k, low = .33 * r, z - drop
    m.quad(rim[-1], w.pt(s - k, low, .15), w.pt(s - k, low, 1), hub, wedge)
    m.tri(w.pt(s - k, low, 1), w.pt(s + k, low, 1), hub, wedge)
    m.quad(w.pt(s + k, low, 1), w.pt(s + k, low, .15), rim[0], hub, wedge)
    if low - foot > 1:
        w.panel(s, foot, 2 * k + .5, low - foot, sky, .12)
    if m.detail:
        for p in rim[::2]:
            m.beam(hub, p, .07, rib, 3)
        m.rail(rim, .2, trim, 4)


def loft(m, a, b, tint):
    for (p, q), (u, v) in zip(zip(a, a[1:]), zip(b, b[1:])):
        m.quad(p, q, v, u, tint)


def bay(m, w, plan, z0, z1, tint):
    """A faceted glass bay, closed above and below."""
    low, high = ([w.pt(s, z, o) for s, o in plan] for z in (z0, z1))
    loft(m, low, high, tint)
    for i in range(1, len(plan) - 1):
        m.tri(high[0], high[i], high[i + 1], tint)
        m.tri(low[0], low[i + 1], low[i], rib)


def long_crown(m, w, s):
    """Wide double arch over the long side of the tower."""
    n = 14 if m.detail else 8
    outer, inner = arc(w, s, 116.5, 10.3, 10.3, .3, n), arc(w, s, 116.5, 6.4, 6.4, 1.7, n)
    for (p, q), (u, v) in zip(zip(outer, outer[1:]), zip(inner, inner[1:])):
        m.quad(p, q, v, u, wedge)
    hub = w.pt(s, 116.5, 3.5)
    for p, q in zip(inner, inner[1:]):
        m.tri(hub, p, q, fanlight)
    bay(m, w, [(s - 6.4, .1), (s - 6.4, 1.7), (s - 3.2, 3.5), (s + 3.2, 3.5), (s + 6.4, 1.7), (s + 6.4, .1)],
        105, 116.5, sky)
    bay(m, w, [(s - 3.6, .1), (s - 2.4, 3), (s + 2.4, 3), (s + 3.6, .1)], 98, 105, sky)
    if m.detail:
        m.rail(outer, .24, trim, 4)
        m.rail(inner, .16, rib, 4)
        for p in inner[::2]:
            m.beam(hub, p, .09, rib, 3)


def end_crown(m, w, s):
    """Tall narrow fan at each end of the tower."""
    n = 10 if m.detail else 6
    outer, inner = arc(w, s, 120.7, 5.4, 5.4, .3, n), arc(w, s, 117.6, 4.7, 4.7, 1.9, n)
    for (p, q), (u, v) in zip(zip(outer, outer[1:]), zip(inner, inner[1:])):
        m.quad(p, q, v, u, wedge)
    hub = w.pt(s, 111.5, 1.6)
    for p, q in zip(inner, inner[1:]):
        m.tri(hub, p, q, fanlight)
    m.quad(inner[-1], w.pt(s - 4.7, 109.5, .2), w.pt(s - 1.3, 109.5, 1.6), hub, wedge)
    m.quad(w.pt(s + 1.3, 109.5, 1.6), w.pt(s + 4.7, 109.5, .2), inner[0], hub, wedge)
    m.tri(w.pt(s - 1.3, 109.5, 1.6), w.pt(s + 1.3, 109.5, 1.6), hub, wedge)
    if m.detail:
        m.rail(outer, .22, trim, 4)
        for p in inner[::2]:
            m.beam(hub, p, .09, rib, 3)


class Turned:
    """Draw in the west slab's coordinates, optionally turned half a turn."""

    def __init__(self, m, turned):
        self.m, self.turned = m, turned
        self.detail = m.detail

    def at(self, x, y):
        return (-33.8 - x, -31.8 - y) if self.turned else (x, y)

    def block(self, x0, x1, y0, y1, z0, z1, tint, top=roof):
        x, y = self.at((x0 + x1) / 2, (y0 + y1) / 2)
        self.m.box(x, y, z0, x1 - x0, y1 - y0, z1 - z0, tint, top=top, bottom=False)

    def wall(self, a, b):
        return Wall(self.m, self.at(*a), self.at(*b))

    def vault(self, along, c, half, a, b, spring, rise, tint):
        if self.turned:
            c, a, b = ((-31.8 - c, -33.8 - b, -33.8 - a) if along == 'x'
                       else (-33.8 - c, -31.8 - b, -31.8 - a))
        barrel(self.m, along, c, half, a, b, spring, rise, tint)


def slab(m, turned):
    t = Turned(m, turned)
    south, north = 4.3, -15.9
    flank, spine = MARKET if turned else MISSION
    foot = 33.5 if turned else DECK
    # The podium draws its own windows below its roof on both long sides.
    outer = DECK if turned else 27.5
    for x0, x1, top, blue, kind in [(*f, 0, 'room') for f in flank] + FLANK:
        behind = x0 > -35
        y0 = -5.9 if behind else north
        spring = top - 2.7 if kind == 'fan' else top
        t.block(x0, x1, y0, south, DECK - .3, spring - blue, stone, False if blue or kind == 'fan' else roof)
        if blue:
            t.block(x0, x1, y0, south, top - blue, top, sky)
        c, wide = (x0 + x1) / 2, x1 - x0
        faces = [(t.wall((x1, south), (x0, south)), outer)]
        if not behind:
            faces.append((t.wall((x0, north), (x1, north)), DECK))
        if kind == 'fan':
            t.vault('y', c, wide / 2, y0, south, spring, 2.7, stone)
        for w, base in faces:
            # The Fourth Street wing covers this side up to its own roof.
            if not turned and w is faces[0][0] and x1 > -29:
                base = 58.5
            if kind == 'fan':
                fan(m, w, wide / 2, spring, wide * .42, wide * .42, 8.5, base)
            elif x0 == -38.3 and w is faces[-1][0]:
                # A dark glazed slot separates each slab from the tower.
                w.panel(wide / 2, base, wide - .5, top - blue - base, dark, .1)
            else:
                stop = top - blue
                rooms(m, w, wide / 2, stop - int((stop - base) / FLOOR) * FLOOR, stop, 2.5)
    # Bands of windows on the stepped ends, one step above the next.
    last = foot
    for x0, x1, top in flank + [(-57, -52, 83)]:
        for y1, y0 in ((south, -1.8), (-10, north)):
            w = t.wall((x0, y1), (x0, y0))
            rooms(m, w, w.length / 2, last, top, w.length - 1.1)
            if m.detail and top < 80:
                w.box(w.length / 2, top, w.length, .22, .95, trim, -.3)
        last = top
    # The spine climbs through four small vaults to the tall one.
    last = foot
    for x0, x1, top in spine + [(spine[-1][1], -47, 94)]:
        t.block(x0, x1, -9.9, -1.9, DECK - .3, top - 2.6, stone, False)
        t.vault('x', -5.9, 4, x0, x1, top - 2.6, 2.6, stone)
        w = t.wall((x0, -1.9), (x0, -9.9))
        fan(m, w, 4, top - 2.6, 2.75, 2.4, 8.5 if top > 90 else 5.4, last - 2 if top > 90 else last - 2.5)
        last = top
    t.block(-42, -31, -9, -1, 98, 101, stone)


def tower(m):
    x0, x1, y0, y1 = -35.3, 1.4, -26, -5.9
    cx, cy = (x0 + x1) / 2, -15.95
    m.box(cx, cy, 11, x1 - x0, y1 - y0, 92.5, stone, top=False, bottom=False)
    m.box(cx, cy, 103.5, x1 - x0, y1 - y0, 19, sky, top=roof, bottom=False)
    m.box(cx, cy, 122.3, 21, 16.6, 3.2, metal('9b9d9c'), top=roof, bottom=False)
    for a, b in ((x0, cx - 10.5), (cx + 10.5, x1)):
        barrel(m, 'x', cy, 5.2, a, b, 122.4, 3.8, sky)
    for a, b in ((y0, y0 + 1.8), (y1 - 1.8, y1)):
        barrel(m, 'y', cx, 8.5, a, b, 122.4, 4.4, sky)
    for a, b in (((x0, y0), (x1, y0)), ((x1, y1), (x0, y1))):
        w = m.wall(a, b)
        long_crown(m, w, w.length / 2)
        # Beyond the slab the pier stands clear, down to the light court.
        base = DECK if a[1] == y0 else 12
        for s in (3, 9.6):
            rooms(m, w, s, base, 103, 2.4)
        w.panel(6.3, base, 1.7, 103.5 - base, sky, .12)
        w.panel(14.6, base, 5.2, 98 - base, dark, .1)
    for a, b in (((x0, y1), (x0, y0)), ((x1, y0), (x1, y1))):
        w = m.wall(a, b)
        end_crown(m, w, w.length / 2)
        base = DECK if a[0] == x0 else 12
        # Only the half beyond the slab shows below the crown.
        w.panel(11.9, base, 3.4, 109.5 - base, dark, .15)
        w.panel(17.4, base, 1.3, 91 - base, dark, .1)
        for z in (93, 96.6, 100.2):
            w.panel(17.4, z, 1.7, 1.5, pane, .08)
    if m.detail:
        # The crown's square glazing grid.
        for a, b in edges([(x0, y0), (x1, y0), (x1, y1), (x0, y1)]):
            w = m.wall(a, b)
            n = round(w.length / 2.3)
            for i in range(n + 1):
                w.panel(.1 + i * (w.length - .2) / n, 103.5, .15, 19, grid, .07)
            for i in range(1, 8):
                w.panel(w.length / 2, 103.5 + i * 2.375, w.length, .15, grid, .09)
        for x, y, w, d, h in ((-23, -13, 6, 4, 1.1), (-12, -18.5, 7, 3.6, 1.3), (-21, -20.5, 4, 3, .8)):
            m.box(x, y, 125.5, w, d, h, metal('83898b'), bottom=False)
    m.beam((-19.5, -13, 129), (-10.8, -24, 129), .4, metal('c9ccc9'), 4)
    m.beam((-17.5, -15.5, 125.5), (-17.5, -15.5, 129), .5, metal('83898b'), 5)


def fourth_street(m):
    """The lower dark glass wing with its single stone arch."""
    m.box(-13.2, 27.95, 11, 28.6, 18.9, 47, dark, top=roof, bottom=False)
    m.box(-19.5, 11.4, 11, 16, 14.4, 47, dark, top=roof, bottom=False)
    m.box(-29, 11.4, DECK, 3, 14.4, 15.5, stone, top=roof, bottom=False)
    for x, sign in ((-27.5, -1), (1.1, 1)):
        plan = [(x, 19), (x + sign * 4.8, 19), (x + sign * 4.8, 23), (x + sign * 6.4, 26), (x + sign * 6.4, 31),
                (x + sign * 4.8, 34), (x + sign * 4.8, 37.3), (x, 37.3)]
        m.prism(plan if sign > 0 else plan[::-1], 11, 52.2, dark, roof)
    for x, y, w, d in ((-22, 28, 7, 12), (-5, 28, 9, 12)):
        m.box(x, y, 58, w, d, 2.1, metal('a3a49f'), bottom=False)
    w = m.wall((6, 37.4), (-32.4, 37.4))
    for s, wide in ((7, 11), (31.4, 11)):
        w.box(s, DECK - .2, wide, 1.2, 15.4, stone, -.3, roof)
        front = m.wall(w.xy(s - wide / 2, .3), w.xy(s + wide / 2, .3))
        for k in (.2, .5, .8):
            rooms(m, front, wide * k, DECK + .6, 39, 2.3)
    for s in (15.6, 22.8):
        w.box(s, DECK - .2, 4.4, 1.6, 26.3, stone, -.1)
        if m.detail:
            for k in (-1.1, 0, 1.1):
                w.box(s + k, DECK - .1, .55, .3, 26, trim, .8)
    front = m.wall(w.xy(0, .35), w.xy(w.length, .35))
    front.panel(19.2, DECK, 2.8, 26, sky, .1)
    rim = arc(front, 19.2, 50.5, 6.2, 6.9, .1, 10 if m.detail else 6)
    hub = front.pt(19.2, 48.8, 2.1)
    for p, q in zip(rim, rim[1:]):
        m.tri(hub, p, q, fanlight)
    m.quad(rim[-1], front.pt(17.8, 43, .5), front.pt(20.6, 43, .5), hub, wedge)
    m.tri(front.pt(20.6, 43, .5), rim[0], hub, wedge)
    if m.detail:
        m.rail(rim, .3, trim, 4)
        for p in rim[::2]:
            m.beam(hub, p, .09, rib, 3)


def podium(m):
    granite, rose = '7b4643', 'b88f86'
    m.sides(BASE, -3, BASE, 5.6, granite)
    m.sides(BASE, 5.6, BASE, DECK, stone)
    m.cap(BASE, DECK, roof, [ATRIUM, COURT])
    for ring, floor, tint in ((ATRIUM, 16, dark), (COURT, 11.7, stone)):
        m.sides(ring, floor, ring, DECK, tint)
        m.cap(ring[::-1], floor, 'a39f92')
    for a, b in edges(BASE):
        w = m.wall(tuple(a), tuple(b))
        if w.length < 3.4:
            continue
        x, y = w.xy(w.length / 2)
        if x < -67 and y > 30:      # The glazed notch at Fourth and Mission.
            if w.length < 6:
                w.panel(w.length / 2, .4, w.length - .3, 23, dark, .1)
                continue
        n = max(1, round(w.length / 7.6))
        step = w.length / n
        for i in range(n):
            s = (i + .5) * step
            px, py = w.xy(s)
            if px < -75 and abs(py + 6) < 8:
                continue
            wide = step * .72
            w.panel(s, .5, wide, 4.4, glass('37424a'), .1)
            if m.detail:
                w.panel(s, 6.1, wide + .7, 7.9, rose, .06)
            for z in (7, 11.2):
                on, tint = occupied(px, py, z)
                w.panel(s, z, wide, 2.3, window(tint) if on else pane, .12)
            for z in (15.7, 19.4):
                for k in (-1, 1):
                    on, tint = occupied(px + k, py, z)
                    if on or m.detail:
                        w.panel(s + k * step * .22, z, step * .27, 1.9, window(tint) if on else pane, .12)
    # Great arched window over the Mission Street entrance.
    w = m.wall((-75.8, 3), (-75.8, -15))
    w.panel(9, 7.5, 14, 9.5, wedge, .2)
    n = 12 if m.detail else 6
    outer, inner = arc(w, 9, 17, 7, 7, .2, n), arc(w, 9, 17, 3, 3, .9, n)
    for (p, q), (u, v) in zip(zip(outer, outer[1:]), zip(inner, inner[1:])):
        m.quad(p, q, v, u, wedge)
    for p, q in zip(inner, inner[1:]):
        m.tri(w.pt(9, 17, .9), p, q, fanlight)
    w.panel(9, .5, 13, 5.4, window('ffd9a0'), .15)
    if m.detail:
        m.rail(outer, .3, trim, 4)
        for i in range(0, n + 1, 2):
            m.beam(inner[i], outer[i], .1, rib, 3)
        for s in (4.5, 7.5, 10.5, 13.5):
            w.box(s, 7.5, .25, .3, 9.5, rib, .3)
    # Raised garden deck and the grid of pyramid skylights over the ballroom.
    m.box(-49.1, 17.3, DECK - .2, 37.2, 26, 3.1, stone, top='b3ae9f', bottom=False)
    for j, y in enumerate((21.7, 17.7, 13.6, 9.3)):
        for i in range(6):
            if i in (0, 5) and j in (0, 3):
                continue
            x = -57 + i * 4.25
            p = [(x - 1.8, y - 1.8, 27.45), (x + 1.8, y - 1.8, 27.45), (x + 1.8, y + 1.8, 27.45), (x - 1.8, y + 1.8, 27.45)]
            for a, b in edges(p):
                m.tri(a, b, (x, y, 28.8), fanlight)
    # Lower steps toward Market Street.
    m.box(44.1, -27, DECK - .2, 27.6, 18.4, 9.2, stone, top=roof, bottom=False)
    m.box(53.3, -26.5, 33.4, 10.6, 7, 3.2, stone, top=roof, bottom=False)
    m.box(42.8, -26, 33.4, 10.4, 5, 1.1, metal('9b9d9c'), bottom=False)
    m.box(62.55, -22.4, DECK - .2, 9.2, 16.6, 3.2, stone, top=roof, bottom=False)
    m.box(71.4, -19.3, DECK - .2, 8.4, 10.4, 3.2, stone, top=roof, bottom=False)
    m.box(62.2, -18.9, 27.4, 8.4, 9.4, 2.7, stone, top=roof, bottom=False)
    for a, b in (((30.6, -36.2), (57.9, -36.2)), ((57.9, -17.8), (30.6, -17.8))):
        w = m.wall(a, b)
        for i in range(7):
            rooms(m, w, (i + .5) * w.length / 7, 24.8, 33.5, 2.4)
    if m.detail:
        m.box(-52, -21, 16, 17, 6, 2.6, metal('8f9695'), bottom=False)
        for x, y, w, d in ((14, 3, 9, 6), (22, -7, 6, 8)):
            m.box(x, y, 11.7, w, d, .7, '87986f', bottom=False)
        for a, b in edges(BASE):
            w = m.wall(tuple(a), tuple(b))
            if w.length > 6:
                w.box(w.length / 2, DECK - .1, w.length, .35, .9, trim, -.2)


def build(m):
    podium(m)
    fourth_street(m)
    slab(m, False)
    slab(m, True)
    tower(m)
