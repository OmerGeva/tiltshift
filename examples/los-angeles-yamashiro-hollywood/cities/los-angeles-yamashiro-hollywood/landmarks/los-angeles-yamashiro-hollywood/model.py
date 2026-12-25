"""Yamashiro, the 1914 Bernheimer villa on its hilltop above Hollywood.

The frame sits in the courtyard. The entrance front faces -Y. Z starts at the
forecourt, because the summit falls away below it on the other sides.
"""
from art import (ashlar, glass, leaf, lit, metal, pavers, rectangle,
                 standing_seam, warm, washed, water)


PLACE = dict(name="Yamashiro Hollywood", at=[-118.342122236, 34.105831868], angle=18.95,
             group="attraction", view=[-1, -5, 3.6, 19.42, 57, -47], detail=74,
             replace=[[(-20.8, -18.8), (18.4, -18.8), (18.4, -2.3), (20.9, -2.3), (20.9, 13.7),
                       (17.1, 13.7), (17.1, 24.1), (-13.6, 24.1), (-13.6, 19.4), (-20.8, 19.4)],
                      [-28.3, -15.4, -20.7, -7.6],
                      [(-17, -18.9), (-15.4, -25.3), (-8.4, -28.4), (-2.7, -29.2),
                       (2.2, -29.2), (8.1, -28.3), (14.2, -26.1), (14.9, -18.9)]],
             lot=dict(ground=[(-29, -16.4), (-19, -28.4), (-8, -33), (8, -33), (17, -29.5),
                              (22.6, -21), (21.2, -9), (20.95, 13.75), (17.3, 13.85), (17.2, 24.2), (16.2, 27.5), (-14.4, 27.5),
                              (-21.3, 20), (-21.3, -7.1), (-29, -7.1)],
                      surface="lawn",
                      driveway=dict(path=[[0, -29], [0, -32.9]], width=2.2, color="b7ada0")))

TILE = standing_seam("b4babb")
RIDGE = metal("c3c8c6")
CREST = "716a5d"
TIMBER = "493229"
SOFFIT = "4f3b31"
STUCCO = washed("eee5cf")
CREAM = "e9dfc8"
CAP = "d9d6c8"
RED = "a63a2c"
STONE = ashlar("8f897e")
FLAT = "a8aaa6"
DUCT = metal("c2c5c4")
DARK = glass("38444a")
ROOM = warm("9a6238")
SHADE = "a4a8a3"
PAVE = pavers("b7ada0")
ASPHALT = "77777a"
BULB = lit("ffcf92")
SHRUB = leaf("5f7d45")
BLOSSOM = "d99dba"

EAVE, MID, APEX = 6.32, 7.5, 9.85
CUSP = [(-3.6, 6.42), (-3, 6.62), (-2.5, 6.95), (-2, 7.36), (-1.45, 7.78), (-.8, 8.1), (0, 8.26),
        (.8, 8.1), (1.45, 7.78), (2, 7.36), (2.5, 6.95), (3, 6.62), (3.6, 6.42)]


def crest(m, x, y, z, h, along):
    """A frog-leg finial, simplified to a stepped plate."""
    w, d = (.9, .24) if along else (.24, .9)
    m.box(x, y, z, w, d, h*.6, CREST, bottom=False)
    if m.detail:
        m.box(x, y, z+h*.6, w*.55, d*.55 if d > .5 else d, h*.4, CREST, bottom=False)


class Wing:
    """A hipped roof with a gablet. S runs along the ridge, T to its left."""
    def __init__(self, m, x, y, half, turn):
        self.m, self.x, self.y, self.half, self.turn = m, x, y, half, turn

    def p(self, s, t, z):
        return (self.x-t, self.y+s, z) if self.turn else (self.x+s, self.y+t, z)

    def strip(self, low, high, tint):
        for a, b, c, d in zip(low, low[1:], high[1:], high):
            self.m.quad(self.p(*a), self.p(*b), self.p(*c), self.p(*d), tint)

    def eave(self, a, b, lift=(1, 1)):
        """Eave points from A to B, swept up at the free corners."""
        n = max(abs(b[0]-a[0]), abs(b[1]-a[1]))
        cuts = [(0, .36*lift[0]), (1.3/n, .13*lift[0]), (3.2/n, 0), (1-3.2/n, 0), (1-1.3/n, .13*lift[1]), (1, .36*lift[1])]
        return [(a[0]+(b[0]-a[0])*k, a[1]+(b[1]-a[1])*k, EAVE+z) for k, z in cuts]

    def side(self, eave, top, inner):
        self.strip(eave, top, TILE)
        low = [(s, t, z-.2) for s, t, z in eave]
        self.strip(low, eave, TIMBER)
        self.strip([(s, t, EAVE-.12) for s, t in inner], low, SOFFIT)

    def roof(self, ends, free):
        """ENDS are the eave ends, FREE marks which have a gablet."""
        m, h = self.m, self.half
        g = [e-(2.25 if k else -2.25) if f else e for e, k, f in zip(ends, (0, 1), free)]
        band = h-2.1
        for sign in (-1, 1):
            a, b = (ends[0], ends[1]) if sign < 0 else (ends[1], ends[0])
            u, v = (g[0], g[1]) if sign < 0 else (g[1], g[0])
            lift = free if sign < 0 else free[::-1]
            eave = self.eave((a, sign*h), (b, sign*h), lift)
            ks = [0]+[(e[0]-a)/(b-a) for e in eave[1:-1]]+[1]
            row = [(u+(v-u)*k, sign*band, MID) for k in ks]
            self.side(eave, row, [(u+(v-u)*k, sign*(h-1.9)) for k in ks])
            self.strip([row[0], row[-1]], [(u, 0, APEX), (v, 0, APEX)], TILE)
        for i, (e, f) in enumerate(zip(ends, free)):
            if not f:
                continue
            out = 1 if i else -1
            face, tip = g[i]-out*.32, g[i]
            eave = self.eave((e, -out*h), (e, out*h))
            ks = [(p[1]+out*h)/(2*out*h) for p in eave]
            row = [(tip, -out*band*(1-2*k), MID) for k in ks]
            self.side(eave, row, [(e-out*1.9, p[1]) for p in row])
            self.strip([row[0], row[-1]], [(face, -out*band, MID), (face, out*band, MID)], TILE)
            m.tri(self.p(face, -out*band, MID), self.p(face, out*band, MID), self.p(face, 0, APEX), TIMBER)
            q = face+out*.05
            for t0, t1 in ((-2.05, -.72), (.72, 2.05)):
                a, b = (t0, t1) if out > 0 else (t1, t0)
                za, zb = [MID+.2+max(0, (band-.75-abs(t))*.54) for t in (a, b)]
                m.quad(self.p(q, a, MID+.18), self.p(q, b, MID+.18), self.p(q, b, zb), self.p(q, a, za), STUCCO)
            a = -.55*out
            m.quad(self.p(q, a, MID+.22), self.p(q, -a, MID+.22), self.p(q, -a, MID+1.12), self.p(q, a, MID+1.12), DARK)
            for sign in (-1, 1):
                m.beam(self.p(tip, sign*band, MID+.06), self.p(tip, 0, APEX+.06), .17, TIMBER if m.detail else RIDGE, 4)
                m.beam(self.p(tip, sign*band, MID+.06), self.p(e, sign*h, EAVE+.45), .15, RIDGE, 4)
                crest(m, *self.p(tip+out*.12, sign*band, MID+.05), .55, self.turn)
                if m.detail:
                    crest(m, *self.p(e-out*.3, sign*(h-.3), EAVE+.4), .42, self.turn)
            crest(m, *self.p(tip-out*.1, 0, APEX+.2), .55, self.turn)
        a, b = self.p(g[0], 0, APEX-.12), self.p(g[1], 0, 0)
        w, d = abs(b[0]-a[0]) or .42, abs(b[1]-a[1]) or .42
        m.box((a[0]+b[0])/2, (a[1]+b[1])/2, a[2], w, d, .35, RIDGE, bottom=False)
        return g


def cusp(m, y, back, out):
    """The swept gable. OUT is -1 at the entrance and 1 in the courtyard."""
    pts = CUSP if m.detail else [CUSP[i] for i in (0, 2, 4, 6, 8, 10, 12)]
    pts = pts if out < 0 else pts[::-1]
    for (x1, z1), (x2, z2) in zip(pts, pts[1:]):
        m.quad((x1, y, z1), (x2, y, z2), (x2, back, z2), (x1, back, z1), TILE)
        m.quad((x1, y, z1-.34), (x2, y, z2-.34), (x2, y, z2), (x1, y, z1), TIMBER)
        m.quad((x2, y, z2-.34), (x1, y, z1-.34), (x1, back, z1-.34), (x2, back, z2-.34), SOFFIT)
        m.wire((x1, y+out*.07, z1-.02), (x2, y+out*.07, z2-.02), .05, BULB)
    crest(m, 0, y-out*.3, 8.26, .5, True)
    # Tie beam, posts and the lit wall behind the open pediment.
    f = m.wall((-3, back), (3, back)) if out < 0 else m.wall((3, back), (-3, back))
    f.panel(3, 6, 3.7, 1.5, STUCCO, .05)
    for s in (1.75, 3, 4.25):
        f.panel(s, 6, .22, 1.7, TIMBER, .12)
    f.panel(3, 6.62, .9, .62, DARK, .1)
    m.box(0, y-out*.35, 6.3, 5.3, .26, .24, RED if out < 0 else TIMBER)
    m.box(0, y-out*.35, 7.12, 2.9, .22, .2, TIMBER)
    for s in (-1.3, 1.3):
        m.box(s, y-out*.35, 6.5, .2, .2, .66, TIMBER, top=False, bottom=False)
    if m.detail:
        m.box(0, y-out*.12, 7.42, 1.5, .1, .34, CREST)


def battens(f, a, b, z, h, n, tint=STUCCO, out=.05):
    """Stucco between closely set dark posts."""
    if not f.model.detail:
        n = max(1, n//4)
    w = (b-a)/n
    for i in range(n):
        f.panel(a+(i+.5)*w, z, w-(.12 if f.model.detail else .3), h, tint, out)


def casement(f, s, z, w, h, on):
    f.panel(s, z, w, h, CREAM, .09)
    f.panel(s, z+.08, w-.17, h-.16, ROOM if on else DARK, .12)
    if f.model.detail:
        f.panel(s, z+.08, .07, h-.16, CREAM, .15)
        f.panel(s, z+h*.5, w-.17, .06, CREAM, .15)


def upper(f, marks, seed):
    """The clerestory storey between the verandah roofs and the main eaves."""
    for i, (a, b) in enumerate(zip(marks, marks[1:])):
        w, c = b-a-.42, (a+b)/2
        ww = min(1.75, w*.52)
        casement(f, c, 4.72, ww, 1.2, (i*5+seed) % 7 == 0)
        side = (w-ww)/2-.12
        for t in (-1, 1):
            battens(f, c+t*(ww/2+.12+side/2)-side/2, c+t*(ww/2+.12+side/2)+side/2, 4.62, 1.4, max(1, round(side/.42)))
        f.panel(c, 4.1, w, .4, STUCCO, .05)
    for s in marks:
        # Stacked brackets carry white metal caps below the eaves.
        f.box(s, 5.62, .24, 1.7, .26, TIMBER, .75)
        f.panel(s, 5.58, .27, .32, CAP, 1.62)
        if f.model.detail:
            f.box(s, 5.16, .24, 1.05, .24, TIMBER, .5)
            f.panel(s, 5.13, .27, .3, CAP, 1.05)


def court(f, marks, doors, seed):
    """Full height courtyard elevation. Horizontal timbers below, posts above."""
    for i, (a, b) in enumerate(zip(marks, marks[1:])):
        c, w = (a+b)/2, b-a-.32
        if i in doors:
            f.panel(c, 1.3, w, 2.5, TIMBER, .07)
            for j in range(4):
                f.panel(c+(j-1.5)*w/4, 1.42, w/4-.12, 2.26, ROOM if (j+seed) % 3 else DARK, .1)
        else:
            casement(f, c, 1.95, w*.46, 1.85, (i+seed) % 3 == 0)
            for t in (-1, 1):
                for j in range(5 if f.model.detail else 1):
                    f.panel(c+t*w*.375, 1.35+j*.5, w*.22, .4 if f.model.detail else 2.4, STUCCO, .05)
        battens(f, a+.16, b-.16, 4.15, .62, max(2, round(w/.42)))
        battens(f, a+.16, b-.16, 5, 1.05, max(2, round(w/.42)))
        if i not in doors:
            casement(f, c, 5.06, w*.42, .86, (i*2+seed) % 5 == 0)
    for s in marks:
        f.box(s, 5.55, .22, 1.1, .24, TIMBER, .5)
        f.panel(s, 5.52, .25, .28, CAP, 1.07)


def glazing(f, n, seed, base=0, top=3.02, sill=1.45):
    """Dining verandah: rough stone, a batten band, then picture windows."""
    m = f.model
    w = f.length/n
    for i in range(n):
        s = (i+.5)*w
        f.panel(s, sill+.08, w-.24, top-sill-.16, ROOM if (i*5+seed) % 7 in (0, 2, 5) else DARK, .05)
    battens(f, .1, f.length-.1, .9, .46, max(2, round(f.length/.62)))
    if m.detail:
        f.panel(f.length/2, base, f.length, .84, STONE, .07)


def verandahs(m):
    # Tiled front verandahs either side of the steps, hipped toward the entry.
    for sign, far in ((-1, -20.7), (1, 18.3)):
        near = sign*2.75
        a, b = min(near, far), max(near, far)
        inner = near+sign*.5
        lo, hi = min(inner, far+sign*-.45), max(inner, far+sign*-.45)
        m.prism([(lo, -18.15), (hi, -18.15), (hi, -13.2), (lo, -13.2)], 0, 3.02, TIMBER, cap=False)
        glazing(m.wall((lo, -18.15), (hi, -18.15)), 7, 1 if sign < 0 else 3)
        side = m.wall((hi, -18.15), (hi, -13.2)) if sign < 0 else m.wall((lo, -13.2), (lo, -18.15))
        glazing(side, 2, 2)
        ra, rb = (a+.5, b-1.35) if sign < 0 else (a+1.35, b-.5)
        eave = [(a, -18.72), (b, -18.72), (b, -13.95), (a, -13.95)]
        m.sides(eave, 2.94, eave, 3.12, TIMBER)
        m.quad(*[(*p, 2.94) for p in eave[::-1]], SOFFIT)
        r1, r2 = (ra, -16.45, 4), (rb, -16.45, 4)
        v1, v2 = (a, -15.2, 3.5), (b, -15.2, 3.5)
        m.quad((a, -18.72, 3.12), (b, -18.72, 3.12), r2, r1, TILE)
        m.quad(v2, v1, r1, r2, TILE)
        m.quad(v1, v2, (b, -13.6, 4.02), (a, -13.6, 4.02), TILE)
        m.tri((b, -18.72, 3.12), v2, r2, TILE)
        m.tri(v1, (a, -18.72, 3.12), r1, TILE)
        m.quad((a, -13.6, 4.02), (b, -13.6, 4.02), (b, -11.85, 4.06), (a, -11.85, 4.06), FLAT)
        for q in (a, b):
            y = [(q, -18.72, 3.12), (q, -13.95, 3.12), (q, -13.6, 4.02), (q, -15.2, 3.5)]
            m.quad(*(y if q == b else y[::-1]), TIMBER)
        m.box((ra+rb)/2, -16.45, 3.94, rb-ra, .24, .18, RIDGE, bottom=False)
        # Small cusped gables over the original window boxes.
        c = sign*9.9
        arc = [(-2.1, 4.12), (-1.5, 4.3), (-.95, 4.72), (0, 4.98), (.95, 4.72), (1.5, 4.3), (2.1, 4.12)]
        m.quad((c-1.5, -13.2, 4), (c+1.5, -13.2, 4), (c+.8, -13.2, 4.66), (c-.8, -13.2, 4.66), "b98a4e")
        for (x1, z1), (x2, z2) in zip(arc, arc[1:]):
            m.quad((c+x1, -13.35, z1), (c+x2, -13.35, z2), (c+x2, -11.85, z2), (c+x1, -11.85, z1), TILE)
            m.quad((c+x1, -13.35, z1-.2), (c+x2, -13.35, z2-.2), (c+x2, -13.35, z2), (c+x1, -13.35, z1), TIMBER)
    # West, east and south-east glass rooms under low flat roofs.
    m.prism([(-20.4, -13.6), (-15, -13.6), (-15, 19), (-20.4, 19)], 0, 3.38, TIMBER, cap=False)
    glazing(m.wall((-20.4, 19), (-20.4, -13.6)), 13, 4, top=3.2)
    glazing(m.wall((-15.1, 19), (-20.4, 19)), 2, 1, top=3.2)
    m.box(-17.85, 2.82, 3.38, 5.7, 33.1, .22, TIMBER, top=FLAT)
    for y, d in ((8.4, 15.4), (-10, 6.9)):
        m.box(-18.9, y, 3.6, 1.5, d, .4, FLAT if y < 0 else DUCT, bottom=False)
    m.box(-17.6, 8.4, 3.6, .75, 15, .82, DUCT, bottom=False)
    m.prism([(15, -2.1), (20.5, -2.1), (20.5, 13.5), (15, 13.5)], 0, 4.1, TIMBER, cap=False)
    e = m.wall((20.5, -2.1), (20.5, 13.5))
    glazing(e, 6, 1, top=3.9)
    glazing(m.wall((15, -2.1), (20.5, -2.1)), 2, 0, top=3.9)
    glazing(m.wall((20.5, 13.5), (15.1, 13.5)), 2, 2, top=3.9)
    m.prism([(15, -2.3), (20.9, -2.3), (20.9, 13.7), (15, 13.7)], 4.08, 4.32, TIMBER, cap=False)
    m.quad((15, -2.3, 4.88), (20.9, -2.3, 4.32), (20.9, 13.7, 4.32), (15, 13.7, 4.88), FLAT)
    m.tri((15, -2.3, 4.32), (20.9, -2.3, 4.32), (15, -2.3, 4.88), TIMBER)
    m.tri((20.9, 13.7, 4.32), (15, 13.7, 4.32), (15, 13.7, 4.88), TIMBER)
    m.box(16.75, -7.95, 0, 3.4, 11.3, 3.42, TIMBER, top=FLAT, bottom=False)
    glazing(m.wall((18.45, -13.6), (18.45, -2.3)), 4, 5, top=3.2)
    # Low pavilion at the south-west corner.
    m.box(-24.5, -11.5, 2.6, 7.6, 7.8, .24, TIMBER, top=FLAT)
    m.box(-24.3, -11.5, 0, 6.8, 7, 2.6, TIMBER, top=False, bottom=False)
    for a, b, n in (((-27.7, -15), (-20.9, -15), 3), ((-27.7, -8), (-27.7, -15), 3)):
        glazing(m.wall(a, b), n, 2, top=2.55)


def entry(m):
    for i in range(7 if m.detail else 3):
        n = 7 if m.detail else 3
        z = 1.24*(i+1)/n
        m.box(0, -14.3+i*2.2/n/2, 0, 4.6, 2.2-i*2.2/n, z, PAVE if i == n-1 else "a59d92", bottom=False)
    m.box(0, -12.6, 0, 4.7, 1.6, 1.25, PAVE, bottom=False)
    f = m.wall((-3, -11.9), (3, -11.9))
    f.panel(3, 1.25, 2.5, 2.42, TIMBER, .1)
    f.panel(3, 1.3, 1.02, 2.22, warm("b5603c"), .14)
    for t in (-1, 1):
        f.panel(3+t*.86, 1.3, .62, 2.22, "7d5a35", .14)
        if m.detail:
            for j in range(4):
                f.panel(3+t*.86, 2+j*.36, .46, .07, "c79c55", .17)
        f.panel(3+t*2.1, 1.62, .82, 1.78, washed("e8d9b4"), .1)
        for j in range(5 if m.detail else 2):
            f.panel(3+t*2.1, 1.7+j*(.36 if m.detail else .9), .8, .05, TIMBER, .13)
        f.box(3+t*2.76, 1.25, .34, .34, 4.6, TIMBER, .16)
        for j, z in enumerate((4.35, 4.95, 5.55)):
            f.box(3+t*2.76, z, .26, 1.1+j*.42, .24, TIMBER, .6+j*.2)
            f.panel(3+t*2.76, z-.03, .3, .3, "8fa596", 1.2+j*.41)
        m.beam((t*2.2, -15.2, .9), (t*2.2, -13.1, 2.1), .05, TIMBER, 4)
        m.light(t*1.6, -13.4, 3.6, 5, "ffcc8c")
    battens(f, .5, 5.5, 3.82, .52, 12)
    battens(f, .5, 5.5, 5.15, .8, 12)
    for s in (1.6, 3, 4.4):
        f.panel(s, 4.44, .95, .55, "b99a67", .12)
    # The hanging sign keeps its panel and frame, left blank.
    f.box(3, 4.95, .82, .14, 1.28, TIMBER, .75)
    f.panel(3, 5.03, .62, 1.12, "8b4a35", .84)


def northern(m):
    # The rebuilt service wing: flat roofs, plant and a parapet over the court.
    m.box(1.75, 20.6, 0, 30.5, 6.8, 3.98, "c9bfaa", top=FLAT, bottom=False)
    m.box(-.2, 20.55, 3.98, 22.2, 3.3, .85, "c9bfaa", top=FLAT, bottom=False)
    m.prism(rectangle(-.2, 16, 11.4, 6.6), 0, 4.62, TIMBER, cap=False)
    m.quad((-5.7, 12.6, 4.62), (5.3, 12.6, 4.62), (5.3, 19.3, 5.95), (-5.7, 19.3, 5.95), FLAT)
    m.quad((5.3, 19.3, 4.6), (-5.7, 19.3, 4.6), (-5.7, 19.3, 5.95), (5.3, 19.3, 5.95), "c9bfaa")
    m.box(-.2, 12.5, 4.1, 11.2, .24, 1.84, TIMBER, top=RIDGE)
    f = m.wall((5.4, 12.38), (-5.8, 12.38))
    battens(f, .2, 11, 5.15, .62, 22)
    # Tiled pent roof and the open audience room behind it.
    m.quad((5.5, 10.75, 4.35), (-5.9, 10.75, 4.35), (-5.9, 12.36, 5.05), (5.5, 12.36, 5.05), TILE)
    m.quad((5.5, 10.75, 4.17), (-5.9, 10.75, 4.17), (-5.9, 10.75, 4.35), (5.5, 10.75, 4.35), TIMBER)
    g = m.wall((5.3, 12.7), (-5.7, 12.7))
    for i in range(3):
        g.panel(1.9+3.6*i, 1.3, 3.1, 2.7, ROOM if i == 1 else DARK, .06)
    for x in (-3.9, -.2, 3.5):
        m.box(x, 11, 1.2, .3, .3, 3, TIMBER, top=False, bottom=False)
    for x, y, w, d, z, top in ((-4.5, 17.7, 2.1, 1.9, 5.4, 7.35), (1.9, 18, 1.9, 2.2, 5.4, 7.35),
                               (-1.3, 21.3, .9, 1, 4.83, 6.15), (.6, 21.3, .9, 1, 4.83, 6.2),
                               (13.5, 21.2, 1.4, 2.1, 3.98, 5.2)):
        m.box(x, y, z, w, d, top-z, DUCT, bottom=False)
        if m.detail:
            m.column(x, y, top, min(w, d)*.33, .1, "646a6b", 8)
    n = m.wall((17, 24), (-13.5, 24))
    for i in range(8):
        n.panel(1.9+i*3.8, 1.2, 1.5, 1.3, ROOM if i in (2, 5) else DARK, .05)


def garden(m):
    m.box(-.2, 4.5, 0, 13.4, 14, .7, SHRUB, bottom=False)
    walk = "8d7a69"
    for x, y, w, d in ((-6.1, 4.4, 1.5, 13.6), (5.7, 4.4, 1.5, 13.6), (-.2, -1.65, 10.3, 1.5), (-.2, 11.5, 10.3, 2.4)):
        m.box(x, y, .5, w, d, .75, walk, bottom=False)
    pond = [(-2.6, 1), (.4, .4), (2.6, 1.5), (3, 4.4), (1.3, 6.2), (.1, 4.2), (-1.9, 3.2)]
    m.cap(pond, .76, water("32545a"))
    m.box(1.2, 3.9, .98, 3.7, .95, .1, "6b4a3c")
    for t in (-.5, .5):
        m.beam((-.6, 3.9+t, 1.5), (3, 3.9+t, 1.5), .06, RED, 4)
    rail = [(-5.3, -.85), (4.9, -.85), (4.9, 10.25), (-5.3, 10.25)]
    for z in ((1.75, 2.15) if m.detail else (2.15,)):
        m.edge(rail, z, .06, RED, 4)
    if m.detail:
        for a, b in zip(rail, rail[1:]+rail[:1]):
            for i in range(4):
                m.box(a[0]+(b[0]-a[0])*i/4, a[1]+(b[1]-a[1])*i/4, 1.2, .13, .13, 1.12, RED, bottom=False)
        for x, y in ((-3.4, 5.4), (-2.4, 6.6), (-1.2, 7.6), (.2, 8.4), (-4.1, 4.1)):
            m.box(x, y, .72, .95, .7, .06, "b5aa97", angle=x, bottom=False)
        m.column(3.7, 7.6, .7, .2, .9, "a7a296", 6)
        m.column(3.7, 7.6, 1.6, .55, .4, "a7a296", 6, upper=.12)
    m.tree(-3.2, 3.6, .7, 3.6, "")
    for x, y, r in ((-4.2, .4, .7), (3.7, .2, .8), (-3.9, 8.8, .8), (3.6, 9.2, .7), (-.3, 7, .6)):
        m.dome(x, y, .68, r, r*1.1, SHRUB, 6, 2)
    for x, y in ((-3.9, 1.8), (3.6, 5.8)):
        m.light(x, y, 1.6, 4, "ffc98a")


def forecourt(m):
    ground = [(-17.6, -18.2), (-15.9, -25.7), (-8.6, -28.9), (-2.7, -29.8), (2.3, -29.8), (8.3, -28.8), (14.7, -26.5), (15.6, -18.2)]
    m.prism(ground, -.3, .07, ASPHALT)
    m.box(0, -31.2, -.3, 2.2, 3.4, .36, "b7ada0", bottom=False)
    m.box(0, -15.4, -.2, 6.6, 7, .29, PAVE, bottom=False)
    left = [(-2.8, -29.2), (-2.8, -18.85), (-17, -18.85), (-15.4, -25.3), (-8.4, -28.4)]
    right = [(2.3, -18.85), (2.3, -29.2), (8.1, -28.3), (14.2, -26.1), (14.9, -18.85)]
    for ring, n, s in ((left, 4.3, 3.98), (right, 3.9, 3.84)):
        # The fabric roofs tip gently toward the garden.
        high = lambda y: s+(n-s)*(y+29.2)/10.35
        for z, order, tint in ((0, 1, SHADE), (-.12, -1, SHADE)):
            path = [(*p, high(p[1])+z) for p in ring][::order]
            for i in range(1, len(path)-1):
                m.tri(path[0], path[i], path[i+1], tint)
        for p, q in zip(ring, ring[1:]+ring[:1]):
            m.quad((*p, high(p[1])-.24), (*q, high(q[1])-.24), (*q, high(q[1])), (*p, high(p[1])), TIMBER)
            m.column(*p, 0, .09, high(p[1])-.12, TIMBER, 4, cap=False)
        a, b = min(p[0] for p in ring), max(p[0] for p in ring)
        front = sorted(p for p in ring if p[1] < -19)
        for i in range(1, 6 if m.detail else 3):
            # Ribs run out to the curved front edge.
            x = a+(b-a)*i/(6 if m.detail else 3)
            for p, q in zip(front, front[1:]):
                if p[0] <= x <= q[0]:
                    y = p[1]+(q[1]-p[1])*(x-p[0])/(q[0]-p[0])
                    m.beam((x, y, high(y)+.04), (x, -18.9, high(-18.9)+.04), .06, "8d918c", 4)
        for x, y in ((a+4, -21.5), (b-4, -21.5), ((a+b)/2, -25.5)):
            m.light(x, y, 1.5, 2.3, "ffc489")
        for x, y in ((a+3.6, -21.6), (a+7, -21.6), (b-3, -21.6), (a+5.4, -25), (b-3, -25)):
            m.box(x, y, .07, 1.5, .85, .72, "6a4e3b", bottom=False)
    m.column(0, -24, .05, 1.25, .35, STONE, 10, cap=SHRUB)
    # The blossom tree that greets arrivals.
    m.beam((0, -24, .3), (.2, -24, 2.5), .2, "6d5646", 5)
    for x, y, z, w, d, h in ((-.75, -24.6, 3.2, 1.1, 1.2, .75), (.95, -23.5, 3.3, 1.15, 1.2, .75), (.1, -25.1, 3.7, 1.1, 1, .7),
                             (.3, -23.9, 4, 1.2, 1.3, .7), (-.6, -23, 3.5, .95, 1, .65)):
        if m.detail:
            m.beam((.15, -24, 2.3), (x, y, z), .09, "6d5646", 4)
        m.ellipsoid(x, y, z, w, d, h, BLOSSOM, 8 if m.detail else 6, 5 if m.detail else 3)


def grounds(m):
    # Clipped terraces and the tall bamboo screen behind the kitchens.
    for i in range(6):
        x = -8.6+i*3.6
        m.tree(x, 26.2+(i % 2)*.5, 0, 8.3+(i*7 % 4)*.3, "")
    m.tree(-18.6, -25.6, 0, 6.8, "")
    m.tree(20.6, -21.3, 0, 8.7, "cedar")
    for x, y, r in ((20.2, -11.2, 1), (20.6, -15.6, 1.2), (-20.6, -19.4, 1.3),
                    (-10.5, -30.4, 1), (9.8, -30.2, 1), (16.6, -26.6, 1), (4.4, -31.3, .9), (-4.4, -31.3, .9)):
        m.dome(x, y, -.05, r, r*.95, SHRUB, 7, 2)


def build(m):
    # Timber-framed body. Its bright panels sit in front of these dark walls.
    m.prism([(-15.1, -11.9), (15.1, -11.9), (15.1, -2.5), (-15.1, -2.5)], 0, EAVE, TIMBER, cap=False)
    m.prism([(-15.1, -2.5), (-6.9, -2.5), (-6.9, 17.2), (-15.1, 17.2)], 0, EAVE, TIMBER, cap=False)
    m.prism([(6.5, -2.5), (15.1, -2.5), (15.1, 17.2), (6.5, 17.2)], 0, EAVE, TIMBER, cap=False)
    south = Wing(m, 0, -7.5, 6.1, False)
    west = Wing(m, -10.95, 0, 5.36, True)
    east = Wing(m, 10.8, 0, 5.52, True)
    south.roof((-17.6, 17.6), (1, 1))
    west.roof((-7.3, 18.8), (0, 1))
    east.roof((-7.3, 18.8), (0, 1))
    f = m.wall((-15.1, -11.9), (15.1, -11.9))
    upper(f, [.2, 4.2, 8.2, 12], 0)
    upper(f, [18.2, 22, 26, 30], 3)
    upper(m.wall((15.1, -11.9), (15.1, 17.2)), [.2, 4.2, 8.3, 12.5, 16.7, 20.8, 24.9, 28.9], 2)
    upper(m.wall((-15.1, 17.2), (-15.1, -11.9)), [.2, 4.2, 8.3, 12.5, 16.7, 20.8, 24.9, 28.9], 4)
    upper(m.wall((15.1, 17.2), (6.5, 17.2)), [.2, 4.3, 8.4], 1)
    upper(m.wall((-6.9, 17.2), (-15.1, 17.2)), [.2, 4.1, 8], 5)
    court(m.wall((6.5, -2.5), (-6.9, -2.5)), [.2, 2.3, 4.2, 9.2, 11.1, 13.2], (2,), 1)
    court(m.wall((-6.9, -2.5), (-6.9, 12.6)), [.2, 3.9, 7.6, 11.3, 15], (2,), 0)
    court(m.wall((6.5, 12.6), (6.5, -2.5)), [.2, 3.9, 7.6, 11.3, 15], (1,), 2)
    cusp(m, -14.3, -10.4, -1)
    cusp(m, -1.15, -4.7, 1)
    entry(m)
    verandahs(m)
    northern(m)
    garden(m)
    forecourt(m)
    grounds(m)
    # Rafter ends give the long eaves their beat.
    if m.detail:
        for i in range(34):
            x = -16.5+i
            if abs(x) > 3.4:
                m.box(x, -13.42, EAVE-.26, .13, .5, .16, CAP, top=False)
        for i in range(19):
            for x in (-16.1, 16.12):
                m.box(x, -.7+i, EAVE-.26, .5, .13, .16, CAP, top=False)
    # The festoon lights that trace the roof after dark.
    y = -13.68
    for a, b in (((-15.3, -7.5, 10.12), (15.3, -7.5, 10.12)), ((-14.4, y, 6.3), (-3.6, y, 6.3)), ((3.6, y, 6.3), (14.4, y, 6.3)),
                 ((-17.6, y, 6.7), (-14.4, y, 6.3)), ((14.4, y, 6.3), (17.6, y, 6.7)),
                 ((-17.6, y, 6.85), (-15.35, -11.5, 7.8)), ((15.35, -11.5, 7.8), (17.6, y, 6.85))):
        m.wire(a, b, .045, BULB)
