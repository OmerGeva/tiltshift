"""Harper Memorial Library · Chicago. Two unlike towers beside a seven-bay hall.

Local x runs along 59th Street, y toward the quadrangle. The footprint, roof
levels and turret heights come from the lidar grid. Openings are illustrative.
"""
from math import cos, pi, sin, tau

import mapbox_earcut as earcut
import numpy as np
from art import ashlar, circle, clay, edges, glass, rectangle, warm

PLACE = dict(name="Harper Memorial Library", at=[-87.59961503, 41.78798144], angle=.7,
             group="attraction", order=60, view=[0, 0, 15, 18.5, 57, -27],
             anchor=[0, 0, 30], replace=[])

STONE = ashlar("d8caa6")
PLAIN = "d8caa6"
TRIM = "e6dbbd"
SHADE = "ac9f82"
DECK = "bdbab0"
TILE = clay("925a49")
PANE = glass("3b474e")
ROOM = warm("4c5557")
LEAD = "8e8979"
OAK = "4a3527"

BASE = -1.3             # below the lower grade on the 59th Street side
HALL, HALL_Y = 20, 10.2
OUT, TOWER_Y = 39.7, 10.8
BAY = 2*HALL/7
PIER = 3.9


def head(s, z, w, h, arched, n):
    """Counterclockwise opening with an optional low Tudor arch."""
    a = [(s-w/2, z), (s+w/2, z)]
    if not arched:
        return a+[(s+w/2, z+h), (s-w/2, z+h)]
    rise = w*.42
    for i in range(n+1):
        t = pi*i/n
        a.append((s+w/2*cos(t), z+h-rise+rise*(.86*sin(t)+.14*(1-abs(cos(t))))))
    return a


def opening(s, z, w, h, arched=False, lights=3, bars=(), rooms=(), hood=True, fill=None):
    """rooms holds (first light, last light, bottom, top) as fractions."""
    return dict(s=s, z=z, w=w, h=h, arched=arched, lights=lights, bars=bars,
                rooms=rooms, hood=hood, fill=fill or PANE)


def face(m, w, z, top, holes, tint=STONE):
    """One stone plane. Close up its openings are cut through and glazed behind."""
    def flat(loop, out, paint):
        p = np.array(loop, dtype=np.float64)
        for i, j, k in earcut.triangulate_float64(p, np.array([len(p)], dtype=np.uint32)).reshape(-1, 3):
            m.tri(*(w.pt(*loop[q], out) for q in (i, j, k)), paint)
    outer = [(0, z), (w.length, z), (w.length, top), (0, top)]
    if not m.detail:
        flat(outer, 0, tint)
        for o in holes:
            flat(head(o['s'], o['z'], o['w'], o['h'], o['arched'], 3 if o['w'] > 2 else 2), .07, o['fill'])
            for a, b, c, d in o['rooms']:
                wide = o['w']/o['lights']
                w.panel(o['s']-o['w']/2+(a+b)/2*wide, o['z']+c*o['h'], (b-a)*wide-.16, (d-c)*o['h'], ROOM, .15)
        return
    loops = [head(o['s'], o['z'], o['w'], o['h'], o['arched'], 6) for o in holes]
    points = outer+[p for q in loops for p in q]
    ends = np.cumsum([4]+[len(q) for q in loops], dtype=np.uint32)
    for i, j, k in earcut.triangulate_float64(np.array(points, dtype=np.float64), ends).reshape(-1, 3):
        m.tri(*(w.pt(*points[q]) for q in (i, j, k)), tint)
    for o, loop in zip(holes, loops):
        s, z0, wide, h = o['s'], o['z'], o['w'], o['h']
        for p, q in edges(loop):
            m.quad(w.pt(*p), w.pt(*q), w.pt(*q, -.5), w.pt(*p, -.5), SHADE)
        flat(loop, -.5, o['fill'])
        cell = wide/o['lights']
        for a, b, c, d in o['rooms']:
            w.panel(s-wide/2+(a+b)/2*cell, z0+c*h, (b-a)*cell-.16, (d-c)*h, ROOM, -.4)
        clear = h-(wide*.42 if o['arched'] else 0)
        for i in range(1, o['lights']):
            x = i/o['lights']*2-1
            rise = wide*.4*(1-x*x)**.5 if o['arched'] else 0
            w.panel(s-wide/2+i*cell, z0, .13, clear+rise, TRIM, -.26)
        for t, thick in o['bars']:
            w.panel(s, z0+t*h, wide, thick, TRIM, -.2)
        if o['arched'] and o['lights'] > 3:
            # Small pointed heads where the lights meet the tracery.
            for i in range(o['lights']):
                x = s-wide/2+(i+.5)*cell
                y = z0+clear
                for side in (-1, 1):
                    p = [(x+side*cell/2, y-.35), (x+side*cell/2, y+.12), (x, y+.12)]
                    m.tri(*(w.pt(*q, -.24) for q in (p if side > 0 else p[::-1])), TRIM)
        block(m, w, s, z0-.2, wide+.4, .3, .2, .08)
        if o['hood']:
            if o['arched']:
                over = head(s, z0, wide+.5, h+.27, True, 6)[2:]
                under = loop[2:]
                for (p, q), (u, v) in zip(zip(over, over[1:]), zip(under, under[1:])):
                    m.quad(w.pt(*u, .12), w.pt(*p, .12), w.pt(*q, .12), w.pt(*v, .12), TRIM)
                    m.quad(w.pt(*p, .12), w.pt(*p, 0), w.pt(*q, 0), w.pt(*q, .12), TRIM)
            else:
                block(m, w, s, z0+h, wide+.5, .3, .18, .08)


def course(m, w, z, h=.24, out=.2, start=0, end=None):
    """Front, top and underside only. Ends run past the corner to close it."""
    a, b = start-out, (w.length if end is None else end)+out
    if not m.detail and h < .3:
        return
    m.quad(w.pt(a, z, out), w.pt(b, z, out), w.pt(b, z+h, out), w.pt(a, z+h, out), TRIM)
    m.quad(w.pt(a, z+h, out), w.pt(b, z+h, out), w.pt(b, z+h, 0), w.pt(a, z+h, 0), TRIM)
    if m.detail:
        m.quad(w.pt(a, z, 0), w.pt(b, z, 0), w.pt(b, z, out), w.pt(a, z, out), TRIM)


def block(m, w, s, z, wide, deep, h, out, tint=PLAIN):
    """A box standing on other stone, without a hidden underside."""
    m.box(*w.xy(s, out), z, wide, deep, h, tint, w.angle, TRIM, False)


def buttress(m, w, s, wide, stages):
    """Stages of (bottom, top, projection), each shedding onto the next."""
    for k, (z, top, d) in enumerate(stages):
        def ring(depth):
            return [w.xy(s-wide/2, depth), w.xy(s+wide/2, depth), w.xy(s+wide/2, -.05), w.xy(s-wide/2, -.05)]
        after = stages[k+1][2] if k+1 < len(stages) else .02
        m.prism(ring(d), z, top, STONE, cap=False)
        m.prism(ring(d), top, top+(d-after)*1.35, TRIM, roof=ring(after))


def pinnacle(m, x, y, z, shaft, tip, r=.42):
    m.box(x, y, z, r*1.7, r*1.7, shaft-z, PLAIN, bottom=False)
    if not m.detail:
        m.column(x, y, shaft, r*1.15, tip-shaft, PLAIN, 4, upper=0, phase=pi/4)
        return
    m.box(x, y, shaft-.12, r*2.2, r*2.2, .16, TRIM)
    m.column(x, y, shaft, r, tip-shaft, PLAIN, 4, upper=0, phase=pi/4)
    for t in (.2, .5, .78):       # crockets climbing the spire
        q = r*(1-t)+.1
        m.column(x, y, shaft+(tip-shaft)*t, q, .13, TRIM, 4, upper=q*.8)


def crest(m, w, a, b, z, steps, inset=.3):
    """Stepped battlement: nested blocks rising to the middle of a bay."""
    for share, h in steps:
        block(m, w, (a+b)/2, z, (b-a)*share, .5, h, -inset)
        z += h


def battlement(m, w, a, b, z, pitch, h=.65):
    n = max(1, round((b-a)/pitch))
    for i in range(n):
        block(m, w, a+(i+.5)*(b-a)/n, z, (b-a)/n*.58, .5, h, -.27)


def turret(m, x, y, capped):
    n = 8
    ph = pi/8
    neck = 38.7 if capped else 39.45
    m.column(x, y, 36.1, 1.85, neck-36.1, PLAIN, n, cap=False, phase=ph)
    m.column(x, y, neck, 1.85, .35, TRIM, n, upper=2.08, cap=False, phase=ph)
    if m.detail:
        ring = circle(x, y, 1.85, n, ph)
        for i, w in enumerate(m.walls(ring)):
            m.beam((*ring[i], 36.1), (*ring[i], neck), .15, TRIM, 3)
            w.arch(w.length/2, 36.65, .72 if i % 2 else .5, neck-37.05, "4c493f" if i % 2 else SHADE, .03, 4)
            if i % 2:
                w.box(w.length/2, 36.45, .95, .3, .16, TRIM, .05)
    if capped:
        # West: closed ribbed caps
        profile = [(2.08, 39.05), (1.98, 39.6), (1.68, 40.4), (1.14, 41.2), (.5, 41.8), (0, 42.1)]
        for (r, z), (q, t) in zip(profile, profile[1:]):
            m.column(x, y, z, r, t-z, PLAIN, n, upper=q, cap=False, phase=ph)
        if m.detail:
            for i in range(n):
                a = ph+tau*i/n
                m.rail([(x+r*cos(a), y+r*sin(a), z) for r, z in profile[:5]], .1, TRIM, 3)
    else:
        # East: open battlements
        m.column(x, y, 39.8, 2.08, .65, PLAIN, n, cap=SHADE, phase=ph)
        for i in range(n):
            a = tau*i/n
            m.box(x+1.74*cos(a), y+1.74*sin(a), 40.45, .32, .86, .65, PLAIN, a, TRIM, False)


def tower(m, side):
    x0, x1 = sorted((side*HALL, side*OUT))
    ring = [(x0, -TOWER_Y), (x1, -TOWER_Y), (x1, TOWER_Y), (x0, TOWER_Y)]
    south, east, north, west = m.walls(ring)
    mid = (x0+x1)/2
    m.cap(ring, 34.6, DECK)
    bars = [(.36, .5)]
    seed = 0 if side < 0 else 1

    def belfry(s, rooms=()):
        return opening(s, 25.6, 2.9, 6.9, True, 3, bars, rooms)

    holes = []
    for k, s in enumerate((south.length/2-3.4, south.length/2+3.4)):
        dark = (k+seed) % 2
        holes += [opening(s, 1.2, 2.7, 2.8, False, 3, [(.6, .12)], [] if dark else [(0, 2, 0, .57)]),
                  opening(s, 6.2, 2.7, 2.8, False, 3, [(.6, .12)], [(1, 3, 0, .57)] if dark else []),
                  opening(s, 21, 1.5, 1.6, False, 2),
                  belfry(s, [(0, 1, 0, .34)] if dark else [])]
        for j in (-.85, .85):
            holes.append(opening(s+j, 13.3, 1.15, 4.4, True, 2, [(.5, .22)],
                                 [(0, 2, 0, .48)] if dark and j > 0 else []))
    face(m, south, BASE, 34.6, holes)

    # Toward the quadrangle a lower block hides the outer bay up to 20.2 m.
    near = north.length/2+(3.4 if side > 0 else -3.4)
    far = north.length-near
    holes = [belfry(near, [(1, 3, 0, .34)] if seed else []), belfry(far),
             opening(near, 21, 1.5, 1.6, False, 2)]
    for j in (-.75, .75):
        holes.append(opening(near+j, 13.3, 1.05, 4.2, True, 2, [(.5, .22)], [(0, 2, 0, .48)] if j*side > 0 else []))
        if side < 0:
            holes.append(opening(near+j, 6.4, 1.05, 2.6, False, 1))
    if side < 0:
        holes.append(opening(near, .2, 2.5, 3.9, True, 2, [], [], True, OAK))
    else:
        holes += [opening(near, 1.2, 2.6, 2.8, False, 3, [(.6, .12)]),
                  opening(near, 6.2, 2.6, 2.8, False, 3, [(.6, .12)], [(0, 1, 0, .57)])]
    face(m, north, BASE, 34.6, holes)

    # The outer flank meets a neighboring hall, so its lower stone stays plain.
    outer, inner = (east, west) if side > 0 else (west, east)
    c = outer.length/2
    face(m, outer, BASE, 34.6, [belfry(c-4.5), opening(c, 28.2, 1.3, 3.6, True, 2), belfry(c+4.5, [(2, 3, 0, .34)])])
    face(m, inner, 23.6, 34.6, [opening(c+j, 28.9, 2.6, 3.5, True, 3) for j in (-4.5, 4.5)])

    for k, w in enumerate((south, east, north, west)):
        flank = k % 2 == 1
        low = w is not inner
        course(m, w, 34.35, .35, .3)
        if low:
            course(m, w, 24.4)
            if k == 0:
                course(m, w, 4.85)
                course(m, w, 9.6)
            course(m, w, .55, .3, .25)
        # Parapet between corner piers
        a, b = PIER, w.length-PIER
        block(m, w, (a+b)/2, 34.7, b-a, .5, 1, -.27)
        marks = [w.length/2-1.95, w.length/2+1.95] if flank else [w.length/2]
        stops = [a, *marks, b]
        for i, (p, q) in enumerate(zip(stops, stops[1:])):
            crest(m, w, p+.35, q-.35, 35.7, [(.62, .5), (.26, .5)])
            if m.detail:
                count = max(2, round((q-p)/.95))
                for j in range(count):      # sunk tracery panels
                    w.panel(p+.4+(j+.5)*(q-p-.8)/count, 34.88, .52, .6, SHADE, .015)
        for s in marks:
            pinnacle(m, *w.xy(s, -.1), 34.6, 36.7, 38.7)
            bottom = 24.6 if k != 0 else 9.8
            if m.detail:
                block(m, w, s, bottom, .5, .36, 34.35-bottom, .08)

    for x, sx in ((x0, 1), (x1, -1)):
        for y, sy in ((-TOWER_Y, 1), (TOWER_Y, -1)):
            px, py = x+sx*PIER/2, y+sy*PIER/2
            m.box(px, py, 34.7, PIER+.12, PIER+.12, 1.3, PLAIN, top=False, bottom=False)
            m.box(px, py, 35.95, PIER+.3, PIER+.3, .18, TRIM, bottom=m.detail)
            turret(m, px, py, side < 0)
            # Clasping corner buttresses, thinner above each weathering
            for z, top, more in ((BASE, 10.2, .8), (10.2, 21, .55), (21, 29.4, .32)):
                a = rectangle(px, py, PIER+2*more, PIER+2*more)
                b = rectangle(px, py, PIER+.04, PIER+.04)
                m.prism(a, z, top, STONE, cap=False)
                m.prism(a, top, top+more*1.4, TRIM, roof=b, cap=False)
            if m.detail:
                for k, w in enumerate((south, north)):
                    if (k == 0) == (sy > 0):
                        s = (px-w.a[0])*w.cs
                        for u, v in ((-.95, 0), (0, .95)):
                            m.quad(w.pt(s+u, 29.4 if u else 30.7, .36), w.pt(s+v, 29.4 if v else 30.7, .36),
                                   w.pt(s+v, 29.4 if v else 30.7, 0), w.pt(s+u, 29.4 if u else 30.7, 0), TRIM)
                        m.tri(w.pt(s-.95, 29.4, .36), w.pt(s+.95, 29.4, .36), w.pt(s, 30.7, .36), TRIM)


def annex(m, side):
    """Lower battlemented block and the passage reaching toward the next hall."""
    x0, x1 = sorted((side*28, side*OUT))
    y0, y1 = TOWER_Y, 14.2
    ring = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    _, east, north, west = m.walls(ring)
    lo, hi = (-38, -33.7) if side < 0 else (32.4, 37.6)
    free = (x0+lo)/2 if side > 0 else (hi+x1)/2
    s = x1-free
    face(m, north, BASE, 20.2, [opening(s, z, 1.35, 2.1, False, 2, [(.5, .12)], r)
                               for z, r in ((2, []), (7, [(0, 1, 0, .48)] if side < 0 else []), (12, []), (16.6, []))])
    for w in (east, west):
        face(m, w, BASE, 20.2, [])
    m.cap(ring, 20.2, DECK)
    for w in (east, north, west):
        for z in (4.85, 9.6, 19.95):
            course(m, w, z)
        block(m, w, w.length/2, 20.2, w.length, .5, .65, -.27)
        battlement(m, w, 0, w.length, 20.85, 1.9)

    # Passage: a stone room carried on a low arch
    end = 19
    top = 15.3 if side < 0 else 14.6
    n = 8 if m.detail else 4
    arch = [(y1+(end-.7-y1)*i/n, 5.3+2.5*sin(pi*i/n)**.8) for i in range(n+1)]
    for x, sign in ((lo, -1), (hi, 1)):
        for (a, za), (b, zb) in zip(arch, arch[1:]):
            q = [(x, a, za), (x, b, zb), (x, b, top-.6), (x, a, top-.6)]
            m.quad(*(q if sign > 0 else q[::-1]), STONE)
        w = m.wall((x, y1), (x, end)) if sign > 0 else m.wall((x, end), (x, y1))
        s = w.length/2
        w.panel(s, 10.3, 1.7, 2.1, PANE, .05)
        if m.detail:
            w.box(s, 10.1, 2, .2, .2, TRIM, .08)
            w.box(s, 12.4, 2, .2, .2, TRIM, .08)
            w.panel(s, 10.3, .12, 2.1, TRIM, .1)
            w.panel(s, 10.3, 1.7, .5, TRIM, .09)
        course(m, w, 8.9, .22)
        course(m, w, top-.85, .22)
        battlement(m, w, 0, w.length, top-.6, 1.7, .6)
    for (a, za), (b, zb) in zip(arch, arch[1:]):
        m.quad((lo, a, za), (lo, b, zb), (hi, b, zb), (hi, a, za), SHADE)
    m.quad((lo, y1, top-.6), (hi, y1, top-.6), (hi, end, top-.6), (lo, end, top-.6), DECK)
    m.box((lo+hi)/2, end-.35, BASE, hi-lo, .7, top-.6-BASE, STONE, bottom=False)


def hall(m):
    south = m.wall((-HALL, -HALL_Y), (HALL, -HALL_Y))
    north = m.wall((HALL, HALL_Y), (-HALL, HALL_Y))
    # The reading room stays open late. Lamps show through some of its lights.
    late = {0: {0: [(1, 3, .02, .4)], 2: [(0, 2, .02, .4)], 3: [(1, 4, .02, .4), (1, 3, .5, .8)], 5: [(2, 4, .02, .4)]},
            1: {1: [(0, 2, .02, .4), (1, 2, .5, .8)], 2: [(2, 4, .02, .4)], 4: [(0, 3, .02, .4)], 6: [(1, 3, .02, .4)]}}
    offices = {0: ({1, 6}, {4}), 1: ({0, 4}, {2, 5})}
    for k, w in enumerate((south, north)):
        holes = []
        for i in range(7):
            s = (i+.5)*BAY
            holes.append(opening(s, 12.7, 3.3, 8.8, True, 4, [(.42, .55)], late[k].get(i, ())))
            half = [(i % 2, i % 2+2, 0, .56)]
            holes.append(opening(s, 6.2, 3, 2.8, False, 4, [(.58, .12)], half if i in offices[k][1] else ()))
            if i != 3:
                holes.append(opening(s, 1.2, 3, 2.8, False, 4, [(.58, .12)], half if i in offices[k][0] else ()))
            elif k == 0:
                holes.append(opening(s, .4, 3, 3.9, True, 2, [(.68, .16)], (), True, OAK))
        if k:       # the porch covers the middle bay
            holes = [o for o in holes if abs(o['s']-HALL) > .1 or o['z'] > 10]
        face(m, w, BASE, 24, holes)
        for z in (.55, 4.85, 9.6, 23.3):
            course(m, w, z)
        block(m, w, HALL, 24, 2*HALL, .5, .6, -.27)
        for i in range(7):
            if i != 3:
                battlement(m, w, i*BAY+.35, (i+1)*BAY-.35, 24.6, 1.7)
        crest(m, w, 3*BAY+.4, 4*BAY-.4, 24.6, [(.96, .65), (.52, .65), (.26, .75 if k == 0 else .4)])
        for i in range(1, 7):
            s = i*BAY
            if k == 0:
                buttress(m, w, s, .95, [(BASE, 5, .95), (5, 11.4, .7), (11.4, 23.2, .3)])
            else:
                pinnacle(m, *w.xy(s, -.1), 24, 26, 28, .36)
    # Low gable set behind stone gutters
    e, z, r = 8.05, 24.45, 28.65
    m.quad((-HALL, -HALL_Y, 24), (HALL, -HALL_Y, 24), (HALL, HALL_Y, 24), (-HALL, HALL_Y, 24), DECK)
    m.quad((-HALL, -e, z), (HALL, -e, z), (HALL, 0, r), (-HALL, 0, r), TILE)
    m.quad((HALL, e, z), (-HALL, e, z), (-HALL, 0, r), (HALL, 0, r), TILE)
    for y in (-e, e):
        m.box(0, y, 24, 2*HALL, .14, .46, LEAD, bottom=False)
    if m.detail:
        m.box(0, 0, r-.08, 2*HALL, .34, .2, "7f4a3c")

    # Quadrangle porch, its top close to the 10 m return
    f = m.wall((3.7, 12.1), (-3.7, 12.1))
    face(m, f, BASE, 7.6, [opening(3.7, .4, 3, 3.9, True, 2, [(.68, .16)], (), True, OAK),
                          opening(3.7, 5.5, 1.7, 1.7, False, 3, (), [(0, 3, 0, 1)])])
    for x, a, b in ((3.7, 10.2, 12.1), (-3.7, 12.1, 10.2)):
        m.quad((x, a, BASE), (x, b, BASE), (x, b, 7.6), (x, a, 7.6), STONE)
    m.quad((-3.7, 10.2, 7.6), (3.7, 10.2, 7.6), (3.7, 12.1, 7.6), (-3.7, 12.1, 7.6), DECK)
    course(m, f, 7.4)
    crest(m, f, 0, 7.4, 7.6, [(1, .6), (.62, .7), (.28, 1)])
    for s in (.55, 6.85):
        buttress(m, f, s, 1.1, [(BASE, 4, .7), (4, 6.2, .35)])
    for i in range(3 if m.detail else 0):
        m.box(0, 12.1+.8-.2*i, BASE, 4.6-.3*i, 1.6-.4*i, .13*(i+1)-BASE, "c2bbaa", bottom=False)
        m.box(0, -10.2-1.2+.25*i, BASE, 4.6-.2*i, 2.4-.5*i, .25*(i+1)-.36-BASE, "c2bbaa", bottom=False)
    for x in (-2.2, 2.2):
        m.light(x, 12.6, 3.2, 3.5, "ffc27d", True)
        m.light(x, -10.8, 3.2, 3.5, "ffc27d", True)


def build(m):
    hall(m)
    for side in (-1, 1):
        tower(m, side)
        annex(m, side)
