"""Painted townhouses and the slate-roofed corner turret at 19th and M Streets NW."""
from math import cos, pi, sin, tau

from art import brick, glass, warm, metal, shingle, circle, edges
from details import cafe

PLACE = dict(
    name='19th & M Rowhouses',
    at=[-77.043149, 38.9059283],
    angle=0,
    group='attraction',
    detail=46,
    replace=[[0, 0, 7, 7]],
    view=[-2, -2, 6.5, 19.45, 57, 47],
)

BLUE, MAROON = brick("8fa3bd"), brick("8a4a4e")
ROSE, BUFF = brick("b98a80"), brick("cf9f62")
CREAM, RED = brick("dcdabd"), brick("8f5647")
SLATE, SLATE2 = shingle("5d6670"), shingle("6e767c")
TRIM, STONE = "eeebdd", "d8d2c0"
MEMBRANE, GRAVEL, IRON = "aeaea8", "85827c", metal("2c2f33")
PANE = [glass("3c4a57"), glass("465664"), glass("34414d")]
LAMP = warm("6a5a48")

EAVE, FLAT = 8.9, 12.7          # street eave and the surveyed median roof
BLOCK, TOP = 15.5, 17.75        # rear block and its tallest duct
W = -10.07                      # 19th Street wall
S = -16.7                       # M Street wall


def opening(w, s, z, wide, h, k=0, on=False, sill=True):
    """White sash with a meeting rail. Same panes at both scales."""
    w.panel(s, z-.1, wide+.26, h+.22, TRIM, .05)
    w.panel(s, z, wide, h, LAMP if on else PANE[k % 3], .09)
    if w.model.detail:
        w.panel(s, z+h*.5-.04, wide, .09, TRIM, .12)
        if sill:
            w.box(s, z-.24, wide+.42, .2, .14, STONE, .1)


def slope_roof(m, a, b, run, z, top, paint, ends, back):
    """Steep slate slope above the wall a-b and a flat roof running back."""
    w = m.wall(a, b)
    n = w.length
    over = .34
    m.quad(w.pt(0, z, over), w.pt(n, z, over), w.pt(n, top, -run), w.pt(0, top, -run), paint)
    m.quad(w.pt(0, z, over), w.pt(0, z, -back), w.pt(n, z, -back), w.pt(n, z, over), TRIM)
    for s, tint in ((0, ends[0]), (n, ends[1])):
        if not tint:
            continue
        ring = [w.pt(s, z, over), w.pt(s, top, -run), w.pt(s, top, -back), w.pt(s, z, -back)]
        m.quad(*(ring if s == 0 else ring[::-1]), tint)
    # painted cornice, gutter and the pale membrane behind the ridge
    w.box(n/2, z-.42, n, .3, .42, TRIM, .15)
    if m.detail:
        w.box(n/2, z-.02, n, .13, .14, IRON, over+.04)
        w.box(n/2, top-.04, n, .24, .13, "a9aaa5", -run)
    return w


def dormer(w, s, z, wide, h, cheek, gable=False, depth=2.2, on=False, k=0):
    """Slate-cheeked dormer. The body ends inside the roof slope."""
    m = w.model
    front = -.42
    w.box(s, z, wide, depth, h, cheek, front-depth/2, top=False)
    face = w
    def pane(width, height, lift):
        m.quad(*[face.pt(s+u, z+v, front+.05) for u, v in
                 ((-width/2-.12, lift-.1), (width/2+.12, lift-.1),
                  (width/2+.12, lift+height+.1), (-width/2-.12, lift+height+.1))], TRIM)
        m.quad(*[face.pt(s+u, z+v, front+.09) for u, v in
                 ((-width/2, lift), (width/2, lift), (width/2, lift+height),
                  (-width/2, lift+height))], LAMP if on else PANE[k % 3])
        if m.detail:
            face.panel(s, z+lift+height*.5-.04, width, .08, TRIM, front+.12)
    pane(wide*.62, h*.62, h*.22)
    r = wide/2+.24
    if gable:
        peak = z+h+wide*.52
        a, b, c = front+.24, front-depth-.5, z+h-.06
        m.quad(w.pt(s-r, c, a), w.pt(s, peak, a), w.pt(s, peak, b), w.pt(s-r, c, b), SLATE2)
        m.quad(w.pt(s, peak, a), w.pt(s+r, c, a), w.pt(s+r, c, b), w.pt(s, peak, b), SLATE2)
        m.tri(w.pt(s-r, c, front+.02), w.pt(s+r, c, front+.02), w.pt(s, peak, front+.02), cheek)
    else:
        w.box(s, z+h, 2*r, depth+.6, .16, TRIM, front-depth/2+.12, top=SLATE2)


def canted_bay(m, y0, y1, z, top, paint, base):
    """Three-sided 19th Street bay with a small hipped slate roof."""
    x = -11.1
    ring = [(W, y0), (W, y1), (x, y1-.92), (x, y0+.92)]
    m.prism(ring, -1, top, paint, cap=False)
    eave = [(W, y0-.25), (W, y1+.25), (x-.3, y1-.78), (x-.3, y0+.78)]
    ridge = [(W, y0+.7), (W, y1-.7), (W-.12, y1-1.2), (W-.12, y0+1.2)]
    m.prism(eave, top, top+1.0, SLATE, roof=ridge, bottom=True)
    for i, w in enumerate(m.walls(ring)):
        if i == 0:
            continue
        mid = w.length/2
        wide = 1.25 if i == 2 else .62
        opening(w, mid, 2.45, wide, 2.35, i, on=(i == 2 and paint is ROSE))
        opening(w, mid, .25, wide, 1.05, i+1, sill=False)
        if m.detail:
            w.panel(mid, top-.16, w.length, .16, TRIM, .06)
            if base:
                w.panel(mid, -.6, w.length, 1.75, base, .03)


def arched_door(w, s, z):
    w.arch(s, z, 1.62, 2.75, "5f3a3b", .05, 8 if w.model.detail else 4)
    w.arch(s, z, 1.32, 2.58, "1f2226", .09, 8 if w.model.detail else 4)


def stoop(m, x, y, wide, top, run, paint, n):
    """Solid west-facing steps descending from the 19th Street wall."""
    n = n if m.detail else 3
    for i in range(n):
        m.box(x-run*(i+.5)/n, y, -.6, run/n, wide, top*(n-i)/n+.6, paint, bottom=False)


def railing(m, a, b, h=.95):
    if not m.detail:
        return
    m.beam((*a[:2], a[2]+h), (*b[:2], b[2]+h), .035, IRON, 4)
    n = max(2, round(((b[0]-a[0])**2+(b[1]-a[1])**2)**.5/.62))
    for i in range(n+1):
        x, y, z = (p+(q-p)*i/n for p, q in zip(a, b))
        m.beam((x, y, z), (x, y, z+h), .022, IRON, 3)


def nineteenth_street(m):
    # Two houses share a chimney line. Their bays follow the survey steps.
    m.prism([(W, 10.85), (2.4, 10.85), (2.4, 17.13), (-10.08, 16.85)], -1, EAVE, BLUE, cap=False)
    m.prism([(W, 4.75), (-3.2, 4.75), (-3.2, 10.85), (W, 10.85)], -1, EAVE, MAROON, cap=False)
    blue = slope_roof(m, (W, 16.85), (W, 10.85), 2.15, EAVE, 12.45, SLATE, (RED, None), 12.45)
    red = slope_roof(m, (W, 10.85), (W, 4.75), 2.15, EAVE, 12.45, SLATE, (None, None), 6.85)
    m.cap([(W+2.15, 10.85), (2.4, 10.85), (2.4, 17.13), (W+2.15, 16.85)], 12.45, MEMBRANE)
    m.cap([(W+2.15, 4.75), (-3.2, 4.75), (-3.2, 10.85), (W+2.15, 10.85)], 12.45, MEMBRANE)
    # the rear of the blue house shows above the low northeast wing
    m.quad((2.38, 10.85, EAVE), (2.38, 17.1, EAVE), (2.38, 17.1, 12.45), (2.38, 10.85, 12.45), RED)
    # exposed common-brick alley wall
    alley = m.wall((2.4, 17.13), (-10.08, 16.85))
    alley.panel(alley.length/2, -1, alley.length, EAVE+1, RED, .03)
    for i, s in enumerate((2.4, 5.6, 8.9)):
        opening(alley, s, 2.7, .8, 1.7, i)
        opening(alley, s, 6.1, .8, 1.5, i+1)
    canted_bay(m, 12.84, 16.6, -1, 5.25, BLUE, None)
    canted_bay(m, 5.0, 8.65, -1, 5.25, ROSE, "74393f")
    for w, big, small, door, shutter, k in ((blue, 2.15, 4.75, 4.9, "a5805a", 0),
                                          (red, 3.95, 1.25, 1.2, "33343a", 1)):
        opening(w, big, 6.45, 1.35, 1.45, k, on=k == 0)
        opening(w, small, 6.6, .8, 1.25, k+1)
        for s, half in ((big, .675), (small, .4)):
            for j in (-1, 1):
                w.panel(s+j*(half+.36), 6.4, .42, 1.5, shutter, .1)
        arched_door(w, door, 1.75)
        dormer(w, big, 9.55, 2.5, 1.95, SLATE2, k=k, on=k == 1)
    stoop(m, W, 10.85, 3.5, 1.75, 2.5, "8a4d45", 8)
    for y in (12.5, 10.85, 9.2):
        railing(m, (W-.15, y, 1.75), (W-2.4, y, .25))
    # Black awning over the north door.
    q = [blue.pt(3.95, 4.95, .1), blue.pt(5.85, 4.95, .1), blue.pt(5.85, 4.0, 1.5), blue.pt(3.95, 4.0, 1.5)]
    m.quad(q[3], q[2], q[1], q[0], "25282d")
    blue.box(4.9, 3.72, 1.9, .06, .3, "25282d", 1.5)
    # Low brick terrace in front of the north house.
    m.box(-15.1, 14.75, -.6, 4.6, 4.2, 1.25, brick("7d8078"), top="aaa9a1", bottom=False)
    if m.detail:
        t = m.walls([(-17.4, 12.65), (-12.8, 12.65), (-12.8, 16.85), (-17.4, 16.85)])
        for w in (t[0], t[2], t[3]):
            w.box(w.length/2, .65, w.length, .32, .32, "8f8f88", -.16)

    # Buff brick house: projecting centre, oval window and three shed dormers.
    y0, y1 = -3.2, 4.75
    m.prism([(W, y0), (-3.2, y0), (-3.2, y1), (W, y1)], -1, EAVE, BUFF, cap=False)
    buff = slope_roof(m, (W, y1), (W, y0), 2.3, EAVE, 12.7, SLATE, (MAROON, None), 6.85)
    m.cap([(W+2.3, y0), (-3.2, y0), (-3.2, y1), (W+2.3, y1)], 12.7, "a19f97")
    mid = buff.length/2
    buff.box(mid, -1, 2.55, .62, EAVE+.55, BUFF, .31, top=TRIM)
    buff.box(mid, EAVE-.5, 2.85, .3, .3, TRIM, .55)
    for i, s in enumerate((1.3, mid, buff.length-1.3)):
        off = .62 if i == 1 else 0
        face = m.wall(buff.xy(0, off), buff.xy(buff.length, off))
        opening(face, s, 3.1, 1.02, 2.35, i, on=i == 2, sill=False)
        if i != 1:
            opening(face, s, 6.35, .98, 1.6, i+1)
            opening(face, s, .15, 1.05, 2.05, i, sill=False)
        if m.detail:
            face.box(s, 3.02, 1.5, .34, .06, IRON, .2)
            face.box(s, 3.88, 1.5, .05, .06, IRON, .36)
            for j in range(9):
                face.box(s-.72+j*.18, 3.05, .035, .035, .85, IRON, .36)
        dormer(buff, s, 9.6, 1.5, 1.85, SLATE2, k=i, on=i == 0)
    n = 14 if m.detail else 8
    for r, h, tint, out in ((.55, .82, "b78a55", .67), (.42, .68, PANE[1], .7)):
        c = buff.pt(mid, 7.15, out)
        ring = [buff.pt(mid+r*cos(tau*i/n), 7.15+h*sin(tau*i/n), out) for i in range(n)]
        for a, b in edges(ring):
            m.tri(c, a, b, tint)
    buff.box(mid, 2.42, 3.0, 1.1, .36, STONE, .95)
    buff.panel(mid, 0, 1.15, 2.2, PANE[2], .67)
    for j in (-1, 1):
        m.column(*buff.xy(mid+j*1.08, 1.12), -.6, .22, 3.02, STONE, 10 if m.detail else 5, cap=False)
    # The raking party walls stand just proud of the slate.
    for s, tint in ((.02, MAROON), (buff.length, TRIM)):
        m.beam(buff.pt(s, EAVE+.05, .36), buff.pt(s, 12.8, -2.3), .17, tint, 4)
    m.box(-7.3, 4.75, 12.4, 1.5, .62, 1.25, RED)
    if m.detail:
        for j in (-1, 0, 1):
            m.column(-7.3+j*.45, 4.75, 13.65, .14, .32, "b4664d", 6)


def corner(m):
    # Shell of the corner house, open at the turret.
    shell = [(W, -13.6), (-5.6, -13.6), (-5.6, S), (10.62, S), (10.5, -6), (-3.2, -6),
             (-3.2, -3.2), (W, -3.2)]
    m.prism(shell, -1, EAVE, CREAM, cap=False)
    west = slope_roof(m, (W, -3.2), (W, -13.6), 2.3, EAVE, FLAT, SLATE, (None, None), 6.85)
    south = slope_roof(m, (-5.6, S), (4.5, S), 2.6, EAVE, FLAT, SLATE, (SLATE, None), 10.7)
    east = slope_roof(m, (4.5, S), (10.6, S), 3.7, EAVE, FLAT-.12, SLATE2, (None, CREAM), 10.7)
    m.cap([(W+2.3, -13.6), (-5.6, S+2.6), (4.5, S+2.6), (4.5, -6), (-3.2, -6),
           (-3.2, -3.2), (W+2.3, -3.2)], FLAT, MEMBRANE)
    m.cap([(4.5, S+3.7), (10.6, S+3.7), (10.6, -6), (4.5, -6)], FLAT-.12, "b8b7b0")
    m.beam(east.pt(0, EAVE+.05, .36), (4.5, S+2.6, FLAT+.05), .13, TRIM, 4)
    for x in (-2.6, 4.5):
        m.box(x, -10, FLAT-.1, .22, 7.8, .34, "b4b4ae", bottom=False)

    # 19th Street side: raised door, paired small lights and one gabled dormer.
    opening(west, 1.7, 2.9, 1.7, 2.1, 0, on=True)
    opening(west, 1.7, 6.35, 1.5, 1.55, 1)
    for i, s in enumerate((4.75, 5.75)):
        opening(west, s, 6.7, .42, 1.05, i, on=i == 1)
    west.panel(4.7, 2.1, 2.1, 2.55, "24262a", .06)
    for j in (-.48, .48):
        west.panel(4.7+j, 2.2, .78, 2.2, LAMP, .1)
    west.box(4.7, 4.95, 3.5, 1.35, .62, "26282c", .7)
    dormer(west, 3.1, 9.55, 1.7, 1.5, SLATE2, gable=True, k=1)
    m.box(-11.5, -7.9, -.6, 2.9, 3, 2.7, brick("8b5b4a"), top="9a8f86", bottom=False)
    n = 9 if m.detail else 3
    for i in range(n):
        m.box(-12.1, -9.4-2.9*(i+.5)/n, -.6, 1.7, 2.9/n, 2.1*(n-i)/n+.6, brick("8b5b4a"), bottom=False)
    railing(m, (-12.9, -6.45, 2.1), (-12.9, -9.4, 2.1))
    railing(m, (-12.9, -9.4, 2.1), (-12.9, -12.3, .2))
    railing(m, (-11.3, -9.4, 2.1), (-11.3, -12.3, .2))

    # M Street: shallow bay beside the turret, glazed box bay and flat east front.
    ring = [(-2.3, S+.1), (-5.55, S+.1), (-4.9, S-.55), (-2.95, S-.55)]
    m.prism(ring, -1, EAVE-.45, CREAM, cap=False)
    for i, w in enumerate(m.walls(ring)):
        if i == 0:
            continue
        c, wide = w.length/2, 1.12 if i == 2 else .5
        opening(w, c, .7, wide, 1.6, i)
        opening(w, c, 3.45, wide, 2.15, i+1, on=i == 2)
        opening(w, c, 6.5, wide, 1.55, i)
    m.prism([(-2.1, S), (-5.75, S), (-5.0, S-.8), (-2.85, S-.8)], EAVE-.45, EAVE, TRIM, cap=SLATE, bottom=True)
    flat = m.wall((-2.3, S), (4.5, S))
    for i, s in enumerate((1.1, 3.6, 5.8)):
        opening(flat, s, 6.5, 1.45 if i == 1 else .85, 1.5, i, on=i == 0)
    opening(flat, 1.1, 3.5, .85, 1.9, 2)
    opening(flat, .95, .1, .95, 2.15, 0, sill=False)
    flat.box(4.0, -.6, 2.5, .95, 6.1, TRIM, .47, top=False)
    flat.box(4.0, 5.5, 2.85, 1.15, .22, "4a4d50", .5)
    bay = m.wall(flat.xy(0, .95), flat.xy(flat.length, .95))
    for z, h, tint in ((.15, 2.15, PANE[0]), (3.3, 2.0, LAMP)):
        for j in ((-.56, .56) if m.detail else (0,)):
            bay.panel(4.0+j, z, 1.0 if m.detail else 2.1, h, tint, .04)
    bay.panel(4.0, 2.45, 2.1, .68, "d2cfae", .04)
    front = m.wall((4.5, S), (10.6, S))
    for i, s in enumerate((1.05, 3.05, 5.05)):
        opening(front, s, .5, 1.25, 1.9, i, on=i == 1)
        opening(front, s, 3.45, 1.05, 2.05, i+1, on=i == 0)
        opening(front, s, 6.45, 1.0, 1.55, i+2)
    for i, x in enumerate((-3.9, -.7, 2.5)):
        dormer(south, x+5.6, 9.6, 1.55, 1.45, SLATE2, gable=True, k=i, on=i == 1)
    m.box(-5.0, -14.55, EAVE, 1.0, 1.0, 5.25, "d5cfba", bottom=False)
    if m.detail:
        m.box(-5.0, -14.55, 14.15, 1.22, 1.22, .2, STONE)
        m.box(-7.2, -8.4, FLAT, .7, .8, .85, RED, bottom=False)

    # Octagonal corner turret, a storey taller than the terrace.
    cx, cy, r = -8.3, -13.85, 2.98
    ring = circle(cx, cy, r, 8, pi/8)
    m.prism(ring, -1, 11.45, CREAM, cap=False)
    for i, w in enumerate(m.walls(ring)):
        # Faces run counterclockwise from northeast.
        c = w.length/2
        if i in (3, 4, 5):
            opening(w, c, 9.55, 1.2, 1.15, i, on=i == 4)
        if i in (3, 4):
            opening(w, c, 6.5, 1.28, 1.7, i, on=i == 3)
        if i in (3, 4):
            opening(w, c, 3.3, 1.42, 2.3, i, on=i == 4)
            opening(w, c, .55, 1.42, 1.65, i+1)
        if m.detail:
            w.panel(c, 11.13, w.length, .32, TRIM, .06)
    eave = circle(cx, cy, r+.42, 8, pi/8)
    m.cap(eave[::-1], 11.4, TRIM)
    m.prism(eave, 11.4, 11.58, "4b5157", cap=False)
    m.prism(eave, 11.58, 14.45, SLATE, roof=circle(cx, cy, .13, 8, pi/8))
    m.column(cx, cy, 14.35, .22, .22, "3c4247", 6)
    m.column(cx, cy, 14.57, .12, .75, "3c4247", 6, .02)

    # Lower door on M Street under an arched black iron canopy.
    door = m.wall((-9.75, S+.08), (-6.95, S+.08))
    door.panel(1.45, -.05, 1.5, 2.45, TRIM, .06)
    door.panel(1.45, 0, 1.05, 2.15, "25282b", .1)
    k = 6 if m.detail else 3
    arc = [(-9.75+2.9*i/k, 2.75+.5*sin(pi*i/k)) for i in range(k+1)]
    for (a, z), (b, y) in zip(arc, arc[1:]):
        lo, hi = S-1.55, S+.2
        m.quad((a, lo, z), (b, lo, y), (b, hi, y), (a, hi, z), "2b2e33")
        m.quad((a, hi, z-.07), (b, hi, y-.07), (b, lo, y-.07), (a, lo, z-.07), "1f2125")
    for x in (-9.55, -7.05):
        m.beam((x, S-1.35, 0), (x-.12 if x < -8 else x+.12, S-1.45, 2.8), .06, IRON, 4)
        railing(m, (x, S-.25, 0), (x, S-1.35, 0))


def rear(m):
    # Tall rear block with slate slopes toward both streets and a sunken plant deck.
    # One third in from 19th Street and half the survey depth from the alley.
    x0, x1, y0, y1 = -3.2, 10.45, -6, 10.85
    m.prism([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], EAVE, FLAT+.25, RED, cap=False)
    base = [(x0-.12, y0-.12), (x1, y0-.12), (x1, y1), (x0-.12, y1)]
    top = [(x0+2.0, y0+1.7), (x1, y0+1.7), (x1, y1), (x0+2.0, y1)]
    z = FLAT+.25
    for i, tint in enumerate((SLATE2, RED, RED, SLATE2)):
        a, b, c, d = base[i], base[(i+1) % 4], top[(i+1) % 4], top[i]
        m.quad((*a, z), (*b, z), (*c, BLOCK), (*d, BLOCK), tint)
    inner = [(x0+2.25, y0+1.95), (x1-.25, y0+1.95), (x1-.25, y1-.25), (x0+2.25, y1-.25)]
    m.cap(top, BLOCK, "b9b6ad", holes=[inner])
    for a, b in edges(inner):
        m.quad((*b, BLOCK-.5), (*a, BLOCK-.5), (*a, BLOCK), (*b, BLOCK), "9a968d")
    deck = BLOCK-.5
    m.cap(inner, deck, GRAVEL)
    # Generic even layout: a 5 by 5 condenser grid fills the north of the deck, with a duct run, exhaust hood and the duct at the high point
    for j in range(5):
        for i in range(5):
            x, y = 1.5+1.75*i, 2.0+1.75*j
            m.box(x, y, deck+.12, .92, .92, .82, "c6c5bd", bottom=False)
            if m.detail:
                m.column(x, y, deck+.94, .36, .05, "3d4144", 8)
        if m.detail:
            m.box(5.0, 2.0+1.75*j-.7, deck+.05, 7.6, .1, .1, "70706b", bottom=False)
    m.box(9.75, 5.5, deck, .62, 6.0, 1.05, "8f979b", bottom=False)
    m.box(0, 0, deck, 1.15, 1.5, 1.35, "9aa2a6", bottom=False)
    m.column(0, 2.0, deck, .38, TOP-deck, "939b9f", 10 if m.detail else 6)
    m.beam((0, .6, deck+.9), (0, 2.0, deck+1.25), .3, "939b9f", 6)
    m.box(5.5, -2.0, deck, 2.1, 1.2, 1.3, "8d5a4b", top="c0c0ba", bottom=False)
    m.box(2.0, -2.5, deck, 1.3, 1.3, 1.0, "c9c5b6", bottom=False)
    m.box(9.3, -2.0, deck, 1.0, 1.2, 1.55, RED, bottom=False)
    north = m.wall((x1, y1), (2.4, y1))
    for i, s in enumerate((1.7, 4.0, 6.3)):
        opening(north, s, 7.6, .95, 1.6, i, on=i == 1)
        opening(north, s, 11.0, .95, 1.4, i+1)
        opening(north, s, 13.4, .95, 1.2, i)

    # Low service wing on the alley with its own plant and an iron stair.
    m.prism([(2.4, y1), (10.42, y1), (10.41, 11.75), (9.02, 11.75), (8.83, 17.29), (2.4, 17.13)],
            -1, 6.4, RED, cap="7c7a76")
    alley = m.wall((8.83, 17.29), (2.4, 17.13))
    for i, s in enumerate((1.6, 4.4)):
        opening(alley, s, 3.6, .9, 1.6, i, on=i == 0)
    alley.panel(3.0, 0, 1.2, 2.2, "4a4d50", .06)
    m.box(4.1, 13.2, 6.4, 1.6, 1.8, 1.25, "a9aaa4", bottom=False)
    m.box(7.1, 13.0, 6.4, 1.9, 1.3, 1.0, "b7b5ad", bottom=False)
    m.column(6.4, 15.4, 6.4, .5, .9, "a4a8a7", 10 if m.detail else 6)
    if m.detail:
        for i in range(12):
            m.box(-2.4+i*.4, 17.5, 3.4+i*.26, .36, .75, .07, IRON)
        m.box(3.4, 17.55, 6.45, 2.4, .8, .1, IRON)
        for y in (17.2, 17.9):
            m.beam((-2.5, y, 4.2), (2.3, y, 7.35), .035, IRON, 4)


def build(m):
    nineteenth_street(m)
    corner(m)
    rear(m)
    if m.detail:
        for i, (x, y) in enumerate(((-15.2, -4.6), (-15.6, -8.2), (-15.1, -11.8), (-15.3, -.9))):
            cafe(m, x, y, .08, "c8364a", i*.7)
