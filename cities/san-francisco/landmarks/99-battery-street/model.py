"""99 Battery Street, the Donohoe Building. Local metres, Pine Street on +Y, Battery Street on +X. See source.json."""
from math import cos, sin, tau
from art import brick, glass, metal, warm, window

W, S, E, N = -15.8, -8.0, 14.05, 6.25     # brick wall planes from the laser returns
PLACE = dict(name="99 Battery Street", at=[-122.4000158, 37.7920771], angle=9.3,
             group="building", view=[1, 0, 11, 19.55, 52, 205], detail=54,
             replace=[[(-14.9, -7.6), (14.4, -7.6), (14.9, 7.4), (-14.9, 7.6)]])

BUFF, SIDE, JOINT, CREAM = brick("ccb99c"), brick("bcaa90"), "9c8d76", "d8ccb3"
COAL, COAL_TRIM, COAL_JOINT, LINE = "4a4f50", "3b4041", "34393a", "cfc2a8"
FRAME, IRON = metal("2f3335"), metal("4b4c49")
DARK, SHOP = glass("3f5462"), glass("394a52")
ROOM = (window("6b6a5c"), window("5e6764"), window("746c58"))
AMBER = warm("8f7550")
WHITE, BLACK = "e6e3da", "34373a"
DECK, COPING = "8e8580", "c3b59c"

REVEAL = .36
ROOF, RIM = 25.0, 26.1
FLOORS = ((6.2, 2.85), (10.4, 2.4), (14.0, 2.45), (17.85, 2.35), (21.2, 2.4))   # sill, height
PINE = [(2.48+3.53*i, 2.25) for i in range(8)]                                  # centre, width
BATTERY = [(2.34, 1.65), (5.5, 2.25), (9.14, 2.3), (12.3, 1.65)]
# Occupied rooms as (floor, bay). Both detail levels light the same ones.
LIT = {"pine": {(0, 1), (0, 2), (0, 5), (1, 4), (2, 0), (2, 6), (3, 3), (4, 1), (4, 7)},
       "battery": {(0, 3), (1, 1), (3, 2), (4, 0)}}


def rect(w, s, e, n):
    return [(w, s), (e, s), (e, n), (w, n)]


def slab(w, a, b, z, h, tint, out, back=0, ends=(1, 1), top=True, under=True):
    """A projecting block, leaving out the hidden face against the wall."""
    q, m = w.pt, w.model
    m.quad(q(a, z, out), q(b, z, out), q(b, z+h, out), q(a, z+h, out), tint)
    if top:
        m.quad(q(a, z+h, out), q(b, z+h, out), q(b, z+h, back), q(a, z+h, back), tint)
    if under:
        m.quad(q(a, z, back), q(b, z, back), q(b, z, out), q(a, z, out), tint)
    if ends[0]:
        m.quad(q(a, z, back), q(a, z, out), q(a, z+h, out), q(a, z+h, back), tint)
    if ends[1]:
        m.quad(q(b, z, out), q(b, z, back), q(b, z+h, back), q(b, z+h, out), tint)


def sash(m, w, name, f, b, s, wide, z, h):
    lit = (f, b) in LIT[name]
    w.panel(s, z, wide, h, ROOM[(f*5+b) % 3] if lit else DARK, -REVEAL+.03)
    if not m.detail:
        return
    at = -REVEAL+.07
    rail = z+h*(.7 if f == 0 else .48)
    w.panel(s, rail, wide, .13, FRAME, at)
    if f:
        w.panel(s, z, .17, h, FRAME, at+.01)
    else:
        w.panel(s, rail, .1, h*.3, FRAME, at+.01)
    for k in (-1, 1):
        w.panel(s+k*(wide/2-.05), z, .1, h, FRAME, at+.02)


def upper(m, w, name, bays):
    """Grooved brick piers with sunken spandrels, above a painted second floor."""
    piers = [0]+[x for s, k in bays for x in (s-k/2, s+k/2)]+[w.length]
    for i in range(0, len(piers), 2):
        a, b = piers[i], piers[i+1]
        ends = (i > 0, i < len(piers)-2)
        for z, top, tint, joint in ((6., 9.05, COAL, COAL_JOINT), (10.1, 23.7, BUFF, JOINT)):
            slab(w, a, b, z, top-z, tint, 0, -REVEAL, ends, False, False)
            if m.detail:
                n = round((top-z)/.62)
                for j in range(1, n):
                    w.panel((a+b)/2, z+j*(top-z)/n-.03, b-a, .06, joint, .02)
    for f, (z, h) in enumerate(FLOORS):
        for b, (s, k) in enumerate(bays):
            sash(m, w, name, f, b, s, k, z, h)
            if f:
                low = FLOORS[f-1][0]+FLOORS[f-1][1] if f > 1 else 10.1
                slab(w, s-k/2, s+k/2, low, z-low, BUFF, -.09, -REVEAL, (0, 0))
                if m.detail and f > 1:
                    w.panel(s, low+.22, k-.3, z-low-.5, SIDE, -.06)
                    slab(w, s-k/2, s+k/2, z-.12, .12, CREAM, .03, -.09, (0, 0))
    for b, (s, k) in enumerate(bays):
        slab(w, s-k/2, s+k/2, 6., .2, COAL, -.05, -REVEAL, (0, 0), under=False)
        slab(w, s-k/2, s+k/2, 23.6, .1, BUFF, 0, -REVEAL, (0, 0), top=False)


def crown(m):
    """Belts and cornice turn the street corner as continuous rings."""
    def ring(o):
        return rect(W, S, E+o, N+o)

    def band(profile, tint):
        for (a, z), (b, top) in zip(profile, profile[1:]):
            if z == top:
                big, small = max(a, b), min(a, b)
                flat = [(W, N+small), (E+small, N+small), (E+small, S), (E+big, S), (E+big, N+big), (W, N+big)]
                m.cap(flat[::-1] if b > a else flat, z, tint)
            else:
                r, q = ring(a), ring(b)
                for i in (1, 2):
                    m.quad((*r[i], z), (*r[i+1], z), (*q[i+1], top), (*q[i], top), tint)
        # Close the exposed west and south ends.
        for x, y, dx, dy, turn in ((W, N, 0, 1, 1), (E, S, 1, 0, -1)):
            for (a, z), (b, top) in zip(profile, profile[1:]):
                if z != top:
                    p = [(x+dx*o, y+dy*o, h) for o, h in ((0, z), (0, top), (b, top), (a, z))]
                    m.quad(*(p if turn > 0 else p[::-1]), tint)

    band([(0, 4.75), (.1, 4.75), (.1, 5.62)], COAL)
    band([(.1, 5.62), (.38, 5.72), (.38, 5.94)], COAL_TRIM)
    band([(.38, 5.94), (.38, 6.), (0, 6.)], LINE)
    band([(0, 9.05), (.1, 9.05), (.1, 9.62)], COAL)
    band([(.1, 9.62), (.3, 9.68), (.56, 9.86), (.56, 10.1), (0, 10.1)], COAL_TRIM)
    band([(0, 23.7), (.1, 23.7), (.1, 24.7)], CREAM)
    band([(.1, 24.7), (.42, 24.8), (.42, 25.1), (.92, 25.35), (1., 25.6), (1., RIM)], CREAM)
    if m.detail:
        for w in fronts(m):
            slab(w, 0, w.length, 23.85, .12, COPING, .17, .1, (1, 1))
            n = round(w.length/.62)
            for i in range(n):
                s = (i+.5)*w.length/n
                slab(w, s-.13, s+.13, 24.86, .22, COPING, .56, .42, under=False, top=False)


def fronts(m):
    return m.wall((E, N), (W, N)), m.wall((E, S), (E, N))


def shopfront(m, w, bays, street):
    """Iron pilasters, tall shop windows and transoms. Sign bands stay blank."""
    half = [0]+[(a[0]+b[0])/2 for a, b in zip(bays, bays[1:])]+[w.length]
    posts = [(max(0, h-.3), min(w.length, h+.3)) for h in half]
    posts[0], posts[-1] = (0, .5), (w.length-.5, w.length)
    for i, (a, b) in enumerate(posts):
        slab(w, a, b, -1.2, 5.95, COAL, .06, -REVEAL, (i > 0, i < len(posts)-1), under=False)
        if m.detail:
            c = (a+b)/2
            w.panel(c, .75, b-a-.24, 3.45, COAL_TRIM, .085)
            slab(w, a, b, 4.45, .3, COAL_TRIM, .16, .06, under=True)
            slab(w, a, b, -.6, 1.1, COAL_TRIM, .12, .06, under=False)
    for i in range(len(bays)):
        a, b = posts[i][1], posts[i+1][0]
        s, k = (a+b)/2, b-a
        pine = street == "pine"
        entry = pine and i in (0, 3, 7)
        lit = (i in (0, 1, 4, 7)) if pine else i == 3
        w.panel(s, 3.3, k, 1.45, AMBER if lit and i != 7 else SHOP, -REVEAL+.04)
        w.panel(s, .05, k, 3.1, COAL if entry else (ROOM[0] if lit else SHOP), -REVEAL+.03)
        slab(w, a, b, 3.1, .22, COAL_TRIM, -.1, -REVEAL, (0, 0))
        if entry:
            w.panel(s, .05, 1.7, 2.6, AMBER if i != 3 else SHOP, -REVEAL+.07)
            if m.detail:
                w.panel(s, .05, .14, 2.6, FRAME, -REVEAL+.1)
                for g in (-1.05, 1.05):
                    w.panel(s+g, .8, .32, 1.8, SHOP, -REVEAL+.07)
        else:
            slab(w, a, b, -1.2, 1.85, COAL, -.12, -REVEAL, (0, 0), under=False)
            if m.detail:
                w.panel(s, .65, .09, 2.45, FRAME, -REVEAL+.08)
        if pine and 0 < i < 7:
            awning(m, w, s)
    if street == "pine":
        s = (posts[0][1]+posts[1][0])/2
        m.light(*w.pt(s, 3.0, .9), 4.5, "ffbf84")
        office_door(m, w, (posts[7][1]+posts[8][0])/2)


def awning(m, w, s):
    """Eleven stripes on each sloping awning, 3.05 m wide and 1.2 m deep."""
    n, wide, back = 11, 3.05, .1
    step = wide/n
    for i in range(n):
        a, b = s-wide/2+i*step, s-wide/2+(i+1)*step
        tint = WHITE if i % 2 else BLACK
        m.quad(w.pt(a, 2.55, 1.2), w.pt(b, 2.55, 1.2), w.pt(b, 3.38, back), w.pt(a, 3.38, back), tint)
        m.quad(w.pt(a, 2.3, 1.2), w.pt(b, 2.3, 1.2), w.pt(b, 2.55, 1.2), w.pt(a, 2.55, 1.2), tint)
    a, b = s-wide/2, s+wide/2
    m.quad(w.pt(a, 2.53, 1.19), w.pt(a, 3.36, back), w.pt(b, 3.36, back), w.pt(b, 2.53, 1.19), BLACK)
    m.tri(w.pt(a, 2.55, 1.2), w.pt(a, 3.38, back), w.pt(a, 2.55, back), BLACK)
    m.tri(w.pt(b, 2.55, 1.2), w.pt(b, 2.55, back), w.pt(b, 3.38, back), BLACK)


def office_door(m, w, s):
    """West bay for the upstairs offices, with a plain framed panel and blank canopy."""
    slab(w, s-1.75, s+1.72, 4.62, 1.55, COAL, .24, 0)
    slab(w, s-1.3, s+1.3, 3.15, 1., BLACK, 1.15, 0)
    m.light(*w.pt(s, 2.9, .8), 4, "ffc98d")
    if m.detail:
        for k in (-1.38, 1.35):
            w.panel(s+k, 4.85, .56, 1.05, COAL_TRIM, .27)
            for i in range(8):
                at = [w.pt(s+k+.22*cos(tau*j/8), 5.37+.22*sin(tau*j/8), .3) for j in (i, i+1)]
                m.tri(w.pt(s+k, 5.37, .3), *at, IRON)


def fire_escape(m, w):
    """Five iron landings on the second bay from the corner, then a roof ladder."""
    a, b, out = 3.95, 8.05, 1.05
    levels = (5.95, 9.95, 13.3, 17.1, 20.85)
    for i, z in enumerate(levels):
        back = .57 if i == 1 else (.39 if i == 0 else 0)
        slab(w, a, b, z+(.18 if i < 2 else 0), .09, IRON, out, back)
        z += .27 if i < 2 else .09
        tops = (.95, .5) if m.detail else (.95,)
        for h in tops:
            m.wire(w.pt(a, z+h, out), w.pt(b, z+h, out), .03, "4b4c49")
            for s in (a, b):
                m.wire(w.pt(s, z+h, back), w.pt(s, z+h, out), .03, "4b4c49")
        if m.detail:
            for j in range(14):
                s = a+(b-a)*j/13
                m.wire(w.pt(s, z, out), w.pt(s, z+.95, out), .017, "4b4c49")
        if i+1 < len(levels):
            top = levels[i+1]+(.2 if i == 0 else 0)
            for d in (.55, .95):
                m.beam(w.pt(5.35, z, d), w.pt(6.4, top, d), .045, IRON, 3)
            if m.detail:
                for j in range(1, 10):
                    t = j/10
                    m.wire(w.pt(5.35+1.05*t, z+(top-z)*t, .55), w.pt(5.35+1.05*t, z+(top-z)*t, .95), .025, "4b4c49")
    for s in (7.35, 7.75):
        m.beam(w.pt(s, 20.94, 1.09), w.pt(s, 26.95, 1.09), .04, IRON, 3)
        m.beam(w.pt(s, 26.95, 1.09), w.pt(s, 26.15, -.2), .04, IRON, 3)
    if m.detail:
        for j in range(15):
            z = 21.3+j*.38
            m.wire(w.pt(7.35, z, 1.09), w.pt(7.75, z, 1.09), .022, "4b4c49")


def roof(m):
    inner = rect(W+.6, S+.55, E-.65, N-.6)
    m.cap(rect(W, S, E+1, N+1), RIM, COPING, [inner[::-1]])
    m.sides(inner[::-1], ROOF, inner[::-1], RIM, SIDE)
    m.cap(inner, ROOF, DECK)
    # Stair and lift house against the west parapet.
    m.box(-13.65, .4, ROOF, 3.05, 3.15, 3., SIDE, top="a9a29a", bottom=False)
    east = m.wall((-12.125, -1.175), (-12.125, 1.975))
    east.panel(2.2, ROOF+.05, .9, 2., FRAME, .03)
    # Low plant and a pipe run along the south side.
    m.box(-7., -5.2, ROOF, 3.6, 1.7, .65, metal("a8acab"), bottom=False)
    m.box(-9.6, -6.75, ROOF, 4.6, .75, .95, metal("9ca09f"), bottom=False)
    m.box(-13.9, -5.6, ROOF, 2.2, 1.7, 1.25, metal("b0b2ae"), bottom=False)
    m.box(-13.5, 3.5, ROOF, .7, .7, 1.45, metal("9ca09f"), bottom=False)
    if m.detail:
        m.column(-11.4, -4.2, ROOF, .22, .75, metal("b5b8b5"), 8)
        m.box(-4.4, -5.6, ROOF, .7, .7, .5, metal("b5b8b5"), bottom=False)
        for k in (-8.1, -7., -5.9):
            m.box(k, -5.2, ROOF+.65, .8, 1.3, .08, metal("6f7677"), bottom=False)


def build(m):
    # The body sits at the back of the window reveals on the two streets.
    for i, (a, b) in enumerate((((E, S), (E, N)), ((E, N), (W, N)), ((W, N), (W, S)), ((W, S), (E, S)))):
        w = m.wall(a, b)
        out = -REVEAL if i < 2 else 0
        m.quad(w.pt(0, -1.2, out), w.pt(w.length, -1.2, out), w.pt(w.length, RIM, out), w.pt(0, RIM, out),
               SIDE)
    pine, battery = fronts(m)
    upper(m, pine, "pine", PINE)
    upper(m, battery, "battery", BATTERY)
    shopfront(m, pine, PINE, "pine")
    shopfront(m, battery, BATTERY, "battery")
    crown(m)
    fire_escape(m, pine)
    roof(m)
