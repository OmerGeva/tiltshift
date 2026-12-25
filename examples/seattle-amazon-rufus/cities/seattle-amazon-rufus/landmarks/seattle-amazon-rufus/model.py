"""Amazon Rufus, 550 Terry Avenue North, 2011.

Five storeys: shops, three concrete floors with punched windows and a metal
clad top floor set back from both streets. Republican Street is on the
negative Y side and Terry Avenue North on the negative X side. Extents and
heights follow the 2021 federal lidar. Zero is 12.2 m NAVD88.
"""
from art import glass, metal, window

PLACE = dict(
    name="Amazon Rufus",
    at=[-122.33674144, 47.62358668],
    angle=-0.17,
    group="attraction",
    view=[0, 0, 9, 18.35, 60, 38],
    detail=60,
    replace=[[[-18.2, -32.5], [16.9, -32.5], [16.9, 31.6], [7.9, 31.6], [7.9, 39.4],
              [-13.4, 36.8], [-13.4, 31.6], [-18.2, 31.6]]],
    lot=dict(ground=[[-19.8, -34.3], [17.15, -34.3], [17.15, 32.4], [8.8, 32.4], [8.8, 40.4],
                     [-14.3, 37.6], [-14.3, 32.4], [-19.8, 32.4]], surface="plaza"),
)

CONCRETE = "b9bbba"
RIBBED = "9fa19f"
JOINT = "969897"
PANEL = metal("c5cbd2")
SEAM = "a4abb3"
FRAME = "8d9499"
SHADE = metal("8b9299")
ROOF = "d9d9d5"
UNIT = "b4b9bb"
MULLION = "dfe3e4"
SPANDREL = glass("9dbab5")
DARK = glass("34434f")
ROOM = window("5a6468")
FRIT = glass("7f9793")
SHOP = glass("2a2f33")
SHOPLIT = window("66594a")
TILE = "bd9c55"
BRONZE = "3a3532"

W, E, S, N = -18.2, 16.9, -32.5, 31.6      # concrete faces
TW, TE, TS = -16.8, 16.8, -31.15           # metal top floor
NOTCH = 29.0                               # concrete stops here on Terry
BAND, LEDGE, CONC, DECK, TOP = 4.5, 17.1, 17.7, 21.4, 21.95
SILLS = [5.65, 9.5, 13.4]                  # lidar returns on the sills
HIGH = 1.95
REVEAL = .32
ANNEX = [(-13.4, N), (7.9, N), (7.9, 39.4), (-13.4, 36.8)]


def occupied(face, floor, bay):
    """The same scattered rooms at both levels of detail."""
    return (face * 7 + floor * 5 + bay * 11 + floor * bay * 3) % 17 in (0, 4, 9)


def pane(w, s, z, width, h, lit, out, cols=0, detail=False):
    w.panel(s, z, width, h, ROOM if lit else DARK, out)
    if not detail:
        return
    t = .08
    for i in range(cols + 1):
        w.panel(s - width / 2 + t / 2 + (width - t) * i / cols, z, t, h, FRAME, out + .03)
    w.panel(s, z + h * .34, width, t, FRAME, out + .034)


def punched(m, wall, face, holes, flip=False):
    """Three floors of windows between concrete bands and piers.

    `holes` holds (centre, width, ribbed pier width) from the street corner.
    """
    length = wall.length
    at = (lambda s: length - s) if flip else (lambda s: s)
    if not m.detail:
        wall.panel(length / 2, BAND, length, CONC - BAND, CONCRETE, 0)
        for f, z in enumerate(SILLS):
            for b, (s, width, _) in enumerate(holes):
                pane(wall, at(s), z, width, HIGH, occupied(face, f, b), .05)
        return
    levels = [BAND] + [v for z in SILLS for v in (z, z + HIGH)] + [CONC]
    for lo, hi in zip(levels[::2], levels[1::2]):
        wall.panel(length / 2, lo, length, hi - lo, CONCRETE, 0)
    spans = sorted((at(s) - width / 2, at(s) + width / 2) for s, width, _ in holes)
    for f, z in enumerate(SILLS):
        x = 0
        for a, b in spans + [(length, length)]:
            if a - x > .02:
                wall.panel((a + x) / 2, z, a - x, HIGH, CONCRETE, 0)
            x = b
        for a, b in spans:
            for s in (a, b):               # jambs, none at the shared corner
                if s < .01 or s > length - .01:
                    continue
                p, q = (wall.pt(s, z, 0), wall.pt(s, z, -REVEAL))
                r, t = (wall.pt(s, z + HIGH, -REVEAL), wall.pt(s, z + HIGH, 0))
                m.quad(*((p, q, r, t) if s == b else (q, p, t, r)), RIBBED)
            for v, up in ((z, True), (z + HIGH, False)):
                p, q, r, t = (wall.pt(a, v, 0), wall.pt(b, v, 0),
                              wall.pt(b, v, -REVEAL), wall.pt(a, v, -REVEAL))
                m.quad(*((p, q, r, t) if up else (t, r, q, p)), RIBBED)
        for b, (s, width, rib) in enumerate(holes):
            trim = REVEAL if s < width / 2 + .01 else 0
            pane(wall, at(s + trim / 2), z, width - trim, HIGH, occupied(face, f, b), -REVEAL + .02,
                 3 if width > 2.5 else 1, True)
            if rib:
                side = s + width / 2 + rib / 2
                wall.panel(at(side), z, rib - .06, HIGH, RIBBED, .025)


def shade(m, wall, s, z, width, depth):
    """A sunshade on the street side of a window head."""
    if m.detail:
        wall.box(s, z, width, depth, .09, SHADE, depth / 2)
        for k in (-1, 1):
            m.beam(wall.pt(s + k * width * .36, z - .02, 0),
                   wall.pt(s + k * width * .36, z - .02, depth * .8), .06, FRAME, 4)
    else:
        a, b = s - width / 2, s + width / 2
        m.quad(wall.pt(a, z, depth), wall.pt(b, z, depth), wall.pt(b, z, 0), wall.pt(a, z, 0), SHADE)
        wall.panel(s, z - .1, width, .1, SHADE, depth)


def shops(m, wall, bays, face, flip=False):
    """Dark shopfronts between concrete piers, with plain tiled reveals."""
    length = wall.length
    at = (lambda s: length - s) if flip else (lambda s: s)
    for b, (s, width) in enumerate(bays):
        wall.panel(at(s), .3, width, 3.9, SHOP, .04)
        n = max(2, round(width / 1.9))
        for i in range(n):
            if (b * 3 + i * 5 + face) % 4 == 0:
                wall.panel(at(s - width / 2 + width * (i + .5) / n), .7, width / n * .8, 2.3, SHOPLIT, .07)
        if m.detail:
            for i in range(n + 1):
                wall.panel(at(s - width / 2 + .05 + (width - .1) * i / n), .3, .1, 3.9, BRONZE, .1)
            wall.panel(at(s), 3.15, width, .12, BRONZE, .11)
            for k in (-1, 1):
                wall.panel(at(s + k * (width / 2 + .28)), .3, .5, 3.9, TILE, .03)


def curtain(m, wall, face, z0, z1, floors, bays, dark=DARK, spandrel=True):
    """A flat glass wall with pale mullions and separate lit rooms."""
    L = wall.length
    wall.panel(L / 2, z0, L, z1 - z0, dark, .02)
    for f, z in enumerate(floors):
        if spandrel:
            wall.panel(L / 2, z - .75, L, 1.0, SPANDREL, .05)
        for b in range(bays):
            if occupied(face, f, b):
                wall.panel(L * (b + .5) / bays, z + .35, L / bays * .86, 2.2, ROOM, .06)
    if m.detail:
        for b in range(bays + 1):
            wall.panel(min(max(L * b / bays, .06), L - .06), z0, .12, z1 - z0, MULLION, .1)
        for z in floors:
            for v in (z - .8, z + .25):
                wall.panel(L / 2, v, L, .1, MULLION, .11)


def build(m):
    near = m.detail

    # ground floor and the solid sides of the concrete block
    south = m.wall((W, S), (E, S))
    east = m.wall((E, S), (E, N))
    north = m.wall((E, N), (TW, N))
    west = m.wall((W, NOTCH), (W, S))
    for w in (south, east, west):
        w.panel(w.length / 2, 0, w.length, BAND, CONCRETE, 0)
    glazed = m.wall((TW, N), (TW, NOTCH))
    step = m.wall((TW, NOTCH), (W, NOTCH))
    step.panel(step.length / 2, 0, step.length, CONC, CONCRETE, 0)

    # Terry and Republican share a corner window. Each following bay has a
    # narrow window, a ribbed pier and a wide window.
    sh = [(2.0, 4.0, 0)]
    for i in range(3):
        o = 6.0 + i * 9.75
        sh += [(o + 1.0, 2.0, 1.05), (o + 5.0, 3.9, 0)]
    wh = [(1.3, 2.6, 0), (4.6, 1.7, 0)]
    for i in range(6):
        o = 7.0 + i * 9.05
        wh += [(o + 2.0, 3.6, 1.0), (o + 5.7, 1.7, 0)]
    eh = [(o, 3.4, 0) for o in [4.0 + 6.2 * i for i in range(10)]]
    punched(m, south, 1, sh)
    punched(m, west, 2, wh, flip=True)
    punched(m, east, 3, eh)

    shops(m, south, [(3.0, 4.2), (10.6, 6.6), (20.3, 6.6), (30.0, 6.2)], 1)
    shops(m, west, [(3.0, 4.2)] + [(11.2 + 9.05 * i, 6.4) for i in range(6)], 2, flip=True)
    # service doors on the alley
    for s in (14, 38):
        east.panel(s, 0, 5, 3.6, FRAME, .04)

    # concrete parapet and the ledges beside the metal floor
    m.quad((W, S, CONC), (E, S, CONC), (E, S + .3, CONC), (W, S + .3, CONC), CONCRETE)
    m.quad((W, S + .3, CONC), (W + .3, S + .3, CONC), (W + .3, NOTCH, CONC), (W, NOTCH, CONC), CONCRETE)
    m.quad((W + .3, S + .3, LEDGE), (E, S + .3, LEDGE), (E, TS, LEDGE), (W + .3, TS, LEDGE), ROOF)
    m.quad((W + .3, TS, LEDGE), (TW, TS, LEDGE), (TW, NOTCH, LEDGE), (W + .3, NOTCH, LEDGE), ROOF)
    m.wall((E, S + .3), (W + .3, S + .3)).panel((E - W - .3) / 2, LEDGE, E - W - .3, CONC - LEDGE, CONCRETE, 0)
    m.wall((W + .3, S + .3), (W + .3, NOTCH)).panel((NOTCH - S - .3) / 2, LEDGE, NOTCH - S - .3,
                                                     CONC - LEDGE, CONCRETE, 0)
    m.quad((E, TS, CONC), (E, N, CONC), (TE, N, CONC), (TE, TS, CONC), CONCRETE)

    # metal top floor
    ts, te = m.wall((TW, TS), (TE, TS)), m.wall((TE, TS), (TE, N))
    tw = m.wall((TW, NOTCH), (TW, TS))
    for w, z in ((ts, LEDGE), (te, CONC), (tw, LEDGE)):
        w.panel(w.length / 2, z, w.length, TOP - z, PANEL, 0)
    strips = [(6.3, 6.4), (16.0, 6.4), (25.6, 6.2), (31.8, 2.0)]
    for b, (s, width) in enumerate(strips):
        cells = max(1, round(width / 2.1))
        for i in range(cells):
            pane(ts, s - width / 2 + width * (i + .5) / cells, 17.8, width / cells, 1.8,
                 occupied(1, 3, b * 3 + i), .05, 1, near)
        shade(m, ts, s, 19.72, width + .5, 1.0)
    for b in range(7):
        s, width = (3.2, 2.2) if b == 0 else (9.3 + 9.05 * (b - 1), 5.6)
        if s + width / 2 > tw.length:
            continue
        cells = max(1, round(width / 1.9))
        for i in range(cells):
            pane(tw, tw.length - (s - width / 2 + width * (i + .5) / cells), 18.0, width / cells, 1.4,
                 occupied(2, 3, b * 3 + i), .05, 1, near)
    for b in range(10):
        pane(te, 3.0 + 6.2 * b, 18.0, 3.4, 1.4, occupied(3, 3, b), .05, 2, near)
    if near:
        for w in (ts, te, tw):
            n = round(w.length / 3.1)
            for i in range(1, n):
                w.panel(w.length * i / n, 20.0, .05, TOP - 20.0, SEAM, .02)
            w.panel(w.length / 2, 20.6, w.length, .05, SEAM, .022)
        for w in (south, west):
            for z in (7.95, 11.85, 15.75):
                w.panel(w.length / 2, z, w.length, .05, JOINT, .012)

    # sunshades on Republican, turning the corner onto Terry
    for z in (7.62, 11.55, 15.45):
        for i, (s, width, _) in enumerate(sh):
            if i:
                shade(m, south, s, z, width + .45, 1.0)
        ring = [(W - 1.2, S - 1.0), (W + 4.4, S - 1.0), (W + 4.4, S), (W, S), (W, S + 3.2), (W - 1.2, S + 3.2)]
        m.prism(ring, z, z + .1, SHADE, bottom=near)

    # glazed north end
    floors = [BAND, 8.4, 12.3, 16.2]
    curtain(m, north, 4, 0, TOP, floors, 11)
    curtain(m, glazed, 5, 0, TOP, floors, 1)

    # glass bay over the courtyard
    a, b, c, d = ANNEX
    z0, z1 = 4.5, 17.9
    levels = [z0 + .8, 8.4, 12.3]
    for face, (p, q, n) in enumerate(((b, c, 3), (c, d, 8), (d, a, 2))):
        curtain(m, m.wall(p, q), 6 + face, z0, z1, levels, n, FRIT, spandrel=False)
        m.wall(p, q).panel(m.wall(p, q).length / 2, z1 - .25, m.wall(p, q).length, .25, MULLION, .12)
    m.cap(ANNEX, z1 - 1.0, ROOF)
    m.quad(*[(*p, z0) for p in ANNEX[::-1]], UNIT)
    for p, q in ((b, c), (c, d), (d, a)):      # inside of the parapet
        w = m.wall(q, p)
        w.panel(w.length / 2, z1 - 1.0, w.length, 1.0, UNIT, 0)
    for x, y in ((-11.6, 35.2), (-5.0, 36.0), (6.2, 37.4)):
        m.column(x, y, 0, .4, z0, CONCRETE, 12 if near else 6, cap=False)

    # roof and parapet
    roof = [(TW, TS), (TE, TS), (TE, N), (TW, N)]
    t = .4
    lip = [(TW + t, TS + t), (TE - t, TS + t), (TE - t, N - t), (TW + t, N - t)]
    m.cap(lip, DECK, ROOF)
    for i in range(4):
        j = (i + 1) % 4
        m.quad((*roof[i], TOP), (*roof[j], TOP), (*lip[j], TOP), (*lip[i], TOP), PANEL)
        m.quad((*lip[j], DECK), (*lip[i], DECK), (*lip[i], TOP), (*lip[j], TOP), PANEL)

    # open equipment screen, which widens at its south end
    out = [(-9.1, -17.5), (10.35, -17.5), (10.35, -7.7), (9.0, -7.7), (9.0, 19.6), (-9.1, 19.6)]
    k = .25
    ins = [(-9.1 + k, -17.5 + k), (10.35 - k, -17.5 + k), (10.35 - k, -7.7 - k), (9.0 - k, -7.7 - k),
           (9.0 - k, 19.6 - k), (-9.1 + k, 19.6 - k)]
    for i in range(6):
        j = (i + 1) % 6
        m.quad((*out[i], DECK), (*out[j], DECK), (*out[j], 25.1), (*out[i], 25.1), PANEL)
        m.quad((*ins[j], DECK), (*ins[i], DECK), (*ins[i], 25.1), (*ins[j], 25.1), UNIT)
        m.quad((*out[i], 25.1), (*out[j], 25.1), (*ins[j], 25.1), (*ins[i], 25.1), PANEL)
        if near:
            w = m.wall(out[i], out[j])
            for v in (22.4, 23.3, 24.2):
                w.panel(w.length / 2, v, w.length, .06, SEAM, .02)
    m.box(3.6, 13.85, DECK, 4.2, 7.5, 3.6, UNIT, bottom=False)
    m.box(.6, -12.1, DECK, 15.1, 3.8, 3.6, UNIT, bottom=False)
    m.box(-3.2, 15.5, DECK, 6.2, 7.0, 1.5, UNIT, bottom=False)
    m.box(0, 1.5, DECK, 1.2, 1.8, 1.8, UNIT, bottom=False)
    if near:
        for i in range(5):
            m.column(-5.4 + 3 * i, -12.1, 25.0, .95, .12, SEAM, 12)
        for y in (12.0, 15.6):
            m.column(3.6, y, 25.0, 1.1, .12, SEAM, 12)
        for x in (-4.8, -1.6):
            m.box(x, 15.5, DECK + 1.5, 2.2, 5.6, .1, SEAM, bottom=False)
