"""The Harrison. Local measurements in metres. See source.json.

+X faces Harrison Street, -Y is the bowed bay-side front, +Y the podium.
"""
from math import hypot
from art import edges, glass, metal, window

PLACE = {'name': 'The Harrison',
 'at': [-122.39205035, 37.78639815],
 'angle': 135.367,
 'group': 'building',
 'order': 62,
 'view': [0, 0, 72.6, 17.37, 54, -103],
 'detail': 54,
 'replace': [[[-18.91, 11.74], [-19.23, -13.13], [-13.61, -13.19], [-13.62, -14.97], [-2.59, -16.08],
              [6.72, -15.91], [19.23, -12.67], [19.23, 7.11], [16.71, 7.97], [16.86, 16.02],
              [-12.29, 14.6], [-12.48, 12.3]]]}

FLOOR = 2.97
CANOPY = 7 * FLOOR   # underside of the tower where the street corner is cut away
STEP = 125.7         # roof of the podium-side slab
ROOF = 49 * FLOOR    # main roof
DRUM = 156.7         # parapet of the oval plant enclosure
SCREEN = 158.0       # top of the bowed white screen

# The bow is split at its pier lines: balcony bay first, then seven window bays.
BOW = [(-13.2, -13.0), (-9.6, -14.15), (-6.1, -14.95), (-2.6, -15.3), (.9, -15.3),
       (4.4, -14.9), (7.8, -14.1), (11.1, -12.95), (14.4, -11.5), (17.2, -10.1)]
SHAFT = [(-17.6, -12.3)] + BOW + [(17.2, 15.6), (-11.8, 13.5), (-11.8, 9.7), (-17.6, 9.3)]
UPPER = [(-17.6, -12.3)] + BOW + [(17.2, 5.6), (12.5, 7.7), (12.5, 11.6), (-17.6, 9.3)]
BASE = [(-17.6, -12.3)] + BOW + [(17.2, 1.8), (13.7, 1.8), (13.7, 15.35),
                                 (-11.8, 13.5), (-11.8, 9.7), (-17.6, 9.3)]
OVAL = [(17.2, 5.5), (13, 7.5), (9, 8.35), (4, 8.75), (-1, 8.6), (-6, 7.25), (-9.5, 5.25),
        (-12.75, 2.5), (-14.6, 0), (-15.1, -2.6), (-14.5, -5.5), (-12.75, -8), (-10.5, -9.8),
        (-8.4, -11)]
PIT = [(-6.5, -13.1), (6.7, -13.1), (6.7, -6), (-6.5, -6)]


def inset(ring, d):
    """Move every edge of a counterclockwise ring inwards by d."""
    out = []
    for p, q, r in zip(ring[-1:] + ring[:-1], ring, ring[1:] + ring[:1]):
        a, b = hypot(q[0]-p[0], q[1]-p[1]), hypot(r[0]-q[0], r[1]-q[1])
        n = (-(q[1]-p[1])/a, (q[0]-p[0])/a)
        k = (-(r[1]-q[1])/b, (r[0]-q[0])/b)
        s = d/(1+n[0]*k[0]+n[1]*k[1])
        out.append((q[0]+s*(n[0]+k[0]), q[1]+s*(n[1]+k[1])))
    return out


def chance(*key):
    n = 2166136261
    for k in key:
        n = ((n ^ (k+17))*16777619) & 0xffffffff
    n ^= n >> 15
    n = (n*2246822519) & 0xffffffff
    return ((n ^ (n >> 13)) & 0xffff)/65536


def build(m):
    teal = glass('37808a')
    pale = glass('5ea2a6')
    room = window('3f7d83')
    white = metal('e9e8e1')
    slab = metal('c9cdca')
    shade = metal('2c3b40')
    louver = metal('8799a3')
    seam = metal('5b6d78')
    deck = metal('c8c5bc')
    plant = metal('8d9696')

    def shell(ring, lo, hi, tint):
        m.sides(ring, lo, ring, hi, tint)

    # Shaft, street-corner undercut and the one real step.
    shell(BASE, -3, CANOPY, teal)
    shell(SHAFT, CANOPY, STEP, teal)
    shell(UPPER, STEP, ROOF, teal)
    cut = [(13.7, 1.8), (17.2, 1.8), (17.2, 15.6), (13.7, 15.35)]
    m.cap(cut[::-1], CANOPY, white)
    m.cap([(17.2, 5.6), (17.2, 15.6), (-11.8, 13.5), (-11.8, 9.75), (12.5, 11.6), (12.5, 7.7)],
          STEP, deck)
    m.column(15.9, 14.1, -3, .6, CANOPY+3, white, 8, cap=False)
    # Pale canopy edge around the street corner, kept clear of the podium.
    for a, b in (((17.2, 1.8), (17.2, 15.6)), ((17.2, 15.6), (13.7, 15.35))):
        w = m.wall(a, b)
        w.box(w.length/2, CANOPY-.1, w.length+(.7 if a[1] < 5 else 0), .7, .8, white, .35)

    # Floor edges stay on every storey, so the facade keeps its tone when the
    # detail level changes. Balconies alternate in the overview.
    every = 1 if m.detail else 2

    def bands(a, b, first, last, split=.5, top=None):
        w = m.wall(a, b)
        for f in range(first, last+1):
            z = f*FLOOR
            if not m.detail:
                w.panel(w.length/2, z-.3, w.length, .58, white, .16)
                continue
            # Alternating weight on the two halves of each long face.
            c = w.length*split
            w.panel(c/2, z-.36, c, .72, white, .16)
            w.panel((c+w.length)/2, z-.2, w.length-c, .4, white, .16)
        if top:
            w.panel(w.length/2, top-.7, w.length, .75, white, .2)

    def rooms(a, b, first, last, bays, seed, lo=0., hi=1., skip=(), out=.07):
        """Sparse occupied rooms, identical in both detail levels."""
        w = m.wall(a, b)
        pitch = w.length*(hi-lo)/bays
        for f in range(first, last):
            for i in range(bays):
                if i in skip:
                    continue
                s = w.length*lo+(i+.5)*pitch
                p = chance(seed, f, i)
                if p < .15:
                    w.panel(s, f*FLOOR+.55, pitch*.84, 1.75, room, out)
                elif m.detail and p > .76:
                    w.panel(s, f*FLOOR+.42, pitch*.9, 2.05, pale, out)
        if m.detail:
            for i in range(1, bays):
                if i not in skip:
                    w.panel(w.length*lo+i*pitch, first*FLOOR, .1, (last-first)*FLOOR, shade, .1)

    south, corner = (-17.6, 9.3), (-17.6, -12.3)
    # Freeway side, with its balcony slot between y = 1.7 and 4.8.
    bands(south, (-17.6, 4.8), 1, 48, 1, ROOF)
    bands((-17.6, 1.7), corner, 1, 48, .55, ROOF)
    rooms(south, (-17.6, 4.8), 1, 49, 2, 11)
    rooms((-17.6, 1.7), corner, 1, 49, 5, 12)
    bands(corner, BOW[0], 1, 48, 1, ROOF)
    rooms(corner, BOW[0], 1, 49, 2, 13)
    w = m.wall((-17.6, 4.8), (-17.6, 1.7))
    w.panel(w.length/2, FLOOR, w.length, 46*FLOOR, shade, .06)
    bands((-17.6, 4.8), (-17.6, 1.7), 47, 48, 1, ROOF)
    # Podium side: broad slab to the step, then the set-back upper wall.
    bands((17.2, 15.6), (-11.8, 13.5), 8, 42, .52, STEP)
    rooms((17.2, 15.6), (-11.8, 13.5), 8, 42, 10, 21)
    bands((12.5, 11.6), south, 43, 48, .5, ROOF)
    rooms((12.5, 11.6), south, 43, 49, 10, 22)
    for a, b, n in (((17.2, 5.6), (12.5, 7.7), 2), ((12.5, 7.7), (12.5, 11.6), 1)):
        bands(a, b, 43, 48, 1, ROOF)
        rooms(a, b, 43, 49, n, 23+n)
    # Harrison Street side, with a broad projecting balcony stack.
    bands((17.2, -10.1), (17.2, -5.8), 1, 48, 1, ROOF)
    rooms((17.2, -10.1), (17.2, -5.8), 1, 49, 1, 31)
    bands((17.2, 4.4), (17.2, 15.6), 8, 41, .4, STEP)
    rooms((17.2, 4.4), (17.2, 15.6), 8, 42, 4, 32)
    rooms((17.2, -5.8), (17.2, 4.4), 8, 49, 3, 33)
    bands((17.2, -5.8), (17.2, 1.8), 2, 7, 1)
    rooms((17.2, -5.8), (17.2, 1.8), 2, 7, 3, 35)
    # Glazed lower floors behind the undercut.
    bands((13.7, 1.8), (13.7, 15.35), 2, 6, .5)
    rooms((13.7, 1.8), (13.7, 15.35), 2, 6, 4, 34)
    street = m.wall((17.2, -10.1), (17.2, 1.8))
    street.box(7.8, 3.35, 7.2, 1.7, .32, white, .85)
    street.panel(7.8, -1, 6.4, 4.2, shade, .1)
    for i in (0, 2, 3):
        street.panel(5.55+i*1.5, .3, 1.15, 2.5, room, .16)

    # Balconies: slab and a pale glass guard, on alternating storeys far away.
    for f in range(2, 49):
        if f % every:
            continue
        z, thick = f*FLOOR-.18, .3 if m.detail else .5
        if f >= 8:
            m.box(18.1, -.7, z, 1.8, 10.2, thick, slab)
        if f <= 46:
            m.box(-18.05, 3.25, z, .9, 3.1, thick, slab)
        if 7 <= f <= 42:
            m.box(-14.3, 11.0, z, 5.0, 3.0, thick, slab)
        if m.detail:
            if f >= 8 and f < 48:
                m.wall((19, -5.8), (19, 4.4)).panel(5.1, z+.3, 10.2, .85, pale, 0)
            if f < 46:
                m.wall((-18.5, 4.8), (-18.5, 1.7)).panel(1.55, z+.3, 3.1, .85, pale, 0)
            if 7 <= f < 42:
                m.wall((-11.8, 12.5), (-16.8, 12.5)).panel(2.5, z+.3, 5, .85, pale, 0)
    # The step's inside corner stays in shadow behind the balconies.
    for a, b in (((-11.8, 13.5), (-11.8, 9.7)), ((-11.8, 9.7), south)):
        w = m.wall(a, b)
        w.panel(w.length/2, CANOPY, w.length, STEP-CANOPY, shade, .05)

    # Bowed front: white piers and a belt every six floors frame seven tall bays.
    belts = [1+6*i for i in range(8)]
    spans = list(zip(BOW, BOW[1:]))
    for i, (a, b) in enumerate(spans):
        w = m.wall(a, b)
        for f in belts:
            w.panel(w.length/2, f*FLOOR-.5, w.length, 1.0, white, .3)
        if i == 0:
            w.panel(w.length/2, FLOOR, w.length, 47*FLOOR, shade, .05)
            if m.detail:
                for f in range(2, 48):
                    if f not in belts:
                        w.panel(w.length/2, f*FLOOR-.18, w.length, .85, slab, .1)
        elif i < 8:
            rooms(a, b, 1, 48, 2, 40+i, .1, .9)
            if m.detail:
                for f in range(2, 48):
                    if f not in belts:
                        w.panel(w.length/2, f*FLOOR-.1, w.length, .2, shade, .12)
        w.panel(w.length/2, 48*FLOOR-.5, w.length, ROOF-48*FLOOR+.5, white, .3)
    for i, p in enumerate(BOW):
        a, b = BOW[max(0, i-1)], BOW[min(len(BOW)-1, i+1)]
        w = m.wall(a, b)
        at = (p[0]-a[0])*w.cs+(p[1]-a[1])*w.sn
        width = 1.3 if i == 0 else .85
        if i == 9:      # the last bay is one broad solid pier
            w.panel(w.length/2, -3, w.length+.2, 48*FLOOR+3, white, .42)
        else:
            w.box(at+(.4 if i == 0 else 0), -3, width, .55, 48*FLOOR+3, white, .2, top=False)

    # Bowed white screen, one metre thick, rising past the oval enclosure.
    back = [(x-(.35 if i > 7 else 0), y+1.05) for i, (x, y) in enumerate(BOW)]
    face = []
    for i, p in enumerate(BOW):
        w = m.wall(BOW[max(0, i-1)], BOW[min(len(BOW)-1, i+1)])
        face.append((p[0]+.3*w.sn, p[1]-.3*w.cs))
    screen = face+back[::-1]
    m.prism(screen, ROOF, SCREEN, white)

    # Oval enclosure with a deep parapet, sunken plant deck and cooling pit.
    lower = [(x, y) for x, y in back if x > -8]
    ring = [(-8.4, -13.3)]+lower+OVAL
    ring[len(lower)] = (17.2, -9.05)
    inner = inset(ring, 1.65)
    m.cap(UPPER, ROOF, deck)
    shell(ring, ROOF, DRUM, louver)
    m.cap(ring, DRUM, louver, [inner[::-1]])
    shell(inner[::-1], 154.4, DRUM, louver)
    pit = [(x, max(y, -12.0)) for x, y in PIT]
    pit[0], pit[1] = (-6.2, -11.6), (6.7, -11.6)
    m.cap(inner, 154.4, deck, [pit[::-1]])
    shell(pit[::-1], 148.7, 154.4, shade)
    m.cap(pit, 148.7, shade)
    m.box(2.9, -8.8, 148.7, 4.0, 4.6, 2.3, plant)
    m.box(-3.2, -8.8, 148.7, 4.6, 4.2, 1.6, plant)
    # Window-washing rig on its long cradle.
    m.box(6.2, -1.6, 154.4, 2.1, 3.0, 3.2, white)
    m.box(-1.8, -2.6, 156.4, 14.4, .75, .8, white, .075)
    m.box(-8.9, -3.2, 154.4, .8, 3.6, 3.0, white)
    for x, y, a, b, h in ((4, 5, 4.4, 1.9, 1.4), (-6.8, 2.8, 3.8, 1.5, 1.3), (-.4, 2.8, 1.5, 3.4, 1.2),
                          (11.2, -4.6, 5.8, .9, 1.3)):
        m.box(x, y, 154.4, a, b, h, plant)
    # Louvre joints and the shadow gap under the drum.
    curve = list(zip(OVAL, OVAL[1:]))+[((17.2, -9.05), (17.2, 5.5))]
    for a, b in curve:
        w = m.wall(a, b)
        w.panel(w.length/2, ROOF, w.length, .8, shade, .08)
        if m.detail:
            for z in (148.6, 150.3, 152, 153.7, 155.4):
                w.panel(w.length/2, z, w.length, .28, seam, .08)
    if m.detail:
        # Two cooling fans in the open pit.
        for x in (1.9, 3.9):
            m.column(x, -8.8, 151, .85, .35, shade, 10)
