"""509–511 Rio Grande Street · Austin, Texas.

Local +X runs from the street to the rear, +Y toward West Sixth. Z=0 is the
sidewalk on Rio Grande. Roof tiers follow survey returns. The street front is
a plain interpretation of a masonry commercial building.
"""
from art import brass, glass, metal, window

PLACE = dict(name='509 Rio Grande', at=[-97.7494197, 30.2695551], angle=-17.5,
             group='building', order=36,
             view=[-1.5, -1.0, 2.6, 20.35, 55, 72],
             detail=52, replace=[[0, 0, 3, 3]], anchor=[-6, 7.9, 9.4])

W, E, N, S = -10.81, 10.24, 11.49, -12.93
FOOT = -1.1
STUCCO = 'cfc5b4'
UPPER = 'a99e90'
REAR = 'b5b0a6'
COPING = 'dad6cb'
ROOF = 'c6c7c4'
INK = metal('33363a')
DARK = glass('3d4a52')
ROOM = window('5a5248')


def volume(m, ring, roof, paint, top=ROOF):
    m.prism(ring, FOOT, roof, paint, top)


def parapet(m, a, b, z, h, paint, t=.28):
    """The wall below ends at the roof, so this owns the face above it."""
    w = m.wall(a, b)
    w.box(w.length/2, z, w.length, t, h, paint, -t/2, top=COPING)


def opening(m, w, s, z, wide, high, pane, *, mullions=1, transom=0, sill=True):
    """Pane with a proud frame, kept as one bay at both scales."""
    if not m.detail:
        w.panel(s, z, wide, high, pane, .06)
        return
    w.panel(s, z, wide, high, INK, .04)
    n = mullions+1
    pitch = (wide-.1)/n
    for i in range(n):
        u = s-wide/2+.05+pitch*(i+.5)
        split = high-transom if transom else high
        w.panel(u, z+.09, pitch-.09, split-.17, pane, .075)
        if transom:
            w.panel(u, z+split, pitch-.09, transom-.09, pane, .075)
    if sill:
        w.box(s, z-.13, wide+.22, .24, .13, COPING, .09)


def door(m, w, s, z, wide, high, *, lit=False):
    w.panel(s, z, wide, high, INK, .05)
    if m.detail:
        for sign in (-1, 1):
            u = s+sign*wide/4
            w.panel(u, z+.28, wide/2-.24, high-.46, ROOM if lit else DARK, .09)
            w.box(s+sign*.1, z+.92, .045, .08, .5, brass('c7ae78'), .13)


def unit(m, x, y, z, w, d, h, fans=1):
    """Packaged roof equipment on a curb."""
    m.box(x, y, z, w, d, h, metal('aeb4b4'), top='c3c7c5', bottom=False)
    if m.detail:
        m.box(x, y, z+h*.32, w+.05, d+.05, h*.3, '7d8586', top=False, bottom=False)
        for i in range(fans):
            u = x+w*((i+.5)/fans-.5)
            m.column(u, y, z+h, min(w/fans, d)*.34, .1, '4c5558', 10)


def main_roof(m):
    ring = [(W, -10.4), (-1.89, -10.4), (-1.89, -9.32), (1.2, -9.32),
            (1.2, -1.2), (2.9, -1.2), (2.9, 4.3), (W, 4.3)]
    volume(m, ring, 4.0, STUCCO)
    parapet(m, (W, 4.3), (W, -10.4), 4.0, .62, STUCCO)
    parapet(m, (W+.28, -10.4), (-1.89, -10.4), 4.0, .5, STUCCO)
    # Low screen, set .6 m clear of the two surveyed units.
    for a, b in [((-6.65, -7.55), (-1.35, -7.55)), ((-1.35, -7.55), (-1.35, -1.55)),
                 ((-1.35, -1.55), (-6.65, -1.55)), ((-6.65, -1.55), (-6.65, -7.55))]:
        w = m.wall(a, b)
        w.box(w.length/2, 4.0, w.length, .1, .62, metal('a3a8a6'), -.05)
    unit(m, -3.3, -3.2, 4.0, 2.7, 2.1, 1.28, 2)
    unit(m, -5.2, -6.2, 4.0, 1.7, 1.5, .92)
    unit(m, -.6, -8.4, 4.0, 1.7, 1.0, .92)
    if m.detail:
        for x, y in [(-8.6, 1.9), (-5.7, 2.6), (.2, 1.4)]:
            m.column(x, y, 4.0, .13, .55, '8d9493', 7)


def rear_roofs(m):
    volume(m, [(2.9, -1.2), (E, -1.2), (E, N), (2.9, N)], 3.62, REAR)
    parapet(m, (E, -1.2), (E, N), 3.62, .3, REAR)
    parapet(m, (E-.28, N), (2.9, N), 3.62, .3, REAR)
    unit(m, 3.0, 1.7, 3.62, 2.5, 1.9, 1.4, 2)
    if m.detail:
        m.column(8.3, 3.2, 3.62, .24, .6, '6f7879', 8)
    # Raised rear hall and the shed roof falling south behind it.
    volume(m, [(1.2, -10.4), (E, -10.4), (E, -1.2), (1.2, -1.2)], 5.98, UPPER)
    parapet(m, (1.2, -10.4), (E, -10.4), 5.98, .98, UPPER)
    parapet(m, (E, -10.12), (E, -1.48), 5.98, .66, UPPER)
    parapet(m, (E, -1.2), (1.2, -1.2), 5.98, .62, UPPER)
    parapet(m, (1.2, -1.48), (1.2, -10.12), 5.98, .3, UPPER)
    unit(m, 8.0, -7.0, 5.98, 1.6, 1.6, .92)
    a, b, y0, y1 = .68, E, S, -10.4
    lo, hi = 3.75, 4.9
    m.quad((a, y0, FOOT), (b, y0, FOOT), (b, y0, lo), (a, y0, lo), REAR)
    m.quad((b, y0, FOOT), (b, y1, FOOT), (b, y1, hi), (b, y0, lo), REAR)
    m.quad((a, y1, FOOT), (a, y0, FOOT), (a, y0, lo), (a, y1, hi), REAR)
    m.quad((a, y1, FOOT), (a, y1, hi), (1.2, y1, hi), (1.2, y1, FOOT), REAR)
    m.quad((a, y0, lo), (b, y0, lo), (b, y1, hi), (a, y1, hi), 'b9b9b3')


def two_storey(m):
    """North block, the tallest part, with a roof falling gently to the rear."""
    x, y = 2.9, 4.3
    ring = [(W, y), (x, y), (x, N), (W, N)]
    m.sides(ring, FOOT, ring, 6.72, UPPER)
    m.quad((W, y, 7.08), (x, y, 6.72), (x, N, 6.72), (W, N, 7.08), ROOF)
    for a, b, h in [((x, y), (x, N), .18), ((W, N), (W, y), .98),
                    ((W+.28, y), (x-.28, y), .72), ((x-.28, N), (W+.28, N), .98)]:
        parapet(m, a, b, 6.72, h, UPPER)


def street_front(m):
    # South to north along the street the wall reads as five bays and a door.
    w = m.wall((W, 4.3), (W, -10.4))
    if m.detail:
        w.box(w.length/2, -.28, w.length, .1, .6, '8d867c', .05)
    pitch = w.length/5
    for i in range(5):
        s = pitch*(i+.5)
        if i == 2:
            door(m, w, s, -.02, 1.85, 2.5, lit=True)
            if m.detail:
                for sign in (-1, 1):
                    m.light(*w.xy(s+sign*1.18, .3), 2.05, 2.4, 'ffbd7a', True)
        else:
            opening(m, w, s, .5, 2.22, 2.02, ROOM if i in (1, 4) else DARK,
                    mullions=1, transom=.46)
        if m.detail and i:
            w.box(pitch*i, .32, .34, .16, 4.05, STUCCO, .06)
    # Shallow blade canopy over the sidewalk.
    w.box(w.length/2, 2.72, w.length-.3, .95, .17, INK, .475)
    if m.detail:
        for i in range(6):
            s = .4+(w.length-.8)*i/5
            m.wire(w.pt(s, 2.9, .82), w.pt(s, 3.95, .13), .016, '33363a')
    # Narrow north bar with windows to the upper room.
    q = m.wall((W, N), (W, 4.3))
    door(m, q, 5.55, .02, 1.3, 2.4)
    opening(m, q, 2.55, .72, 3.1, 1.75, ROOM, mullions=2)
    if m.detail:
        q.box(q.length/2, 3.38, q.length, .2, .2, COPING, .07)
        m.light(*q.xy(4.5, .3), 2.3, 2.2, 'ffb46e', True)
    for i in range(3):
        opening(m, q, 1.42+2.17*i, 4.28, 1.35, 1.75, ROOM if i == 1 else DARK)
    # Upper room facing the lower roof.
    p = m.wall((W, 4.3), (2.9, 4.3))
    for i in range(4):
        opening(m, p, 2.05+2.6*i, 4.72, 1.7, 1.38, ROOM if i == 2 else DARK, sill=False)
    # Solid rear walls have only small service openings.
    r = m.wall((.68, S), (E, S))
    door(m, r, 2.1, -.2, 1.05, 2.15)
    if m.detail:
        opening(m, r, 6.2, 1.55, 1.2, .8, DARK, mullions=0)


def patio(m):
    """Open canopy on the south side, sloping away from the main wall."""
    a, b, y0, y1 = -10.35, .55, -13.15, -10.42
    lo, hi, t = 2.5, 2.88, .14
    p, q = [(a, y0), (b, y0), (b, y1), (a, y1)], [lo, lo, hi, hi]
    top = [(*v, z) for v, z in zip(p, q)]
    low = [(*v, z-t) for v, z in zip(p, q)]
    m.quad(*top, 'd9d9d4')
    m.quad(*low[::-1], '9d8c76')
    for i in range(4):
        j = (i+1) % 4
        m.quad(low[i], low[j], top[j], top[i], INK)
    for i in range(5 if m.detail else 3):
        x = a+.12+(b-a-.24)*i/(4 if m.detail else 2)
        m.box(x, y0+.14, FOOT, .12, .12, lo-t-FOOT, INK, top=False, bottom=False)
    m.box((a+b)/2, (y0+y1)/2, FOOT, b-a, y1-y0, FOOT*-1-.16, 'b1a898', bottom=False)
    w = m.wall((-1.89-8.92, -10.4), (-1.89, -10.4))
    for i in range(3):
        opening(m, w, 1.75+2.75*i, .25, 1.9, 2.0, ROOM if i == 1 else DARK, sill=False)
    if not m.detail:
        return
    # Slatted screen toward the alley and low planter at the sidewalk.
    m.box(a+.2, -11.95, -.16, .34, 1.9, .72, INK, top='66784f', bottom=False)
    for i in range(4):
        x = a+.12+(b-a-.24)*(i+.5)/4
        for k in range(3):
            m.box(x, y0+.14, .12+.3*k, (b-a)/4-.2, .05, .1, '92785c')
    for i in range(4):
        x = -8.7+2.55*i
        m.box(x, -11.85, .5, .8, .8, .06, '8a684b')
        m.column(x, -11.85, -.16, .05, .66, INK, 5, cap=False)
        for sign in (-1, 1):
            m.box(x+sign*.72, -11.85, -.16, .42, .42, .46, '4b4f50', bottom=False)
        if i % 2:
            m.light(x, -11.85, .74, 1.7, 'ffbf80', True)


def build(m):
    main_roof(m)
    rear_roofs(m)
    two_storey(m)
    street_front(m)
    patio(m)
