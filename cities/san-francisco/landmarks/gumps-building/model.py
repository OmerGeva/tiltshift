"""Gump's Building, 246-268 Post Street. Metres. See source.json.

+X runs along Post Street toward Grant, +Y toward Campton Place. Z = 0 is the
sloping site's mid level, 21.4 m in the survey datum. Post Street lies lower.
"""
from math import cos, pi, sin
from art import glass, metal, standing_seam, window

PLACE = {'name': "Gump's Building",
         'at': [-122.4062191, 37.7888444],
         'angle': 9.04,
         'group': 'building',
         'view': [0, -12, 6, 19.1, 48, 44],
         'detail': 60,
         'replace': [[[-14, -18.3], [13.9, -18.3], [13.9, 18.3], [-14, 18.3]]]}

W, E, S, N = -14.4, 14.3, -19.3, 18.3      # party walls, Post front, alley
MID = -.05
STONE, TRIM, PALE = 'cdb294', 'dcc6a9', 'e6e6e6'
FRAME, DARK = '20242a', glass('46565f')
RED, ROOF, CURB = 'c3202e', '8d8f8f', 'a5a39d'
GROUPS = (-9.3, 0, 9.3)
BAYS = [MID+g+b for g in GROUPS for b in (-3.0, 0, 3.0)]
PIERS = [MID-13.95, MID-4.65, MID+4.65, MID+13.95]

# The same rooms glow at both detail levels.
SHOP = {0, 1, 3, 4, 5, 6, 8}
MEZZ = {4, 7}
UPPER = {3, 5, 8}
ALLEY = {(1, 0), (4, 1), (6, 0)}


def front(m):
    f = m.wall((W, S), (E, S))
    at = lambda x: x-W

    def arch(x, z, w, h, paint, out, n):
        f.arch(at(x), z, w, h, paint, out, n)

    # Pilasters, courses and the deep cornice shape the front at every scale.
    for x in PIERS:
        x = min(max(x, W+.42), E-.42)
        f.box(at(x), -2.2, .84, .5, 11.2, TRIM, .05)
        f.panel(at(x), .1, .42, 8.0, PALE, .37)
        f.box(at(x), 8.35, 1.08, .8, .6, PALE, .08)
    length = f.length
    f.box(length/2, 4.62, length, .36, .86, TRIM, .03)
    f.box(length/2, 9.0, length, .5, .4, TRIM, .05)
    f.panel(length/2, 9.4, length, .72, PALE, .1)
    f.box(length/2, 10.12, length, 1.5, .18, TRIM, .35)
    f.box(length/2, 10.3, length, 2.1, .3, TRIM, 0)

    for i, x in enumerate(BAYS):
        gumps = i > 5
        door = i in (4, 7)
        # Street level drops one metre between the west and east party walls.
        base = -.42-.037*(x-W)
        f.panel(at(x), base, 2.62, 2.75-base, FRAME, .08)
        shop = window('80786a') if i in SHOP else DARK
        if door:
            f.panel(at(x), base+.05, 1.7, 2.15-base, shop, .18)
        else:
            f.panel(at(x), base+.4, 2.36, 1.88-base, shop, .18)
        f.panel(at(x), 2.88, 2.52, 1.64, FRAME, .08)
        f.panel(at(x), 5.62, 2.24, .16, FRAME, .2)
        arch(x, 5.7, 2.12, 2.6, FRAME, .08, 10 if m.detail else 6)

        mezz = window('857a68') if i in MEZZ else DARK
        upper = window('857a68') if i in UPPER else DARK
        if m.detail:
            for d, w in ((-.94, .4), (0, 1.22), (.94, .4)):
                f.panel(at(x+d), 3.0, w, 1.4, mezz, .18)
            for d, w in ((-.72, .32), (0, .94), (.72, .32)):
                f.panel(at(x+d), 5.82, w, 1.32, upper, .18)
            # Fanlight in five panes over the transom.
            for j in range(5):
                a0, a1 = pi*(j+.07)/5, pi*(j+.93)/5
                p = lambda r, a: f.pt(at(x)+r*cos(a), 7.27+r*sin(a), .18)
                m.quad(p(.25, a0), p(.88, a0), p(.88, a1), p(.25, a1), upper)
        else:
            f.panel(at(x), 3.0, 2.28, 1.4, mezz, .18)
            f.panel(at(x), 5.82, 1.76, 1.32, upper, .18)
            arch(x, 7.05, 1.76, 1.08, upper, .2, 6)

        if gumps:                          # red awnings on the three east bays
            z, h, r, d = 7.2, .02, 1.12, .72
            steps = 8 if m.detail else 4
            rows = 3 if m.detail else 2
            pt = lambda a, b: f.pt(at(x)+r*cos(a), z+r*sin(a)*cos(b), .22+d*sin(a)*sin(b))
            for j in range(steps):
                for k in range(rows):
                    a0, a1 = pi*j/steps, pi*(j+1)/steps
                    b0, b1 = pi/2*k/rows, pi/2*(k+1)/rows
                    m.quad(pt(a0, b1), pt(a0, b0), pt(a1, b0), pt(a1, b1), RED)
            a, b = at(x)-1.27, at(x)+1.27
            m.quad(f.pt(a, 3.85, .95), f.pt(b, 3.85, .95), f.pt(b, 4.55, .2), f.pt(a, 4.55, .2), RED)
            m.tri(f.pt(a, 3.85, .2), f.pt(a, 3.85, .95), f.pt(a, 4.55, .2), RED)
            m.tri(f.pt(b, 3.85, .95), f.pt(b, 3.85, .2), f.pt(b, 4.55, .2), RED)

        if m.detail:
            # Moulded arch, imposts and keystone.
            c, inner, outer = at(x), 1.1, 1.36
            for j in range(12):
                a0, a1 = pi*j/12, pi*(j+1)/12
                p = lambda r, a: f.pt(c+r*cos(a), 7.24+r*sin(a), .16)
                m.quad(p(inner, a0), p(outer, a0), p(outer, a1), p(inner, a1), TRIM)
            for d in (-1.23, 1.23):
                f.panel(c+d, 5.62, .24, 1.5, TRIM, .14)
                f.box(c+d, 7.1, .32, .36, .16, TRIM, .06)
            f.box(c, 8.3, .32, .55, .68, PALE, .08)
            f.box(c, 2.72, 2.72, .3, .14, TRIM, .05)
            if not door:
                f.panel(c, base+.02, 2.36, .3, '6b6258', .16)
            else:
                f.panel(c, base+.05, .07, 2.05-base, FRAME, .27)

    # Slim ornamented strips between the three bays of each group.
    for g in GROUPS:
        for d in (-1.5, 1.5):
            x = at(MID+g+d)
            f.panel(x, 5.75, .4, 2.95, PALE, .2)
            f.panel(x, 2.95, .36, 1.5, PALE, .2)
            if m.detail:
                f.box(x, -2, .34, .3, 4.7, TRIM, .04)
                f.box(x, 8.55, .54, .5, .28, PALE, .08)
                for j in range(7):
                    f.box(x, 5.95+j*.37, .24, .16, .17, TRIM, .2)
                for j in range(4):
                    f.box(x, 3.08+j*.35, .22, .16, .16, TRIM, .2)

    if m.detail:
        for g in (-9.3, 9.3):
            f.panel(at(MID+g), 4.76, 8.1, .54, PALE, .28)
        for j in range(72):                 # dentils below the cornice
            f.box((j+.5)*length/72, 9.98, .18, .36, .14, TRIM, .22)
        for x in PIERS:                     # white globe lamps on the pilasters
            x = min(max(x, W+.42), E-.42)
            for z in (2.35, 5.05):
                m.ellipsoid(x, S-.44, z, .2, .16, .27, 'f0eee6', 8, 4)

    # Central canopy, surveyed top 5.05 m.
    f.box(at(MID), 4.67, 4.35, 1.9, .38, TRIM, .92)
    if m.detail:
        f.box(at(MID), 4.99, 4.5, 2.0, .08, PALE, .95)
    # Blank fascia above the central entrance.
    f.box(at(MID), 2.2, 2.6, .3, .62, '17191c', .2)

    # Blank blade banners hang square to the front.
    for x, c in ((PIERS[0]+.35, '24272c'), (PIERS[1], '24272c'),
                 (PIERS[2]+.2, RED), (PIERS[3]-.3, RED)):
        m.box(x, S-.85, 2.9, .09, .75, 2.9, c)
        if m.detail:
            for z in (2.95, 5.72):
                m.beam((x, S, z), (x, S-1.28, z), .035, FRAME, 4)


def parapet(m):
    y = S+.3
    m.box((W+E)/2, y, 10.0, E-W, .5, 1.72, STONE)
    m.box((W+E)/2, y, 11.72, E-W, .72, .15, TRIM)
    for i, x in enumerate(PIERS):
        x = min(max(x, W+.45), E-.45)
        m.box(x, y, 10.6, .9, .85, 1.36, TRIM)
        if m.detail:
            m.box(x, S-.17, 10.85, .5, .06, .75, PALE)
    # Low centre pediment with a shield-like boss, kept plain.
    a, b = PIERS[1]+.45, PIERS[2]-.45
    ring = [(a, 11.8), (b, 11.8), (b, 12.02), (1.0, 12.63), (-1.1, 12.63), (a, 12.02)]
    for q, sign in ((y-.36, 1), (y+.36, -1)):
        for i in range(1, len(ring)-1):
            t = [(px, q, pz) for px, pz in (ring[0], ring[i], ring[i+1])]
            m.tri(*(t if sign > 0 else t[::-1]), STONE)
    for (x0, z0), (x1, z1) in zip(ring[1:], ring[2:]+ring[:1]):
        m.quad((x0, y-.36, z0), (x0, y+.36, z0), (x1, y+.36, z1), (x1, y-.36, z1), TRIM)
    m.ellipsoid(MID, S-.1, 11.85, .52, .2, .78, TRIM, 8, 4)
    if m.detail:
        for g in GROUPS:
            for d in (-3.05, 0, 3.05):
                if g or d:
                    m.box(MID+g+d, S-.03, 11.0, 2.35, .14, .42, PALE)
            for d in (-1.52, 1.52):
                m.box(MID+g+d, y, 10.6, .42, .74, 1.22, TRIM)
        for side in (-1, 1):                # raised triangular panels
            x = MID+side*1.0
            m.beam((x, S-.08, 12.05), (MID+side*3.1, S-.08, 11.62), .06, PALE, 4)
            m.beam((x, S-.08, 11.62), (MID+side*3.1, S-.08, 11.62), .06, PALE, 4)
            m.ellipsoid(MID+side*.5, S-.12, 12.25, .2, .14, .3, TRIM, 6, 4)


def flag(m):
    x, y = -.15, -18.52
    m.column(x, y, 10.0, .11, 11.4, 'e8e6df', 8 if m.detail else 5, upper=.06)
    m.column(x, y, 21.4, .13, .14, metal('c9a955'), 6)
    n = 7 if m.detail else 3
    x0, w, top, h = x+.09, 2.5, 21.1, 1.45
    for i in range(n):
        lo, hi = top-h*(i+1)/n, top-h*i/n
        c = 'b5273a' if i % 2 == 0 else 'f1ede5'
        a, b = (x0, y), (x0+w, y+.35)
        m.quad((*a, lo), (*b, lo-.12), (*b, hi-.12), (*a, hi), c)
        m.quad((*b, lo-.12), (*a, lo), (*a, hi), (*b, hi-.12), c)
    for q, sign in ((-.05, 1), (.05, -1)):
        p = [(x0, y+q, top-.78), (x0+1.0, y+.14+q, top-.83),
             (x0+1.0, y+.14+q, top-.05), (x0, y+q, top)]
        m.quad(*(p if sign > 0 else p[::-1]), '2f4270')


def roofs(m):
    mid = 7.2
    # Front hall with party walls. Its roof falls gently toward Post Street.
    m.prism([(W, S), (E, S), (E, mid), (W, mid)], -3, 9.95, STONE, cap=False)
    m.quad((W, S, 9.8), (E, S, 9.8), (E, mid, 10.4), (W, mid, 10.4), ROOF)
    m.box(E-.17, (S+mid)/2+.3, 9.7, .34, mid-S-.6, 2.0, CURB)
    m.box(W+.17, (S+mid)/2+.3, 9.7, .34, mid-S-.6, 1.6, CURB)
    # Taller block on Campton Place, with its low parapet.
    m.box((W+E)/2, (mid+N)/2, -3, E-W, N-mid, 17.3, STONE, top=ROOF)
    for y in (mid+.2, N-.2):
        m.box((W+E)/2, y, 14.3, E-W, .4, .72, CURB)
    for x in (W+.2, E-.2):
        m.box(x, (mid+N)/2, 14.3, .4, N-mid-.8, .72, CURB)

    # Long gabled roof monitor over the hall.
    x0, x1, ridge, y0, y1 = -1.6, 4.1, 1.22, -8.8, mid
    seam = standing_seam('b7afa3')
    m.box((x0+x1)/2, (y0+y1)/2, 9.9, x1-x0+1.6, y1-y0, 1.4, CURB)
    m.box((x0+x1)/2, (y0+y1)/2, 11.3, x1-x0, y1-y0, 2.2, '9ba3a5', top=False)
    m.quad((x0-.1, y0-.1, 13.4), (ridge, y0-.1, 15.7), (ridge, y1, 15.7), (x0-.1, y1, 13.4), seam)
    m.quad((ridge, y0-.1, 15.7), (x1+.1, y0-.1, 13.4), (x1+.1, y1, 13.4), (ridge, y1, 15.7), seam)
    m.tri((x0, y0, 13.45), (x1, y0, 13.45), (ridge, y0, 15.62), TRIM)
    # The part of the far gable that clears the rear parapet.
    m.tri((x1, y1, 13.45), (x0, y1, 13.45), (ridge, y1, 15.62), TRIM)
    # Flat pale roof enclosure on the west side.
    m.box(-8.15, -1.3, 9.9, 3.6, 14.4, 3.65, 'a9b2b0', top='cbd2cf')
    # Plant along both party walls.
    m.box(-12.5, -1.6, 9.9, 1.3, 15.2, 1.95, metal('a9adab'))
    m.box(11.75, -6.0, 9.9, 1.8, 3.5, 3.6, metal('b9bdbd'))
    m.box(10.8, 4.2, 9.9, 4.2, 3.4, 3.4, 'a7a49d')
    for x, y, w, d, h in ((9.4, 14.3, 1.2, 1.2, 1.5), (8.5, 11.5, 1.1, 1.0, 1.1), (3.4, 8.7, 1.0, .9, 1.2)):
        m.box(x, y, 14.3, w, d, h, metal('bec2c2'))
    if m.detail:
        for x, side in ((x0, -1), (x1, 1)):  # clerestory panes, mostly dark
            for j in range(8):
                y = y0+1+j*1.93
                p = [(x+side*.07, y-.75, 11.65), (x+side*.07, y+.75, 11.65),
                     (x+side*.07, y+.75, 13.0), (x+side*.07, y-.75, 13.0)]
                m.quad(*(p if side > 0 else p[::-1]), DARK)
        m.beam((ridge, y0-.1, 15.68), (ridge, y1, 15.68), .07, CURB, 4)
        for j in range(4):
            m.box(11.75, -7.2+j*.8, 13.5, 1.3, .12, .1, '6d7476')
        for y in (-7, -3, 1, 4):
            m.box(-12.5, y, 11.85, .8, 1.1, .16, '757c7d')
        for x, y in ((-6, -14.5), (7.5, -13), (-3, 12), (-10, 13.5)):
            m.column(x, y, 9.9 if y < 0 else 14.3, .18, .7, metal('b8bcbb'), 7)


def alley(m):
    f = m.wall((E, N), (W, N))
    for i in range(8):
        s = f.length*(i+.5)/8
        for j, z in enumerate((5.2, 9.6)):
            if m.detail:
                f.panel(s, z-.1, 2.0, 2.5, TRIM, .08)
            f.panel(s, z, 1.7, 2.3, window('857a68') if (i, j) in ALLEY else DARK, .17)
            if m.detail:
                f.box(s, z-.2, 2.1, .3, .14, TRIM, .08)
                f.panel(s, z, .09, 2.3, FRAME, .25)
                f.panel(s, z+1.4, 1.7, .09, FRAME, .25)
        if i in (1, 5, 6):
            f.panel(s, .7, 2.3, 2.7, '5a5e60', .12)


def build(m):
    roofs(m)
    front(m)
    parapet(m)
    flag(m)
    alley(m)
