"""Museum of Miami (HistoryMiami until 2026), North Building.

Philip Johnson's long gabled hall on the Miami-Dade Cultural Center plaza.
Zero is the sidewalk on NW 1st Street. The entrance opens onto a plaza deck one
storey higher. That deck is shared with other buildings and stays with the map.
Roof planes, walls and levels follow the 2019 federal lidar.
"""
from math import cos, pi, sin

import mapbox_earcut as earcut
import numpy as np

from art import ashlar, clay, glass, metal, pavers, warm, washed

PLACE = dict(
    name="Museum of Miami · North Building",
    at=[-80.196436968, 25.774833091],
    angle=1.97,
    group="attraction",
    view=[-1, 0, 10, 18.9, 58, 57],
    detail=60,
    replace=[[[-27.4, -10.1], [27.4, -10.1], [27.4, 10.1], [2.0, 10.1], [2.0, 12.7], [-27.4, 12.7]]],
    lot=dict(ground=[-28.7, -11.5, 28.7, 13.9], surface="plaza"),
)

STUCCO = "ecd6a4"
REVEAL = "d5bd8b"
INNER = "dfc794"
CORAL = ashlar("d3c6ab")
CORNICE = "d2c4a6"
CORNICE_LOW = "bdae90"
TILE = clay("a05c48")
RIDGE = clay("8a4a3a")
SAND = pavers("dcb878")
COPING = "d8cfba"
SHADE = "75684f"
IRON = metal("2c2a29")
LOUVRE = metal("393736")
SLAT = metal("555250")
PANE = glass("28323a")
LAMP = warm("d9c9a4")

X, Y = 27.05, 9.78              # walls
RX, RY = 27.65, 10.45           # roof edge
TX = 26.85                      # tiles stop at the gable copings
DECK = 4.8                      # plaza above NW 1st Street
EAVE, RIDGE_Z = 17.0, 22.2
SLOPE = (RIDGE_Z - EAVE) / RY
SPRING = 16.1                   # underside of the cornice
# Covered ramp on NW 1st Street: west end, east end, roof at the wall and eave.
RAMP = [(-27.05, -16.6, 10.0, 8.3), (-16.6, -9.0, 8.65, 7.1), (-9.0, 2.0, 7.55, 5.9)]
RAMP_Y = 12.55
ARCHES = [-18.25, -14.35, -10.45]
AW, AH = 3.05, 4.7
PORCH = 3.3
LUNETTE, LUNE_Z = 3.3, 16.75


def arc(s, z, r, n):
    """Half circle from right to left."""
    return [(s + r * cos(pi * i / n), z + r * sin(pi * i / n)) for i in range(n + 1)]


def sheet(w, outline, tint, holes=(), out=0):
    """A flat face on a wall, with real openings."""
    pts = outline + [p for h in holes for p in h]
    ends = np.cumsum([len(outline)] + [len(h) for h in holes], dtype=np.uint32)
    for i, j, k in earcut.triangulate_float64(np.array(pts, dtype=np.float64), ends).reshape(-1, 3):
        w.model.tri(*(w.pt(*pts[q], out) for q in (i, j, k)), tint)


def ramp(m):
    """The stepped, tiled ramp shelter against the street wall."""
    for i, (x0, x1, high, low) in enumerate(RAMP):
        drop = (high - low) / (RAMP_Y + .35 - Y)
        eave = low + .35 * drop - .12
        w = m.wall((x1, RAMP_Y), (x0, RAMP_Y))
        n = max(2, round(w.length / 3.7))
        holes = []
        for j in range(n):
            s = w.length * (j + .5) / n
            ring = [(s - .8, low - 3.4), (s + .8, low - 3.4)] + arc(s, low - 1.9, .8, 8 if m.detail else 4)
            holes.append(ring)
            for (a, za), (b, zb) in zip(ring, ring[1:] + ring[:1]):
                m.quad(w.pt(a, za, 0), w.pt(a, za, -.4), w.pt(b, zb, -.4), w.pt(b, zb, 0), REVEAL)
            sheet(w, ring, SHADE, out=-.4)
            if m.detail:
                w.box(s, low - 3.52, 1.9, .22, .12, CORAL, .06)
        sheet(w, [(0, 0), (w.length, 0), (w.length, eave), (0, eave)], STUCCO, holes)
        w.box(w.length / 2, 0, w.length, .1, 1.1, CORAL, .05)
        # Side walls show where the roof steps down and at the street entrance.
        for x, flip in ((x0, i == 0), (x1, False)):
            if x == x0 and not flip:
                continue
            q = [(x, Y, 0), (x, RAMP_Y, 0), (x, RAMP_Y, eave), (x, Y, high - .1)]
            m.quad(*(q[::-1] if flip else q), STUCCO)
        a, b, c, d = (x1, RAMP_Y + .35), (x0, RAMP_Y + .35), (x0, Y), (x1, Y)
        m.quad((*a, low), (*b, low), (*c, high), (*d, high), TILE)
        m.quad((*a, low - .16), (*b, low - .16), (*b, low), (*a, low), RIDGE)
        m.quad((x1, Y, high - .16), (*a, low - .16), (*a, low), (x1, Y, high), RIDGE)
        m.quad((x0, RAMP_Y + .35, low - .16), (x0, Y, high - .16), (x0, Y, high), (x0, RAMP_Y + .35, low), RIDGE)
        if m.detail:
            k = round((x1 - x0) / 1.2)
            for j in range(k + 1):
                x = x0 + .15 + (x1 - x0 - .3) * j / k
                rib(m, x, (RAMP_Y + .35, low), (Y, high))
    # The street end of the ramp is open.
    x0, x1, high, low = RAMP[-1]
    end = m.wall((x1, Y), (x1, RAMP_Y))
    end.panel(end.length / 2, .02, 1.9, 3.1, SHADE, .04)


def rib(m, x, eave, top):
    """One soft barrel tile line from eave to ridge."""
    ya, za = eave
    yb, zb = top
    a = [(x - .15, ya, za + .01), (x, ya, za + .13), (x + .15, ya, za + .01)]
    b = [(u, yb, z + zb - za) for u, _, z in a]
    if ya > yb:
        a, b = a[::-1], b[::-1]
    m.quad(a[0], a[1], b[1], b[0], TILE)
    m.quad(a[1], a[2], b[2], b[1], TILE)


def cornice(w, s, length, m, z=SPRING, k=1.0):
    """Coral stone moulding: a neck, a bed and a crown."""
    if m.detail:
        w.box(s, z, length + .16 * k, .5, .26, CORNICE_LOW, -.06)
        w.box(s, z + .26, length + .5 * k, .7, .26, CORNICE, .02)
        w.box(s, z + .52, length + .9 * k, .9, .3, CORNICE, .08)
    else:
        w.box(s, z + .1, length + .8 * k, .8, .72, CORNICE, .05)


def porch(m, w):
    """Two entrance bays and a blank niche behind three round arches."""
    n = 12 if m.detail else 6
    r = AW / 2
    holes = []
    for x in ARCHES:
        s = x + X
        top = arc(s, DECK + AH - r, r, n)
        ring = [(s - r, DECK + .01), (s + r, DECK + .01)] + top
        holes.append(ring)
        deep = PORCH if x != ARCHES[-1] else 1.5
        # Curved soffit and jambs face into the opening.
        path = [(s + r, DECK)] + top + [(s - r, DECK)]
        for (a, za), (b, zb) in zip(path, path[1:]):
            m.quad(w.pt(a, za, 0), w.pt(a, za, -deep), w.pt(b, zb, -deep), w.pt(b, zb, 0), INNER)
        m.quad(w.pt(s - r, DECK + .02, -deep), w.pt(s + r, DECK + .02, -deep),
               w.pt(s + r, DECK + .02, 0), w.pt(s - r, DECK + .02, 0), SAND)
        sheet(w, ring, INNER, out=-deep)
        if deep < PORCH:
            continue
        w.arch(s, DECK + .02, AW - .3, AH - .2, IRON, -deep + .05, n)
        for side in (-1, 1):
            tint = LAMP if side < 0 else PANE
            w.panel(s + side * .62, DECK + .2, 1.02, 2.35, tint, -deep + .1)
            if m.detail:
                w.panel(s + side * .12, DECK + 1.0, .05, .7, CORNICE, -deep + .16)
        # Fanlight.
        k = 8 if m.detail else 4
        fan = arc(s, DECK + AH - r - .05, 1.12, k)
        for a, b in zip(fan, fan[1:]):
            m.tri(w.pt(s, DECK + AH - r - .05, -deep + .1), w.pt(*a, -deep + .1), w.pt(*b, -deep + .1), PANE)
        if m.detail:
            for a in (pi / 4, pi / 2, 3 * pi / 4):
                m.beam(w.pt(s, DECK + 3.15, -deep + .16),
                       w.pt(s + 1.1 * cos(a), DECK + 3.15 + 1.1 * sin(a), -deep + .16), .035, IRON, 4)
            m.wire(w.pt(s, DECK + AH - .05, -1.5), w.pt(s, DECK + 3.8, -1.5), .02, IRON)
            m.column(*w.xy(s, -1.5), DECK + 3.2, .13, .55, LAMP, 6, .2, IRON)
        m.light(*w.xy(s, .3), DECK + 2.6, 4.6, "ffc988")
    # Coral stone columns between the arches.
    for a, b in zip(ARCHES, ARCHES[1:]):
        x = (a + b) / 2
        m.column(x, -Y - .02, DECK, .36, 2.75, CORAL, 10 if m.detail else 6)
        w.box(x + X, DECK + 2.75, .92, .8, .42, CORNICE, -.08)
        if m.detail:
            w.box(x + X, DECK, .92, .86, .26, CORAL, -.05)
    return holes


def plinth(m, w, holes=()):
    """Coral base course, broken at the arches."""
    at = 0
    for a, b in list(holes) + [(w.length, w.length)]:
        if a - at > .1:
            w.box((at + a) / 2, DECK, a - at, .14, .48, CORAL, .03)
        at = b


def gable(m, w, louvre=True):
    """End wall, open pediment and louvred lunette."""
    c = w.length / 2

    def under(s):
        return RIDGE_Z - .22 - abs(s - c) * SLOPE

    n = 16 if m.detail else 8
    lune = arc(c, LUNE_Z, LUNETTE, n)
    sheet(w, [(0, DECK), (w.length, DECK), (w.length, under(w.length)), (c, under(c)), (0, under(0))],
          STUCCO, [lune])
    for (a, za), (b, zb) in zip(lune, lune[1:] + lune[:1]):
        m.quad(w.pt(a, za, 0), w.pt(a, za, -.45), w.pt(b, zb, -.45), w.pt(b, zb, 0), REVEAL)
    sheet(w, lune, LOUVRE, out=-.45)
    if m.detail:
        for i in range(1, 11):
            z = i * .29
            half = (LUNETTE ** 2 - z ** 2) ** .5
            w.panel(c, LUNE_Z + z, 2 * half - .08, .11, SLAT, -.36)
    # Cornice returns stop at either side of the lunette.
    part = c - LUNETTE - .55
    for s in (part / 2, w.length - part / 2):
        cornice(w, s, part, m, k=.35)
    # Raking cornice under the tiles.
    for side in (-1, 1):
        for lo, hi, out, tint in ((-.72, -.38, .22, CORNICE_LOW), (-.38, -.02, .5, CORNICE)):
            if not m.detail and lo < -.5:
                continue
            e, base = RY - .08, RIDGE_Z
            if not m.detail:
                lo = -.7
            p = [(c, base + lo), (c, base + hi),
                 (c + side * e, base - e * SLOPE + hi), (c + side * e, base - e * SLOPE + lo)]
            f = [w.pt(*q, out) for q in p]
            g = [w.pt(*q, -.02) for q in p]
            if side > 0:
                f, g = f[::-1], g[::-1]
            m.quad(*f, tint)
            low = (0, 3) if side < 0 else (3, 0)
            a, b = low
            m.quad(g[a], g[b], f[b], f[a], tint)
    if m.detail:
        # Fine control joints frame the middle bay.
        for s in (c - LUNETTE - .55, c + LUNETTE + .55):
            w.panel(s, DECK + .5, .05, SPRING - DECK - .3, REVEAL, .02)


def walls(m):
    ring = [(-X, -Y), (X, -Y), (X, Y), (-X, Y)]
    south, east, north, west = m.walls(ring)

    # The south wall faces the plaza.
    holes = porch(m, south)
    top = SPRING + .8
    sheet(south, [(0, DECK), (2 * X, DECK), (2 * X, top), (0, top)], STUCCO, holes)
    plinth(m, south, [(ARCHES[0] + X - AW / 2, ARCHES[-1] + X + AW / 2)])
    cornice(south, X, 2 * X, m)
    if m.detail:
        for s in (18.7, 36.4):
            south.panel(s, DECK + .5, .05, SPRING - DECK - .5, REVEAL, .02)

    # Below the plaza the south and west walls are plain.
    for w in (south, west):
        w.panel(w.length / 2, 0, w.length, DECK, CORAL, 0)
    # Coral base up to plaza level along both street sides.
    for w, t in ((east, .1), (north, -.1)):
        s = w.length / 2 + t
        w.box(s, 0, w.length + .2, .5, DECK, CORAL, -.05, top=CORNICE)
        w.box(s, DECK, w.length + .2, .56, .24, CORNICE, -.04)
    sheet(north, [(0, DECK), (2 * X, DECK), (2 * X, top), (0, top)], STUCCO)
    cornice(north, X, 2 * X, m)
    if m.detail:
        for s in (9, 18, 27, 36, 45):
            north.panel(s, DECK + .3, .05, SPRING - DECK - .3, REVEAL, .02)
    grilles = [(north, s) for s in (4.5, 11.5, 18.5)] + [(east, 5.2), (east, 14.4)]
    for i, (w, s) in enumerate(grilles):
        w.panel(s, 1.75, 1.15, 1.15, LAMP if i == 1 else PANE, .24)
        if m.detail:
            for d in (-.29, 0, .29):
                w.panel(s + d, 1.75, .05, 1.15, IRON, .28)
                w.panel(s, 2.3 + d, 1.15, .05, IRON, .29)

    gable(m, east)
    gable(m, west)
    plinth(m, west)
    # Low slot windows beside the plaza.
    for i in range(4):
        s = 9.0 + i * 1.2
        west.panel(s, DECK + .75, .85, 1.5, LAMP if i == 2 else PANE, .05)
        if m.detail:
            west.box(s, DECK + .6, 1.0, .2, .14, CORAL, .06)
            west.panel(s, DECK + .75, .06, 1.5, IRON, .09)
    m.light(*west.xy(11.4, .8), DECK + 1.5, 3.2, "ffd59a")


def roof(m):
    for d in (-1, 1):
        a, b = (d * RX, d * RY), (-d * RX, d * RY)
        for x0, x1, tint in ((RX, TX, COPING), (TX, -TX, TILE), (-TX, -RX, COPING)):
            m.quad((d * x0, d * RY, EAVE), (d * x1, d * RY, EAVE), (d * x1, 0, RIDGE_Z), (d * x0, 0, RIDGE_Z), tint)
        # Tile edge and shaded soffit.
        m.quad((*a, EAVE - .16), (*b, EAVE - .16), (*b, EAVE), (*a, EAVE), RIDGE)
        y = Y if a[1] > 0 else -Y
        m.quad((a[0], y, EAVE - .17), (b[0], y, EAVE - .17), (*b, EAVE - .16), (*a, EAVE - .16), CORNICE_LOW)
    for x, d in ((-RX, -1), (RX, 1)):
        p = [(x, d * RY, EAVE - .16), (x, d * RY, EAVE), (x, 0, RIDGE_Z), (x, 0, RIDGE_Z - .16)]
        q = [(x, -d * RY, EAVE - .16), (x, 0, RIDGE_Z - .16), (x, 0, RIDGE_Z), (x, -d * RY, EAVE)]
        m.quad(*p, COPING)
        m.quad(*q, COPING)
    m.beam((-TX, 0, RIDGE_Z - .1), (TX, 0, RIDGE_Z - .1), .17, RIDGE, 6 if m.detail else 4)
    if m.detail:
        # Barrel tile ribs, wide enough to stay calm at map scale.
        n = 46
        for i in range(n + 1):
            x = -TX + .2 + (2 * TX - .4) * i / n
            for side in (-1, 1):
                rib(m, x, (side * RY, EAVE), (0, RIDGE_Z))
        for i in range(7):
            x = -24 + 8 * i
            m.wire((x, 0, RIDGE_Z), (x, 0, RIDGE_Z + .7), .025, IRON)


def build(m):
    walls(m)
    ramp(m)
    roof(m)
