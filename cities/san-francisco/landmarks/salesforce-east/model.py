"""Salesforce East, 350 Mission Street. Local metres. See source.json.

+X faces 45 Fremont Street, +Y Fremont Street, -X Mission Street and -Y
50 Beale Street. The open lobby corner is at (-X, +Y).
"""
from art import glass, lit, metal, rectangle, silvered, warm

PLACE = {'name': 'Salesforce East',
 'at': [-122.39669102, 37.79089521],
 'angle': 134.829,
 'group': 'building',
 'order': 100,
 'view': [0, 0, 66, 17.7, 44, 278],
 'detail': 54,
 'replace': [[[21.1, -20.63], [21.28, 21.19], [-21.28, 21.19], [-21.23, -21.13]]]}

W, E, N, S = -21.4, 18.9, -16.6, 21.8       # tower faces, from laser returns
TOWER = [(W, N), (E, N), (E, S), (W, S)]
WELL = [(-17.9, -13), (15.4, -13), (15.4, 17.4), (-17.9, 17.4)]
BASE = [(W, -19.8), (21.2, -19.8), (21.2, 8), (E, 8), (E, S), (W, S)]
# The same base with its street corner carved out below the soffit.
OPEN = BASE[:-1] + [(W+9, S), (W+9, S-2.5), (W+2.5, S-2.5), (W+2.5, S-9), (W, S-9)]
PODIUM, SOFFIT, LEDGE, ROOF, TOP = 15.2, 12.6, 5, 117.2, 126.1
FOOT = 16
LINES = [FOOT+(ROOF-FOOT)*i/26 for i in range(27)] + [(ROOF+TOP)/2, TOP]
LEAN = .36

SKY = silvered('6696b8')
STREET = silvered('4c7a9b')
FLAT = silvered('446c82')
CLEAR = silvered('64858c')
STITCH = metal('b4c6d1')
PALE = metal('d3d7d5')
STONE = metal('b9bdbb')
PLANT = metal('b2b6b3')
GREY = metal('8d989c')
DARK = metal('566369')
ROOMS = (warm('6e95b1'), lit('7398b2'), warm('6e95b1'))
REAR_ROOMS = (warm('4b7188'), lit('557b91'), warm('4b7188'))


def occupied(face, row, col, rooms=ROOMS):
    """Two to four neighbouring bays share a room. Both scales use this."""
    if row > 25:
        return None
    room = (col + 3*(row % 2) + face) // 4
    seed = (room*7919 + row*104729 + face*1299709) * 2654435761 % 2**32 >> 8
    if seed % 100 > 22 or (col + 3*(row % 2) + face) % 4 > 1 + seed//100 % 3:
        return None
    return rooms[seed//300 % 3]


def weave(m, w, face, count):
    """Storey-high panes lean out and in by turns, offset between bays."""
    step = w.length/count
    if not m.detail:
        w.panel(w.length/2, FOOT, w.length, TOP-FOOT, silvered('5988aa'), 0)
        for r, (z, top) in enumerate(zip(LINES, LINES[1:])):
            for c in range(count):
                room = occupied(face, r, c)
                if room:
                    w.panel((c+.5)*step, z+.2, step, top-z-.4, room, .3)
        return

    def out(c, r):
        return LEAN*((c+r) % 2) if 0 <= c < count else 0
    for c in range(count):
        a, b = c*step, (c+1)*step
        for r, (z, top) in enumerate(zip(LINES, LINES[1:])):
            lo, hi = out(c, r), out(c, r+1)
            m.quad(w.pt(a, z, lo), w.pt(b, z, lo), w.pt(b, top, hi), w.pt(a, top, hi),
                   occupied(face, r, c) or (SKY if lo > hi else STREET))
    # The exposed edges between opposite leans make a line of slim diamonds.
    for c in range(count+1):
        s = c*step
        for r, z in enumerate(LINES):
            p, q = out(c-1, r), out(c, r)
            if p == q:
                continue
            inner = c in (0, count)
            below = LINES[r-1] if r else z
            above = LINES[r+1] if r+1 < len(LINES) else z
            k = 1 if inner else .5
            mid = 0 if inner else LEAN/2
            low = w.pt(s, z+(below-z)*k, mid)
            high = w.pt(s, z+(above-z)*k, mid)
            near, far = w.pt(s, z, 0), w.pt(s, z, LEAN)
            if p > q:       # visible from the next bay
                near, far = far, near
            if r:
                m.tri(low, far, near, STITCH)
            if r+1 < len(LINES):
                m.tri(near, far, high, STITCH)


def rear(m, w):
    """The side toward 50 Beale is flat glass with visible floor edges."""
    w.panel(w.length/2, PODIUM, w.length, TOP-PODIUM, FLAT, 0)
    for r, (z, top) in enumerate(zip(LINES, LINES[1:])):
        for c in range(13):
            room = occupied(0, r, 2*c, REAR_ROOMS)
            if room:
                step = w.length/13
                w.panel((c+.5)*step, z+.75, step-.2, top-z-.85, room, .06)
    if m.detail:
        for z in LINES[:-1]:
            w.panel(w.length/2, z, w.length, .65, metal('6b8995'), .1)
        for c in range(1, 13):
            w.panel(c*w.length/13, FOOT, .16, TOP-FOOT, STITCH, .16)


def lobby(m):
    m.sides(OPEN, -3, OPEN, SOFFIT, CLEAR)
    m.sides(BASE, SOFFIT, BASE, PODIUM, CLEAR)
    m.cap(BASE, PODIUM, PLANT)
    m.quad(*[(x, y, SOFFIT) for x, y in
             ((W, S-9), (W, S), (W+9, S), (W+9, S-9))], PALE)
    # Solid party walls behind, away from both streets.
    for a, b in ((BASE[0], BASE[1]), (BASE[1], BASE[2]), (BASE[2], BASE[3])):
        w = m.wall(a, b)
        w.panel(w.length/2, -3, w.length, PODIUM+3, STONE, .05)

    fremont, mission = m.wall((E, S), (W+9, S)), m.wall((W, S-9), (W, -19.8))
    for w in (fremont, mission):
        # Deep piers stand below the projecting glass of the mezzanine.
        for i in range(5):
            s = .8+(w.length-1.6)*i/4
            w.box(s, -3, 1.6, .5, LEDGE+3, STONE, .2)
        for i in range(4):
            s = .8+(w.length-1.6)*(i+.5)/4
            w.panel(s, .2, 5.6, LEDGE-.3, glass('3b5058'), .06)
            if i % 2 == 0:
                w.panel(s-1.2, .5, 2.1, 3.3, warm('66756f'), .12)
        w.box(w.length/2, LEDGE, w.length, .6, .45, PALE, .25)
        if m.detail:
            n = round(w.length/1.52)
            for i in range(1, n):
                w.panel(i*w.length/n, LEDGE+.45, .1, PODIUM-LEDGE-.45, PALE, .1)
            for z in (8.8, SOFFIT):
                w.panel(w.length/2, z, w.length, .15, PALE, .12)
    for k, (a, b) in enumerate(((OPEN[6], OPEN[7]), (OPEN[7], OPEN[8]))):
        w = m.wall(a, b)
        for i in range(4):
            if (i+k) % 2:
                w.panel((i+.5)*w.length/4, LEDGE+.5, w.length/4-.2, 3.2, warm('78908f'), .06)
        w.box(w.length/2, LEDGE, w.length, .4, .45, PALE, .15)
        if m.detail:
            for i in range(1, 4):
                w.panel(i*w.length/4, 0, .1, SOFFIT, PALE, .1)
            w.panel(w.length/2, 8.8, w.length, .15, PALE, .12)
    # Tall pale piers frame the open corner.
    m.box(W+9.5, S-1.2, -3, 1.5, 2.6, SOFFIT+3, PALE, top=False, bottom=False)
    m.box(W+1.2, S-9.5, -3, 2.6, 1.5, SOFFIT+3, PALE, top=False, bottom=False)
    # The bright line where the clear base meets the woven tower.
    for a, b in ((TOWER[1], TOWER[2]), (TOWER[2], TOWER[3]), (TOWER[3], BASE[0])):
        w = m.wall(a, b)
        w.box(w.length/2, PODIUM, w.length+.8, .9, FOOT-PODIUM, PALE, 0)


def roof(m):
    m.cap(TOWER, TOP, metal('8fa5b0'), [WELL])
    m.sides(WELL[::-1], ROOF, WELL[::-1], TOP, GREY)
    m.cap(WELL, ROOF, metal('a3a49f'))
    # Survey heights: long plant room, its side bay, and two raised cores.
    m.prism([(-11.5, -12.9), (5.3, -12.9), (5.3, 17.3), (-7.4, 17.3), (-7.4, -5.6),
             (-11.5, -5.6)], ROOF, 123.3, PLANT, cap=metal('bcbbb4'))
    m.box(.7, 1.8, 123.3, 4.6, 5.6, 2.7, GREY, top=PLANT, bottom=False)
    m.box(-3.2, 0, 123.3, 3, 5, 1.7, PLANT, bottom=False)
    m.box(1.5, -11, 123.3, 5, 2.4, 2, PLANT, bottom=False)
    m.box(11.1, 12.5, ROOF, 7.8, 6.2, 4, GREY, bottom=False)       # cooling towers
    if not m.detail:
        return
    for x in (8.6, 11.1, 13.6):
        for y in (11, 14):
            m.column(x, y, 121.2, 1.05, .45, DARK, 10)
    for x, y, w, d, h in ((-13.2, 9, 2.2, 5.4, 2), (-13.4, 3.4, 2.4, 3, 1.8),
                          (-14, -9.5, 1.2, 5.5, 1.7), (-2.2, -7, 3.6, 1.6, 1.6)):
        m.box(x, y, 123.3 if x > -7 else ROOF, w, d, h, GREY, bottom=False)
    # Open joints divide the flat glazed frame around the sunken roof.
    for i in range(1, 13):
        x, y = W+(E-W)*i/13, N+(S-N)*i/13
        for cy, d in ((N+1.8, 2.8), (S-2.2, 3.4)):
            m.quad(*[(*p, TOP+.07) for p in rectangle(x, cy, .22, d)], DARK)
        if -13 < y < 17.4:
            for cx in (W+1.75, E-1.75):
                m.quad(*[(*p, TOP+.07) for p in rectangle(cx, y, 2.8, .22)], DARK)


def build(m):
    lobby(m)
    walls = m.walls(TOWER)
    rear(m, walls[0])
    for face, count in ((1, 25), (2, 27), (3, 25)):
        weave(m, walls[face], face, count)
    roof(m)
    for ring, r in ((TOWER, .3), (WELL, .12)):
        for w in m.walls(ring):
            w.box(w.length/2, TOP-.12, w.length+r, 2*r, .4, PALE, .1 if ring is TOWER else 0)
